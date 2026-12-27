# Windowjoin release comparison

Same-runner measurements. Times are milliseconds. The build includes ordering. The dense warm query has one sample per release. Fresh totals are medians of five separate trials. Retained memory counts only the index buffers.

| Workload | Version | Strategy | Build | Warm query | Index MiB | Peak RSS MiB | Fresh total |
|---|---|---|---:|---:|---:|---:|---:|
| Irregular int64 codes · 1M rows · uniform · 1,024 probes | 0.4.0 | schedule | 2.126 | 0.093 | 9.63 | 79.9 | 1.354 |
| Irregular int64 codes · 1M rows · uniform · 1,024 probes | 0.3.0 | packed | 6.167 | 0.094 | 9.06 | 80.0 | 4.959 |
| Irregular int64 codes · 1M rows · uniform · 1,000,000 probes | 0.4.0 | schedule | 2.472 | 12.532 | 9.63 | 139.5 | 13.196 |
| Irregular int64 codes · 1M rows · uniform · 1,000,000 probes | 0.3.0 | packed | 6.722 | 18.674 | 9.06 | 139.8 | 22.240 |
| Irregular int64 codes · 1M rows · skew · 1,024 probes | 0.4.0 | pages | 9.692 | 0.150 | 9.63 | 88.4 | 3.697 |
| Irregular int64 codes · 1M rows · skew · 1,024 probes | 0.3.0 | packed | 8.747 | 0.148 | 9.06 | 87.5 | 3.386 |
| Irregular int64 codes · 1M rows · skew · 1,000,000 probes | 0.4.0 | pages | 9.845 | 18.995 | 9.63 | 141.3 | 19.794 |
| Irregular int64 codes · 1M rows · skew · 1,000,000 probes | 0.3.0 | packed | 7.830 | 16.366 | 9.06 | 141.7 | 18.392 |
| Irregular int64 codes · 10M rows · uniform · 1,024 probes | 0.4.0 | schedule | 12.756 | 0.139 | 79.87 | 356.6 | 12.080 |
| Irregular int64 codes · 10M rows · uniform · 1,024 probes | 0.3.0 | packed | 40.071 | 0.245 | 79.87 | 359.0 | 38.848 |
| Irregular int64 codes · 10M rows · skew · 1,024 probes | 0.4.0 | pages | 36.376 | 0.395 | 79.87 | 359.6 | 36.532 |
| Irregular int64 codes · 10M rows · skew · 1,024 probes | 0.3.0 | packed | 36.223 | 0.400 | 79.87 | 359.6 | 37.895 |
| 65,536 signed codes · 1M rows · uniform · 1,024 probes | 0.4.0 | schedule | 2.994 | 0.042 | 9.63 | 68.9 | 1.836 |
| 65,536 signed codes · 1M rows · uniform · 1,024 probes | 0.3.0 | columns | 68.136 | 0.226 | 22.89 | 94.2 | 54.150 |
| 65,536 signed codes · 1M rows · uniform · 1,000,000 probes | 0.4.0 | schedule | 3.387 | 10.551 | 9.63 | 141.9 | 12.046 |
| 65,536 signed codes · 1M rows · uniform · 1,000,000 probes | 0.3.0 | columns | 60.498 | 206.569 | 22.89 | 155.2 | 265.359 |
| 65,536 signed codes · 10M rows · uniform · 1,024 probes | 0.4.0 | schedule | 12.841 | 0.063 | 79.87 | 357.1 | 12.665 |
| 65,536 signed codes · 10M rows · uniform · 1,024 probes | 0.3.0 | columns | 578.115 | 0.205 | 228.88 | 506.2 | 558.845 |
| Wide signed codes · 1M rows · uniform · 1,024 probes | 0.4.0 | schedule | 2.096 | 0.081 | 9.63 | 79.7 | 1.629 |
| Wide signed codes · 1M rows · uniform · 1,024 probes | 0.3.0 | packed | 6.494 | 0.092 | 9.06 | 79.2 | 3.537 |
| Wide signed codes · 1M rows · uniform · 1,000,000 probes | 0.4.0 | schedule | 4.190 | 6.399 | 9.63 | 140.2 | 7.038 |
| Wide signed codes · 1M rows · uniform · 1,000,000 probes | 0.3.0 | packed | 6.396 | 16.990 | 9.06 | 140.3 | 20.273 |
| Wide signed codes · 1M rows · skew · 1,024 probes | 0.4.0 | pages | 8.069 | 0.134 | 9.63 | 86.1 | 3.199 |
| Wide signed codes · 1M rows · skew · 1,024 probes | 0.3.0 | packed | 5.397 | 0.155 | 9.06 | 86.0 | 3.277 |
| Wide signed codes · 1M rows · skew · 1,000,000 probes | 0.4.0 | pages | 8.058 | 16.777 | 9.63 | 147.0 | 18.586 |
| Wide signed codes · 1M rows · skew · 1,000,000 probes | 0.3.0 | packed | 8.383 | 14.636 | 9.06 | 146.9 | 17.467 |
| Wide signed codes · 10M rows · uniform · 1,024 probes | 0.4.0 | schedule | 12.892 | 0.129 | 79.87 | 355.1 | 12.379 |
| Wide signed codes · 10M rows · uniform · 1,024 probes | 0.3.0 | packed | 29.318 | 0.238 | 79.87 | 356.0 | 27.403 |
| Wide signed codes · 10M rows · skew · 1,024 probes | 0.4.0 | pages | 35.569 | 0.391 | 79.87 | 358.0 | 34.663 |
| Wide signed codes · 10M rows · skew · 1,024 probes | 0.3.0 | packed | 36.075 | 0.391 | 79.87 | 358.5 | 35.947 |
| Compact codes · 1M rows · uniform · 1,024 probes | 0.4.0 | schedule | 2.740 | 0.077 | 9.63 | 78.5 | 1.336 |
| Compact codes · 1M rows · uniform · 1,024 probes | 0.3.0 | packed | 3.492 | 0.083 | 9.06 | 78.8 | 2.821 |
| Compact codes · 1M rows · uniform · 1,000,000 probes | 0.4.0 | schedule | 2.926 | 4.781 | 9.63 | 129.9 | 6.296 |
| Compact codes · 1M rows · uniform · 1,000,000 probes | 0.3.0 | packed | 3.612 | 16.478 | 9.06 | 125.6 | 19.009 |
| Compact codes · 1M rows · skew · 1,024 probes | 0.4.0 | pages | 6.965 | 0.115 | 9.63 | 80.6 | 2.787 |
| Compact codes · 1M rows · skew · 1,024 probes | 0.3.0 | packed | 4.154 | 0.152 | 9.06 | 79.4 | 2.648 |
| Compact codes · 1M rows · skew · 1,000,000 probes | 0.4.0 | pages | 3.870 | 15.389 | 9.63 | 134.2 | 17.268 |
| Compact codes · 1M rows · skew · 1,000,000 probes | 0.3.0 | packed | 4.307 | 15.362 | 9.06 | 133.8 | 16.294 |
| Compact codes · 10M rows · uniform · 1,024 probes | 0.4.0 | schedule | 12.829 | 0.123 | 79.87 | 354.7 | 12.975 |
| Compact codes · 10M rows · uniform · 1,024 probes | 0.3.0 | packed | 24.376 | 0.122 | 79.87 | 356.4 | 17.851 |
| Compact codes · 10M rows · skew · 1,024 probes | 0.4.0 | pages | 37.497 | 0.400 | 79.87 | 359.1 | 41.106 |
| Compact codes · 10M rows · skew · 1,024 probes | 0.3.0 | packed | 39.285 | 0.385 | 79.87 | 358.8 | 40.725 |
