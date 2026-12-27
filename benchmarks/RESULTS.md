# Warm queries and cumulative costs

All times are milliseconds. Peak sampled RSS is in MiB. See [methods](README.md) and [first calls](FIRST.md).

## 65,536 irregular codes, shuffled visits · 1M rows · uniform · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0009 | 0.0000 | 8.4091 | 0.0004 | 0.0394 | 105.5 |
| pandas | 0.4262 | 0.0000 | 0.0000 | 0.3127 | 26.9646 | 183.6 |
| Polars | 0.1531 | 0.0000 | 0.0000 | 0.1249 | 18.3198 | 287.5 |
| Windowjoin 0.4.0 | 0.0009 | 0.0000 | 18.6935 | 0.0003 | 0.1071 | 112.2 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 8.454 | 8.881 | 12.915 | — |
| pandas | 27.948 | 283.777 | 2748.256 | 1 |
| Polars | 25.311 | 187.612 | 1843.231 | 1 |
| Windowjoin 0.4.0 | 18.781 | 19.796 | 29.859 | 1 |

## 65,536 irregular codes, shuffled visits · 1M rows · uniform · 1,000,000 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0009 | 0.0000 | 8.4157 | 0.0018 | 19.1724 | 175.1 |
| pandas | 0.4171 | 0.0000 | 0.0000 | 0.3799 | 54.8420 | 276.2 |
| Polars | 0.1545 | 0.0000 | 0.0000 | 0.1528 | 80.9882 | 382.7 |
| Windowjoin 0.4.0 | 0.0011 | 0.0000 | 19.0102 | 0.0017 | 46.2473 | 179.4 |

| Library | 1 batch | Windowjoin ahead from |
|---|---:|---:|
| Windowjoin | 27.591 | — |
| pandas | 55.639 | 1 |
| Polars | 81.296 | 1 |
| Windowjoin 0.4.0 | 65.260 | 1 |

## 65,536 irregular codes, shuffled visits · 10M rows · uniform · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0011 | 0.0000 | 45.7144 | 0.0012 | 0.0253 | 585.9 |
| pandas | 0.4739 | 0.0000 | 0.0000 | 0.3990 | 83.7692 | 582.4 |
| Polars | 0.1863 | 0.0000 | 0.0000 | 0.1529 | 85.0305 | 1021.6 |
| Windowjoin 0.4.0 | 0.0011 | 0.0000 | 126.3587 | 0.0011 | 0.0973 | 610.5 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 45.750 | 46.003 | 48.572 | — |
| pandas | 85.902 | 831.361 | 8671.475 | 1 |
| Polars | 108.523 | 908.084 | 8902.998 | 1 |
| Windowjoin 0.4.0 | 126.460 | 127.358 | 136.385 | 1 |

## Irregular int64 codes · 1M rows · uniform · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0013 | 0.0000 | 2.3772 | 0.0002 | 0.0948 | 79.9 |
| pandas | 0.4331 | 0.0000 | 0.0000 | 0.2100 | 10.2413 | 167.1 |
| Polars | 0.1831 | 0.0000 | 0.0000 | 0.1018 | 9.8301 | 189.9 |
| Windowjoin 0.4.0 | 0.0012 | 0.0000 | 6.7503 | 0.0002 | 0.0834 | 78.8 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 2.515 | 3.544 | 13.005 | — |
| pandas | 12.392 | 115.189 | 1061.505 | 1 |
| Polars | 14.234 | 101.202 | 1006.200 | 1 |
| Windowjoin 0.4.0 | 6.894 | 7.893 | 16.238 | 1 |

## Irregular int64 codes · 1M rows · uniform · 1,000,000 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0011 | 0.0000 | 2.5764 | 0.0020 | 13.2447 | 141.2 |
| pandas | 0.4151 | 0.0000 | 0.0000 | 0.4353 | 32.4699 | 219.6 |
| Polars | 0.1500 | 0.0000 | 0.0000 | 0.1370 | 28.4668 | 254.0 |
| Windowjoin 0.4.0 | 0.0011 | 0.0000 | 2.0951 | 0.0014 | 11.9562 | 140.1 |

| Library | 1 batch | Windowjoin ahead from |
|---|---:|---:|
| Windowjoin | 15.824 | — |
| pandas | 33.320 | 1 |
| Polars | 28.754 | 1 |
| Windowjoin 0.4.0 | 14.054 | outside run |

## Irregular int64 codes · 1M rows · skew · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0010 | 0.0000 | 4.2090 | 0.0002 | 0.1857 | 88.1 |
| pandas | 0.2204 | 0.0000 | 0.0000 | 0.1345 | 6.6396 | 167.5 |
| Polars | 0.0885 | 0.0000 | 0.0000 | 0.0761 | 11.7211 | 215.7 |
| Windowjoin 0.4.0 | 0.0006 | 0.0000 | 7.2569 | 0.0003 | 0.1930 | 87.1 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 4.464 | 6.341 | 23.087 | — |
| pandas | 10.841 | 73.628 | 692.384 | 1 |
| Polars | 18.811 | 132.413 | 1237.310 | 1 |
| Windowjoin 0.4.0 | 7.510 | 9.504 | 27.894 | 1 |

## Irregular int64 codes · 1M rows · skew · 1,000,000 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0006 | 0.0000 | 5.6540 | 0.0016 | 16.6467 | 141.4 |
| pandas | 0.1787 | 0.0000 | 0.0000 | 0.2645 | 30.0455 | 229.2 |
| Polars | 0.0875 | 0.0000 | 0.0000 | 0.0956 | 29.5504 | 270.4 |
| Windowjoin 0.4.0 | 0.0006 | 0.0000 | 4.8052 | 0.0014 | 17.2206 | 141.5 |

| Library | 1 batch | Windowjoin ahead from |
|---|---:|---:|
| Windowjoin | 22.303 | — |
| pandas | 30.489 | 1 |
| Polars | 29.734 | 1 |
| Windowjoin 0.4.0 | 22.028 | outside run |

## Irregular int64 codes · 10M rows · uniform · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0007 | 0.0000 | 12.8272 | 0.0001 | 0.1606 | 356.6 |
| pandas | 0.5691 | 0.0000 | 0.0000 | 0.2442 | 44.7641 | 372.8 |
| Polars | 0.1651 | 0.0000 | 0.0000 | 0.1038 | 73.7858 | 853.1 |
| Windowjoin 0.4.0 | 0.0011 | 0.0000 | 12.8496 | 0.0001 | 0.1449 | 356.7 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 13.262 | 16.335 | 31.674 | — |
| pandas | 49.977 | 472.905 | 4546.544 | 1 |
| Polars | 87.548 | 785.695 | 7752.625 | 1 |
| Windowjoin 0.4.0 | 13.250 | 15.791 | 29.481 | outside run |

## Irregular int64 codes · 10M rows · skew · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0010 | 0.0000 | 28.4563 | 0.0001 | 0.1934 | 359.5 |
| pandas | 0.4215 | 0.0000 | 0.0000 | 0.2010 | 32.9221 | 373.3 |
| Polars | 0.1702 | 0.0000 | 0.0000 | 0.0997 | 87.0579 | 869.4 |
| Windowjoin 0.4.0 | 0.0011 | 0.0000 | 29.6943 | 0.0001 | 0.1947 | 359.7 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 28.934 | 31.240 | 48.764 | — |
| pandas | 33.999 | 327.136 | 3341.509 | 1 |
| Polars | 90.763 | 880.788 | 8847.507 | 1 |
| Windowjoin 0.4.0 | 30.173 | 33.103 | 50.697 | 1 |

## 65,536 signed codes · 1M rows · uniform · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0010 | 0.0000 | 3.8158 | 0.0002 | 0.0571 | 80.9 |
| pandas | 0.4606 | 0.0000 | 0.0000 | 0.2216 | 26.8817 | 162.6 |
| Polars | 0.1561 | 0.0000 | 0.0000 | 0.0950 | 17.1149 | 252.2 |
| Windowjoin 0.4.0 | 0.0011 | 0.0000 | 3.0979 | 0.0002 | 0.0500 | 80.9 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 3.893 | 4.486 | 9.625 | — |
| pandas | 27.259 | 284.265 | 2753.044 | 1 |
| Polars | 23.486 | 176.703 | 1745.843 | 1 |
| Windowjoin 0.4.0 | 3.170 | 3.865 | 9.144 | outside run |

## 65,536 signed codes · 1M rows · uniform · 1,000,000 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0045 | 0.0000 | 5.4157 | 0.0012 | 10.1047 | 141.8 |
| pandas | 0.4780 | 0.0000 | 0.0000 | 0.3723 | 63.1918 | 223.1 |
| Polars | 0.1544 | 0.0000 | 0.0000 | 0.2385 | 82.3505 | 337.3 |
| Windowjoin 0.4.0 | 0.0011 | 0.0000 | 2.8144 | 0.0017 | 9.7840 | 141.8 |

| Library | 1 batch | Windowjoin ahead from |
|---|---:|---:|
| Windowjoin | 15.526 | — |
| pandas | 64.042 | 1 |
| Polars | 82.743 | 1 |
| Windowjoin 0.4.0 | 12.601 | outside run |

## 65,536 signed codes · 10M rows · uniform · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0010 | 0.0000 | 12.7678 | 0.0001 | 0.0468 | 357.2 |
| pandas | 0.5015 | 0.0000 | 0.0000 | 0.2364 | 79.7078 | 368.7 |
| Polars | 0.1720 | 0.0000 | 0.0000 | 0.1048 | 82.5220 | 811.6 |
| Windowjoin 0.4.0 | 0.0011 | 0.0000 | 12.5977 | 0.0001 | 0.0443 | 357.2 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 12.974 | 14.282 | 18.706 | — |
| pandas | 80.972 | 833.467 | 8222.062 | 1 |
| Polars | 104.446 | 953.433 | 8625.608 | 1 |
| Windowjoin 0.4.0 | 12.734 | 13.673 | 18.273 | outside run |

## Wide signed codes · 1M rows · uniform · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0012 | 0.0000 | 5.8976 | 0.0002 | 0.0982 | 79.2 |
| pandas | 0.4087 | 0.0000 | 0.0000 | 0.2086 | 10.4287 | 162.7 |
| Polars | 0.1534 | 0.0000 | 0.0000 | 0.0988 | 9.8666 | 188.4 |
| Windowjoin 0.4.0 | 0.0012 | 0.0000 | 2.1205 | 0.0002 | 0.0933 | 79.7 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 6.015 | 6.988 | 16.143 | — |
| pandas | 12.710 | 110.059 | 1062.696 | 1 |
| Polars | 13.576 | 106.613 | 1016.771 | 1 |
| Windowjoin 0.4.0 | 2.240 | 3.263 | 11.578 | outside run |

## Wide signed codes · 1M rows · uniform · 1,000,000 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0012 | 0.0000 | 1.7993 | 0.0016 | 7.6419 | 137.4 |
| pandas | 0.4478 | 0.0000 | 0.0000 | 0.3664 | 34.1035 | 215.4 |
| Polars | 0.1622 | 0.0000 | 0.0000 | 0.2490 | 27.6567 | 258.4 |
| Windowjoin 0.4.0 | 0.0013 | 0.0000 | 2.5675 | 0.0015 | 6.5213 | 141.7 |

| Library | 1 batch | Windowjoin ahead from |
|---|---:|---:|
| Windowjoin | 9.444 | — |
| pandas | 34.918 | 1 |
| Polars | 28.068 | 1 |
| Windowjoin 0.4.0 | 9.092 | outside run |

## Wide signed codes · 1M rows · skew · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0006 | 0.0000 | 5.5632 | 0.0003 | 0.1917 | 85.9 |
| pandas | 0.2922 | 0.0000 | 0.0000 | 0.1346 | 6.6165 | 177.6 |
| Polars | 0.0897 | 0.0000 | 0.0000 | 0.0725 | 13.3310 | 226.9 |
| Windowjoin 0.4.0 | 0.0006 | 0.0000 | 3.4465 | 0.0003 | 0.1933 | 86.0 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 5.803 | 7.644 | 26.307 | — |
| pandas | 8.893 | 69.716 | 682.800 | 1 |
| Polars | 17.655 | 139.205 | 1376.431 | 1 |
| Windowjoin 0.4.0 | 3.715 | 8.004 | 26.110 | outside run |

## Wide signed codes · 1M rows · skew · 1,000,000 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0008 | 0.0000 | 3.2512 | 0.0010 | 16.0515 | 147.0 |
| pandas | 0.2197 | 0.0000 | 0.0000 | 0.3240 | 32.6717 | 224.3 |
| Polars | 0.0812 | 0.0000 | 0.0000 | 0.1708 | 29.1849 | 279.6 |
| Windowjoin 0.4.0 | 0.0007 | 0.0000 | 3.2309 | 0.0009 | 16.0477 | 147.1 |

| Library | 1 batch | Windowjoin ahead from |
|---|---:|---:|
| Windowjoin | 19.304 | — |
| pandas | 33.215 | 1 |
| Polars | 29.437 | 1 |
| Windowjoin 0.4.0 | 19.280 | outside run |

## Wide signed codes · 10M rows · uniform · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0009 | 0.0000 | 12.0974 | 0.0001 | 0.1573 | 354.5 |
| pandas | 0.4517 | 0.0000 | 0.0000 | 0.2433 | 46.5366 | 368.7 |
| Polars | 0.1693 | 0.0000 | 0.0000 | 0.1058 | 76.5121 | 845.6 |
| Windowjoin 0.4.0 | 0.0011 | 0.0000 | 11.9280 | 0.0001 | 0.1216 | 354.0 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 12.490 | 15.216 | 31.509 | — |
| pandas | 44.583 | 442.210 | 4667.608 | 1 |
| Polars | 92.535 | 792.480 | 7956.064 | 1 |
| Windowjoin 0.4.0 | 12.246 | 14.428 | 25.663 | outside run |

## Wide signed codes · 10M rows · skew · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0009 | 0.0000 | 24.5408 | 0.0001 | 0.1904 | 358.2 |
| pandas | 0.4584 | 0.0000 | 0.0000 | 0.2109 | 33.4883 | 367.8 |
| Polars | 0.1617 | 0.0000 | 0.0000 | 0.1004 | 85.0556 | 858.8 |
| Windowjoin 0.4.0 | 0.0009 | 0.0000 | 26.7728 | 0.0001 | 0.1929 | 358.2 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 25.207 | 28.340 | 45.567 | — |
| pandas | 36.881 | 342.999 | 3430.106 | 1 |
| Polars | 82.232 | 806.807 | 8549.014 | 1 |
| Windowjoin 0.4.0 | 27.316 | 29.989 | 47.480 | 1 |

## Compact codes · 1M rows · uniform · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0011 | 0.0000 | 3.0036 | 0.0002 | 0.0962 | 78.5 |
| pandas | 0.4716 | 0.0000 | 0.0000 | 0.2362 | 11.9705 | 162.2 |
| Polars | 0.1510 | 0.0000 | 0.0000 | 0.1014 | 9.9342 | 187.8 |
| DuckDB | 1.2320 | 0.0000 | 0.0000 | 0.7588 | 70.1698 | 340.5 |
| Iceblood | 46.4523 | 0.0000 | 0.0000 | 1.6851 | 26.4198 | 489.8 |
| Windowjoin 0.4.0 | 0.0012 | 0.0000 | 1.9766 | 0.0002 | 0.0749 | 78.8 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 3.391 | 4.941 | 13.864 | — |
| pandas | 16.352 | 123.597 | 1235.111 | 1 |
| Polars | 13.178 | 102.453 | 1018.524 | 1 |
| DuckDB | 71.192 | 720.622 | 7117.792 | 1 |
| Iceblood | 76.622 | 348.588 | 2843.630 | 1 |
| Windowjoin 0.4.0 | 2.102 | 2.967 | 9.733 | outside run |

## Compact codes · 1M rows · uniform · 1,000,000 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0015 | 0.0000 | 2.2438 | 0.0017 | 5.9784 | 132.9 |
| pandas | 0.4259 | 0.0000 | 0.0000 | 0.4388 | 32.6671 | 207.6 |
| Polars | 0.1504 | 0.0000 | 0.0000 | 0.2631 | 28.9832 | 257.9 |
| DuckDB | 1.1968 | 0.0000 | 0.0000 | 0.9139 | 189.1392 | 470.4 |
| Iceblood | 46.4633 | 0.0000 | 0.0000 | 53.1918 | 65.8415 | 505.9 |
| Windowjoin 0.4.0 | 0.0011 | 0.0000 | 2.0299 | 0.0013 | 6.0467 | 124.8 |

| Library | 1 batch | Windowjoin ahead from |
|---|---:|---:|
| Windowjoin | 8.225 | — |
| pandas | 33.532 | 1 |
| Polars | 29.397 | 1 |
| DuckDB | 191.250 | 1 |
| Iceblood | 165.497 | 1 |
| Windowjoin 0.4.0 | 8.079 | outside run |

## Compact codes · 1M rows · skew · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0009 | 0.0000 | 4.0359 | 0.0003 | 0.1863 | 80.5 |
| pandas | 0.2302 | 0.0000 | 0.0000 | 0.1277 | 6.9976 | 169.3 |
| Polars | 0.0872 | 0.0000 | 0.0000 | 0.0747 | 14.2880 | 226.9 |
| DuckDB | 0.6825 | 0.0000 | 0.0000 | 0.7700 | 58.0730 | 410.4 |
| Iceblood | 56.8823 | 0.0000 | 0.0000 | 1.4165 | 26.7420 | 527.3 |
| Windowjoin 0.4.0 | 0.0008 | 0.0000 | 6.0362 | 0.0003 | 0.1913 | 79.4 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 4.294 | 6.274 | 23.834 | — |
| pandas | 9.260 | 72.864 | 713.337 | 1 |
| Polars | 19.879 | 149.232 | 1473.515 | 1 |
| DuckDB | 73.240 | 596.538 | 5960.166 | 1 |
| Iceblood | 89.234 | 382.052 | 2970.458 | 1 |
| Windowjoin 0.4.0 | 6.307 | 10.793 | 28.693 | 1 |

## Compact codes · 1M rows · skew · 1,000,000 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0007 | 0.0000 | 5.7909 | 0.0015 | 15.4167 | 134.0 |
| pandas | 0.2286 | 0.0000 | 0.0000 | 0.3044 | 31.2400 | 224.3 |
| Polars | 0.0936 | 0.0000 | 0.0000 | 0.1996 | 31.7970 | 273.6 |
| DuckDB | 0.7258 | 0.0000 | 0.0000 | 0.9196 | 154.2972 | 511.5 |
| Iceblood | 57.8177 | 0.0000 | 0.0000 | 56.7383 | 84.7420 | 513.8 |
| Windowjoin 0.4.0 | 0.0005 | 0.0000 | 6.0724 | 0.0010 | 16.3120 | 135.4 |

| Library | 1 batch | Windowjoin ahead from |
|---|---:|---:|
| Windowjoin | 21.210 | — |
| pandas | 31.773 | 1 |
| Polars | 32.090 | 1 |
| DuckDB | 155.943 | 1 |
| Iceblood | 199.298 | 1 |
| Windowjoin 0.4.0 | 22.386 | 1 |

## Compact codes · 10M rows · uniform · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0012 | 0.0000 | 13.2424 | 0.0001 | 0.1349 | 354.5 |
| pandas | 0.4414 | 0.0000 | 0.0000 | 0.2263 | 37.6557 | 367.9 |
| Polars | 0.1596 | 0.0000 | 0.0000 | 0.1020 | 72.0579 | 880.7 |
| DuckDB | 1.5599 | 0.0000 | 0.0000 | 0.9967 | 432.0333 | 1244.4 |
| Iceblood | 297.9027 | 0.0000 | 0.0000 | 1.7623 | 195.9784 | 1698.9 |
| Windowjoin 0.4.0 | 0.0007 | 0.0000 | 12.3665 | 0.0002 | 0.1253 | 354.6 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 13.573 | 16.189 | 28.674 | — |
| pandas | 37.900 | 385.539 | 3803.759 | 1 |
| Polars | 98.705 | 774.511 | 7704.365 | 1 |
| DuckDB | 439.401 | 4317.098 | 43737.262 | 1 |
| Iceblood | 514.678 | 2490.077 | 20271.190 | 1 |
| Windowjoin 0.4.0 | 12.723 | 15.059 | 28.147 | outside run |

## Compact codes · 10M rows · skew · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0012 | 0.0000 | 23.8504 | 0.0002 | 0.1954 | 359.1 |
| pandas | 0.4269 | 0.0000 | 0.0000 | 0.2016 | 35.1440 | 368.5 |
| Polars | 0.1725 | 0.0000 | 0.0000 | 0.0995 | 90.5226 | 856.6 |
| DuckDB | 1.2093 | 0.0000 | 0.0000 | 0.8966 | 511.3347 | 2059.8 |
| Iceblood | 301.7639 | 0.0000 | 0.0000 | 1.7740 | 168.8585 | 1779.5 |
| Windowjoin 0.4.0 | 0.0012 | 0.0000 | 26.7881 | 0.0002 | 0.1951 | 359.0 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 24.383 | 27.367 | 45.398 | — |
| pandas | 36.407 | 358.418 | 3568.339 | 1 |
| Polars | 98.121 | 914.682 | 9173.460 | 1 |
| DuckDB | 710.416 | 5356.734 | 53907.279 | 1 |
| Iceblood | 498.184 | 2159.913 | 17614.325 | 1 |
| Windowjoin 0.4.0 | 27.450 | 30.346 | 48.007 | 1 |
