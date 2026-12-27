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
    web[f"{n}-{shape}-{b}"] = data
    report.append("")
(root / "benchmarks" / "RESULTS.md").write_text("\n".join(report), encoding="utf8")
(root / "site" / "results.json").write_text(json.dumps(web, indent=2) + "\n")
