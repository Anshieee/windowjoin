# Measured costs

All times are milliseconds. Peak RSS is in MiB. See the [protocol](README.md) for the cost boundaries.

## 1M rows · uniform · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0006 | 0.0000 | 6.3411 | 0.0003 | 0.0856 | 78.6 |
| pandas | 0.2110 | 0.0000 | 0.0000 | 0.1372 | 8.3405 | 162.0 |
| Polars | 0.1003 | 0.0000 | 0.0000 | 0.0655 | 7.3650 | 188.3 |
| DuckDB | 0.6619 | 0.0000 | 0.0000 | 0.8112 | 67.4684 | 339.4 |
| Iceblood | 57.0080 | 0.0000 | 0.0000 | 1.4254 | 26.5144 | 491.4 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 6.495 | 7.574 | 15.962 | — |
| pandas | 11.276 | 88.260 | 855.190 | 1 |
| Polars | 10.570 | 88.274 | 810.100 | 1 |
| DuckDB | 71.085 | 673.747 | 6814.386 | 1 |
| Iceblood | 90.320 | 374.233 | 2950.935 | 1 |

## 1M rows · uniform · 1,000,000 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0006 | 0.0000 | 6.2606 | 0.0011 | 17.6784 | 133.4 |
| pandas | 0.2140 | 0.0000 | 0.0000 | 0.2319 | 32.0356 | 222.7 |
| Polars | 0.1033 | 0.0000 | 0.0000 | 0.2432 | 31.4591 | 258.8 |
| DuckDB | 0.7136 | 0.0000 | 0.0000 | 0.9097 | 187.2318 | 476.5 |
| Iceblood | 59.9194 | 0.0000 | 0.0000 | 59.5708 | 75.9180 | 518.9 |

| Library | 1 batch | Windowjoin ahead from |
|---|---:|---:|
| Windowjoin | 23.941 | — |
| pandas | 32.482 | 1 |
| Polars | 31.806 | 1 |
| DuckDB | 188.855 | 1 |
| Iceblood | 195.408 | 1 |

## 1M rows · skew · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0011 | 0.0000 | 5.3218 | 0.0004 | 0.1943 | 78.1 |
| pandas | 0.5164 | 0.0000 | 0.0000 | 0.2209 | 12.2279 | 168.5 |
| Polars | 0.1468 | 0.0000 | 0.0000 | 0.1138 | 16.4140 | 224.0 |
| DuckDB | 1.2711 | 0.0000 | 0.0000 | 0.8164 | 78.8228 | 423.1 |
| Iceblood | 65.9609 | 0.0000 | 0.0000 | 1.7145 | 32.5415 | 478.3 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 5.539 | 7.475 | 25.116 | — |
| pandas | 16.284 | 129.898 | 1266.776 | 1 |
| Polars | 21.288 | 179.420 | 1675.766 | 1 |
| DuckDB | 83.122 | 797.629 | 8275.055 | 1 |
| Iceblood | 107.952 | 474.117 | 3639.301 | 1 |

## 1M rows · skew · 1,000,000 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0011 | 0.0000 | 5.1530 | 0.0011 | 16.9531 | 132.5 |
| pandas | 0.4117 | 0.0000 | 0.0000 | 0.3562 | 38.6263 | 214.8 |
| Polars | 0.1515 | 0.0000 | 0.0000 | 0.2561 | 35.7854 | 260.7 |
| DuckDB | 1.3441 | 0.0000 | 0.0000 | 1.0298 | 236.1285 | 543.0 |
| Iceblood | 58.4770 | 0.0000 | 0.0000 | 61.8460 | 99.9822 | 508.7 |

| Library | 1 batch | Windowjoin ahead from |
|---|---:|---:|
| Windowjoin | 22.108 | — |
| pandas | 39.394 | 1 |
| Polars | 36.193 | 1 |
| DuckDB | 238.502 | 1 |
| Iceblood | 220.305 | 1 |

## 10M rows · uniform · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0009 | 0.0000 | 27.3877 | 0.0002 | 0.2319 | 356.3 |
| pandas | 0.4185 | 0.0000 | 0.0000 | 0.2225 | 66.5244 | 367.7 |
| Polars | 0.1699 | 0.0000 | 0.0000 | 0.1022 | 100.0035 | 832.7 |
| DuckDB | 1.2803 | 0.0000 | 0.0000 | 0.7985 | 561.6895 | 1248.5 |
| Iceblood | 440.0368 | 0.0000 | 0.0000 | 1.6256 | 250.6990 | 1614.2 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 27.561 | 28.955 | 49.078 | — |
| pandas | 65.679 | 667.826 | 6758.573 | 1 |
| Polars | 118.212 | 1071.192 | 10397.296 | 1 |
| DuckDB | 550.894 | 5592.970 | 56374.392 | 1 |
| Iceblood | 730.258 | 3186.020 | 25752.360 | 1 |

## 10M rows · skew · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0012 | 0.0000 | 42.9060 | 0.0004 | 0.4231 | 358.6 |
| pandas | 0.4367 | 0.0000 | 0.0000 | 0.2567 | 60.7551 | 367.1 |
| Polars | 0.1681 | 0.0000 | 0.0000 | 0.1098 | 201.8432 | 769.5 |
| DuckDB | 1.3566 | 0.0000 | 0.0000 | 1.0197 | 858.7602 | 1891.7 |
| Iceblood | 616.6007 | 0.0000 | 0.0000 | 1.8367 | 353.1593 | 1645.7 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 43.532 | 47.681 | 85.955 | — |
| pandas | 61.936 | 618.041 | 6115.211 | 1 |
| Polars | 198.889 | 2018.240 | 20540.155 | 1 |
| DuckDB | 886.467 | 8770.109 | 88607.938 | 1 |
| Iceblood | 1043.473 | 4478.744 | 36417.532 | 1 |
