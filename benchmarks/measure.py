"""One fresh process per engine, shape and size. Run from the repository root."""
from importlib.metadata import version
import json
import os
from pathlib import Path
import platform
import sys
import threading
from time import perf_counter_ns

import numpy as np
import psutil

ENGINE, SIZE, SHAPE, WIDTH, COUNT = sys.argv[1:]
N, B, K = int(SIZE), int(WIDTH), int(COUNT)
SKEW = SHAPE == "skew"
SEED = 31415
KEYS = os.getenv("WJ_KEYS", "compact")
CARDINALITY = 65536 if KEYS in ("many", "shuffled", "random", "iid") else 1024
if CARDINALITY == 65536 and SKEW:
    raise ValueError("The high-cardinality workloads use uniform groups")
if KEYS not in ("compact", "wide", "irregular", "many", "shuffled", "random", "iid"):
    raise ValueError(KEYS)
if KEYS in ("irregular", "shuffled", "random", "iid"):
    labels = np.random.default_rng(61073).integers(-(2**63), 2**63, CARDINALITY, dtype=np.int64)
    labels[:3] = [-(2**63), 2**63 - 1, 0]
    assert len(np.unique(labels)) == len(labels)
if KEYS == "shuffled":
    # Each round visits every station once in a new order. The independent
    # reference knows the original offset of each visit, including partial rounds.
    rounds = (N + CARDINALITY - 1) // CARDINALITY
    visits = np.random.default_rng(4109).permuted(
        np.broadcast_to(np.arange(CARDINALITY, dtype=np.int64), (rounds, CARDINALITY)), axis=1)
    offsets = np.empty_like(visits)
    offsets[np.arange(rounds)[:, None], visits] = np.arange(CARDINALITY)
if KEYS in ("random", "iid"):
    # Keep the 0.5.0 case exactly. The second control starts drawing at row zero.
    rng = np.random.default_rng(4109)
    visits = rng.integers(0, CARDINALITY, N, dtype=np.int64)
    if KEYS == "random":
        visits[:CARDINALITY] = rng.permutation(CARDINALITY)
    # Reference only. Each group owns a non-overlapping range of N+1 integers.
    ordered = np.sort(visits * (N + 1) + np.arange(N, dtype=np.int64))


def relabel(codes):
    # Apply the same injective change to both inputs outside conversion.
    # The oracle uses the original codes. Any internal mapping is timed.
    if KEYS in ("wide", "many"):
        return codes * 104729 - 1000001
    if KEYS in ("irregular", "shuffled", "random", "iid"):
        return labels[codes]
    return codes

SQL = """SELECT probes.qid, history.rid
FROM probes ASOF LEFT JOIN history
ON probes.g = history.g AND probes.t >= history.t
ORDER BY probes.qid"""


def groups(i):
    if KEYS in ("shuffled", "random", "iid"):
        return visits.ravel()[i]
    if SKEW:
        return np.where(i % 10 == 9, (i // 10) % 1023 + 1, 0)
    return i % CARDINALITY


def batch(k):
    rng = np.random.default_rng(SEED + k)
    t = np.sort(rng.integers(-10, 2 * N + 10, B, dtype=np.int64))
    g = groups(rng.integers(0, N, B, dtype=np.int64))
    # Independent closed form. Each cold group recurs every 10,230 rows.
    i = np.minimum(t // 2, N - 1)
    if KEYS in ("random", "iid"):
        pos = np.searchsorted(ordered, g * (N + 1) + i, side="right") - 1
        value = ordered[np.maximum(pos, 0)]
        hit = np.where((pos >= 0) & (value // (N + 1) == g), value % (N + 1), -1)
    elif KEYS == "shuffled":
        block = np.maximum(i // CARDINALITY, 0)
        candidate = block * CARDINALITY + offsets[block, g]
        earlier = (block - 1) * CARDINALITY + offsets[np.maximum(block - 1, 0), g]
        hit = np.where(candidate <= i, candidate, earlier)
    elif SKEW:
        first = (g - 1) * 10 + 9
        hit = np.where(g == 0, i - (i % 10 == 9), i - (i - first) % 10230)
    else:
        hit = i - (i - g) % CARDINALITY
    return dict(t=t, g=relabel(g), qid=np.arange(B, dtype=np.int64)), np.maximum(hit, -1)


def configure():
    if ENGINE == "windowjoin":
        from windowjoin import Index
        return lambda x: x, lambda x: Index(x["g"], x["t"]), lambda h, q: h.query(q["g"], q["t"])
    if ENGINE == "pandas":
        import pandas as pd

        def run(h, q):
            out = pd.merge_asof(q, h, on="t", by="g")
            return out.rid.fillna(-1).to_numpy(dtype=np.int64)

        return lambda x: pd.DataFrame(x, copy=False), None, run
    if ENGINE == "polars":
        import polars as pl

        def run(h, q):
            out = q.join_asof(h, on="t", by="g", strategy="backward", check_sortedness=False)
            return out["rid"].fill_null(-1).to_numpy()

        return pl.DataFrame, None, run
    import pyarrow as pa

    if ENGINE == "duckdb":
        import duckdb
        conn = duckdb.connect(config={"threads": 4})
    elif ENGINE == "iceblood":
        import iceblood
        conn = iceblood.connect(init=False, workers=4)
    else:
        raise ValueError(ENGINE)

    def convert(x):
        conn.register("history" if "rid" in x else "probes", pa.table(x))

    def run(h, q):
        result = conn.sql(SQL)
        table = result.to_arrow_table() if ENGINE == "duckdb" else result.arrow()
        return table.column(1).combine_chunks().fill_null(-1).to_numpy()

    return convert, None, run


def timed(fn, *args):
    start = perf_counter_ns()
    value = fn(*args)
    return value, perf_counter_ns() - start


# Includes subprocesses (Iceblood) at the same instant. Shared pages may count twice.
proc = psutil.Process()
stop = threading.Event()
peak = 0


def monitor():
    global peak
    while not stop.is_set():
        rss = proc.memory_info().rss
        for child in proc.children(recursive=True):
            try:
                rss += child.memory_info().rss
            except psutil.NoSuchProcess:
                pass
        peak = max(peak, rss)
        stop.wait(0.01)


def main():
    convert, build, run = configure()
    # Resolve lazy imports (notably Arrow's pandas detection) and initialize
    # the engine with a separate single-row example before measuring setup.
    tiny = np.array([0], dtype=np.int64)
    sample = convert(dict(t=tiny, g=tiny, rid=tiny))
    probe = convert(dict(t=tiny, g=tiny, qid=tiny))
    np.testing.assert_array_equal(run(build(sample) if build else sample, probe), tiny)
    row = np.arange(N, dtype=np.int64)
    right = dict(t=2 * row, g=relabel(groups(row)), rid=row)
    thread = threading.Thread(target=monitor, daemon=True)
    thread.start()
    h, conversion = timed(convert, right)
    creation = 0
    if build:
        h, creation = timed(build, h)
    samples = []
    for k in range(K):
        x, expected = batch(k)
        q, cost = timed(convert, x)
        # Validate every individual input before starting its query clock.
        np.testing.assert_array_equal(run(h, q), expected)
        got, elapsed = timed(run, h, q)
        np.testing.assert_array_equal(got, expected)
        samples.append([cost, elapsed])
        if k in (0, 9, 99):
            print(ENGINE, N, SHAPE, k + 1, elapsed, peak, flush=True)
    stop.set()
    thread.join()
    cpu = platform.processor()
    if Path("/proc/cpuinfo").exists():
        cpu = next(x.split(":", 1)[1].strip() for x in Path("/proc/cpuinfo").read_text().splitlines()
                   if x.startswith("model name"))
    if build:
        from windowjoin import __version__ as release
    meta = dict(engine=ENGINE, version=release if build else version(ENGINE), rows=N,
                shape=SHAPE, batch=B, seed=SEED, right_conversion_ns=conversion,
                index_ns=creation - (h.order_ns if build else 0),
                right_sort_ns=h.order_ns if build else 0, peak_tree_rss_bytes=peak,
                sample_columns=["left_conversion_ns", "query_ns"], samples=samples,
                validated_rows=K * B, python=platform.python_version(), cpu=cpu,
                platform=platform.platform(), numpy=np.__version__, logical_cpus=os.cpu_count(),
                run=os.getenv("GITHUB_RUN_ID"), revision=os.getenv("GITHUB_SHA"))
    meta.update(keys=KEYS, layout=h.layout if build else None, retained_bytes=h.nbytes if build else None,
                strategy=getattr(h, "strategy", h.layout) if build else None)
    prefix = "" if KEYS == "compact" else KEYS + "-"
    path = Path(os.getenv("WJ_RESULTS", "benchmarks/raw")) / f"{prefix}{ENGINE}-{N}-{SHAPE}-{B}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(meta, indent=2) + "\n")


if __name__ == "__main__":
    main()
