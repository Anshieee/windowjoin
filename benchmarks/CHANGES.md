# Windowjoin release comparison

Same-runner measurements. Times are milliseconds. RSS is sampled in MiB. Build includes ordering. The dense warm query has one sample per release. Fresh totals are medians of five separate trials.

| Workload | Version | Build | Warm query | Peak RSS | Fresh total |
|---|---|---:|---:|---:|---:|
| 1M rows · uniform · 1,024 probes | 0.1.0 | 39.980 | 0.226 | 93.5 | 37.147 |
| 1M rows · uniform · 1,024 probes | 0.2.0 | 6.341 | 0.086 | 78.6 | 3.091 |
| 1M rows · uniform · 1,000,000 probes | 0.1.0 | 48.539 | 142.628 | 142.5 | 166.969 |
| 1M rows · uniform · 1,000,000 probes | 0.2.0 | 6.261 | 17.678 | 133.4 | 19.447 |
| 1M rows · skew · 1,024 probes | 0.1.0 | 16.556 | 0.187 | 92.8 | 15.900 |
| 1M rows · skew · 1,024 probes | 0.2.0 | 5.322 | 0.194 | 78.1 | 4.468 |
| 1M rows · skew · 1,000,000 probes | 0.1.0 | 16.864 | 66.880 | 147.1 | 84.109 |
| 1M rows · skew · 1,000,000 probes | 0.2.0 | 5.153 | 16.953 | 132.5 | 20.534 |
| 10M rows · uniform · 1,024 probes | 0.1.0 | 378.273 | 0.230 | 505.3 | 399.995 |
| 10M rows · uniform · 1,024 probes | 0.2.0 | 27.388 | 0.232 | 356.3 | 26.691 |
| 10M rows · skew · 1,024 probes | 0.1.0 | 331.885 | 0.402 | 506.0 | 322.355 |
| 10M rows · skew · 1,024 probes | 0.2.0 | 42.906 | 0.423 | 358.6 | 35.747 |
