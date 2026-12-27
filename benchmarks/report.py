"""Validate release artifacts, then regenerate the four reports and site data."""
from itertools import product
import json
from pathlib import Path
from statistics import median

root = Path(__file__).resolve().parents[1]
bench = root / "benchmarks"
previous, release = "0.5.0", "0.6.0"
names = dict(windowjoin="Windowjoin", pandas="pandas", polars="Polars", duckdb="DuckDB",
             iceblood="Iceblood", previous="Windowjoin 0.5.0")
labels = dict(compact="Compact codes", wide="Wide signed codes", irregular="Irregular int64 codes",
              many="65,536 signed codes", shuffled="65,536 irregular codes, shuffled visits",
              random="65,536 irregular codes, sampling with replacement",
              iid="65,536 possible irregular codes, random from row zero")
workloads = [(n, shape, b) for n, shape, b in product((10**6, 10**7), ("uniform", "skew"),
             (1024, 10**6)) if b == 1024 or n == 10**6]
runs, revisions = set(), set()
fresh, warm = {}, {}
for folder in ("first", "raw", "previous"):
    for file in sorted((bench / folder).glob("*.json")):
        if file.name.startswith("modes-"):
            continue
        r = json.loads(file.read_text())
        runs.add(r["run"])
        revisions.add(r["revision"])
        engine = r["engine"]
        if engine == "windowjoin":
            assert r["version"] in (previous, release)
            if r["version"] == previous:
                engine = "previous"
        key = (r["rows"], r["shape"], r["batch"], r["keys"], engine)
        if folder == "first":
            assert key not in fresh and len(r["samples"]) == 5
            assert all(len(s) == 4 and min(s) >= 0 and s[-1] > 0 for s in r["samples"])
            fresh[key] = r
        else:
            assert (folder == "previous") == (engine == "previous")
            assert key not in warm and len(r["samples"]) == (100 if r["batch"] == 1024 else 1)
            assert r["validated_rows"] == len(r["samples"]) * r["batch"]
            assert all(c >= 0 and q > 0 for c, q in r["samples"])
            assert r["peak_tree_rss_bytes"] > 0
            warm[key] = r
assert len(runs) == len(revisions) == 1
assert len(fresh) == 132 and len(warm) == 120

first = ["# First call on a newly built snapshot", "",
         "Five trials per cell in milliseconds. Median totals include conversion, construction "
         "and the first query. Phase medians need not add to the median total. "
         "See [methods](README.md) and [raw samples](first/).", ""]
report = ["# Warm queries and cumulative costs", "",
          "All times are milliseconds. Peak sampled RSS is in MiB. "
          "See [methods](README.md) and [first calls](FIRST.md).", ""]
changes = ["# Windowjoin release comparison", "",
           "Same-runner measurements. Times are milliseconds. The build includes ordering. "
           "The dense warm query has one sample per release. Fresh totals are medians of "
           "five separate trials. Retained memory counts only the index buffers.", "",
           "| Workload | Version | Strategy | Build | Warm query | Index MiB | Peak RSS MiB | Fresh total |",
           "|---|---|---|---:|---:|---:|---:|---:|"]
web = {}


def fresh_costs(record):
    phases = [median(v) / 1e6 for v in zip(*record["samples"])]
    totals = [sum(v) / 1e6 for v in record["samples"]]
    return [*phases, median(totals), min(totals), max(totals)]


for codes, (n, shape, b) in product(("random", "iid", "shuffled", "irregular", "many", "wide", "compact"), workloads):
    if codes in ("many", "shuffled", "random", "iid") and shape != "uniform":
        continue
    title = f"{labels[codes]} · {n // 10**6}M rows · {shape} · {b:,} probes"
    engines = list(names) if codes == "compact" else ["windowjoin", "pandas", "polars", "previous"]
    base = (n, shape, b, codes)
    key = f"{n}-{shape}-{b}-{codes}"
    first += [f"## {title}", "",
              "| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |",
              "|---|---:|---:|---:|---:|---:|---:|"]
    items = []
    for engine in engines:
        r = fresh[(*base, engine)]
        assert r["groups"] == (65536 if codes in ("many", "shuffled", "random", "iid") else 1024)
        assert r["version"] == fresh[n, shape, b, "compact", engine]["version"]
        if engine in ("windowjoin", "previous"):
            assert r["layout"] == "packed"
            if codes == "shuffled":
                strategy = "rounds"
            elif codes in ("random", "iid"):
                strategy = "stream" if engine == "windowjoin" else "extended"
            else:
                strategy = "pages" if shape == "skew" else "schedule"
            assert r["strategy"] == strategy, (key, engine, r["strategy"])
        costs = fresh_costs(r)
        first.append("| " + names[r["engine"]] + " " + r["version"] + " | " +
                     " | ".join(f"{v:.4f}" for v in costs[:5]) +
                     f" | {costs[5]:.3f}–{costs[6]:.3f} |")
        items.append(dict(name="v" + previous if engine == "previous" else names[engine],
                          ms=[round(costs[4], 5)], build=round(costs[1], 5), query=round(costs[3], 5),
                          strategy=r["strategy"], retained=r["retained_bytes"]))
    first.append("")
    web[key + "-fresh"] = items
    if codes == "iid":
        continue
    assert len({warm[(*base, e)]["cpu"] for e in engines}) == 1
    rows = {}
    report += [f"## {title}", "",
               "| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |",
               "|---|---:|---:|---:|---:|---:|---:|"]
    for engine in engines:
        r = warm[(*base, engine)]
        f = fresh[(*base, engine)]
        assert r["version"] == f["version"] and r["layout"] == f["layout"]
        assert r["strategy"] == f["strategy"]
        setup = [r[k] / 1e6 for k in ("right_conversion_ns", "right_sort_ns", "index_ns")]
        query = [q / 1e6 for c, q in r["samples"]]
        convert = [c / 1e6 for c, q in r["samples"]]
        total = [sum(setup) + sum(query[:k]) + sum(convert[:k]) for k in range(1, len(query) + 1)]
        peak = r["peak_tree_rss_bytes"] / 2**20
        rows[engine] = (median(query), total, peak)
        report.append("| " + names[engine] + " | " +
                      " | ".join(f"{v:.4f}" for v in [*setup, median(convert), median(query)]) +
                      f" | {peak:.1f} |")
        if engine in ("windowjoin", "previous"):
            assert f["retained_bytes"] == r["retained_bytes"]
            changes.append(f"| {title} | {r['version']} | {r['strategy']} | {sum(setup[1:]):.3f} | "
                           f"{median(query):.3f} | {r['retained_bytes']/2**20:.2f} | {peak:.1f} | "
                           f"{fresh_costs(f)[4]:.3f} |")
    counts = [1, 10, 100] if b == 1024 else [1]
    report += ["", "| Library | " + " | ".join(f"{k} batch" + ("es" if k > 1 else "") for k in counts) +
               " | Windowjoin ahead from |", "|---|" + "---:|" * (len(counts) + 1)]
    data = []
    for engine, (q, total, peak) in rows.items():
        values = [total[k - 1] for k in counts]
        behind = [i for i, v in enumerate(total) if v <= rows["windowjoin"][1][i]]
        parity = max(behind, default=-1) + 2
        label = "—" if engine == "windowjoin" else str(parity) if parity <= len(total) else "outside run"
        report.append("| " + names[engine] + " | " + " | ".join(f"{v:.3f}" for v in values) + f" | {label} |")
        data.append(dict(name="v" + previous if engine == "previous" else names[engine],
                         ms=[round(v, 5) for v in values], warm=round(q, 5), peak=round(peak, 1), ahead=label,
                         strategy=warm[(*base, engine)]["strategy"],
                         retained=warm[(*base, engine)]["retained_bytes"]))
    web[key] = data
    report.append("")
for filename, lines in [("RESULTS", report), ("FIRST", first), ("CHANGES", changes)]:
    (bench / f"{filename}.md").write_text("\n".join(lines).rstrip() + "\n", encoding="utf8")
(root / "site" / "results.json").write_text(json.dumps(web, indent=2) + "\n")

modes = ["# Other match rules and input order", "",
         "Medians of three independently checked warm queries, in milliseconds. "
         "SQL engines run single directional joins only. Setup and conversion are excluded.", "",
         "| Rows | Rule | 0.5.0 | 0.6.0 | pandas | Polars | DuckDB | Iceblood |",
         "|---|---|---:|---:|---:|---:|---:|---:|"]
ordering = ["", "## Preprocessing", "",
            "Milliseconds for individual builds. The separate NumPy time argsort excludes gathering.", "",
            "| Rows | Version | Time argsort | Shuffled order | Shuffled build | Grouped check | Grouped build |",
            "|---|---|---:|---:|---:|---:|---:|"]
for n in (10**6, 10**7):
    path = root / "benchmarks" / f"modes-{n}.json"
    a, b = [json.loads(p.read_text()) for p in (path.parent / "previous" / path.name, path)]
    assert a["run"] == b["run"] and a["revision"] == b["revision"] and b["revision"] in revisions
    assert a["versions"]["windowjoin"] == previous and b["versions"]["windowjoin"] == release
    for kind, label in (("strict_backward", "Strict backward"), ("forward", "Forward"),
                        ("nearest", "Nearest"), ("tolerance", "Tolerance")):
        old_values = a["queries_ns"][kind]["windowjoin"]
        results = b["queries_ns"][kind]
        samples = [old_values] + [results.get(engine) for engine in names if engine != "previous"]
        assert all(len(s) == 3 and min(s) > 0 for s in samples if s is not None)
        cells = ["—" if s is None else f"{median(s) / 1e6:.4f}" for s in samples]
        modes.append(f"| {n // 10**6}M | {label} | " + " | ".join(cells) + " |")
    for rec in (a, b):
        values = [rec["stable_time_argsort_ns"]] + [rec[layout][phase]
                  for layout in ("shuffled", "grouped") for phase in ("order_ns", "index_ns")]
        ordering.append(f"| {n // 10**6}M | {rec['versions']['windowjoin']} | " +
                        " | ".join(f"{v / 1e6:.3f}" for v in values) + " |")
(root / "benchmarks" / "MODES.md").write_text("\n".join(modes + ordering) + "\n", encoding="utf8")
