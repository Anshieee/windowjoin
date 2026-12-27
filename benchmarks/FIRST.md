# First call on a newly built snapshot

Five trials per cell in milliseconds. Median totals include conversion, construction and the first query. Phase medians need not add to the median total. See [methods](README.md) and [raw samples](first/).

## Wide signed codes · 1M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.3.0 | 0.0004 | 3.4390 | 0.0002 | 0.1387 | 3.5591 | 3.550–4.082 |
| pandas 3.1.2 | 0.3255 | 0.0000 | 0.0977 | 10.4495 | 10.9267 | 10.728–12.057 |
| Polars 2.2.0 | 0.1279 | 0.0000 | 0.0402 | 9.2400 | 9.4066 | 8.245–11.071 |
| Windowjoin 0.2.0 | 0.0009 | 83.9652 | 0.0009 | 0.4315 | 84.3824 | 83.574–85.602 |

## Wide signed codes · 1M rows · uniform · 1,000,000 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.3.0 | 0.0015 | 3.8641 | 0.0003 | 19.0672 | 23.0118 | 22.878–23.379 |
| pandas 3.1.2 | 0.3689 | 0.0000 | 0.1006 | 34.4724 | 34.9395 | 30.997–47.067 |
| Polars 2.2.0 | 0.1289 | 0.0000 | 0.0396 | 23.5666 | 23.7356 | 23.042–26.400 |
| Windowjoin 0.2.0 | 0.0016 | 84.6948 | 0.0008 | 106.5511 | 191.4733 | 189.841–193.761 |

## Wide signed codes · 1M rows · skew · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.3.0 | 0.0008 | 3.0876 | 0.0004 | 0.2301 | 3.3189 | 3.289–3.378 |
| pandas 3.1.2 | 0.3558 | 0.0000 | 0.1033 | 9.3308 | 9.7901 | 9.501–10.713 |
| Polars 2.2.0 | 0.1290 | 0.0000 | 0.0523 | 11.2030 | 11.3710 | 9.978–14.544 |
| Windowjoin 0.2.0 | 0.0009 | 23.1018 | 0.0006 | 0.3944 | 23.4776 | 23.352–23.963 |

## Wide signed codes · 1M rows · skew · 1,000,000 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.3.0 | 0.0013 | 3.2280 | 0.0005 | 14.5773 | 17.8079 | 17.632–18.227 |
| pandas 3.1.2 | 0.3329 | 0.0000 | 0.0969 | 29.5272 | 29.9843 | 29.901–38.141 |
| Polars 2.2.0 | 0.1367 | 0.0000 | 0.0415 | 21.9735 | 22.1569 | 20.719–26.006 |
| Windowjoin 0.2.0 | 0.0014 | 21.2593 | 0.0007 | 57.7639 | 78.9025 | 78.564–81.086 |

## Wide signed codes · 10M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.3.0 | 0.0006 | 23.4334 | 0.0007 | 0.3712 | 23.8242 | 23.566–24.916 |
| pandas 3.1.2 | 0.2052 | 0.0000 | 0.0634 | 42.0118 | 42.2904 | 37.824–43.843 |
| Polars 2.2.0 | 0.1039 | 0.0000 | 0.0276 | 79.0174 | 79.1497 | 60.828–84.474 |
| Windowjoin 0.2.0 | 0.0004 | 1001.5017 | 0.0007 | 0.5466 | 1002.0496 | 994.453–1006.497 |

## Wide signed codes · 10M rows · skew · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.3.0 | 0.0012 | 34.2349 | 0.0009 | 0.5844 | 34.8282 | 34.663–34.962 |
| pandas 3.1.2 | 0.2808 | 0.0000 | 0.0789 | 46.8250 | 47.2011 | 46.459–48.222 |
| Polars 2.2.0 | 0.1337 | 0.0000 | 0.0324 | 146.0354 | 146.2001 | 138.846–160.413 |
| Windowjoin 0.2.0 | 0.0013 | 595.2699 | 0.0010 | 0.6932 | 595.9485 | 578.444–613.256 |

## Compact codes · 1M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.3.0 | 0.0009 | 2.5808 | 0.0003 | 0.1411 | 2.7279 | 2.605–3.335 |
| pandas 3.1.2 | 0.3256 | 0.0000 | 0.0975 | 11.9081 | 12.2721 | 12.230–15.526 |
| Polars 2.2.0 | 0.1083 | 0.0000 | 0.0431 | 9.5657 | 9.7240 | 9.140–11.441 |
| DuckDB 2.0.1 | 0.8673 | 0.0000 | 0.4056 | 63.5051 | 64.7702 | 62.730–65.384 |
| Iceblood 0.2.2 | 45.0552 | 0.0000 | 1.2603 | 25.7025 | 71.9868 | 71.221–72.988 |
| Windowjoin 0.2.0 | 0.0005 | 2.6660 | 0.0002 | 0.1215 | 2.7885 | 2.579–3.386 |

## Compact codes · 1M rows · uniform · 1,000,000 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.3.0 | 0.0015 | 3.1890 | 0.0003 | 16.8681 | 19.7596 | 19.474–20.806 |
| pandas 3.1.2 | 0.3215 | 0.0000 | 0.1007 | 31.6670 | 32.0624 | 31.952–33.468 |
| Polars 2.2.0 | 0.1326 | 0.0000 | 0.0405 | 25.4314 | 25.6083 | 23.096–27.127 |
| DuckDB 2.0.1 | 0.9342 | 0.0000 | 0.3747 | 176.7476 | 178.1241 | 174.465–181.777 |
| Iceblood 0.2.2 | 44.7654 | 0.0000 | 51.3222 | 62.1172 | 157.7938 | 156.452–160.945 |
| Windowjoin 0.2.0 | 0.0017 | 2.9153 | 0.0002 | 17.2351 | 20.1373 | 19.479–20.771 |

## Compact codes · 1M rows · skew · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.3.0 | 0.0006 | 2.3828 | 0.0003 | 0.2030 | 2.5798 | 2.562–3.507 |
| pandas 3.1.2 | 0.3173 | 0.0000 | 0.0978 | 9.8627 | 10.3841 | 9.951–11.986 |
| Polars 2.2.0 | 0.1152 | 0.0000 | 0.0395 | 10.0193 | 10.1673 | 9.668–13.231 |
| DuckDB 2.0.1 | 0.9051 | 0.0000 | 0.3899 | 57.0104 | 58.2583 | 57.284–62.057 |
| Iceblood 0.2.2 | 45.8189 | 0.0000 | 1.2739 | 28.1588 | 75.3460 | 74.189–75.574 |
| Windowjoin 0.2.0 | 0.0004 | 2.4195 | 0.0002 | 0.2067 | 2.6461 | 2.604–3.405 |

## Compact codes · 1M rows · skew · 1,000,000 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.3.0 | 0.0012 | 2.5500 | 0.0002 | 13.7892 | 16.2931 | 16.208–17.059 |
| pandas 3.1.2 | 0.3465 | 0.0000 | 0.0970 | 30.3255 | 30.7737 | 30.704–35.129 |
| Polars 2.2.0 | 0.1352 | 0.0000 | 0.0424 | 22.2221 | 22.3975 | 22.121–27.833 |
| DuckDB 2.0.1 | 0.9627 | 0.0000 | 0.4413 | 146.7170 | 148.4365 | 146.277–251.978 |
| Iceblood 0.2.2 | 46.3265 | 0.0000 | 49.4661 | 70.8882 | 166.6808 | 165.738–173.043 |
| Windowjoin 0.2.0 | 0.0019 | 3.2897 | 0.0002 | 14.1543 | 17.4114 | 16.600–17.750 |

## Compact codes · 10M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.3.0 | 0.0007 | 15.9276 | 0.0006 | 0.3405 | 16.2824 | 16.035–16.911 |
| pandas 3.1.2 | 0.1773 | 0.0000 | 0.0624 | 35.8405 | 36.1224 | 33.893–38.817 |
| Polars 2.2.0 | 0.1015 | 0.0000 | 0.0282 | 63.6335 | 63.7662 | 59.909–77.500 |
| DuckDB 2.0.1 | 0.8352 | 0.0000 | 0.3796 | 368.6079 | 369.8864 | 365.731–378.044 |
| Iceblood 0.2.2 | 283.0814 | 0.0000 | 1.2881 | 204.5559 | 489.7102 | 487.088–529.705 |
| Windowjoin 0.2.0 | 0.0009 | 17.6849 | 0.0008 | 0.3758 | 18.0640 | 17.755–18.682 |

## Compact codes · 10M rows · skew · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.3.0 | 0.0011 | 39.0118 | 0.0009 | 0.5504 | 39.5732 | 38.981–39.763 |
| pandas 3.1.2 | 0.2938 | 0.0000 | 0.0756 | 45.0197 | 45.3808 | 44.763–75.780 |
| Polars 2.2.0 | 0.1226 | 0.0000 | 0.0334 | 152.9933 | 153.1727 | 139.935–174.953 |
| DuckDB 2.0.1 | 0.9395 | 0.0000 | 0.4335 | 641.0276 | 642.4047 | 626.124–885.979 |
| Iceblood 0.2.2 | 515.7953 | 0.0000 | 1.3839 | 340.7474 | 857.4266 | 851.933–934.424 |
| Windowjoin 0.2.0 | 0.0012 | 37.6632 | 0.0009 | 0.6187 | 38.2290 | 37.838–38.713 |

## Irregular int64 codes · 1M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.3.0 | 0.0008 | 5.2136 | 0.0003 | 0.1622 | 5.3857 | 5.355–6.131 |
| pandas 3.1.2 | 0.2888 | 0.0000 | 0.0966 | 10.5145 | 10.8999 | 10.134–12.601 |
| Polars 2.2.0 | 0.1097 | 0.0000 | 0.0394 | 8.6985 | 8.8862 | 8.095–11.540 |
| Windowjoin 0.2.0 | 0.0009 | 81.7165 | 0.0007 | 0.4222 | 82.1315 | 81.508–83.072 |

## Irregular int64 codes · 1M rows · uniform · 1,000,000 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.3.0 | 0.0012 | 5.2618 | 0.0003 | 18.6708 | 23.9339 | 23.484–24.261 |
| pandas 3.1.2 | 0.2907 | 0.0000 | 0.0950 | 30.3934 | 30.7777 | 30.579–33.239 |
| Polars 2.2.0 | 0.1249 | 0.0000 | 0.0389 | 22.8548 | 23.0275 | 22.607–25.788 |
| Windowjoin 0.2.0 | 0.0012 | 78.2136 | 0.0007 | 85.4922 | 163.6401 | 163.215–164.089 |

## Irregular int64 codes · 1M rows · skew · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.3.0 | 0.0005 | 3.2321 | 0.0003 | 0.2218 | 3.4527 | 3.361–3.797 |
| pandas 3.1.2 | 0.3299 | 0.0000 | 0.0999 | 9.4937 | 9.9234 | 9.663–12.424 |
| Polars 2.2.0 | 0.1232 | 0.0000 | 0.0400 | 12.7348 | 12.9105 | 11.837–16.368 |
| Windowjoin 0.2.0 | 0.0008 | 24.4358 | 0.0008 | 0.4190 | 24.8529 | 24.227–25.456 |

## Irregular int64 codes · 1M rows · skew · 1,000,000 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.3.0 | 0.0016 | 3.2752 | 0.0004 | 15.1111 | 18.3813 | 18.330–18.904 |
| pandas 3.1.2 | 0.3307 | 0.0000 | 0.0952 | 31.0909 | 31.5207 | 31.258–35.704 |
| Polars 2.2.0 | 0.1322 | 0.0000 | 0.0424 | 22.4753 | 22.6448 | 22.233–25.175 |
| Windowjoin 0.2.0 | 0.0015 | 21.3354 | 0.0008 | 63.2387 | 84.5767 | 78.716–96.012 |

## Irregular int64 codes · 10M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.3.0 | 0.0004 | 35.0600 | 0.0007 | 0.3663 | 35.4271 | 35.331–35.619 |
| pandas 3.1.2 | 0.1676 | 0.0000 | 0.0631 | 41.8246 | 42.0347 | 39.297–42.651 |
| Polars 2.2.0 | 0.1020 | 0.0000 | 0.0279 | 60.8669 | 61.0035 | 57.121–93.891 |
| Windowjoin 0.2.0 | 0.0004 | 1344.9375 | 0.0008 | 0.5467 | 1345.4854 | 1333.937–1349.070 |

## Irregular int64 codes · 10M rows · skew · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.3.0 | 0.0011 | 35.8448 | 0.0008 | 0.5622 | 36.4871 | 35.737–36.718 |
| pandas 3.1.2 | 0.2573 | 0.0000 | 0.0756 | 44.8202 | 45.1538 | 44.905–45.478 |
| Polars 2.2.0 | 0.1433 | 0.0000 | 0.0325 | 134.0396 | 134.2313 | 127.304–143.558 |
| Windowjoin 0.2.0 | 0.0014 | 677.6179 | 0.0010 | 0.7155 | 678.3451 | 658.272–714.115 |

## 65,536 distinct signed codes · 1M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.3.0 | 0.0007 | 45.5306 | 0.0008 | 0.3492 | 45.9421 | 45.385–46.564 |
| pandas 3.1.2 | 0.2723 | 0.0000 | 0.0990 | 25.2584 | 25.6105 | 25.428–33.595 |
| Polars 2.2.0 | 0.1152 | 0.0000 | 0.0399 | 13.9339 | 14.1082 | 13.353–20.472 |
| Windowjoin 0.2.0 | 0.0005 | 44.9161 | 0.0008 | 0.3332 | 45.2509 | 45.036–45.670 |

## 65,536 distinct signed codes · 1M rows · uniform · 1,000,000 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.3.0 | 0.0016 | 44.3717 | 0.0007 | 171.3577 | 215.7318 | 209.636–223.988 |
| pandas 3.1.2 | 0.3244 | 0.0000 | 0.0971 | 52.7154 | 53.1399 | 51.999–56.143 |
| Polars 2.2.0 | 0.1325 | 0.0000 | 0.0405 | 59.5124 | 59.6758 | 57.799–71.088 |
| Windowjoin 0.2.0 | 0.0014 | 43.5407 | 0.0008 | 168.4058 | 212.1498 | 208.257–216.328 |

## 65,536 distinct signed codes · 10M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.3.0 | 0.0007 | 529.3004 | 0.0007 | 0.5974 | 529.9012 | 524.086–530.895 |
| pandas 3.1.2 | 0.2227 | 0.0000 | 0.0622 | 70.2072 | 70.4845 | 70.029–73.390 |
| Polars 2.2.0 | 0.0988 | 0.0000 | 0.0270 | 60.7892 | 60.9150 | 60.439–73.370 |
| Windowjoin 0.2.0 | 0.0009 | 533.5631 | 0.0007 | 0.5976 | 534.1618 | 533.574–538.731 |
