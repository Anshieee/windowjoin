from concurrent.futures import ThreadPoolExecutor
from itertools import product

import numpy as np
import pytest

from windowjoin import Index

LO, HI = -(2**63), 2**63 - 1


@pytest.mark.parametrize("n", [4096, 4097, 8193, 15701])
def test_chronological(n):
    rng = np.random.default_rng(873 + n)
    # Uneven, noncontiguous codes and very long runs of duplicate events.
    groups = rng.choice([0, 1, 3, 7, 27], n, p=[0.85, 0.08, 0.04, 0.02, 0.01])
    times = np.sort(rng.integers(0, 150, n))
    times += LO if n % 2 == 0 else HI - 150
    index = Index(groups, times)
    assert index.layout == "packed"
    assert index.nbytes < 24 * n
    assert len(index) == n
    # A mask forces the stable radix and independent binary-search path.
    control = Index(np.ma.array(groups, mask=False), times)
    assert control.layout == "columns"
    groups[:] = -1
    candidates = np.r_[times[::11], [LO, 0, HI]]
    times[:] = 0
    for kind in ("sparse", "ordered", "late-inversion", "masked"):
        m = 179 if kind == "sparse" else n // 2
        g = rng.choice([-1, 0, 1, 3, 4, 7, 27, 98765, HI], m)
        q = rng.choice(candidates, m)
        if kind != "sparse":
            q.sort()
        if kind == "late-inversion":
            q[m * 3 // 4] = LO
        if kind == "masked":
            g = np.ma.array(g, mask=rng.random(m) < .2)
        for direction, exact, duplicates, tol in product(
                ("backward", "forward", "nearest"), (True, False),
                ("directional", "first", "last"), (None, 0, 11)):
            options = dict(direction=direction, allow_exact_matches=exact,
                           duplicates=duplicates, tolerance=tol)
            np.testing.assert_array_equal(index.query(g, q, **options), control.query(g, q, **options))


def test_eligibility_and_fallback():
    t = np.arange(8192)
    g = t % 51
    for bad in (-1, HI):
        wrong = g.copy()
        wrong[-1] = bad
        idx = Index(wrong, t)
        assert idx.layout == "columns"
        assert idx.query([bad], [8191])[0] == 8191
    for last in (LO, HI, 30):
        wrong = t.copy()
        wrong[-1] = last
        idx = Index(g, wrong)
        assert idx.layout == "columns"
        np.testing.assert_array_equal(idx.query(g, wrong), t)
    with pytest.raises(ValueError):
        Index(g, t, sorted=True)
    assert Index(g[:4095], t[:4095]).layout == "columns"
    assert Index(g, t).order_ns == 0


def test_empty_groups_and_duplicate_runs():
    t = np.repeat([1, 5, 7, 12], 4096)
    g = np.full(len(t), 4)
    idx = Index(g, t)
    assert idx.layout == "packed"
    assert idx.query([3, 4, 5, 4], [7, 7, 7, 7], direction="nearest",
                     allow_exact_matches=False).tolist() == [-1, 8191, -1, 8191]
    assert idx.query([4], [6], direction="nearest", duplicates="first")[0] == 4096
    assert idx.query([4], [7], direction="forward", duplicates="last")[0] == 12287
    assert idx.query([], []).size == 0
    typed = Index(g, t.astype("datetime64[ns]"))
    assert typed.layout == "packed"
    assert typed.query([4], np.array([6], dtype="datetime64[ns]"))[0] == 8191
    for size in (99, 2048, 5001):
        np.testing.assert_array_equal(np.concatenate([v for _, v in idx.chunks(g, t, size=size)]),
                                      idx.query(g, t))


def test_multiple_dense_readers():
    t = np.arange(32000, dtype=np.int64)
    g = t % 101
    idx = Index(g, t)
    with ThreadPoolExecutor(max_workers=5) as pool:
        outputs = list(pool.map(lambda _: idx.query(g, t), range(18)))
    for result in outputs:
        np.testing.assert_array_equal(result, t)
