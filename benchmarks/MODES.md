# Other match rules and input order

Medians of three independently checked warm queries, in milliseconds. SQL engines run single directional joins only. Setup and conversion are excluded.

| Rows | Rule | 0.1.0 | 0.2.0 | pandas | Polars | DuckDB | Iceblood |
|---|---|---:|---:|---:|---:|---:|---:|
| 1M | Strict backward | 0.2734 | 0.1418 | 7.6449 | 6.9933 | 50.9301 | 20.3202 |
| 1M | Forward | 0.2627 | 0.1310 | 7.5267 | 6.5806 | 52.9268 | 19.8163 |
| 1M | Nearest | 0.3347 | 0.1587 | 13.9484 | 7.5720 | — | — |
| 1M | Tolerance | 0.2734 | 0.1375 | 7.6427 | 6.1040 | 54.3934 | 19.4627 |
| 10M | Strict backward | 0.4707 | 0.3130 | 57.1945 | 91.0004 | 523.8023 | 348.4413 |
| 10M | Forward | 0.4947 | 0.3903 | 55.7742 | 89.0759 | 541.6266 | 302.9358 |
| 10M | Nearest | 0.5009 | 0.3045 | 102.4797 | 108.3697 | — | — |
| 10M | Tolerance | 0.4819 | 0.2895 | 56.2965 | 86.2767 | 522.5701 | 310.2440 |

## Preprocessing

Milliseconds for individual builds. The separate NumPy time argsort excludes gathering.

| Rows | Version | Time argsort | Shuffled order | Shuffled build | Grouped check | Grouped build |
|---|---|---:|---:|---:|---:|---:|
| 1M | 0.1.0 | 79.562 | 24.546 | 4.041 | 1.034 | 0.928 |
| 1M | 0.2.0 | 76.237 | 26.265 | 5.232 | 1.103 | 0.924 |
| 10M | 0.1.0 | 1206.625 | 1474.865 | 123.252 | 40.013 | 35.427 |
| 10M | 0.2.0 | 1233.610 | 1443.113 | 120.251 | 38.652 | 35.818 |
