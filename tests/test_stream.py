"""Uneven visits compared with the stable column path and independent positions."""
from concurrent.futures import ThreadPoolExecutor
from itertools import product

import numpy as np
import pytest

from windowjoin import Index

BLOCK = 65536
LO, HI = -(2**63), 2**63 - 1


def history(seed, initial_round):
    rng = np.random.default_rng(seed)
    keys = rng.integers(LO, HI + 1, BLOCK, dtype=np.int64)
    keys[:4] = LO, HI, 0, -1
    n = 8 * BLOCK + 39
    g = rng.choice(keys, n)
    if initial_round:
        g[:BLOCK] = rng.permutation(keys)
    return keys, g, np.arange(n, dtype=np.int64)


@pytest.mark.parametrize("initial", [True, False])
def test_all_rules_and_reversal(initial):
    keys, g, positions = history(61073, initial)
    # Ties cross multiple block boundaries and the tail is incomplete.
    t = (positions // 75001) * 19 - 52
    fast = Index(g, t)
    reference = Index(np.ma.array(g, mask=False), t)
    assert fast.strategy == "stream" and fast.layout == "packed"
    assert fast.nbytes <= 24 * len(g)
    assert reference.strategy == "columns"
    rng = np.random.default_rng(114)
    groups = rng.choice(np.r_[keys, 17], 2051)
    groups[:7] = [LO, HI, 0, -1, 17, 83, 19]
    ticks = rng.choice(np.r_[np.unique(t), LO, HI, 1, 2, 3], len(groups))
    masked = np.ma.array(groups, mask=np.arange(len(groups)) % 13 == 1)
    original = len(g)
    g[:] = 0
    t[:] = 0
    for direction, allow, policy, limit in product(
            ("backward", "forward", "nearest"), (True, False),
            ("directional", "first", "last"), (None, 0, 20, 2**64 - 1)):
        opts = dict(direction=direction, allow_exact_matches=allow, duplicates=policy, tolerance=limit)
        np.testing.assert_array_equal(fast.query(masked, ticks, **opts),
                                      reference.query(masked, ticks, **opts))
    m = original // 8 + 48
    qg = rng.choice(keys, m)
    qg[::113] = 17
    qt = np.sort(rng.integers(-80, 103, m))
    qt[2 * m // 3] = -80
    np.testing.assert_array_equal(fast.query(qg, qt), reference.query(qg, qt))
    assert fast.query([], []).size == 0


def test_empty_blocks_late_key_and_extreme_ticks():
    keys, g, pos = history(1729, False)
    # The last key appears only in the partial block. The first key
    # disappears for six blocks. The two large gaps exercise full int64 time.
    g[g == keys[-1]] = keys[23]
    g[g == keys[0]] = keys[24]
    g[BLOCK - 1] = g[7 * BLOCK + 3] = keys[0]
    g[-1] = keys[-1]
    t = np.where(pos < 4 * BLOCK, LO + pos, HI - (len(g) - 1 - pos))
    idx = Index(g, t)
    assert idx.strategy == "stream"
    assert idx.query([keys[0], keys[-1]], [0, 0]).tolist() == [BLOCK - 1, -1]
    assert idx.query([keys[0], keys[-1]], [0, 0], direction="forward").tolist() == [7 * BLOCK + 3, len(g)-1]
    assert idx.query([keys[-1]], [LO], direction="forward", tolerance=2**64 - 2)[0] == -1
    assert idx.query([keys[-1]], [LO], direction="forward", tolerance=2**64 - 1)[0] == len(g) - 1
    assert idx.query([keys[0]], [int(t[BLOCK - 1])], direction="nearest", allow_exact_matches=False)[0] == 7 * BLOCK + 3


def test_capacity_chain_limit_and_rejection():
    keys, g, t = history(432, True)
    k = keys[0]
    g[BLOCK:][g[BLOCK:] == k] = keys[1]
    g[BLOCK:BLOCK + 64] = k
    idx = Index(g, t)
    assert idx.strategy == "stream"
    assert idx.query([k], [BLOCK - 1], direction="forward")[0] == BLOCK
    assert idx.query([k], [BLOCK + 60], allow_exact_matches=False)[0] == BLOCK + 59
    g[BLOCK + 64] = k
    hot = Index(g, t)
    assert hot.strategy == "extended"
    np.testing.assert_array_equal(hot.query(g, t, tolerance=0), t)
    g[-1] = 17
    assert Index(g, t).strategy == "columns"
    assert Index(g, t[::-1]).strategy == "columns"


def test_parallel_dense_and_chunked_arrow():
    pa = pytest.importorskip("pyarrow")
    _, g, t = history(4091, True)
    idx = Index(pa.chunked_array([g[:1000], g[1000:]]), pa.array(t))
    assert idx.strategy == "stream"
    assert idx.query_arrow(pa.array([int(g[0]), None, 17]), pa.array([0, 5, 10])).to_pylist() == [0, None, None]
    with ThreadPoolExecutor(max_workers=3) as pool:
        for rows in pool.map(lambda _: idx.query(g, t), range(4)):
            np.testing.assert_array_equal(rows, t)
    for size in (4095, 72737):
        np.testing.assert_array_equal(np.concatenate([v for _, v in idx.chunks(g, t, size=size)]), t)
