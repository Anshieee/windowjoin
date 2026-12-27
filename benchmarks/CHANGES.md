# Windowjoin release comparison

Same-runner measurements. Times are milliseconds. The build includes ordering. The dense warm query has one sample per release. Fresh totals are medians of five separate trials. Retained memory counts only the index buffers.

| Workload | Version | Layout | Build | Warm query | Index MiB | Peak RSS MiB | Fresh total |
|---|---|---|---:|---:|---:|---:|---:|
| Wide signed codes · 1M rows · uniform · 1,024 probes | 0.3.0 | packed | 5.149 | 0.113 | 9.06 | 79.8 | 3.559 |
| Wide signed codes · 1M rows · uniform · 1,024 probes | 0.2.0 | columns | 86.703 | 0.168 | 22.89 | 93.9 | 84.382 |
| Wide signed codes · 1M rows · uniform · 1,000,000 probes | 0.3.0 | packed | 6.799 | 20.577 | 9.06 | 140.2 | 23.012 |
| Wide signed codes · 1M rows · uniform · 1,000,000 probes | 0.2.0 | columns | 88.725 | 104.376 | 22.89 | 155.1 | 191.473 |
| Wide signed codes · 1M rows · skew · 1,024 probes | 0.3.0 | packed | 4.455 | 0.152 | 9.06 | 86.0 | 3.319 |
| Wide signed codes · 1M rows · skew · 1,024 probes | 0.2.0 | columns | 29.423 | 0.145 | 22.89 | 94.1 | 23.478 |
| Wide signed codes · 1M rows · skew · 1,000,000 probes | 0.3.0 | packed | 8.649 | 15.020 | 9.06 | 147.0 | 17.808 |
| Wide signed codes · 1M rows · skew · 1,000,000 probes | 0.2.0 | columns | 27.803 | 60.669 | 22.89 | 156.0 | 78.903 |
| Wide signed codes · 10M rows · uniform · 1,024 probes | 0.3.0 | packed | 29.992 | 0.109 | 79.87 | 356.1 | 23.824 |
| Wide signed codes · 10M rows · uniform · 1,024 probes | 0.2.0 | columns | 1007.189 | 0.171 | 228.88 | 506.0 | 1002.050 |
| Wide signed codes · 10M rows · skew · 1,024 probes | 0.3.0 | packed | 36.313 | 0.392 | 79.87 | 358.1 | 34.828 |
| Wide signed codes · 10M rows · skew · 1,024 probes | 0.2.0 | columns | 657.656 | 0.356 | 228.88 | 506.0 | 595.948 |
| Compact codes · 1M rows · uniform · 1,024 probes | 0.3.0 | packed | 4.300 | 0.098 | 9.06 | 79.6 | 2.728 |
| Compact codes · 1M rows · uniform · 1,024 probes | 0.2.0 | packed | 5.606 | 0.102 | 8.93 | 78.6 | 2.789 |
| Compact codes · 1M rows · uniform · 1,000,000 probes | 0.3.0 | packed | 7.239 | 19.404 | 9.06 | 139.6 | 19.760 |
| Compact codes · 1M rows · uniform · 1,000,000 probes | 0.2.0 | packed | 5.201 | 20.953 | 8.93 | 140.3 | 20.137 |
| Compact codes · 1M rows · skew · 1,024 probes | 0.3.0 | packed | 5.264 | 0.150 | 9.06 | 79.4 | 2.580 |
| Compact codes · 1M rows · skew · 1,024 probes | 0.2.0 | packed | 3.807 | 0.149 | 8.93 | 79.7 | 2.646 |
| Compact codes · 1M rows · skew · 1,000,000 probes | 0.3.0 | packed | 4.206 | 14.643 | 9.06 | 136.6 | 16.293 |
| Compact codes · 1M rows · skew · 1,000,000 probes | 0.2.0 | packed | 3.709 | 14.904 | 8.93 | 134.1 | 17.411 |
| Compact codes · 10M rows · uniform · 1,024 probes | 0.3.0 | packed | 23.039 | 0.101 | 79.87 | 356.6 | 16.282 |
| Compact codes · 10M rows · uniform · 1,024 probes | 0.2.0 | packed | 26.853 | 0.106 | 79.74 | 356.4 | 18.064 |
| Compact codes · 10M rows · skew · 1,024 probes | 0.3.0 | packed | 41.319 | 0.424 | 79.87 | 359.0 | 39.573 |
| Compact codes · 10M rows · skew · 1,024 probes | 0.2.0 | packed | 37.687 | 0.384 | 79.74 | 358.8 | 38.229 |
