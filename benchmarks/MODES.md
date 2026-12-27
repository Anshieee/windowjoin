# Other match rules and input order

Medians of three independently checked warm queries, in milliseconds. SQL engines run single directional joins only. Setup and conversion are excluded.

| Rows | Rule | 0.3.0 | 0.4.0 | pandas | Polars | DuckDB | Iceblood |
|---|---|---:|---:|---:|---:|---:|---:|
| 1M | Strict backward | 0.0990 | 0.0903 | 9.0496 | 6.8359 | 63.1043 | 29.8229 |
| 1M | Forward | 0.0952 | 0.1101 | 9.0554 | 6.6833 | 64.9701 | 31.7986 |
| 1M | Nearest | 0.1277 | 0.1134 | 14.1894 | 7.5384 | — | — |
| 1M | Tolerance | 0.1113 | 0.1195 | 9.2419 | 6.9197 | 65.2232 | 31.2686 |
| 10M | Strict backward | 0.3448 | 0.2240 | 56.2268 | 105.5880 | 518.1801 | 351.6207 |
| 10M | Forward | 0.3794 | 0.2409 | 55.4973 | 89.2371 | 534.9174 | 297.2482 |
| 10M | Nearest | 0.3792 | 0.2431 | 105.5519 | 105.3729 | — | — |
| 10M | Tolerance | 0.2818 | 0.2110 | 55.4051 | 86.2557 | 521.2080 | 302.1345 |

## Preprocessing

Milliseconds for individual builds. The separate NumPy time argsort excludes gathering.

| Rows | Version | Time argsort | Shuffled order | Shuffled build | Grouped check | Grouped build |
|---|---|---:|---:|---:|---:|---:|
| 1M | 0.3.0 | 90.121 | 76.303 | 6.338 | 1.510 | 1.429 |
| 1M | 0.4.0 | 89.468 | 69.161 | 6.032 | 1.480 | 1.422 |
| 10M | 0.3.0 | 1178.572 | 1192.932 | 113.133 | 40.824 | 34.168 |
| 10M | 0.4.0 | 1174.381 | 1129.018 | 109.946 | 38.651 | 33.730 |
