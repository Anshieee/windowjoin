# Other match rules and input order

Medians of three independently checked warm queries, in milliseconds. SQL engines run single directional joins only. Setup and conversion are excluded.

| Rows | Rule | 0.2.0 | 0.3.0 | pandas | Polars | DuckDB | Iceblood |
|---|---|---:|---:|---:|---:|---:|---:|
| 1M | Strict backward | 0.0972 | 0.1099 | 10.8535 | 9.9064 | 64.3260 | 26.7696 |
| 1M | Forward | 0.1007 | 0.1206 | 11.3345 | 9.3765 | 69.6951 | 28.5906 |
| 1M | Nearest | 0.1637 | 0.1078 | 19.9188 | 9.0976 | — | — |
| 1M | Tolerance | 0.1502 | 0.1045 | 10.9152 | 9.4568 | 66.7728 | 25.6700 |
| 10M | Strict backward | 0.2907 | 0.3268 | 36.9576 | 66.9233 | 415.9410 | 222.5255 |
| 10M | Forward | 0.3071 | 0.2718 | 35.9567 | 69.8345 | 431.6983 | 196.1723 |
| 10M | Nearest | 0.3698 | 0.1295 | 69.7631 | 86.4858 | — | — |
| 10M | Tolerance | 0.3310 | 0.2968 | 37.2093 | 78.4203 | 424.4921 | 195.9565 |

## Preprocessing

Milliseconds for individual builds. The separate NumPy time argsort excludes gathering.

| Rows | Version | Time argsort | Shuffled order | Shuffled build | Grouped check | Grouped build |
|---|---|---:|---:|---:|---:|---:|
| 1M | 0.2.0 | 84.466 | 33.469 | 5.951 | 1.539 | 0.985 |
| 1M | 0.3.0 | 88.090 | 34.541 | 5.602 | 1.540 | 0.888 |
| 10M | 0.2.0 | 1082.525 | 954.536 | 70.641 | 15.342 | 17.320 |
| 10M | 0.3.0 | 1107.465 | 954.079 | 70.890 | 16.568 | 17.415 |
