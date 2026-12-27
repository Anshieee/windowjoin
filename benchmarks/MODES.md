# Other match rules and input order

Medians of three independently checked warm queries, in milliseconds. SQL engines run single directional joins only. Setup and conversion are excluded.

| Rows | Rule | 0.5.0 | 0.6.0 | pandas | Polars | DuckDB | Iceblood |
|---|---|---:|---:|---:|---:|---:|---:|
| 1M | Strict backward | 0.1403 | 0.1401 | 13.1619 | 10.4747 | 79.5850 | 35.3264 |
| 1M | Forward | 0.1353 | 0.1188 | 12.9913 | 13.1753 | 81.2705 | 35.4233 |
| 1M | Nearest | 0.1467 | 0.2010 | 23.5606 | 11.9166 | — | — |
| 1M | Tolerance | 0.1402 | 0.1375 | 13.0564 | 9.8125 | 83.2265 | 30.2126 |
| 10M | Strict backward | 0.2151 | 0.2157 | 56.1233 | 114.9544 | 525.0455 | 327.7482 |
| 10M | Forward | 0.2171 | 0.1992 | 60.8181 | 89.4772 | 537.3518 | 310.0213 |
| 10M | Nearest | 0.3357 | 0.3382 | 100.8666 | 107.9971 | — | — |
| 10M | Tolerance | 0.3072 | 0.2351 | 56.5373 | 119.3079 | 517.3298 | 315.4719 |

## Preprocessing

Milliseconds for individual builds. The separate NumPy time argsort excludes gathering.

| Rows | Version | Time argsort | Shuffled order | Shuffled build | Grouped check | Grouped build |
|---|---|---:|---:|---:|---:|---:|
| 1M | 0.5.0 | 95.979 | 37.890 | 5.877 | 1.903 | 1.007 |
| 1M | 0.6.0 | 97.726 | 32.662 | 5.531 | 1.493 | 0.938 |
| 10M | 0.5.0 | 1202.282 | 1455.881 | 126.102 | 37.583 | 35.972 |
| 10M | 0.6.0 | 1194.328 | 1419.198 | 141.281 | 29.462 | 34.881 |
