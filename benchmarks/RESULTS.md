# Warm queries and cumulative costs

All times are milliseconds. Peak sampled RSS is in MiB. See [methods](README.md) and [first calls](FIRST.md).

## Irregular int64 codes · 1M rows · uniform · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0009 | 0.0000 | 2.1256 | 0.0002 | 0.0931 | 79.9 |
| pandas | 0.1977 | 0.0000 | 0.0000 | 0.1242 | 7.5951 | 166.5 |
| Polars | 0.0930 | 0.0000 | 0.0000 | 0.0601 | 7.2282 | 190.0 |
| Windowjoin 0.3.0 | 0.0007 | 0.0000 | 6.1673 | 0.0002 | 0.0943 | 80.0 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 2.228 | 3.143 | 11.735 | — |
| pandas | 9.025 | 78.988 | 774.148 | 1 |
| Polars | 10.316 | 83.824 | 774.900 | 1 |
| Windowjoin 0.3.0 | 6.270 | 7.152 | 17.369 | 1 |

## Irregular int64 codes · 1M rows · uniform · 1,000,000 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0006 | 0.0000 | 2.4719 | 0.0010 | 12.5319 | 139.5 |
| pandas | 0.1821 | 0.0000 | 0.0000 | 0.3251 | 30.2865 | 227.3 |
| Polars | 0.1010 | 0.0000 | 0.0000 | 0.1068 | 30.7234 | 261.4 |
| Windowjoin 0.3.0 | 0.0007 | 0.0000 | 6.7218 | 0.0010 | 18.6744 | 139.8 |

| Library | 1 batch | Windowjoin ahead from |
|---|---:|---:|
| Windowjoin | 15.005 | — |
| pandas | 30.794 | 1 |
| Polars | 30.931 | 1 |
| Windowjoin 0.3.0 | 25.398 | 1 |

## Irregular int64 codes · 1M rows · skew · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0011 | 0.0000 | 9.6923 | 0.0002 | 0.1503 | 88.4 |
| pandas | 0.4275 | 0.0000 | 0.0000 | 0.1693 | 8.6723 | 167.0 |
| Polars | 0.1432 | 0.0000 | 0.0000 | 0.0960 | 10.9453 | 222.6 |
| Windowjoin 0.3.0 | 0.0013 | 0.0000 | 8.7469 | 0.0002 | 0.1482 | 87.5 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 9.872 | 11.291 | 25.845 | — |
| pandas | 10.717 | 92.368 | 888.692 | 1 |
| Polars | 15.016 | 120.210 | 1129.180 | 1 |
| Windowjoin 0.3.0 | 8.934 | 10.354 | 24.008 | outside run |

## Irregular int64 codes · 1M rows · skew · 1,000,000 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0008 | 0.0000 | 9.8447 | 0.0015 | 18.9947 | 141.3 |
| pandas | 0.4050 | 0.0000 | 0.0000 | 0.3683 | 29.7626 | 228.8 |
| Polars | 0.1469 | 0.0000 | 0.0000 | 0.1461 | 31.3822 | 269.5 |
| Windowjoin 0.3.0 | 0.0009 | 0.0000 | 7.8301 | 0.0010 | 16.3656 | 141.7 |

| Library | 1 batch | Windowjoin ahead from |
|---|---:|---:|
| Windowjoin | 28.842 | — |
| pandas | 30.536 | 1 |
| Polars | 31.675 | 1 |
| Windowjoin 0.3.0 | 24.197 | outside run |

## Irregular int64 codes · 10M rows · uniform · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0011 | 0.0000 | 12.7563 | 0.0001 | 0.1388 | 356.6 |
| pandas | 0.5345 | 0.0000 | 0.0000 | 0.2200 | 45.6205 | 373.0 |
| Polars | 0.1556 | 0.0000 | 0.0000 | 0.1068 | 73.8571 | 815.3 |
| Windowjoin 0.3.0 | 0.0010 | 0.0000 | 40.0705 | 0.0001 | 0.2451 | 359.0 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 13.107 | 15.741 | 30.111 | — |
| pandas | 48.204 | 460.242 | 4600.268 | 1 |
| Polars | 90.872 | 845.679 | 7809.351 | 1 |
| Windowjoin 0.3.0 | 40.410 | 42.717 | 64.731 | 1 |

## Irregular int64 codes · 10M rows · skew · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0010 | 0.0000 | 36.3758 | 0.0003 | 0.3947 | 359.6 |
| pandas | 0.4774 | 0.0000 | 0.0000 | 0.2133 | 46.0620 | 373.4 |
| Polars | 0.1920 | 0.0000 | 0.0000 | 0.1005 | 147.4744 | 835.7 |
| Windowjoin 0.3.0 | 0.0013 | 0.0000 | 36.2232 | 0.0003 | 0.4004 | 359.6 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 36.953 | 40.746 | 76.113 | — |
| pandas | 46.441 | 450.178 | 4636.198 | 1 |
| Polars | 156.163 | 1476.242 | 15047.192 | 1 |
| Windowjoin 0.3.0 | 36.805 | 40.685 | 77.253 | 20 |

## 65,536 signed codes · 1M rows · uniform · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0009 | 0.0000 | 2.9939 | 0.0002 | 0.0422 | 68.9 |
| pandas | 0.1738 | 0.0000 | 0.0000 | 0.1358 | 18.5512 | 162.4 |
| Polars | 0.0858 | 0.0000 | 0.0000 | 0.0645 | 15.2610 | 252.1 |
| Windowjoin 0.3.0 | 0.0006 | 64.5448 | 3.5908 | 0.0003 | 0.2255 | 94.2 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 3.055 | 3.501 | 7.414 | — |
| pandas | 21.930 | 190.834 | 1870.536 | 1 |
| Polars | 19.811 | 162.358 | 1593.449 | 1 |
| Windowjoin 0.3.0 | 68.373 | 70.515 | 90.895 | 1 |

## 65,536 signed codes · 1M rows · uniform · 1,000,000 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0006 | 0.0000 | 3.3873 | 0.0009 | 10.5512 | 141.9 |
| pandas | 0.2399 | 0.0000 | 0.0000 | 0.2309 | 56.0555 | 223.1 |
| Polars | 0.0958 | 0.0000 | 0.0000 | 0.1971 | 60.9758 | 341.1 |
| Windowjoin 0.3.0 | 0.0008 | 56.6426 | 3.8558 | 0.0010 | 206.5688 | 155.2 |

| Library | 1 batch | Windowjoin ahead from |
|---|---:|---:|
| Windowjoin | 13.940 | — |
| pandas | 56.526 | 1 |
| Polars | 61.269 | 1 |
| Windowjoin 0.3.0 | 267.069 | 1 |

## 65,536 signed codes · 10M rows · uniform · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0012 | 0.0000 | 12.8409 | 0.0001 | 0.0635 | 357.1 |
| pandas | 0.4232 | 0.0000 | 0.0000 | 0.2158 | 80.0744 | 368.6 |
| Polars | 0.1532 | 0.0000 | 0.0000 | 0.0992 | 76.0165 | 857.8 |
| Windowjoin 0.3.0 | 0.0012 | 536.6814 | 41.4338 | 0.0002 | 0.2049 | 506.2 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 12.978 | 13.821 | 19.665 | — |
| pandas | 79.389 | 814.630 | 8007.557 | 1 |
| Polars | 96.015 | 776.801 | 7887.837 | 1 |
| Windowjoin 0.3.0 | 578.592 | 580.899 | 599.511 | 1 |

## Wide signed codes · 1M rows · uniform · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0005 | 0.0000 | 2.0959 | 0.0002 | 0.0809 | 79.7 |
| pandas | 0.1771 | 0.0000 | 0.0000 | 0.1371 | 7.8412 | 162.6 |
| Polars | 0.1012 | 0.0000 | 0.0000 | 0.0604 | 7.4419 | 188.5 |
| Windowjoin 0.3.0 | 0.0005 | 0.0000 | 6.4935 | 0.0003 | 0.0917 | 79.2 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 2.216 | 3.001 | 10.882 | — |
| pandas | 9.381 | 81.565 | 796.840 | 1 |
| Polars | 8.548 | 78.882 | 805.109 | 1 |
| Windowjoin 0.3.0 | 6.627 | 7.607 | 16.695 | 1 |

## Wide signed codes · 1M rows · uniform · 1,000,000 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0005 | 0.0000 | 4.1904 | 0.0009 | 6.3994 | 140.2 |
| pandas | 0.1873 | 0.0000 | 0.0000 | 0.2136 | 31.0152 | 222.9 |
| Polars | 0.1060 | 0.0000 | 0.0000 | 0.1689 | 31.4978 | 257.6 |
| Windowjoin 0.3.0 | 0.0005 | 0.0000 | 6.3955 | 0.0009 | 16.9903 | 140.3 |

| Library | 1 batch | Windowjoin ahead from |
|---|---:|---:|
| Windowjoin | 10.591 | — |
| pandas | 31.416 | 1 |
| Polars | 31.773 | 1 |
| Windowjoin 0.3.0 | 23.387 | 1 |

## Wide signed codes · 1M rows · skew · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0011 | 0.0000 | 8.0688 | 0.0002 | 0.1341 | 86.1 |
| pandas | 0.4363 | 0.0000 | 0.0000 | 0.1764 | 8.6649 | 177.7 |
| Polars | 0.1488 | 0.0000 | 0.0000 | 0.0968 | 10.7325 | 220.7 |
| Windowjoin 0.3.0 | 0.0014 | 0.0000 | 5.3975 | 0.0002 | 0.1548 | 86.0 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 8.280 | 9.954 | 22.142 | — |
| pandas | 11.707 | 97.859 | 897.678 | 1 |
| Polars | 14.977 | 123.752 | 1117.538 | 1 |
| Windowjoin 0.3.0 | 5.596 | 8.138 | 22.534 | 80 |

## Wide signed codes · 1M rows · skew · 1,000,000 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0011 | 0.0000 | 8.0582 | 0.0018 | 16.7772 | 147.0 |
| pandas | 0.4228 | 0.0000 | 0.0000 | 0.4273 | 31.4276 | 223.9 |
| Polars | 0.1447 | 0.0000 | 0.0000 | 0.2347 | 29.2317 | 276.0 |
| Windowjoin 0.3.0 | 0.0011 | 0.0000 | 8.3828 | 0.0014 | 14.6364 | 146.9 |

| Library | 1 batch | Windowjoin ahead from |
|---|---:|---:|
| Windowjoin | 24.838 | — |
| pandas | 32.278 | 1 |
| Polars | 29.611 | 1 |
| Windowjoin 0.3.0 | 23.022 | outside run |

## Wide signed codes · 10M rows · uniform · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0013 | 0.0000 | 12.8919 | 0.0001 | 0.1286 | 355.1 |
| pandas | 0.4976 | 0.0000 | 0.0000 | 0.2458 | 49.0408 | 367.3 |
| Polars | 0.1841 | 0.0000 | 0.0000 | 0.1053 | 77.8909 | 873.3 |
| Windowjoin 0.3.0 | 0.0013 | 0.0000 | 29.3184 | 0.0001 | 0.2381 | 356.0 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 13.191 | 15.088 | 26.713 | — |
| pandas | 46.186 | 466.628 | 4888.548 | 1 |
| Polars | 111.244 | 834.749 | 8260.579 | 1 |
| Windowjoin 0.3.0 | 29.600 | 32.003 | 54.987 | 1 |

## Wide signed codes · 10M rows · skew · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0012 | 0.0000 | 35.5694 | 0.0003 | 0.3911 | 358.0 |
| pandas | 0.4487 | 0.0000 | 0.0000 | 0.2192 | 46.6727 | 368.7 |
| Polars | 0.1889 | 0.0000 | 0.0000 | 0.1001 | 158.6115 | 737.4 |
| Windowjoin 0.3.0 | 0.0012 | 0.0000 | 36.0753 | 0.0003 | 0.3906 | 358.5 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 36.120 | 39.964 | 75.170 | — |
| pandas | 48.210 | 465.870 | 4666.173 | 1 |
| Polars | 166.711 | 1614.935 | 16036.726 | 1 |
| Windowjoin 0.3.0 | 36.687 | 40.497 | 75.686 | 1 |

## Compact codes · 1M rows · uniform · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0006 | 0.0000 | 2.7399 | 0.0002 | 0.0766 | 78.5 |
| pandas | 0.1844 | 0.0000 | 0.0000 | 0.1263 | 8.2323 | 162.1 |
| Polars | 0.0890 | 0.0000 | 0.0000 | 0.0607 | 7.2899 | 186.5 |
| DuckDB | 0.6442 | 0.0000 | 0.0000 | 0.6010 | 63.5220 | 339.0 |
| Iceblood | 55.1266 | 0.0000 | 0.0000 | 1.1786 | 25.3800 | 522.2 |
| Windowjoin 0.3.0 | 0.0008 | 0.0000 | 3.4923 | 0.0002 | 0.0827 | 78.8 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 2.858 | 3.676 | 10.911 | — |
| pandas | 9.903 | 85.205 | 835.712 | 1 |
| Polars | 11.932 | 82.053 | 788.484 | 1 |
| DuckDB | 70.043 | 638.619 | 6420.437 | 1 |
| Iceblood | 84.914 | 351.596 | 2757.001 | 1 |
| Windowjoin 0.3.0 | 3.603 | 4.562 | 12.677 | 1 |

## Compact codes · 1M rows · uniform · 1,000,000 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0007 | 0.0000 | 2.9264 | 0.0009 | 4.7807 | 129.9 |
| pandas | 0.1878 | 0.0000 | 0.0000 | 0.2090 | 30.2685 | 222.7 |
| Polars | 0.0930 | 0.0000 | 0.0000 | 0.1537 | 29.5952 | 259.9 |
| DuckDB | 0.6404 | 0.0000 | 0.0000 | 0.5357 | 188.1500 | 482.6 |
| Iceblood | 55.3176 | 0.0000 | 0.0000 | 53.3515 | 69.8602 | 497.6 |
| Windowjoin 0.3.0 | 0.0008 | 0.0000 | 3.6122 | 0.0010 | 16.4779 | 125.6 |

| Library | 1 batch | Windowjoin ahead from |
|---|---:|---:|
| Windowjoin | 7.709 | — |
| pandas | 30.665 | 1 |
| Polars | 29.842 | 1 |
| DuckDB | 189.326 | 1 |
| Iceblood | 178.529 | 1 |
| Windowjoin 0.3.0 | 20.092 | 1 |

## Compact codes · 1M rows · skew · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0013 | 0.0000 | 6.9649 | 0.0002 | 0.1152 | 80.6 |
| pandas | 1.0704 | 0.0000 | 0.0000 | 0.1764 | 9.1594 | 170.0 |
| Polars | 0.1464 | 0.0000 | 0.0000 | 0.0987 | 11.2313 | 230.5 |
| DuckDB | 1.5745 | 0.0000 | 0.0000 | 0.7691 | 63.9916 | 432.9 |
| Iceblood | 45.6781 | 0.0000 | 0.0000 | 1.6480 | 25.1096 | 514.6 |
| Windowjoin 0.3.0 | 0.0011 | 0.0000 | 4.1544 | 0.0002 | 0.1520 | 79.4 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 7.165 | 8.575 | 20.701 | — |
| pandas | 13.920 | 98.197 | 945.209 | 1 |
| Polars | 12.773 | 114.119 | 1163.065 | 1 |
| DuckDB | 62.744 | 684.236 | 6934.583 | 1 |
| Iceblood | 75.189 | 351.864 | 2818.304 | 1 |
| Windowjoin 0.3.0 | 4.336 | 5.948 | 19.693 | outside run |

## Compact codes · 1M rows · skew · 1,000,000 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0013 | 0.0000 | 3.8701 | 0.0012 | 15.3892 | 134.2 |
| pandas | 0.4322 | 0.0000 | 0.0000 | 0.3616 | 30.0043 | 216.5 |
| Polars | 0.1459 | 0.0000 | 0.0000 | 0.2311 | 26.5342 | 270.7 |
| DuckDB | 1.2702 | 0.0000 | 0.0000 | 0.9924 | 157.8597 | 517.1 |
| Iceblood | 45.7808 | 0.0000 | 0.0000 | 49.8258 | 73.7328 | 510.9 |
| Windowjoin 0.3.0 | 0.0015 | 0.0000 | 4.3072 | 0.0015 | 15.3624 | 133.8 |

| Library | 1 batch | Windowjoin ahead from |
|---|---:|---:|
| Windowjoin | 19.262 | — |
| pandas | 30.798 | 1 |
| Polars | 26.911 | 1 |
| DuckDB | 160.122 | 1 |
| Iceblood | 169.339 | 1 |
| Windowjoin 0.3.0 | 19.673 | 1 |

## Compact codes · 10M rows · uniform · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0011 | 0.0000 | 12.8289 | 0.0001 | 0.1228 | 354.7 |
| pandas | 0.4600 | 0.0000 | 0.0000 | 0.2469 | 39.2060 | 368.1 |
| Polars | 0.1636 | 0.0000 | 0.0000 | 0.1039 | 77.0688 | 825.1 |
| DuckDB | 1.4503 | 0.0000 | 0.0000 | 0.9514 | 454.0175 | 1256.1 |
| Iceblood | 316.0566 | 0.0000 | 0.0000 | 1.8961 | 208.2895 | 1658.9 |
| Windowjoin 0.3.0 | 0.0012 | 0.0000 | 24.3763 | 0.0002 | 0.1221 | 356.4 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 13.144 | 15.094 | 27.282 | — |
| pandas | 40.637 | 419.443 | 3969.408 | 1 |
| Polars | 99.154 | 850.309 | 8041.132 | 1 |
| DuckDB | 467.895 | 4478.974 | 45290.605 | 1 |
| Iceblood | 556.822 | 2596.781 | 21499.492 | 1 |
| Windowjoin 0.3.0 | 24.977 | 28.816 | 41.216 | 1 |

## Compact codes · 10M rows · skew · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0012 | 0.0000 | 37.4974 | 0.0003 | 0.3999 | 359.1 |
| pandas | 0.4755 | 0.0000 | 0.0000 | 0.2128 | 46.9217 | 368.4 |
| Polars | 0.1824 | 0.0000 | 0.0000 | 0.1021 | 162.7860 | 781.0 |
| DuckDB | 1.1245 | 0.0000 | 0.0000 | 0.8842 | 666.7096 | 2078.5 |
| Iceblood | 534.2706 | 0.0000 | 0.0000 | 1.6748 | 300.4008 | 1736.9 |
| Windowjoin 0.3.0 | 0.0014 | 0.0000 | 39.2851 | 0.0003 | 0.3854 | 358.8 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 38.160 | 41.988 | 78.547 | — |
| pandas | 47.939 | 478.432 | 4709.717 | 1 |
| Polars | 157.850 | 1626.924 | 16554.546 | 1 |
| DuckDB | 643.476 | 6555.509 | 67910.044 | 1 |
| Iceblood | 876.851 | 3720.301 | 30956.841 | 1 |
| Windowjoin 0.3.0 | 39.928 | 43.753 | 78.867 | 1 |
