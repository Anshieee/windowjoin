# Other match rules and input order

Medians of three independently checked warm queries, in milliseconds. SQL engines run single directional joins only. Setup and conversion are excluded.

| Rows | Rule | 0.4.0 | 0.5.0 | pandas | Polars | DuckDB | Iceblood |
|---|---|---:|---:|---:|---:|---:|---:|
| 1M | Strict backward | 0.0672 | 0.0815 | 7.0086 | 7.1889 | 47.5233 | 18.8790 |
| 1M | Forward | 0.0676 | 0.1256 | 6.7702 | 7.2204 | 47.7186 | 19.4241 |
| 1M | Nearest | 0.0780 | 0.0887 | 12.3794 | 9.8354 | — | — |
| 1M | Tolerance | 0.0912 | 0.0865 | 6.9420 | 6.6452 | 49.2238 | 19.2131 |
| 10M | Strict backward | 0.1870 | 0.2058 | 79.6895 | 112.0540 | 653.8408 | 272.6762 |
| 10M | Forward | 0.2194 | 0.1754 | 75.3155 | 108.4057 | 663.4202 | 279.1386 |
| 10M | Nearest | 0.1997 | 0.1964 | 144.3843 | 129.8377 | — | — |
| 10M | Tolerance | 0.2098 | 0.2015 | 75.9724 | 107.4730 | 652.9851 | 276.0809 |

## Preprocessing

Milliseconds for individual builds. The separate NumPy time argsort excludes gathering.

| Rows | Version | Time argsort | Shuffled order | Shuffled build | Grouped check | Grouped build |
|---|---|---:|---:|---:|---:|---:|
| 1M | 0.4.0 | 72.359 | 23.074 | 3.362 | 1.141 | 0.892 |
| 1M | 0.5.0 | 73.409 | 23.472 | 3.428 | 1.075 | 0.873 |
| 10M | 0.4.0 | 1325.936 | 1334.367 | 115.970 | 23.857 | 23.175 |
| 10M | 0.5.0 | 1311.269 | 1332.780 | 118.303 | 33.646 | 36.990 |
