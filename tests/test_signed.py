"""Check signed dictionaries against the independent column implementation."""
from concurrent.futures import ThreadPoolExecutor
from itertools import product

import numpy as np
import pytest

from windowjoin import Index

LO, HI = -(2**63), 2**63 - 1


@pytest.mark.parametrize("seed", [15, 317, 9405])
def test_signed_differential(seed):
    rng = np.random.default_rng(seed)
    n = 16384
    labels = rng.integers(LO, HI + 1, size=96, dtype=np.int64)
    labels[:8] = [0, LO, HI, -1, 1, -2, 2**40, -(2**40)]
    g = labels[rng.integers(0, len(labels), n)]
    # Include an initially compact prefix, duplicate runs and signed extrema.
    g[:128] = 0
    t = np.sort(rng.integers(-78, 86, n))
    fast = Index(g, t)
    control = Index(np.ma.array(g, mask=False), t)
    assert fast.layout == "packed" and control.layout == "columns"
    assert fast.nbytes < 12 * n
    g[:] = t[:] = 1
    for length, reverse, masked in [(99, False, False), (3021, False, False),
                                    (3021, True, False), (3021, False, True)]:
        left = rng.choice(np.r_[labels, [17, 125, -456, HI - 7]], length)
        ticks = np.sort(rng.integers(-120, 125, length))
        ticks[0], ticks[-1] = LO, HI
        if reverse:
            ticks[1700:1800] = ticks[1700:1800][::-1]
        if masked:
            left = np.ma.array(left, mask=rng.random(length) < .2)
        for d, exact, dup, tol in product(("backward", "forward", "nearest"),
                                         (True, False), ("directional", "first", "last"),
                                         (None, 0, 3, 2**64 - 1)):
            opts = dict(direction=d, allow_exact_matches=exact, duplicates=dup, tolerance=tol)
            np.testing.assert_array_equal(fast.query(left, ticks, **opts),
                                          control.query(left, ticks, **opts))


def test_collision_and_unknown_key_are_distinct():
    # Zero and -1 have identical folded hashes. Other keys can have a numeric
    # value equal to an internal ID without being present in the snapshot.
    g = np.resize(np.array([-1, 0, HI, LO, 1 << 40]), 8192)
    t = np.arange(len(g))
    index = Index(g, t)
    assert index.layout == "packed"
    assert index.query([-1, 0, HI, LO, 1 << 40, 1, 2], [44] * 7).tolist() == [40, 41, 42, 43, 44, -1, -1]
    assert index.query([-1, 0, HI, LO], [44] * 4, direction="forward").tolist() == [45, 46, 47, 48]


def test_count_boundary():
    t = np.arange(8192)
    for count, layout in [(64, "packed"), (65, "columns")]:
        codes = ((t % count) << 32) - 7
        index = Index(codes, t)
        assert index.layout == layout
        np.testing.assert_array_equal(index.query(codes, t), t)
    # Misses with the same low bits as present group IDs must stay misses.
    groups = np.full(len(t), LO, dtype=np.int64)
    assert Index(groups, t).query([0, -1, HI, LO], [100] * 4).tolist() == [-1, -1, -1, 100]


def test_arrow_and_concurrent_chunks():
    pa = pytest.importorskip("pyarrow")
    n = 65536
    t = np.arange(n)
    g = (t % 509) * 104729 - 1000001
    idx = Index(pa.chunked_array([g[:1024], g[1024:]]), pa.array(t))
    assert idx.layout == "packed"
    assert idx.query_arrow(pa.array([int(g[0]), None, 123]), pa.array([0, 5, 0])).to_pylist() == [0, None, None]
    with ThreadPoolExecutor(4) as pool:
        for rows in pool.map(lambda _: idx.query(g, t), range(8)):
            np.testing.assert_array_equal(rows, t)
    np.testing.assert_array_equal(np.concatenate([v for _, v in idx.chunks(g, t, size=10000)]), t)
