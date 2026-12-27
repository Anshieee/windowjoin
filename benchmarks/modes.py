"""Supplementary probes for different match rules, plus shuffled input costs."""
from importlib.metadata import version
import json
import os
from pathlib import Path
import sys
from time import perf_counter_ns

import numpy as np
import pandas as pd
import polars as pl
import pyarrow as pa
import duckdb
import iceblood
from windowjoin import Index, __version__

n = int(sys.argv[1])
rng = np.random.default_rng(9071)
row = np.arange(n, dtype=np.int64)
history = dict(t=row * 4, g=row % 1024, rid=row)
report = dict(rows=n, run=os.getenv("GITHUB_RUN_ID"), versions={k: version(k) for k in
              ("pandas", "polars", "duckdb", "iceblood")}, queries_ns={})


def timed(fn):
    before = perf_counter_ns()
    answer = fn()
    return answer, perf_counter_ns() - before


def validate(fn, expected):
    np.testing.assert_array_equal(fn(), expected)
    result, cost = timed(fn)
    np.testing.assert_array_equal(result, expected)
    return cost


def shuffled():
    shuffle = rng.permutation(n)
    t, g = history["t"][shuffle], history["g"][shuffle]
    inverse = np.empty_like(shuffle)
    inverse[shuffle] = row
    # A common time-sort baseline for APIs that require it.
    def sorted_positions():
        return np.argsort(t, kind="stable")
    report["stable_time_argsort_ns"] = validate(sorted_positions, inverse)
    for label, order in (("shuffled", shuffle), ("grouped", np.argsort(history["g"], kind="stable"))):
        t, g = history["t"][order], history["g"][order]
        inverse[order] = row
        ids = row[::977]
        def build():
            return Index(g, t, sorted=label == "grouped")
        def check(x):
            np.testing.assert_array_equal(x.query(ids % 1024, ids * 4), inverse[ids])
        check(build())
        idx, cost = timed(build)
        check(idx)
        report[label] = dict(order_ns=idx.order_ns, index_ns=cost - idx.order_ns)
        del idx


shuffled()
wj = Index(history["g"], history["t"])
pd_history = pd.DataFrame(history, copy=False)
pl_history = pl.DataFrame(history)
with duckdb.connect(config={"threads": 4}) as duck, iceblood.connect(init=False, workers=4) as ice:
    for conn in (duck, ice):
        conn.register("history", pa.table(history))
    for mode in ("strict_backward", "forward", "nearest", "tolerance"):
        results = {k: [] for k in ("windowjoin", "pandas", "polars")}
        direction = mode if mode in ("forward", "nearest") else "backward"
        exact = mode != "strict_backward"
        tolerance = 400 if mode == "tolerance" else None
        sql = direction != "nearest"
        if sql:
            results.update(duckdb=[], iceblood=[])
        for k in range(3):
            i = np.sort(rng.integers(2048, n - 2048, 1024))
            # Every fourth query hits the same group at i. Odd times avoid nearest ties.
            g = rng.integers(0, 1024, 1024)
            g[::4] = i[::4] % 1024
            t = 4 * i + int(mode in ("nearest", "tolerance"))
            lower = i - (i - g) % 1024
            upper = i + (g - i) % 1024
            if mode == "strict_backward":
                expected = lower - (lower == i) * 1024
            elif mode == "forward":
                expected = upper
            elif mode == "nearest":
                upper += (upper == i) * 1024
                expected = np.where(t - 4 * lower < 4 * upper - t, lower, upper)
            else:
                expected = np.where(t - 4 * lower <= tolerance, lower, -1)
            probes = dict(t=t, g=g, qid=np.arange(len(t)))
            pdf, plf = pd.DataFrame(probes), pl.DataFrame(probes)
            opts = dict(allow_exact_matches=exact, tolerance=tolerance)
            results["windowjoin"].append(validate(
                lambda: wj.query(g, t, direction=direction, **opts), expected))
            results["pandas"].append(validate(
                lambda: pd.merge_asof(pdf, pd_history, by="g", on="t", direction=direction,
                                      **opts).rid.fillna(-1).to_numpy(dtype=np.int64), expected))
            results["polars"].append(validate(
                lambda: plf.join_asof(pl_history, by="g", on="t", strategy=direction,
                                      check_sortedness=False, **opts)["rid"].fill_null(-1).to_numpy(), expected))
            if not sql:
                continue
            op = {"strict_backward": ">", "forward": "<=", "tolerance": ">="}[mode]
            rid = "CASE WHEN p.t - h.t <= 400 THEN h.rid ELSE -1 END" if tolerance else "h.rid"
            stmt = (f"SELECT p.qid, {rid} FROM probes p ASOF LEFT JOIN history h "
                    f"ON p.g=h.g AND p.t {op} h.t ORDER BY p.qid")
            for name, conn in (("duckdb", duck), ("iceblood", ice)):
                conn.register("probes", pa.table(probes))
                def lookup():
                    result = conn.sql(stmt)
                    table = result.to_arrow_table() if name == "duckdb" else result.arrow()
                    return table.column(1).combine_chunks().to_numpy()
                results[name].append(validate(lookup, expected))
        report["queries_ns"][mode] = results
        print(n, mode, results, flush=True)
report["versions"]["windowjoin"] = __version__
report["revision"] = os.getenv("GITHUB_SHA")
target = Path(os.getenv("WJ_MODES", "benchmarks"))
target.mkdir(parents=True, exist_ok=True)
(target / f"modes-{n}.json").write_text(json.dumps(report, indent=2) + "\n")
