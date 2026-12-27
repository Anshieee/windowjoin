"""Five fresh snapshots and first calls, separate from the warm-prefix matrix."""
import gc
import json
import os
from pathlib import Path

import numpy as np

import measure as m


def main():
    row = np.arange(m.N, dtype=np.int64)
    right = dict(t=2 * row, g=m.groups(row), rid=row)
    x, expected = m.batch(0)
    # An injective relabeling preserves every expected position but forces
    # the general layout, giving a control for the compact-code assumption.
    wide = os.getenv("WJ_WIDE") == "1"
    if wide:
        for table in (right, x):
            table["g"] = table["g"] * 104729 - 1000001
    convert, build, run = m.configure()

    def measure_once():
        h, rc = m.timed(convert, right)
        creation = 0
        if build:
            h, creation = m.timed(build, h)
        q, lc = m.timed(convert, x)
        got, elapsed = m.timed(run, h, q)
        np.testing.assert_array_equal(got, expected)
        return [rc, creation, lc, elapsed]

    # Untimed oracle check on a separate snapshot before any reported trial.
    h = convert(right)
    np.testing.assert_array_equal(run(build(h) if build else h, convert(x)), expected)
    del h
    samples = []
    for _ in range(m.K):
        gc.collect()
        samples.append(measure_once())
    if build:
        from windowjoin import __version__ as release
    else:
        release = m.version(m.ENGINE)
    metadata = dict(engine=m.ENGINE, version=release, rows=m.N, shape=m.SHAPE, batch=m.B,
                    seed=m.SEED, run=os.getenv("GITHUB_RUN_ID"), revision=os.getenv("GITHUB_SHA"),
                    sample_columns=["right_conversion_ns", "constructor_ns", "probe_conversion_ns",
                                    "first_query_ns"], samples=samples)
    metadata.update(wide_codes=wide, python=m.platform.python_version(), platform=m.platform.platform(),
                    logical_cpus=os.cpu_count(), numpy=np.__version__)
    path = Path("benchmarks/first") / f"{m.ENGINE}-{release}-{m.N}-{m.SHAPE}-{m.B}.json"
    if wide:
        path = path.with_name("wide-" + path.name)
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(metadata, indent=2) + "\n")
    arr = np.array(samples) / 1e6
    print(path.name, np.median(arr, axis=0).round(3), np.median(arr.sum(axis=1)).round(3))


if __name__ == "__main__":
    main()
