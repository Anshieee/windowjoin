# Warm queries and cumulative costs

All times are milliseconds. Peak sampled RSS is in MiB. See [methods](README.md) and [first calls](FIRST.md).

## 65,536 irregular codes, sampling with replacement · 1M rows · uniform · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0009 | 0.0000 | 15.0066 | 0.0003 | 0.1019 | 110.7 |
| pandas | 0.2274 | 0.0000 | 0.0000 | 0.1931 | 21.2467 | 190.4 |
| Polars | 0.1120 | 0.0000 | 0.0000 | 0.1062 | 17.0729 | 284.0 |
| Windowjoin 0.5.0 | 0.0011 | 0.0000 | 26.2864 | 0.0003 | 0.0949 | 111.6 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 15.136 | 16.314 | 26.834 | — |
| pandas | 35.091 | 229.723 | 2197.434 | 1 |
| Polars | 22.122 | 176.896 | 1785.866 | 1 |
| Windowjoin 0.5.0 | 26.374 | 27.191 | 36.024 | 1 |

## 65,536 irregular codes, sampling with replacement · 1M rows · uniform · 1,000,000 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0012 | 0.0000 | 17.8133 | 0.0023 | 15.8939 | 172.6 |
| pandas | 0.3848 | 0.0000 | 0.0000 | 0.5124 | 69.4238 | 267.5 |
| Polars | 0.1689 | 0.0000 | 0.0000 | 0.1948 | 75.9980 | 374.4 |
| Windowjoin 0.5.0 | 0.0009 | 0.0000 | 26.3233 | 0.0020 | 49.0723 | 172.6 |

| Library | 1 batch | Windowjoin ahead from |
|---|---:|---:|
| Windowjoin | 33.711 | — |
| pandas | 70.321 | 1 |
| Polars | 76.362 | 1 |
| Windowjoin 0.5.0 | 75.399 | 1 |

## 65,536 irregular codes, sampling with replacement · 10M rows · uniform · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0013 | 0.0000 | 59.8357 | 0.0003 | 0.1353 | 549.5 |
| pandas | 0.5001 | 0.0000 | 0.0000 | 0.2285 | 109.2349 | 526.6 |
| Polars | 0.1602 | 0.0000 | 0.0000 | 0.1040 | 123.4688 | 970.8 |
| Windowjoin 0.5.0 | 0.0012 | 0.0000 | 187.9915 | 0.0003 | 0.1271 | 534.3 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 59.998 | 61.285 | 73.359 | — |
| pandas | 117.871 | 1103.379 | 11212.309 | 1 |
| Polars | 131.858 | 1343.953 | 12592.939 | 1 |
| Windowjoin 0.5.0 | 188.128 | 189.297 | 201.033 | 1 |

## 65,536 irregular codes, shuffled visits · 1M rows · uniform · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0009 | 0.0000 | 8.7242 | 0.0006 | 0.0281 | 105.8 |
| pandas | 0.2396 | 0.0000 | 0.0000 | 0.2130 | 23.3479 | 189.8 |
| Polars | 0.1013 | 0.0000 | 0.0000 | 0.1264 | 17.0097 | 278.2 |
| Windowjoin 0.5.0 | 0.0010 | 0.0000 | 8.9289 | 0.0006 | 0.0290 | 105.5 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 8.761 | 9.090 | 12.033 | — |
| pandas | 33.613 | 255.148 | 2400.496 | 1 |
| Polars | 30.753 | 183.981 | 1754.228 | 1 |
| Windowjoin 0.5.0 | 8.966 | 9.270 | 12.331 | 1 |

## 65,536 irregular codes, shuffled visits · 1M rows · uniform · 1,000,000 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0011 | 0.0000 | 8.3982 | 0.0025 | 24.0488 | 174.8 |
| pandas | 0.5900 | 0.0000 | 0.0000 | 0.4929 | 84.9161 | 276.2 |
| Polars | 0.3000 | 0.0000 | 0.0000 | 0.2233 | 76.3251 | 383.3 |
| Windowjoin 0.5.0 | 0.0016 | 0.0000 | 10.0755 | 0.0018 | 25.0807 | 174.5 |

| Library | 1 batch | Windowjoin ahead from |
|---|---:|---:|
| Windowjoin | 32.451 | — |
| pandas | 85.999 | 1 |
| Polars | 76.848 | 1 |
| Windowjoin 0.5.0 | 35.160 | 1 |

## 65,536 irregular codes, shuffled visits · 10M rows · uniform · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0012 | 0.0000 | 63.4617 | 0.0014 | 0.0381 | 586.1 |
| pandas | 0.4201 | 0.0000 | 0.0000 | 0.3896 | 108.9337 | 602.9 |
| Polars | 0.1586 | 0.0000 | 0.0000 | 0.1548 | 114.8722 | 1051.6 |
| Windowjoin 0.5.0 | 0.0010 | 0.0000 | 62.3044 | 0.0013 | 0.0393 | 583.8 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 63.517 | 63.891 | 67.881 | — |
| pandas | 107.874 | 1173.014 | 11118.178 | 1 |
| Polars | 140.028 | 1137.876 | 11850.696 | 1 |
| Windowjoin 0.5.0 | 62.350 | 62.710 | 66.772 | outside run |

## Irregular int64 codes · 1M rows · uniform · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0010 | 0.0000 | 4.9434 | 0.0003 | 0.1042 | 80.5 |
| pandas | 0.3373 | 0.0000 | 0.0000 | 0.1890 | 9.3559 | 166.8 |
| Polars | 0.1404 | 0.0000 | 0.0000 | 0.1075 | 9.0673 | 186.9 |
| Windowjoin 0.5.0 | 0.0008 | 0.0000 | 2.7090 | 0.0003 | 0.0992 | 79.5 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 5.055 | 6.213 | 16.686 | — |
| pandas | 12.525 | 104.921 | 964.748 | 1 |
| Polars | 12.019 | 102.152 | 961.034 | 1 |
| Windowjoin 0.5.0 | 2.824 | 4.191 | 13.684 | outside run |

## Irregular int64 codes · 1M rows · uniform · 1,000,000 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0008 | 0.0000 | 5.6485 | 0.0013 | 14.4878 | 140.5 |
| pandas | 0.4329 | 0.0000 | 0.0000 | 0.6994 | 38.8742 | 227.7 |
| Polars | 0.1247 | 0.0000 | 0.0000 | 0.2252 | 41.0010 | 261.6 |
| Windowjoin 0.5.0 | 0.0013 | 0.0000 | 2.0636 | 0.0027 | 13.7272 | 140.1 |

| Library | 1 batch | Windowjoin ahead from |
|---|---:|---:|
| Windowjoin | 20.138 | — |
| pandas | 40.006 | 1 |
| Polars | 41.351 | 1 |
| Windowjoin 0.5.0 | 15.795 | outside run |

## Irregular int64 codes · 1M rows · skew · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0010 | 0.0000 | 5.6387 | 0.0005 | 0.1992 | 86.5 |
| pandas | 0.5469 | 0.0000 | 0.0000 | 0.2697 | 12.9826 | 166.4 |
| Polars | 0.1571 | 0.0000 | 0.0000 | 0.1169 | 15.9759 | 213.2 |
| Windowjoin 0.5.0 | 0.0014 | 0.0000 | 5.8933 | 0.0005 | 0.2116 | 87.0 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 5.856 | 7.618 | 26.005 | — |
| pandas | 14.611 | 140.200 | 1323.767 | 1 |
| Polars | 22.455 | 174.778 | 1664.816 | 1 |
| Windowjoin 0.5.0 | 6.093 | 7.947 | 27.973 | 1 |

## Irregular int64 codes · 1M rows · skew · 1,000,000 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0011 | 0.0000 | 5.4743 | 0.0014 | 19.5219 | 140.8 |
| pandas | 0.5218 | 0.0000 | 0.0000 | 0.4585 | 39.7166 | 227.8 |
| Polars | 0.1574 | 0.0000 | 0.0000 | 0.1730 | 38.7591 | 270.1 |
| Windowjoin 0.5.0 | 0.0009 | 0.0000 | 6.1890 | 0.0017 | 20.1179 | 140.2 |

| Library | 1 batch | Windowjoin ahead from |
|---|---:|---:|
| Windowjoin | 24.999 | — |
| pandas | 40.697 | 1 |
| Polars | 39.090 | 1 |
| Windowjoin 0.5.0 | 26.310 | 1 |

## Irregular int64 codes · 10M rows · uniform · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0013 | 0.0000 | 11.4030 | 0.0002 | 0.1351 | 356.7 |
| pandas | 0.4261 | 0.0000 | 0.0000 | 0.2163 | 56.7483 | 372.6 |
| Polars | 0.1596 | 0.0000 | 0.0000 | 0.0999 | 100.6116 | 859.6 |
| Windowjoin 0.5.0 | 0.0010 | 0.0000 | 12.3016 | 0.0002 | 0.1885 | 356.7 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 11.576 | 12.968 | 26.309 | — |
| pandas | 56.868 | 572.633 | 5709.053 | 1 |
| Polars | 118.871 | 1067.070 | 10376.256 | 1 |
| Windowjoin 0.5.0 | 12.492 | 14.202 | 31.708 | 1 |

## Irregular int64 codes · 10M rows · skew · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0014 | 0.0000 | 40.1817 | 0.0003 | 0.3967 | 359.9 |
| pandas | 0.4426 | 0.0000 | 0.0000 | 0.2094 | 45.2686 | 373.4 |
| Polars | 0.1715 | 0.0000 | 0.0000 | 0.0975 | 150.4404 | 782.1 |
| Windowjoin 0.5.0 | 0.0012 | 0.0000 | 36.6543 | 0.0003 | 0.3986 | 359.6 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 40.873 | 44.712 | 80.437 | — |
| pandas | 46.579 | 452.551 | 4563.190 | 1 |
| Polars | 153.541 | 1473.729 | 15335.087 | 1 |
| Windowjoin 0.5.0 | 37.282 | 41.098 | 76.845 | outside run |

## 65,536 signed codes · 1M rows · uniform · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0008 | 0.0000 | 4.4123 | 0.0002 | 0.0414 | 80.9 |
| pandas | 0.4419 | 0.0000 | 0.0000 | 0.2659 | 33.9994 | 162.5 |
| Polars | 0.1582 | 0.0000 | 0.0000 | 0.0969 | 17.2236 | 260.5 |
| Windowjoin 0.5.0 | 0.0015 | 0.0000 | 3.7037 | 0.0002 | 0.0435 | 80.8 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 4.488 | 4.886 | 9.966 | — |
| pandas | 35.377 | 311.548 | 3370.390 | 1 |
| Polars | 24.729 | 185.891 | 1815.564 | 1 |
| Windowjoin 0.5.0 | 3.769 | 4.302 | 8.647 | outside run |

## 65,536 signed codes · 1M rows · uniform · 1,000,000 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0010 | 0.0000 | 7.6839 | 0.0018 | 12.4828 | 142.0 |
| pandas | 0.3652 | 0.0000 | 0.0000 | 0.4475 | 74.4871 | 223.2 |
| Polars | 0.1197 | 0.0000 | 0.0000 | 0.3358 | 77.3197 | 337.8 |
| Windowjoin 0.5.0 | 0.0011 | 0.0000 | 3.6717 | 0.0019 | 11.5862 | 141.9 |

| Library | 1 batch | Windowjoin ahead from |
|---|---:|---:|
| Windowjoin | 20.170 | — |
| pandas | 75.300 | 1 |
| Polars | 77.775 | 1 |
| Windowjoin 0.5.0 | 15.261 | outside run |

## 65,536 signed codes · 10M rows · uniform · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0012 | 0.0000 | 11.6347 | 0.0002 | 0.0604 | 357.2 |
| pandas | 0.3976 | 0.0000 | 0.0000 | 0.2153 | 107.9664 | 368.5 |
| Polars | 0.1656 | 0.0000 | 0.0000 | 0.0992 | 106.5012 | 825.5 |
| Windowjoin 0.5.0 | 0.0011 | 0.0000 | 12.5777 | 0.0002 | 0.0639 | 357.2 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 11.719 | 12.442 | 18.747 | — |
| pandas | 107.219 | 1120.131 | 10929.803 | 1 |
| Polars | 129.546 | 1094.976 | 10867.283 | 1 |
| Windowjoin 0.5.0 | 12.666 | 13.435 | 19.252 | 1 |

## Wide signed codes · 1M rows · uniform · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0006 | 0.0000 | 2.4127 | 0.0003 | 0.0817 | 80.0 |
| pandas | 0.2242 | 0.0000 | 0.0000 | 0.1600 | 8.5860 | 162.6 |
| Polars | 0.1377 | 0.0000 | 0.0000 | 0.1053 | 9.4296 | 189.7 |
| Windowjoin 0.5.0 | 0.0006 | 0.0000 | 5.4821 | 0.0003 | 0.0847 | 79.2 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 2.561 | 3.651 | 12.003 | — |
| pandas | 10.853 | 90.046 | 883.954 | 1 |
| Polars | 11.608 | 102.706 | 993.710 | 1 |
| Windowjoin 0.5.0 | 5.623 | 6.555 | 15.021 | 1 |

## Wide signed codes · 1M rows · uniform · 1,000,000 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0017 | 0.0000 | 6.3462 | 0.0021 | 7.5379 | 141.0 |
| pandas | 0.5847 | 0.0000 | 0.0000 | 0.5767 | 39.1131 | 223.3 |
| Polars | 0.1439 | 0.0000 | 0.0000 | 0.3314 | 40.2355 | 252.5 |
| Windowjoin 0.5.0 | 0.0014 | 0.0000 | 5.9352 | 0.0028 | 6.5680 | 141.0 |

| Library | 1 batch | Windowjoin ahead from |
|---|---:|---:|
| Windowjoin | 13.888 | — |
| pandas | 40.274 | 1 |
| Polars | 40.711 | 1 |
| Windowjoin 0.5.0 | 12.507 | outside run |

## Wide signed codes · 1M rows · skew · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0011 | 0.0000 | 4.9524 | 0.0005 | 0.2106 | 85.2 |
| pandas | 0.4589 | 0.0000 | 0.0000 | 0.2568 | 12.3801 | 176.3 |
| Polars | 0.1647 | 0.0000 | 0.0000 | 0.1181 | 15.9672 | 219.8 |
| Windowjoin 0.5.0 | 0.0010 | 0.0000 | 4.5957 | 0.0005 | 0.2058 | 84.9 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 5.159 | 7.068 | 26.522 | — |
| pandas | 14.257 | 134.537 | 1285.051 | 1 |
| Polars | 22.158 | 168.747 | 1672.001 | 1 |
| Windowjoin 0.5.0 | 4.799 | 6.762 | 25.779 | outside run |

## Wide signed codes · 1M rows · skew · 1,000,000 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0009 | 0.0000 | 4.3691 | 0.0013 | 18.9643 | 146.2 |
| pandas | 0.4364 | 0.0000 | 0.0000 | 0.3930 | 38.0017 | 222.9 |
| Polars | 0.1684 | 0.0000 | 0.0000 | 0.2695 | 37.2429 | 277.2 |
| Windowjoin 0.5.0 | 0.0011 | 0.0000 | 4.7095 | 0.0015 | 19.3143 | 145.9 |

| Library | 1 batch | Windowjoin ahead from |
|---|---:|---:|
| Windowjoin | 23.336 | — |
| pandas | 38.831 | 1 |
| Polars | 37.681 | 1 |
| Windowjoin 0.5.0 | 24.026 | 1 |

## Wide signed codes · 10M rows · uniform · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0011 | 0.0000 | 11.5961 | 0.0002 | 0.1378 | 354.3 |
| pandas | 0.3975 | 0.0000 | 0.0000 | 0.2327 | 57.7478 | 368.5 |
| Polars | 0.1840 | 0.0000 | 0.0000 | 0.1016 | 98.7990 | 808.1 |
| Windowjoin 0.5.0 | 0.0013 | 0.0000 | 12.4891 | 0.0002 | 0.1421 | 355.2 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 11.761 | 13.039 | 25.996 | — |
| pandas | 60.697 | 581.902 | 5827.258 | 1 |
| Polars | 122.500 | 1124.976 | 10227.904 | 1 |
| Windowjoin 0.5.0 | 12.688 | 14.261 | 27.658 | 1 |

## Wide signed codes · 10M rows · skew · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0014 | 0.0000 | 37.0975 | 0.0003 | 0.3979 | 358.7 |
| pandas | 0.5524 | 0.0000 | 0.0000 | 0.2152 | 46.9633 | 368.6 |
| Polars | 0.1789 | 0.0000 | 0.0000 | 0.0993 | 160.2076 | 834.0 |
| Windowjoin 0.5.0 | 0.0012 | 0.0000 | 35.9041 | 0.0003 | 0.4019 | 358.2 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 37.735 | 41.624 | 77.898 | — |
| pandas | 51.851 | 497.426 | 4743.389 | 1 |
| Polars | 151.124 | 1645.491 | 16263.168 | 1 |
| Windowjoin 0.5.0 | 36.551 | 40.552 | 78.292 | 28 |

## Compact codes · 1M rows · uniform · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0008 | 0.0000 | 5.1926 | 0.0003 | 0.0803 | 78.5 |
| pandas | 0.4248 | 0.0000 | 0.0000 | 0.1784 | 9.5311 | 161.9 |
| Polars | 0.1355 | 0.0000 | 0.0000 | 0.1101 | 9.4177 | 196.3 |
| DuckDB | 0.9443 | 0.0000 | 0.0000 | 1.0073 | 75.7290 | 341.8 |
| Iceblood | 62.6531 | 0.0000 | 0.0000 | 1.6317 | 27.2555 | 464.1 |
| Windowjoin 0.5.0 | 0.0006 | 0.0000 | 6.0380 | 0.0002 | 0.0785 | 80.2 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 5.336 | 6.559 | 14.714 | — |
| pandas | 13.090 | 101.992 | 981.780 | 1 |
| Polars | 12.862 | 97.493 | 1016.501 | 1 |
| DuckDB | 80.489 | 836.491 | 7741.068 | 1 |
| Iceblood | 99.526 | 404.993 | 3050.981 | 1 |
| Windowjoin 0.5.0 | 6.168 | 7.086 | 14.913 | 1 |

## Compact codes · 1M rows · uniform · 1,000,000 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0010 | 0.0000 | 2.8405 | 0.0019 | 7.0284 | 135.5 |
| pandas | 0.3256 | 0.0000 | 0.0000 | 0.5237 | 37.3064 | 218.9 |
| Polars | 0.1661 | 0.0000 | 0.0000 | 0.3306 | 37.3845 | 260.0 |
| DuckDB | 0.8769 | 0.0000 | 0.0000 | 0.8540 | 206.0893 | 482.5 |
| Iceblood | 62.1804 | 0.0000 | 0.0000 | 65.3353 | 82.9357 | 520.7 |
| Windowjoin 0.5.0 | 0.0006 | 0.0000 | 5.5872 | 0.0019 | 5.8544 | 127.8 |

| Library | 1 batch | Windowjoin ahead from |
|---|---:|---:|
| Windowjoin | 9.872 | — |
| pandas | 38.156 | 1 |
| Polars | 37.881 | 1 |
| DuckDB | 207.820 | 1 |
| Iceblood | 210.451 | 1 |
| Windowjoin 0.5.0 | 11.444 | 1 |

## Compact codes · 1M rows · skew · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0011 | 0.0000 | 4.3685 | 0.0004 | 0.2021 | 79.2 |
| pandas | 0.4829 | 0.0000 | 0.0000 | 0.2521 | 12.6780 | 168.9 |
| Polars | 0.1606 | 0.0000 | 0.0000 | 0.1162 | 16.5503 | 228.4 |
| DuckDB | 2.0853 | 0.0000 | 0.0000 | 0.8670 | 79.8832 | 412.1 |
| Iceblood | 60.1905 | 0.0000 | 0.0000 | 1.7916 | 34.4564 | 511.0 |
| Windowjoin 0.5.0 | 0.0014 | 0.0000 | 5.7319 | 0.0005 | 0.2270 | 78.6 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 4.565 | 6.693 | 25.103 | — |
| pandas | 17.226 | 132.155 | 1319.514 | 1 |
| Polars | 24.464 | 165.426 | 1681.167 | 1 |
| DuckDB | 82.500 | 839.449 | 8510.266 | 1 |
| Iceblood | 105.043 | 495.371 | 3886.822 | 1 |
| Windowjoin 0.5.0 | 6.277 | 9.730 | 30.584 | 1 |

## Compact codes · 1M rows · skew · 1,000,000 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0015 | 0.0000 | 4.2143 | 0.0015 | 17.6460 | 133.5 |
| pandas | 0.4385 | 0.0000 | 0.0000 | 0.4079 | 37.5050 | 215.1 |
| Polars | 0.1627 | 0.0000 | 0.0000 | 0.2527 | 39.7441 | 270.2 |
| DuckDB | 1.4098 | 0.0000 | 0.0000 | 1.3733 | 202.5912 | 521.0 |
| Iceblood | 58.8556 | 0.0000 | 0.0000 | 64.0051 | 108.0384 | 504.7 |
| Windowjoin 0.5.0 | 0.0008 | 0.0000 | 4.5618 | 0.0016 | 17.5194 | 132.8 |

| Library | 1 batch | Windowjoin ahead from |
|---|---:|---:|
| Windowjoin | 21.863 | — |
| pandas | 38.351 | 1 |
| Polars | 40.160 | 1 |
| DuckDB | 205.374 | 1 |
| Iceblood | 230.899 | 1 |
| Windowjoin 0.5.0 | 22.084 | 1 |

## Compact codes · 10M rows · uniform · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0011 | 0.0000 | 11.5377 | 0.0002 | 0.1141 | 354.5 |
| pandas | 0.3688 | 0.0000 | 0.0000 | 0.2259 | 67.3576 | 368.2 |
| Polars | 0.1672 | 0.0000 | 0.0000 | 0.1009 | 99.3777 | 837.3 |
| DuckDB | 1.3415 | 0.0000 | 0.0000 | 0.8102 | 561.7731 | 1240.7 |
| Iceblood | 427.7017 | 0.0000 | 0.0000 | 1.5888 | 245.8385 | 1664.3 |
| Windowjoin 0.5.0 | 0.0009 | 0.0000 | 12.1566 | 0.0002 | 0.1690 | 354.6 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 11.719 | 13.003 | 23.978 | — |
| pandas | 65.941 | 658.606 | 6711.690 | 1 |
| Polars | 119.823 | 1064.203 | 10244.259 | 1 |
| DuckDB | 563.950 | 5553.808 | 56495.961 | 1 |
| Iceblood | 710.249 | 3140.897 | 25269.945 | 1 |
| Windowjoin 0.5.0 | 12.341 | 13.911 | 28.942 | 1 |

## Compact codes · 10M rows · skew · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0011 | 0.0000 | 32.3037 | 0.0003 | 0.3807 | 359.4 |
| pandas | 0.4274 | 0.0000 | 0.0000 | 0.2129 | 47.8549 | 368.4 |
| Polars | 0.1907 | 0.0000 | 0.0000 | 0.0971 | 167.2024 | 846.2 |
| DuckDB | 1.1088 | 0.0000 | 0.0000 | 0.8668 | 666.5169 | 1953.5 |
| Iceblood | 481.1638 | 0.0000 | 0.0000 | 1.6391 | 292.5825 | 1679.0 |
| Windowjoin 0.5.0 | 0.0013 | 0.0000 | 33.6226 | 0.0003 | 0.3862 | 358.8 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 32.908 | 36.742 | 71.379 | — |
| pandas | 48.082 | 484.051 | 4809.763 | 1 |
| Polars | 156.310 | 1721.907 | 16803.361 | 1 |
| DuckDB | 673.795 | 6754.311 | 69365.532 | 1 |
| Iceblood | 833.078 | 3691.491 | 30169.490 | 1 |
| Windowjoin 0.5.0 | 34.263 | 38.094 | 72.728 | 1 |
