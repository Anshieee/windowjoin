# Warm queries and cumulative costs

All times are milliseconds. Peak sampled RSS is in MiB. See [methods](README.md) and [first calls](FIRST.md).

## Wide signed codes · 1M rows · uniform · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0012 | 0.0000 | 5.1491 | 0.0002 | 0.1130 | 79.8 |
| pandas | 0.4064 | 0.0000 | 0.0000 | 0.1787 | 9.8987 | 162.4 |
| Polars | 0.1488 | 0.0000 | 0.0000 | 0.1014 | 9.9905 | 189.2 |
| Windowjoin 0.2.0 | 0.0010 | 71.3569 | 15.3464 | 0.0002 | 0.1682 | 93.9 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 5.290 | 7.426 | 18.318 | — |
| pandas | 13.174 | 106.639 | 1012.820 | 1 |
| Polars | 12.798 | 100.260 | 1001.458 | 1 |
| Windowjoin 0.2.0 | 87.195 | 88.808 | 104.380 | 1 |

## Wide signed codes · 1M rows · uniform · 1,000,000 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0013 | 0.0000 | 6.7986 | 0.0017 | 20.5768 | 140.2 |
| pandas | 0.4180 | 0.0000 | 0.0000 | 0.3731 | 30.9421 | 215.4 |
| Polars | 0.1517 | 0.0000 | 0.0000 | 0.2439 | 28.1889 | 262.0 |
| Windowjoin 0.2.0 | 0.0012 | 73.7533 | 14.9717 | 0.0013 | 104.3761 | 155.1 |

| Library | 1 batch | Windowjoin ahead from |
|---|---:|---:|
| Windowjoin | 27.378 | — |
| pandas | 31.733 | 1 |
| Polars | 28.584 | 1 |
| Windowjoin 0.2.0 | 193.104 | 1 |

## Wide signed codes · 1M rows · skew · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0015 | 0.0000 | 4.4550 | 0.0002 | 0.1520 | 86.0 |
| pandas | 0.4284 | 0.0000 | 0.0000 | 0.1799 | 8.7214 | 177.6 |
| Polars | 0.1663 | 0.0000 | 0.0000 | 0.0979 | 11.0082 | 221.7 |
| Windowjoin 0.2.0 | 0.0015 | 26.1131 | 3.3104 | 0.0003 | 0.1450 | 94.1 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 4.655 | 6.587 | 20.528 | — |
| pandas | 12.638 | 92.864 | 898.421 | 1 |
| Polars | 16.776 | 122.436 | 1127.742 | 1 |
| Windowjoin 0.2.0 | 29.629 | 31.161 | 44.084 | 1 |

## Wide signed codes · 1M rows · skew · 1,000,000 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0010 | 0.0000 | 8.6486 | 0.0015 | 15.0200 | 147.0 |
| pandas | 0.3933 | 0.0000 | 0.0000 | 0.3765 | 30.1922 | 224.0 |
| Polars | 0.1483 | 0.0000 | 0.0000 | 0.2407 | 27.4394 | 274.0 |
| Windowjoin 0.2.0 | 0.0013 | 24.0713 | 3.7318 | 0.0019 | 60.6690 | 156.0 |

| Library | 1 batch | Windowjoin ahead from |
|---|---:|---:|
| Windowjoin | 23.671 | — |
| pandas | 30.962 | 1 |
| Polars | 27.828 | 1 |
| Windowjoin 0.2.0 | 88.475 | 1 |

## Wide signed codes · 10M rows · uniform · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0011 | 0.0000 | 29.9919 | 0.0001 | 0.1094 | 356.1 |
| pandas | 0.3998 | 0.0000 | 0.0000 | 0.1804 | 41.1506 | 368.7 |
| Polars | 0.1522 | 0.0000 | 0.0000 | 0.0904 | 66.7821 | 863.3 |
| Windowjoin 0.2.0 | 0.0012 | 891.0138 | 116.1750 | 0.0001 | 0.1708 | 506.0 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 30.158 | 31.206 | 41.259 | — |
| pandas | 42.630 | 431.741 | 4084.037 | 1 |
| Polars | 84.666 | 718.534 | 7113.291 | 1 |
| Windowjoin 0.2.0 | 1007.429 | 1009.229 | 1024.938 | 1 |

## Wide signed codes · 10M rows · skew · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0013 | 0.0000 | 36.3128 | 0.0003 | 0.3924 | 358.1 |
| pandas | 0.4280 | 0.0000 | 0.0000 | 0.2106 | 46.7898 | 368.5 |
| Polars | 0.1681 | 0.0000 | 0.0000 | 0.1034 | 157.3726 | 735.1 |
| Windowjoin 0.2.0 | 0.0015 | 617.6751 | 39.9811 | 0.0003 | 0.3565 | 506.0 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 36.839 | 40.609 | 76.044 | — |
| pandas | 45.949 | 450.947 | 4677.058 | 1 |
| Polars | 151.252 | 1569.035 | 15997.946 | 1 |
| Windowjoin 0.2.0 | 658.229 | 661.875 | 693.837 | 1 |

## Compact codes · 1M rows · uniform · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0016 | 0.0000 | 4.3004 | 0.0002 | 0.0978 | 79.6 |
| pandas | 0.4113 | 0.0000 | 0.0000 | 0.1801 | 10.7821 | 162.1 |
| Polars | 0.1247 | 0.0000 | 0.0000 | 0.0983 | 9.2616 | 197.1 |
| DuckDB | 1.2014 | 0.0000 | 0.0000 | 0.7513 | 69.2065 | 342.7 |
| Iceblood | 45.9144 | 0.0000 | 0.0000 | 1.5654 | 22.9307 | 468.9 |
| Windowjoin 0.2.0 | 0.0012 | 0.0000 | 5.6056 | 0.0002 | 0.1020 | 78.6 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 4.417 | 5.479 | 14.514 | — |
| pandas | 12.969 | 113.528 | 1100.520 | 1 |
| Polars | 13.225 | 98.033 | 936.397 | 1 |
| DuckDB | 76.482 | 704.836 | 7014.184 | 1 |
| Iceblood | 74.365 | 337.692 | 2629.418 | 1 |
| Windowjoin 0.2.0 | 5.725 | 6.837 | 16.785 | 1 |

## Compact codes · 1M rows · uniform · 1,000,000 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0007 | 0.0000 | 7.2389 | 0.0018 | 19.4044 | 139.6 |
| pandas | 0.4094 | 0.0000 | 0.0000 | 0.3692 | 32.1693 | 207.4 |
| Polars | 0.1514 | 0.0000 | 0.0000 | 0.2538 | 29.7749 | 257.1 |
| DuckDB | 1.2461 | 0.0000 | 0.0000 | 0.9582 | 191.7180 | 482.5 |
| Iceblood | 46.0621 | 0.0000 | 0.0000 | 51.1193 | 60.5102 | 498.1 |
| Windowjoin 0.2.0 | 0.0013 | 0.0000 | 5.2012 | 0.0011 | 20.9531 | 140.3 |

| Library | 1 batch | Windowjoin ahead from |
|---|---:|---:|
| Windowjoin | 26.646 | — |
| pandas | 32.948 | 1 |
| Polars | 30.180 | 1 |
| DuckDB | 193.922 | 1 |
| Iceblood | 157.692 | 1 |
| Windowjoin 0.2.0 | 26.157 | outside run |

## Compact codes · 1M rows · skew · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0016 | 0.0000 | 5.2643 | 0.0002 | 0.1499 | 79.4 |
| pandas | 0.4338 | 0.0000 | 0.0000 | 0.1833 | 9.4817 | 169.9 |
| Polars | 0.1469 | 0.0000 | 0.0000 | 0.1010 | 11.2030 | 222.6 |
| DuckDB | 1.1915 | 0.0000 | 0.0000 | 0.7790 | 64.0120 | 439.4 |
| Iceblood | 46.7709 | 0.0000 | 0.0000 | 1.5595 | 24.4352 | 523.7 |
| Windowjoin 0.2.0 | 0.0012 | 0.0000 | 3.8068 | 0.0002 | 0.1491 | 79.7 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 5.465 | 6.867 | 20.510 | — |
| pandas | 11.690 | 97.145 | 984.204 | 1 |
| Polars | 16.244 | 120.558 | 1152.320 | 1 |
| DuckDB | 64.940 | 658.276 | 6877.877 | 1 |
| Iceblood | 77.099 | 357.273 | 2794.778 | 1 |
| Windowjoin 0.2.0 | 3.995 | 5.423 | 18.516 | outside run |

## Compact codes · 1M rows · skew · 1,000,000 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0018 | 0.0000 | 4.2058 | 0.0012 | 14.6431 | 136.6 |
| pandas | 0.4414 | 0.0000 | 0.0000 | 0.3805 | 31.6706 | 216.3 |
| Polars | 0.1466 | 0.0000 | 0.0000 | 0.2425 | 27.0845 | 270.6 |
| DuckDB | 1.0494 | 0.0000 | 0.0000 | 0.9234 | 171.1000 | 516.7 |
| Iceblood | 46.5140 | 0.0000 | 0.0000 | 48.6593 | 75.5084 | 530.6 |
| Windowjoin 0.2.0 | 0.0011 | 0.0000 | 3.7093 | 0.0014 | 14.9039 | 134.1 |

| Library | 1 batch | Windowjoin ahead from |
|---|---:|---:|
| Windowjoin | 18.852 | — |
| pandas | 32.492 | 1 |
| Polars | 27.474 | 1 |
| DuckDB | 173.073 | 1 |
| Iceblood | 170.682 | 1 |
| Windowjoin 0.2.0 | 18.616 | outside run |

## Compact codes · 10M rows · uniform · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0013 | 0.0000 | 23.0391 | 0.0001 | 0.1005 | 356.6 |
| pandas | 0.4014 | 0.0000 | 0.0000 | 0.1666 | 35.7366 | 368.1 |
| Polars | 0.1497 | 0.0000 | 0.0000 | 0.0894 | 66.6256 | 822.1 |
| DuckDB | 1.2584 | 0.0000 | 0.0000 | 0.7982 | 390.4045 | 1253.3 |
| Iceblood | 282.5273 | 0.0000 | 0.0000 | 1.5520 | 183.9410 | 1724.6 |
| Windowjoin 0.2.0 | 0.0010 | 0.0000 | 26.8534 | 0.0001 | 0.1061 | 356.4 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 23.197 | 24.309 | 33.874 | — |
| pandas | 36.877 | 360.307 | 3581.365 | 1 |
| Polars | 83.457 | 791.759 | 7233.063 | 1 |
| DuckDB | 390.470 | 3889.436 | 39249.850 | 1 |
| Iceblood | 484.670 | 2290.741 | 18884.903 | 1 |
| Windowjoin 0.2.0 | 27.015 | 28.040 | 37.902 | 1 |

## Compact codes · 10M rows · skew · 1,024 probes

| Library | Right conversion | Order | Build | Probe conversion | Warm query | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin | 0.0016 | 0.0000 | 41.3192 | 0.0003 | 0.4239 | 359.0 |
| pandas | 0.4438 | 0.0000 | 0.0000 | 0.2311 | 48.9437 | 368.4 |
| Polars | 0.1838 | 0.0000 | 0.0000 | 0.1023 | 163.0531 | 782.2 |
| DuckDB | 1.1097 | 0.0000 | 0.0000 | 0.8776 | 671.5053 | 1921.0 |
| Iceblood | 468.3507 | 0.0000 | 0.0000 | 1.6620 | 293.5989 | 1783.2 |
| Windowjoin 0.2.0 | 0.0011 | 0.0000 | 37.6874 | 0.0003 | 0.3836 | 358.8 |

| Library | 1 batch | 10 batches | 100 batches | Windowjoin ahead from |
|---|---:|---:|---:|---:|
| Windowjoin | 42.067 | 46.068 | 84.319 | — |
| pandas | 50.092 | 495.410 | 4918.626 | 1 |
| Polars | 162.627 | 1616.063 | 16602.516 | 1 |
| DuckDB | 680.648 | 6957.345 | 68490.536 | 1 |
| Iceblood | 819.360 | 3656.713 | 30201.122 | 1 |
| Windowjoin 0.2.0 | 38.223 | 41.993 | 76.438 | outside run |
