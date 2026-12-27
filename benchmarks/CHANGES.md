# Windowjoin release comparison

Same-runner measurements. Times are milliseconds. The build includes ordering. The dense warm query has one sample per release. Fresh totals are medians of five separate trials. Retained memory counts only the index buffers.

| Workload | Version | Strategy | Build | Warm query | Index MiB | Peak RSS MiB | Fresh total |
|---|---|---|---:|---:|---:|---:|---:|
| 65,536 irregular codes, shuffled visits · 1M rows · uniform · 1,024 probes | 0.5.0 | rounds | 8.409 | 0.039 | 9.63 | 105.5 | 8.349 |
| 65,536 irregular codes, shuffled visits · 1M rows · uniform · 1,024 probes | 0.4.0 | extended | 18.693 | 0.107 | 15.58 | 112.2 | 18.365 |
| 65,536 irregular codes, shuffled visits · 1M rows · uniform · 1,000,000 probes | 0.5.0 | rounds | 8.416 | 19.172 | 9.63 | 175.1 | 27.660 |
| 65,536 irregular codes, shuffled visits · 1M rows · uniform · 1,000,000 probes | 0.4.0 | extended | 19.010 | 46.247 | 15.58 | 179.4 | 65.455 |
| 65,536 irregular codes, shuffled visits · 10M rows · uniform · 1,024 probes | 0.5.0 | rounds | 45.714 | 0.025 | 79.87 | 585.9 | 44.283 |
| 65,536 irregular codes, shuffled visits · 10M rows · uniform · 1,024 probes | 0.4.0 | extended | 126.359 | 0.097 | 92.83 | 610.5 | 124.633 |
| Irregular int64 codes · 1M rows · uniform · 1,024 probes | 0.5.0 | schedule | 2.377 | 0.095 | 9.63 | 79.9 | 1.551 |
| Irregular int64 codes · 1M rows · uniform · 1,024 probes | 0.4.0 | schedule | 6.750 | 0.083 | 9.63 | 78.8 | 1.756 |
| Irregular int64 codes · 1M rows · uniform · 1,000,000 probes | 0.5.0 | schedule | 2.576 | 13.245 | 9.63 | 141.2 | 13.406 |
| Irregular int64 codes · 1M rows · uniform · 1,000,000 probes | 0.4.0 | schedule | 2.095 | 11.956 | 9.63 | 140.1 | 13.288 |
| Irregular int64 codes · 1M rows · skew · 1,024 probes | 0.5.0 | pages | 4.209 | 0.186 | 9.63 | 88.1 | 3.192 |
| Irregular int64 codes · 1M rows · skew · 1,024 probes | 0.4.0 | pages | 7.257 | 0.193 | 9.63 | 87.1 | 3.208 |
| Irregular int64 codes · 1M rows · skew · 1,000,000 probes | 0.5.0 | pages | 5.654 | 16.647 | 9.63 | 141.4 | 21.288 |
| Irregular int64 codes · 1M rows · skew · 1,000,000 probes | 0.4.0 | pages | 4.805 | 17.221 | 9.63 | 141.5 | 22.133 |
| Irregular int64 codes · 10M rows · uniform · 1,024 probes | 0.5.0 | schedule | 12.827 | 0.161 | 79.87 | 356.6 | 12.552 |
| Irregular int64 codes · 10M rows · uniform · 1,024 probes | 0.4.0 | schedule | 12.850 | 0.145 | 79.87 | 356.7 | 12.624 |
| Irregular int64 codes · 10M rows · skew · 1,024 probes | 0.5.0 | pages | 28.456 | 0.193 | 79.87 | 359.5 | 26.879 |
| Irregular int64 codes · 10M rows · skew · 1,024 probes | 0.4.0 | pages | 29.694 | 0.195 | 79.87 | 359.7 | 27.957 |
| 65,536 signed codes · 1M rows · uniform · 1,024 probes | 0.5.0 | schedule | 3.816 | 0.057 | 9.63 | 80.9 | 2.054 |
| 65,536 signed codes · 1M rows · uniform · 1,024 probes | 0.4.0 | schedule | 3.098 | 0.050 | 9.63 | 80.9 | 2.009 |
| 65,536 signed codes · 1M rows · uniform · 1,000,000 probes | 0.5.0 | schedule | 5.416 | 10.105 | 9.63 | 141.8 | 9.452 |
| 65,536 signed codes · 1M rows · uniform · 1,000,000 probes | 0.4.0 | schedule | 2.814 | 9.784 | 9.63 | 141.8 | 9.343 |
| 65,536 signed codes · 10M rows · uniform · 1,024 probes | 0.5.0 | schedule | 12.768 | 0.047 | 79.87 | 357.2 | 12.219 |
| 65,536 signed codes · 10M rows · uniform · 1,024 probes | 0.4.0 | schedule | 12.598 | 0.044 | 79.87 | 357.2 | 12.623 |
| Wide signed codes · 1M rows · uniform · 1,024 probes | 0.5.0 | schedule | 5.898 | 0.098 | 9.63 | 79.2 | 1.479 |
| Wide signed codes · 1M rows · uniform · 1,024 probes | 0.4.0 | schedule | 2.121 | 0.093 | 9.63 | 79.7 | 1.512 |
| Wide signed codes · 1M rows · uniform · 1,000,000 probes | 0.5.0 | schedule | 1.799 | 7.642 | 9.63 | 137.4 | 7.468 |
| Wide signed codes · 1M rows · uniform · 1,000,000 probes | 0.4.0 | schedule | 2.567 | 6.521 | 9.63 | 141.7 | 7.948 |
| Wide signed codes · 1M rows · skew · 1,024 probes | 0.5.0 | pages | 5.563 | 0.192 | 9.63 | 85.9 | 2.929 |
| Wide signed codes · 1M rows · skew · 1,024 probes | 0.4.0 | pages | 3.446 | 0.193 | 9.63 | 86.0 | 2.937 |
| Wide signed codes · 1M rows · skew · 1,000,000 probes | 0.5.0 | pages | 3.251 | 16.051 | 9.63 | 147.0 | 20.002 |
| Wide signed codes · 1M rows · skew · 1,000,000 probes | 0.4.0 | pages | 3.231 | 16.048 | 9.63 | 147.1 | 19.650 |
| Wide signed codes · 10M rows · uniform · 1,024 probes | 0.5.0 | schedule | 12.097 | 0.157 | 79.87 | 354.5 | 12.371 |
| Wide signed codes · 10M rows · uniform · 1,024 probes | 0.4.0 | schedule | 11.928 | 0.122 | 79.87 | 354.0 | 12.565 |
| Wide signed codes · 10M rows · skew · 1,024 probes | 0.5.0 | pages | 24.541 | 0.190 | 79.87 | 358.2 | 23.675 |
| Wide signed codes · 10M rows · skew · 1,024 probes | 0.4.0 | pages | 26.773 | 0.193 | 79.87 | 358.2 | 25.710 |
| Compact codes · 1M rows · uniform · 1,024 probes | 0.5.0 | schedule | 3.004 | 0.096 | 9.63 | 78.5 | 1.439 |
| Compact codes · 1M rows · uniform · 1,024 probes | 0.4.0 | schedule | 1.977 | 0.075 | 9.63 | 78.8 | 1.348 |
| Compact codes · 1M rows · uniform · 1,000,000 probes | 0.5.0 | schedule | 2.244 | 5.978 | 9.63 | 132.9 | 7.741 |
| Compact codes · 1M rows · uniform · 1,000,000 probes | 0.4.0 | schedule | 2.030 | 6.047 | 9.63 | 124.8 | 7.696 |
| Compact codes · 1M rows · skew · 1,024 probes | 0.5.0 | pages | 4.036 | 0.186 | 9.63 | 80.5 | 2.670 |
| Compact codes · 1M rows · skew · 1,024 probes | 0.4.0 | pages | 6.036 | 0.191 | 9.63 | 79.4 | 2.862 |
| Compact codes · 1M rows · skew · 1,000,000 probes | 0.5.0 | pages | 5.791 | 15.417 | 9.63 | 134.0 | 18.825 |
| Compact codes · 1M rows · skew · 1,000,000 probes | 0.4.0 | pages | 6.072 | 16.312 | 9.63 | 135.4 | 18.989 |
| Compact codes · 10M rows · uniform · 1,024 probes | 0.5.0 | schedule | 13.242 | 0.135 | 79.87 | 354.5 | 12.172 |
| Compact codes · 10M rows · uniform · 1,024 probes | 0.4.0 | schedule | 12.367 | 0.125 | 79.87 | 354.6 | 11.832 |
| Compact codes · 10M rows · skew · 1,024 probes | 0.5.0 | pages | 23.850 | 0.195 | 79.87 | 359.1 | 23.783 |
| Compact codes · 10M rows · skew · 1,024 probes | 0.4.0 | pages | 26.788 | 0.195 | 79.87 | 359.0 | 24.236 |
