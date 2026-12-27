"""Shuffled visits, partial rounds, and failures of the one-visit rule."""
import numpy as np
import pytest

from windowjoin import Index

LO, HI = -(2**63), 2**63 - 1


def history(width=8192, rounds=9, tail=5, seed=61):
    rng = np.random.default_rng(seed)
    labels = rng.integers(LO, HI + 1, width, dtype=np.int64)
    labels[:4] = [LO, HI, 0, -1]
    groups = rng.permuted(np.broadcast_to(labels, (rounds + 1, width)), axis=1)
    n = width * rounds + tail
    return groups.ravel()[:n].copy(), np.arange(n, dtype=np.int64)


def test_rounds_are_verified_to_the_end():
    groups, times = history()
    assert Index(groups, times).strategy == "rounds"
    # An unknown key or duplicate in the partial suffix invalidates the
    # candidate just as it would in a complete round.
    for value in (37, groups[-2]):
        broken = groups.copy()
        broken[-1] = value
        index = Index(broken, times)
        assert index.strategy != "rounds"
        np.testing.assert_array_equal(index.query(broken, times), times)
    broken = groups.copy()
    broken[8193] = broken[8192]
    assert Index(broken, times).strategy != "rounds"
    times[-2] = -1
    assert Index(groups, times).strategy == "columns"


@pytest.mark.parametrize("width,tail", [(4096, 0), (6127, 1), (8192, 8191), (65536, 19)])
def test_original_positions_at_boundaries(width, tail):
    groups, times = history(width, max(8, 65536 // width + 1), tail)
    index = Index(groups, times)
    assert index.strategy == "rounds"
    assert index.layout == "packed"
    np.testing.assert_array_equal(index.query(groups, times), times)
    np.testing.assert_array_equal(index.query(groups[::-1], times[::-1]), times[::-1])
    # The last group in the last full round may be missing from the tail.
    probes = np.r_[groups[:width], 37]
    ticks = np.full(len(probes), len(groups) - 1, dtype=np.int64)
    expected = {int(code): i for i, code in enumerate(groups)}
    assert index.query(probes, ticks).tolist() == [expected.get(int(k), -1) for k in probes]
    assert index.query([], []).size == 0


def test_same_tick_across_rounds_and_snapshot_ownership():
    groups, times = history()
    probes = groups[:10].copy()
    last = {int(k): i for i, k in enumerate(groups)}
    times.fill(LO)
    idx = Index(groups, times)
    assert idx.strategy == "rounds"
    groups.fill(0)
    times.fill(0)
    q = np.full(len(probes), LO)
    assert idx.query(probes, q).tolist() == [last[int(k)] for k in probes]
    assert idx.query(probes, q, direction="forward").tolist() == list(range(10))
    assert idx.query(probes, q, direction="nearest", duplicates="first").tolist() == list(range(10))
    assert (idx.query(probes, q, direction="nearest", allow_exact_matches=False) == -1).all()
    assert (idx.query(probes, np.full(10, HI), tolerance=2**64 - 2) == -1).all()
    assert idx.query(probes, np.full(10, HI), tolerance=2**64 - 1).tolist() == [last[int(k)] for k in probes]


def test_nonuniform_counts_and_sparse_unknowns():
    g, t = history()
    rng = np.random.default_rng(510)
    g[8192:] = rng.choice(g[:8192], len(g) - 8192)
    idx = Index(g, t)
    assert idx.strategy == "extended"
    np.testing.assert_array_equal(idx.query(g, t), t)
    assert idx.query([37], [HI]).tolist() == [-1]


def test_mask_and_unit_preservation():
    pa = pytest.importorskip("pyarrow")
    g, t = history()
    idx = Index(pa.array(g), pa.array(t, type=pa.timestamp("ns")))
    assert idx.strategy == "rounds"
    probes = pa.array([int(g[0]), int(g[-1]), None, 37])
    times = pa.array([0, int(t[-1]), 1, 1], type=pa.timestamp("ns"))
    assert idx.query_arrow(probes, times).to_pylist() == [0, len(t)-1, None, None]
    assert Index(np.ma.array(g, mask=t == 34), t).strategy == "columns"
