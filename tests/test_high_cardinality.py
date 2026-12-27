"""Exercise the native schedule and expanded page paths against column lookups."""
from concurrent.futures import ThreadPoolExecutor
from itertools import product

import numpy as np
import pytest

from windowjoin import Index

LO = -(2**63)
HI = 2**63 - 1


def fixture(n, count, shuffle):
    rng = np.random.default_rng(92437 + count)
    keys = rng.integers(LO, HI + 1, size=count, dtype=np.int64)
    keys[:4] = LO, HI, -1, 0
    assert len(np.unique(keys)) == count
    matrix = np.broadcast_to(keys, ((n + count - 1) // count, count))
    if shuffle:
        matrix = rng.permuted(matrix, axis=1)
    g = matrix.flatten()[:n]
    # Multiple equal timestamps in each group, including the partial tail.
    times = (np.arange(n) // (count * 2 + 43)) * 5 - 21
    return keys, g, times


@pytest.mark.parametrize("n,count,shuffle,expected", [
    (65536, 17, False, "schedule"), (65537, 37, False, "schedule"),
    (131079, 1024, False, "schedule"), (524317, 65536, False, "schedule"),
    (524317, 65536, True, "extended"), (65539, 7609, True, "extended"),
    (65537, 8193, True, "columns"),
])
def test_strategies(n, count, shuffle, expected):
    keys, g, t = fixture(n, count, shuffle)
    index = Index(g, t)
    assert index.strategy == expected
    assert index.nbytes <= 24 * n
    control = Index(np.ma.array(g, mask=False), t)
    assert control.strategy == "columns"
    rng = np.random.default_rng(n)
    m = n // 8 + 31
    qg = rng.choice(keys, m)
    qg[::23] = 123456789
    qt = np.sort(rng.integers(t[0] - 3, t[-1] + 4, m))
    qt[0], qt[-1] = LO, HI
    g[:] = 0
    t[:] = 0
    # All directions and duplicate policies on a dense prefix with a late
    # reversal. The suffix must switch to independent searches without loss.
    qt[4 * m // 5] = -32
    for direction, exact, policy in product(("backward", "forward", "nearest"),
                                             (True, False), ("directional", "first", "last")):
        opts = dict(direction=direction, allow_exact_matches=exact, duplicates=policy)
        if direction != "backward" or not exact:
            opts["tolerance"] = 5
        np.testing.assert_array_equal(index.query(qg, qt, **opts), control.query(qg, qt, **opts))
        part = np.ma.array(qg[:67], mask=np.arange(67) % 7 == 0)
        np.testing.assert_array_equal(index.query(part, qt[:67], **opts),
                                      control.query(part, qt[:67], **opts))


def test_schedule_original_ids_and_extreme_times():
    n = 65539
    g = np.arange(n) % 7
    t = np.arange(n) - 10000
    t[:14] = LO
    t[-14:] = HI
    idx = Index(g, t)
    assert idx.strategy == "schedule"
    assert idx.query([0, 1, 2, 7], [LO, LO, LO, HI]).tolist() == [7, 8, 9, -1]
    assert idx.query([0], [LO], direction="forward", allow_exact_matches=False)[0] == 14
    assert idx.query([0], [LO], duplicates="first")[0] == 0
    assert idx.query([0], [LO], direction="nearest", allow_exact_matches=False, tolerance=77)[0] == -1
    np.testing.assert_array_equal(idx.query(g, t, direction="nearest"),
                                  Index(np.ma.array(g, mask=False), t).query(g, t, direction="nearest"))
    assert idx.query([], []).size == 0


def test_reject_broken_schedules():
    n = 65536
    # Keys other than the first can repeat inside a proposed round.
    groups = np.resize([0, 2, 2, 1], n)
    ticks = np.arange(n)
    assert Index(groups, ticks).strategy == "pages"
    groups = ticks % 7001
    groups[n - 3] = -300
    idx = Index(groups, ticks)
    assert idx.strategy == "extended"
    np.testing.assert_array_equal(idx.query(groups, ticks), ticks)
    ticks[n - 2] = 0
    assert Index(groups, ticks).strategy == "columns"


def test_high_cardinality_readers():
    keys, g, _ = fixture(524288, 65536, True)
    t = np.arange(len(g))
    index = Index(g, t)
    assert index.strategy == "extended"
    with ThreadPoolExecutor(max_workers=3) as pool:
        for result in pool.map(lambda _: index.query(g, t), range(3)):
            np.testing.assert_array_equal(result, t)
    expected = np.arange(len(g))
    parts = index.chunks(g, t, size=7739)
    np.testing.assert_array_equal(np.concatenate([v for _, v in parts]), expected)


def test_signed_zero_missing_and_partial_cycle():
    pa = pytest.importorskip("pyarrow")
    t = np.arange(65537, dtype=np.int64)
    keys = np.array([-87, -2, 30, 128, 530], dtype=np.int64)
    g = np.resize(keys, len(t))
    idx = Index(pa.array(g), pa.array(t))
    assert idx.strategy == "schedule"
    rows = idx.query_arrow(pa.array([0, None, -87, -2, 30]), pa.array([0, 0, 65535, 65536, 65536]),
                           direction="forward")
    assert rows.to_pylist() == [None, None, 65535, 65536, None]
