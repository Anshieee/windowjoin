# Windowjoin release comparison

Same-runner measurements. Times are milliseconds. The build includes ordering. The dense warm query has one sample per release. Fresh totals are medians of five separate trials. Retained memory counts only the index buffers.

| Workload | Version | Strategy | Build | Warm query | Index MiB | Peak RSS MiB | Fresh total |
|---|---|---|---:|---:|---:|---:|---:|
| 65,536 irregular codes, sampling with replacement · 1M rows · uniform · 1,024 probes | 0.6.0 | stream | 15.007 | 0.102 | 15.58 | 110.7 | 11.619 |
| 65,536 irregular codes, sampling with replacement · 1M rows · uniform · 1,024 probes | 0.5.0 | extended | 26.286 | 0.095 | 15.58 | 111.6 | 23.450 |
| 65,536 irregular codes, sampling with replacement · 1M rows · uniform · 1,000,000 probes | 0.6.0 | stream | 17.813 | 15.894 | 15.58 | 172.6 | 25.317 |
| 65,536 irregular codes, sampling with replacement · 1M rows · uniform · 1,000,000 probes | 0.5.0 | extended | 26.323 | 49.072 | 15.58 | 172.6 | 68.716 |
| 65,536 irregular codes, sampling with replacement · 10M rows · uniform · 1,024 probes | 0.6.0 | stream | 59.836 | 0.135 | 115.30 | 549.5 | 52.660 |
| 65,536 irregular codes, sampling with replacement · 10M rows · uniform · 1,024 probes | 0.5.0 | extended | 187.991 | 0.127 | 92.83 | 534.3 | 198.093 |
| 65,536 irregular codes, shuffled visits · 1M rows · uniform · 1,024 probes | 0.6.0 | rounds | 8.724 | 0.028 | 9.63 | 105.8 | 7.667 |
| 65,536 irregular codes, shuffled visits · 1M rows · uniform · 1,024 probes | 0.5.0 | rounds | 8.929 | 0.029 | 9.63 | 105.5 | 7.859 |
| 65,536 irregular codes, shuffled visits · 1M rows · uniform · 1,000,000 probes | 0.6.0 | rounds | 8.398 | 24.049 | 9.63 | 174.8 | 20.896 |
| 65,536 irregular codes, shuffled visits · 1M rows · uniform · 1,000,000 probes | 0.5.0 | rounds | 10.076 | 25.081 | 9.63 | 174.5 | 21.982 |
| 65,536 irregular codes, shuffled visits · 10M rows · uniform · 1,024 probes | 0.6.0 | rounds | 63.462 | 0.038 | 79.87 | 586.1 | 62.991 |
| 65,536 irregular codes, shuffled visits · 10M rows · uniform · 1,024 probes | 0.5.0 | rounds | 62.304 | 0.039 | 79.87 | 583.8 | 63.790 |
| Irregular int64 codes · 1M rows · uniform · 1,024 probes | 0.6.0 | schedule | 4.943 | 0.104 | 9.63 | 80.5 | 1.444 |
| Irregular int64 codes · 1M rows · uniform · 1,024 probes | 0.5.0 | schedule | 2.709 | 0.099 | 9.63 | 79.5 | 1.434 |
| Irregular int64 codes · 1M rows · uniform · 1,000,000 probes | 0.6.0 | schedule | 5.649 | 14.488 | 9.63 | 140.5 | 15.375 |
| Irregular int64 codes · 1M rows · uniform · 1,000,000 probes | 0.5.0 | schedule | 2.064 | 13.727 | 9.63 | 140.1 | 13.856 |
| Irregular int64 codes · 1M rows · skew · 1,024 probes | 0.6.0 | pages | 5.639 | 0.199 | 9.63 | 86.5 | 5.352 |
| Irregular int64 codes · 1M rows · skew · 1,024 probes | 0.5.0 | pages | 5.893 | 0.212 | 9.63 | 87.0 | 5.459 |
| Irregular int64 codes · 1M rows · skew · 1,000,000 probes | 0.6.0 | pages | 5.474 | 19.522 | 9.63 | 140.8 | 24.554 |
| Irregular int64 codes · 1M rows · skew · 1,000,000 probes | 0.5.0 | pages | 6.189 | 20.118 | 9.63 | 140.2 | 24.869 |
| Irregular int64 codes · 10M rows · uniform · 1,024 probes | 0.6.0 | schedule | 11.403 | 0.135 | 79.87 | 356.7 | 12.176 |
| Irregular int64 codes · 10M rows · uniform · 1,024 probes | 0.5.0 | schedule | 12.302 | 0.188 | 79.87 | 356.7 | 12.591 |
| Irregular int64 codes · 10M rows · skew · 1,024 probes | 0.6.0 | pages | 40.182 | 0.397 | 79.87 | 359.9 | 37.496 |
| Irregular int64 codes · 10M rows · skew · 1,024 probes | 0.5.0 | pages | 36.654 | 0.399 | 79.87 | 359.6 | 36.952 |
| 65,536 signed codes · 1M rows · uniform · 1,024 probes | 0.6.0 | schedule | 4.412 | 0.041 | 9.63 | 80.9 | 1.846 |
| 65,536 signed codes · 1M rows · uniform · 1,024 probes | 0.5.0 | schedule | 3.704 | 0.043 | 9.63 | 80.8 | 1.877 |
| 65,536 signed codes · 1M rows · uniform · 1,000,000 probes | 0.6.0 | schedule | 7.684 | 12.483 | 9.63 | 142.0 | 11.044 |
| 65,536 signed codes · 1M rows · uniform · 1,000,000 probes | 0.5.0 | schedule | 3.672 | 11.586 | 9.63 | 141.9 | 13.232 |
| 65,536 signed codes · 10M rows · uniform · 1,024 probes | 0.6.0 | schedule | 11.635 | 0.060 | 79.87 | 357.2 | 11.673 |
| 65,536 signed codes · 10M rows · uniform · 1,024 probes | 0.5.0 | schedule | 12.578 | 0.064 | 79.87 | 357.2 | 12.556 |
| Wide signed codes · 1M rows · uniform · 1,024 probes | 0.6.0 | schedule | 2.413 | 0.082 | 9.63 | 80.0 | 1.432 |
| Wide signed codes · 1M rows · uniform · 1,024 probes | 0.5.0 | schedule | 5.482 | 0.085 | 9.63 | 79.2 | 1.466 |
| Wide signed codes · 1M rows · uniform · 1,000,000 probes | 0.6.0 | schedule | 6.346 | 7.538 | 9.63 | 141.0 | 8.521 |
| Wide signed codes · 1M rows · uniform · 1,000,000 probes | 0.5.0 | schedule | 5.935 | 6.568 | 9.63 | 141.0 | 7.695 |
| Wide signed codes · 1M rows · skew · 1,024 probes | 0.6.0 | pages | 4.952 | 0.211 | 9.63 | 85.2 | 4.511 |
| Wide signed codes · 1M rows · skew · 1,024 probes | 0.5.0 | pages | 4.596 | 0.206 | 9.63 | 84.9 | 4.634 |
| Wide signed codes · 1M rows · skew · 1,000,000 probes | 0.6.0 | pages | 4.369 | 18.964 | 9.63 | 146.2 | 23.059 |
| Wide signed codes · 1M rows · skew · 1,000,000 probes | 0.5.0 | pages | 4.709 | 19.314 | 9.63 | 145.9 | 23.524 |
| Wide signed codes · 10M rows · uniform · 1,024 probes | 0.6.0 | schedule | 11.596 | 0.138 | 79.87 | 354.3 | 12.692 |
| Wide signed codes · 10M rows · uniform · 1,024 probes | 0.5.0 | schedule | 12.489 | 0.142 | 79.87 | 355.2 | 12.325 |
| Wide signed codes · 10M rows · skew · 1,024 probes | 0.6.0 | pages | 37.098 | 0.398 | 79.87 | 358.7 | 33.919 |
| Wide signed codes · 10M rows · skew · 1,024 probes | 0.5.0 | pages | 35.904 | 0.402 | 79.87 | 358.2 | 35.112 |
| Compact codes · 1M rows · uniform · 1,024 probes | 0.6.0 | schedule | 5.193 | 0.080 | 9.63 | 78.5 | 1.454 |
| Compact codes · 1M rows · uniform · 1,024 probes | 0.5.0 | schedule | 6.038 | 0.078 | 9.63 | 80.2 | 1.476 |
| Compact codes · 1M rows · uniform · 1,000,000 probes | 0.6.0 | schedule | 2.840 | 7.028 | 9.63 | 135.5 | 8.661 |
| Compact codes · 1M rows · uniform · 1,000,000 probes | 0.5.0 | schedule | 5.587 | 5.854 | 9.63 | 127.8 | 7.262 |
| Compact codes · 1M rows · skew · 1,024 probes | 0.6.0 | pages | 4.368 | 0.202 | 9.63 | 79.2 | 4.277 |
| Compact codes · 1M rows · skew · 1,024 probes | 0.5.0 | pages | 5.732 | 0.227 | 9.63 | 78.6 | 4.268 |
| Compact codes · 1M rows · skew · 1,000,000 probes | 0.6.0 | pages | 4.214 | 17.646 | 9.63 | 133.5 | 21.330 |
| Compact codes · 1M rows · skew · 1,000,000 probes | 0.5.0 | pages | 4.562 | 17.519 | 9.63 | 132.8 | 21.559 |
| Compact codes · 10M rows · uniform · 1,024 probes | 0.6.0 | schedule | 11.538 | 0.114 | 79.87 | 354.5 | 12.056 |
| Compact codes · 10M rows · uniform · 1,024 probes | 0.5.0 | schedule | 12.157 | 0.169 | 79.87 | 354.6 | 12.157 |
| Compact codes · 10M rows · skew · 1,024 probes | 0.6.0 | pages | 32.304 | 0.381 | 79.87 | 359.4 | 31.754 |
| Compact codes · 10M rows · skew · 1,024 probes | 0.5.0 | pages | 33.623 | 0.386 | 79.87 | 358.8 | 36.612 |
