# Measured costs

All times are milliseconds. Peak RSS is in MiB. See the [protocol](README.md) for the cost boundaries.

## 1M rows · uniform · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0008 | 13.0050 | 14.6510 | 0.0002 | 0.1644 | 94.1 |
| pandas | 0.4297 | 0.0000 | 0.0000 | 0.2132 | 11.1450 | 161.9 |
| Polars | 0.1452 | 0.0000 | 0.0000 | 0.1019 | 10.0467 | 188.5 |
| DuckDB | 1.1901 | 0.0000 | 0.0000 | 0.7626 | 70.2018 | 339.8 |
| Iceblood | 46.4804 | 0.0000 | 0.0000 | 1.6464 | 24.2142 | 471.5 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 27.891 | 29.564 | 44.672 | — |
| pandas | 12.813 | 118.937 | 1162.699 | 3 |
| Polars | 12.749 | 104.439 | 1019.002 | 3 |
| DuckDB | 72.707 | 703.257 | 7127.194 | 1 |
| Iceblood | 76.884 | 343.537 | 2735.548 | 1 |

## 1M rows · uniform · 1,000,000 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0013 | 17.6268 | 15.1155 | 0.0013 | 107.5429 | 146.1 |
| pandas | 0.4223 | 0.0000 | 0.0000 | 0.4047 | 31.8160 | 207.1 |
| Polars | 0.1362 | 0.0000 | 0.0000 | 0.2547 | 29.3601 | 253.9 |
| DuckDB | 1.2694 | 0.0000 | 0.0000 | 1.1070 | 194.5884 | 492.5 |
| Iceblood | 46.7611 | 0.0000 | 0.0000 | 51.4952 | 66.7149 | 507.0 |

| Library | 1 batch | Windowjoin ahead from |
|---|---:|---:|
| Windowjoin | 140.288 | — |
| pandas | 32.643 | outside run |
| Polars | 29.751 | outside run |
| DuckDB | 196.965 | 1 |
| Iceblood | 164.971 | 1 |

## 1M rows · skew · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0011 | 8.9580 | 2.5066 | 0.0003 | 0.1456 | 94.6 |
| pandas | 0.4172 | 0.0000 | 0.0000 | 0.1724 | 9.5431 | 169.1 |
| Polars | 0.1351 | 0.0000 | 0.0000 | 0.0974 | 11.3937 | 225.0 |
| DuckDB | 1.1832 | 0.0000 | 0.0000 | 0.7576 | 63.7104 | 428.4 |
| Iceblood | 46.1576 | 0.0000 | 0.0000 | 1.6311 | 24.7802 | 506.4 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 11.638 | 12.891 | 26.780 | — |
| pandas | 12.082 | 100.136 | 983.265 | 1 |
| Polars | 13.619 | 112.570 | 1155.027 | 1 |
| DuckDB | 65.315 | 673.034 | 6884.649 | 1 |
| Iceblood | 76.476 | 352.742 | 2861.331 | 1 |

## 1M rows · skew · 1,000,000 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0012 | 11.3009 | 4.1664 | 0.0010 | 55.5037 | 148.3 |
| pandas | 0.4016 | 0.0000 | 0.0000 | 0.3553 | 29.5726 | 223.8 |
| Polars | 0.1552 | 0.0000 | 0.0000 | 0.2561 | 27.0710 | 262.1 |
| DuckDB | 1.2653 | 0.0000 | 0.0000 | 0.9841 | 167.3792 | 508.9 |
| Iceblood | 46.1476 | 0.0000 | 0.0000 | 48.5068 | 72.8923 | 519.7 |

| Library | 1 batch | Windowjoin ahead from |
|---|---:|---:|
| Windowjoin | 70.973 | — |
| pandas | 30.330 | outside run |
| Polars | 27.482 | outside run |
| DuckDB | 169.629 | 1 |
| Iceblood | 167.547 | 1 |

## 10M rows · uniform · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0010 | 153.3454 | 164.4960 | 0.0004 | 0.2968 | 505.0 |
| pandas | 0.3824 | 0.0000 | 0.0000 | 0.2709 | 78.8042 | 366.9 |
| Polars | 0.1580 | 0.0000 | 0.0000 | 0.1164 | 123.7719 | 830.3 |
| DuckDB | 1.3545 | 0.0000 | 0.0000 | 0.8564 | 698.3169 | 1212.7 |
| Iceblood | 538.7042 | 0.0000 | 0.0000 | 1.7146 | 290.0467 | 1605.5 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 318.190 | 321.268 | 348.632 | — |
| pandas | 76.514 | 797.410 | 7860.119 | 4 |
| Polars | 144.331 | 1302.220 | 13008.234 | 3 |
| DuckDB | 695.903 | 6936.798 | 69877.454 | 1 |
| Iceblood | 897.428 | 3798.126 | 29817.318 | 1 |

## 10M rows · skew · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0014 | 194.7786 | 38.8667 | 0.0003 | 0.3582 | 506.8 |
| pandas | 0.4323 | 0.0000 | 0.0000 | 0.2259 | 47.7960 | 368.3 |
| Polars | 0.1704 | 0.0000 | 0.0000 | 0.1011 | 165.5360 | 721.9 |
| DuckDB | 1.1195 | 0.0000 | 0.0000 | 0.8774 | 670.0196 | 2005.3 |
| Iceblood | 512.8043 | 0.0000 | 0.0000 | 1.6624 | 299.1000 | 1778.3 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 234.243 | 238.049 | 270.199 | — |
| pandas | 47.982 | 504.288 | 4867.111 | 5 |
| Polars | 157.541 | 1683.217 | 16679.831 | 2 |
| DuckDB | 681.106 | 6704.486 | 68551.072 | 1 |
| Iceblood | 851.686 | 3700.150 | 30863.078 | 1 |
