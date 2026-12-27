"""Check the retained measurement matrix and regenerate the tables and site data."""
from itertools import product
import json
from pathlib import Path
from statistics import median

root = Path(__file__).resolve().parents[1]
names = dict(windowjoin="Windowjoin", pandas="pandas", polars="Polars", duckdb="DuckDB", iceblood="Iceblood")
table = {}
for file in (root / "benchmarks" / "raw").glob("*.json"):
    r = json.loads(file.read_text())
    key = (r["rows"], r["shape"], r["batch"], r["engine"])
    assert key not in table
    assert len(r["samples"]) == (100 if r["batch"] == 1024 else 1)
    assert r["validated_rows"] == len(r["samples"]) * r["batch"]
    assert all(t >= 0 and q > 0 for t, q in r["samples"])
    assert r["peak_tree_rss_bytes"] > 0
    table[key] = r

assert len(table) == 30
runs = {r["run"] for r in table.values()}
revisions = {r["revision"] for r in table.values()}
assert len(runs) == len(revisions) == 1
fresh = {}
for file in (root / "benchmarks" / "first").glob("*.json"):
    r = json.loads(file.read_text())
    assert r["run"] in runs and r["revision"] in revisions
    assert len(r["samples"]) == 5
    assert all(len(s) == 4 and all(v >= 0 for v in s) and s[-1] > 0 for s in r["samples"])
    name = "previous" if r["engine"] == "windowjoin" and r["version"] == "0.1.0" else r["engine"]
    key = (r["rows"], r["shape"], r["batch"], name, r["wide_codes"])
    assert key not in fresh
    fresh[key] = r
assert len(fresh) == 45
first = ["# First call on a newly built snapshot", "",
         "Milliseconds, five trials per cell. Phase medians need not add to the median total. "
         "The final column gives the minimum and maximum total across trials. "
         "See [methods](README.md) and [raw samples](first/).", ""]
changes = ["# Windowjoin release comparison", "",
           "Same-runner measurements. Times are milliseconds. RSS is sampled in MiB. "
           "Build includes ordering. The dense warm query has one sample per release. "
           "Fresh totals are medians of five separate trials.", "",
           "| Workload | Version | Build | Warm query | Peak RSS | Fresh total |",
           "|---|---|---:|---:|---:|---:|"]

def fresh_costs(record):
    samples = record["samples"]
    phases = [median(values) / 1e6 for values in zip(*samples)]
    totals = [sum(values) / 1e6 for values in samples]
    return [*phases, median(totals), min(totals), max(totals)]

report = ["# Measured costs", "", "All times are milliseconds. Peak RSS is in MiB. See the [protocol](README.md) for the cost boundaries.", ""]
web = {}
for n, shape, b in product((10**6, 10**7), ("uniform", "skew"), (1024, 10**6)):
    if b > 1024 and n > 10**6:
        continue
    title = f"{n // 10**6}M rows · {shape} · {b:,} probes"
    print(title)
    rows = {}
    for name in names:
        r = table[n, shape, b, name]
        setup = [r[k] / 1e6 for k in ("right_conversion_ns", "right_sort_ns", "index_ns")]
        query = [q / 1e6 for c, q in r["samples"]]
        convert = [c / 1e6 for c, q in r["samples"]]
        total = [sum(setup) + sum(query[:k]) + sum(convert[:k]) for k in range(1, len(query) + 1)]
        rows[name] = (setup, median(query), median(convert), total, r["peak_tree_rss_bytes"] / 2**20)
    report += [f"## {title}", "", "| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |",
               "|---|---:|---:|---:|---:|---:|---:|"]
    for name, (setup, q, c, total, peak) in rows.items():
        report.append("| " + names[name] + " | " + " | ".join(f"{v:.4f}" for v in [*setup, c, q]) + f" | {peak:.1f} |")
    counts = [1, 10, 100] if b == 1024 else [1]
    report += ["", "| Library | " + " | ".join(f"{k} batch" + ("es" if k > 1 else "") for k in counts) +
               " | Windowjoin ahead from |", "|---|" + "---:|" * (len(counts) + 1)]
    data = []
    for name, (setup, q, c, total, peak) in rows.items():
        values = [total[k - 1] for k in counts]
        behind = [i for i, v in enumerate(total) if v <= rows["windowjoin"][3][i]]
        parity = max(behind, default=-1) + 2
        label = "—" if name == "windowjoin" else str(parity) if parity <= len(total) else "outside run"
        report.append("| " + names[name] + " | " + " | ".join(f"{v:.3f}" for v in values) + f" | {label} |")
        print(name, "warm", round(q, 4), "setup", round(sum(setup), 3), "totals",
              [round(v, 2) for v in values], "ahead", label)
        data.append(dict(name=names[name], ms=[round(v, 5) for v in values],
                         warm=round(q, 5), peak=round(peak, 1), ahead=label))
    key = f"{n}-{shape}-{b}"
    web[key] = data
    assert len({table[n, shape, b, e]["cpu"] for e in names}) == 1
    old = json.loads((root / "benchmarks" / "previous" / f"windowjoin-{key}.json").read_text())
    assert old["version"] == "0.1.0" and old["revision"] in revisions and old["run"] in runs
    current = table[n, shape, b, "windowjoin"]
    assert current["cpu"] == old["cpu"] and current["version"] == "0.2.0"
    assert len(current["samples"]) == len(old["samples"])
    for engine, rec in [("previous", old), ("windowjoin", current)]:
        build_ms = (rec["right_sort_ns"] + rec["index_ns"]) / 1e6
        warm = median(s[1] for s in rec["samples"]) / 1e6
        peak = rec["peak_tree_rss_bytes"] / 2**20
        cost = fresh_costs(fresh[n, shape, b, engine, False])[4]
        changes.append(f"| {title} | {rec['version']} | {build_ms:.3f} | {warm:.3f} | {peak:.1f} | {cost:.3f} |")
    for wide in ([False, True] if shape == "uniform" else [False]):
        first.extend(["## " + title + (" · widely spaced codes" if wide else ""), "",
                      "| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |",
                      "|---|---:|---:|---:|---:|---:|---:|"])
        items = []
        for engine in (["windowjoin", "pandas", "polars"] if wide else [*names, "previous"]):
            r = fresh[n, shape, b, engine, wide]
            expected = old if engine == "previous" else table[n, shape, b, engine]
            assert r["version"] == expected["version"]
            label = names[r["engine"]] + " " + r["version"]
            costs = fresh_costs(r)
            first.append("| " + label + " | " + " | ".join(f"{v:.4f}" for v in costs[:5]) +
                         f" | {costs[5]:.3f}–{costs[6]:.3f} |")
            items.append(dict(name="v0.1.0" if engine == "previous" else names[engine],
                              ms=[round(costs[4], 5)], build=round(costs[1], 5), query=round(costs[3], 5)))
        web[key + ("-wide" if wide else "-fresh")] = items
        first.append("")
    report.append("")
for filename, lines in [("RESULTS", report), ("FIRST", first), ("CHANGES", changes)]:
    (root / "benchmarks" / f"{filename}.md").write_text("\n".join(lines).rstrip() + "\n", encoding="utf8")
(root / "site" / "results.json").write_text(json.dumps(web, indent=2) + "\n")

modes = ["# Other match rules and input order", "",
         "Medians of three independently checked warm queries, in milliseconds. "
         "SQL engines run single directional joins only. Setup and conversion are excluded.", "",
         "| Rows | Rule | 0.1.0 | 0.2.0 | pandas | Polars | DuckDB | Iceblood |",
         "|---|---|---:|---:|---:|---:|---:|---:|"]
ordering = ["", "## Preprocessing", "",
            "Milliseconds for individual builds. The separate NumPy time argsort excludes gathering.", "",
            "| Rows | Version | Time argsort | Shuffled order | Shuffled build | Grouped check | Grouped build |",
            "|---|---|---:|---:|---:|---:|---:|"]
for n in (10**6, 10**7):
    path = root / "benchmarks" / f"modes-{n}.json"
    a, b = [json.loads(p.read_text()) for p in (path.parent / "previous" / path.name, path)]
    assert a["run"] == b["run"] and a["revision"] == b["revision"] and b["revision"] in revisions
    for kind, label in (("strict_backward", "Strict backward"), ("forward", "Forward"),
                        ("nearest", "Nearest"), ("tolerance", "Tolerance")):
        old_values = a["queries_ns"][kind]["windowjoin"]
        results = b["queries_ns"][kind]
        samples = [old_values] + [results.get(engine) for engine in names]
        assert all(len(s) == 3 and min(s) > 0 for s in samples if s is not None)
        cells = ["—" if s is None else f"{median(s) / 1e6:.4f}" for s in samples]
        modes.append(f"| {n // 10**6}M | {label} | " + " | ".join(cells) + " |")
    for rec in (a, b):
        values = [rec["stable_time_argsort_ns"]] + [rec[layout][phase]
                  for layout in ("shuffled", "grouped") for phase in ("order_ns", "index_ns")]
        ordering.append(f"| {n // 10**6}M | {rec['versions']['windowjoin']} | " +
                        " | ".join(f"{v / 1e6:.3f}" for v in values) + " |")
(root / "benchmarks" / "MODES.md").write_text("\n".join(modes + ordering) + "\n", encoding="utf8")
