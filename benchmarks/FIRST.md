# First call on a newly built snapshot

Five trials per cell in milliseconds. Median totals include conversion, construction and the first query. Phase medians need not add to the median total. See [methods](README.md) and [raw samples](first/).

## 65,536 irregular codes, shuffled visits · 1M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.5.0 | 0.0005 | 8.2712 | 0.0004 | 0.0796 | 8.3487 | 8.326–8.374 |
| pandas 3.1.2 | 0.3573 | 0.0000 | 0.1013 | 27.0088 | 27.4780 | 27.017–37.696 |
| Polars 2.2.0 | 0.1374 | 0.0000 | 0.0388 | 14.7404 | 14.9173 | 13.980–20.632 |
| Windowjoin 0.4.0 | 0.0009 | 18.1609 | 0.0004 | 0.1889 | 18.3647 | 17.726–19.386 |

## 65,536 irregular codes, shuffled visits · 1M rows · uniform · 1,000,000 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.5.0 | 0.0014 | 8.0302 | 0.0003 | 19.7200 | 27.6603 | 27.318–28.134 |
| pandas 3.1.2 | 0.3530 | 0.0000 | 0.1045 | 78.1000 | 78.5806 | 66.524–82.606 |
| Polars 2.2.0 | 0.1529 | 0.0000 | 0.0404 | 69.4977 | 69.6645 | 61.730–73.539 |
| Windowjoin 0.4.0 | 0.0013 | 18.7264 | 0.0005 | 46.8765 | 65.4549 | 60.703–74.738 |

## 65,536 irregular codes, shuffled visits · 10M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.5.0 | 0.0014 | 44.1555 | 0.0005 | 0.1187 | 44.2834 | 44.218–45.184 |
| pandas 3.1.2 | 0.3531 | 0.0000 | 0.0808 | 80.0381 | 80.4567 | 79.627–89.030 |
| Polars 2.2.0 | 0.1348 | 0.0000 | 0.0304 | 88.3462 | 88.5183 | 76.607–97.650 |
| Windowjoin 0.4.0 | 0.0019 | 124.2563 | 0.0005 | 0.3465 | 124.6335 | 121.845–133.552 |

## 65,536 irregular codes, sampling with replacement · 1M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.5.0 | 0.0012 | 20.5460 | 0.0005 | 0.1837 | 20.7308 | 20.639–22.371 |
| pandas 3.1.2 | 0.3514 | 0.0000 | 0.1011 | 28.9023 | 29.3637 | 26.873–34.201 |
| Polars 2.2.0 | 0.1393 | 0.0000 | 0.0400 | 15.8665 | 16.0418 | 15.090–23.022 |
| Windowjoin 0.4.0 | 0.0010 | 19.0324 | 0.0005 | 0.1649 | 19.1887 | 18.988–22.103 |

## 65,536 irregular codes, sampling with replacement · 1M rows · uniform · 1,000,000 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.5.0 | 0.0014 | 20.4584 | 0.0006 | 46.8651 | 67.7354 | 62.206–72.703 |
| pandas 3.1.2 | 0.3226 | 0.0000 | 0.1028 | 57.7736 | 58.2229 | 56.545–61.403 |
| Polars 2.2.0 | 0.1339 | 0.0000 | 0.0413 | 72.8824 | 73.0533 | 68.097–117.736 |
| Windowjoin 0.4.0 | 0.0016 | 19.2926 | 0.0005 | 49.5082 | 68.6918 | 66.853–71.994 |

## 65,536 irregular codes, sampling with replacement · 10M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.5.0 | 0.0022 | 132.9873 | 0.0004 | 0.3746 | 133.3202 | 132.858–139.994 |
| pandas 3.1.2 | 0.3883 | 0.0000 | 0.0876 | 99.8800 | 100.3390 | 87.710–124.474 |
| Polars 2.2.0 | 0.1625 | 0.0000 | 0.0315 | 94.7630 | 94.9570 | 80.972–114.830 |
| Windowjoin 0.4.0 | 0.0015 | 138.9942 | 0.0005 | 0.3526 | 139.3464 | 136.350–146.921 |

## Irregular int64 codes · 1M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.5.0 | 0.0016 | 1.2748 | 0.0002 | 0.2382 | 1.5509 | 1.461–2.072 |
| pandas 3.1.2 | 0.4023 | 0.0000 | 0.1157 | 10.6428 | 11.1743 | 11.090–15.272 |
| Polars 2.2.0 | 0.1549 | 0.0000 | 0.0412 | 8.5340 | 8.7229 | 8.329–10.961 |
| Windowjoin 0.4.0 | 0.0012 | 1.4882 | 0.0002 | 0.1770 | 1.7562 | 1.440–1.860 |

## Irregular int64 codes · 1M rows · uniform · 1,000,000 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.5.0 | 0.0016 | 1.3019 | 0.0005 | 12.1076 | 13.4062 | 13.405–13.485 |
| pandas 3.1.2 | 0.3637 | 0.0000 | 0.1056 | 30.3237 | 30.7910 | 30.619–33.801 |
| Polars 2.2.0 | 0.1504 | 0.0000 | 0.0413 | 24.1494 | 24.3411 | 23.902–28.125 |
| Windowjoin 0.4.0 | 0.0021 | 1.3866 | 0.0005 | 11.8970 | 13.2884 | 13.202–13.725 |

## Irregular int64 codes · 1M rows · skew · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.5.0 | 0.0010 | 2.9673 | 0.0003 | 0.2250 | 3.1918 | 3.158–4.389 |
| pandas 3.1.2 | 0.2222 | 0.0000 | 0.0761 | 8.7216 | 9.0202 | 8.281–11.825 |
| Polars 2.2.0 | 0.1052 | 0.0000 | 0.0343 | 17.3508 | 17.5021 | 14.301–19.502 |
| Windowjoin 0.4.0 | 0.0009 | 2.9858 | 0.0003 | 0.2443 | 3.2080 | 3.158–4.163 |

## Irregular int64 codes · 1M rows · skew · 1,000,000 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.5.0 | 0.0014 | 3.5249 | 0.0003 | 17.7444 | 21.2881 | 20.900–21.789 |
| pandas 3.1.2 | 0.3098 | 0.0000 | 0.0807 | 32.1934 | 32.5816 | 32.323–34.745 |
| Polars 2.2.0 | 0.1257 | 0.0000 | 0.0312 | 25.5560 | 25.7001 | 24.072–29.926 |
| Windowjoin 0.4.0 | 0.0012 | 3.7595 | 0.0004 | 18.3987 | 22.1331 | 21.316–22.286 |

## Irregular int64 codes · 10M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.5.0 | 0.0019 | 12.0272 | 0.0006 | 0.5242 | 12.5515 | 12.263–12.988 |
| pandas 3.1.2 | 0.3583 | 0.0000 | 0.0852 | 45.4400 | 45.8793 | 45.638–46.077 |
| Polars 2.2.0 | 0.1551 | 0.0000 | 0.0311 | 67.7234 | 67.8988 | 66.254–92.338 |
| Windowjoin 0.4.0 | 0.0016 | 12.1657 | 0.0006 | 0.4562 | 12.6240 | 12.490–12.749 |

## Irregular int64 codes · 10M rows · skew · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.5.0 | 0.0009 | 26.1678 | 0.0003 | 0.7120 | 26.8787 | 26.714–27.287 |
| pandas 3.1.2 | 0.2901 | 0.0000 | 0.0727 | 34.4070 | 34.7771 | 34.288–38.603 |
| Polars 2.2.0 | 0.1233 | 0.0000 | 0.0289 | 89.6613 | 89.8135 | 77.667–99.409 |
| Windowjoin 0.4.0 | 0.0010 | 27.2480 | 0.0005 | 0.7080 | 27.9574 | 27.942–28.482 |

## 65,536 signed codes · 1M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.5.0 | 0.0014 | 1.8990 | 0.0004 | 0.1470 | 2.0543 | 1.617–3.163 |
| pandas 3.1.2 | 0.3717 | 0.0000 | 0.1023 | 28.5887 | 29.0414 | 27.813–38.019 |
| Polars 2.2.0 | 0.1444 | 0.0000 | 0.0423 | 15.0531 | 15.2345 | 15.028–22.545 |
| Windowjoin 0.4.0 | 0.0012 | 1.8760 | 0.0004 | 0.1312 | 2.0093 | 1.589–2.342 |

## 65,536 signed codes · 1M rows · uniform · 1,000,000 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.5.0 | 0.0018 | 1.4585 | 0.0004 | 7.9486 | 9.4519 | 9.251–9.860 |
| pandas 3.1.2 | 0.3575 | 0.0000 | 0.0983 | 59.3202 | 59.7719 | 57.068–68.532 |
| Polars 2.2.0 | 0.1410 | 0.0000 | 0.0406 | 74.4568 | 74.6363 | 65.289–81.734 |
| Windowjoin 0.4.0 | 0.0014 | 1.5379 | 0.0003 | 7.8131 | 9.3426 | 9.129–9.522 |

## 65,536 signed codes · 10M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.5.0 | 0.0026 | 12.0011 | 0.0005 | 0.2148 | 12.2189 | 12.051–12.402 |
| pandas 3.1.2 | 0.3372 | 0.0000 | 0.0816 | 79.4337 | 79.8526 | 78.557–83.036 |
| Polars 2.2.0 | 0.1461 | 0.0000 | 0.0306 | 85.8520 | 86.0286 | 67.467–92.843 |
| Windowjoin 0.4.0 | 0.0023 | 12.4004 | 0.0006 | 0.2120 | 12.6231 | 12.540–13.125 |

## Wide signed codes · 1M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.5.0 | 0.0013 | 1.2377 | 0.0003 | 0.2111 | 1.4790 | 1.435–2.024 |
| pandas 3.1.2 | 0.3817 | 0.0000 | 0.1175 | 10.6753 | 11.1722 | 10.791–15.789 |
| Polars 2.2.0 | 0.1636 | 0.0000 | 0.0410 | 9.0607 | 9.2698 | 8.937–13.493 |
| Windowjoin 0.4.0 | 0.0013 | 1.3657 | 0.0003 | 0.1554 | 1.5117 | 1.445–1.896 |

## Wide signed codes · 1M rows · uniform · 1,000,000 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.5.0 | 0.0017 | 1.2898 | 0.0003 | 6.1764 | 7.4679 | 7.457–7.569 |
| pandas 3.1.2 | 0.3516 | 0.0000 | 0.0978 | 30.3962 | 30.8403 | 30.586–33.158 |
| Polars 2.2.0 | 0.1410 | 0.0000 | 0.0399 | 24.5131 | 24.6997 | 23.855–28.643 |
| Windowjoin 0.4.0 | 0.0023 | 1.4065 | 0.0004 | 6.4691 | 7.9481 | 7.835–8.024 |

## Wide signed codes · 1M rows · skew · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.5.0 | 0.0009 | 2.7104 | 0.0003 | 0.2130 | 2.9294 | 2.921–3.306 |
| pandas 3.1.2 | 0.1907 | 0.0000 | 0.0781 | 8.1046 | 8.4038 | 7.500–8.854 |
| Polars 2.2.0 | 0.0923 | 0.0000 | 0.0313 | 16.8139 | 16.9312 | 14.795–19.219 |
| Windowjoin 0.4.0 | 0.0009 | 2.7211 | 0.0003 | 0.2156 | 2.9371 | 2.932–3.156 |

## Wide signed codes · 1M rows · skew · 1,000,000 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.5.0 | 0.0011 | 3.3708 | 0.0004 | 16.7533 | 20.0018 | 19.925–20.193 |
| pandas 3.1.2 | 0.2504 | 0.0000 | 0.1030 | 31.2036 | 31.5295 | 31.016–33.933 |
| Polars 2.2.0 | 0.1205 | 0.0000 | 0.0324 | 29.3947 | 29.5821 | 26.756–30.506 |
| Windowjoin 0.4.0 | 0.0012 | 3.1661 | 0.0004 | 16.5198 | 19.6502 | 19.540–19.960 |

## Wide signed codes · 10M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.5.0 | 0.0020 | 11.9597 | 0.0006 | 0.4147 | 12.3712 | 12.342–12.563 |
| pandas 3.1.2 | 0.3818 | 0.0000 | 0.0902 | 44.8988 | 45.4403 | 44.706–46.480 |
| Polars 2.2.0 | 0.1483 | 0.0000 | 0.0315 | 72.5018 | 72.6815 | 66.284–101.615 |
| Windowjoin 0.4.0 | 0.0018 | 12.0954 | 0.0005 | 0.4198 | 12.5646 | 12.198–14.704 |

## Wide signed codes · 10M rows · skew · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.5.0 | 0.0010 | 22.9456 | 0.0006 | 0.7280 | 23.6755 | 23.553–23.887 |
| pandas 3.1.2 | 0.2236 | 0.0000 | 0.0660 | 33.4674 | 33.8169 | 33.380–34.581 |
| Polars 2.2.0 | 0.0978 | 0.0000 | 0.0279 | 66.2252 | 66.3461 | 62.512–81.661 |
| Windowjoin 0.4.0 | 0.0005 | 24.9418 | 0.0004 | 0.7600 | 25.7100 | 25.612–25.882 |

## Compact codes · 1M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.5.0 | 0.0011 | 1.2343 | 0.0002 | 0.1400 | 1.4387 | 1.283–2.034 |
| pandas 3.1.2 | 0.3510 | 0.0000 | 0.1009 | 12.3327 | 12.8029 | 11.494–13.390 |
| Polars 2.2.0 | 0.1414 | 0.0000 | 0.0397 | 9.7285 | 9.9060 | 8.413–11.903 |
| DuckDB 2.0.1 | 0.8961 | 0.0000 | 0.4210 | 65.5476 | 66.9332 | 64.774–67.594 |
| Iceblood 0.2.2 | 46.0021 | 0.0000 | 1.3898 | 27.5109 | 75.3643 | 73.476–76.763 |
| Windowjoin 0.4.0 | 0.0005 | 1.2320 | 0.0002 | 0.1225 | 1.3484 | 1.333–1.723 |

## Compact codes · 1M rows · uniform · 1,000,000 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.5.0 | 0.0019 | 1.9005 | 0.0005 | 5.8470 | 7.7409 | 7.108–7.782 |
| pandas 3.1.2 | 0.3597 | 0.0000 | 0.1011 | 31.3536 | 31.8107 | 31.720–39.433 |
| Polars 2.2.0 | 0.1385 | 0.0000 | 0.0415 | 23.7741 | 23.9485 | 22.332–30.705 |
| DuckDB 2.0.1 | 0.9937 | 0.0000 | 0.4133 | 178.5198 | 179.9347 | 173.844–180.578 |
| Iceblood 0.2.2 | 46.1455 | 0.0000 | 52.6439 | 63.1508 | 161.4067 | 160.810–164.422 |
| Windowjoin 0.4.0 | 0.0021 | 1.7820 | 0.0004 | 5.9413 | 7.6964 | 7.485–8.195 |

## Compact codes · 1M rows · skew · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.5.0 | 0.0009 | 2.4506 | 0.0003 | 0.2218 | 2.6701 | 2.639–3.140 |
| pandas 3.1.2 | 0.2035 | 0.0000 | 0.0810 | 8.7404 | 9.0364 | 8.647–10.302 |
| Polars 2.2.0 | 0.1018 | 0.0000 | 0.0318 | 17.2798 | 17.4036 | 13.112–18.708 |
| DuckDB 2.0.1 | 0.8012 | 0.0000 | 0.3968 | 55.0838 | 56.2997 | 55.881–58.330 |
| Iceblood 0.2.2 | 54.0648 | 0.0000 | 1.1667 | 35.2779 | 90.5222 | 89.142–90.869 |
| Windowjoin 0.4.0 | 0.0010 | 2.6338 | 0.0003 | 0.2246 | 2.8618 | 2.789–4.159 |

## Compact codes · 1M rows · skew · 1,000,000 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.5.0 | 0.0009 | 3.4741 | 0.0004 | 15.3411 | 18.8253 | 18.767–19.188 |
| pandas 3.1.2 | 0.2333 | 0.0000 | 0.0768 | 30.0837 | 30.3966 | 30.014–33.274 |
| Polars 2.2.0 | 0.1122 | 0.0000 | 0.0325 | 27.8781 | 28.0385 | 25.906–31.568 |
| DuckDB 2.0.1 | 0.9078 | 0.0000 | 0.4063 | 147.7071 | 149.0212 | 147.013–153.474 |
| Iceblood 0.2.2 | 52.1760 | 0.0000 | 53.8847 | 85.8718 | 193.7259 | 188.035–195.260 |
| Windowjoin 0.4.0 | 0.0009 | 3.6742 | 0.0003 | 15.3347 | 18.9892 | 18.920–19.448 |

## Compact codes · 10M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.5.0 | 0.0019 | 11.7481 | 0.0006 | 0.4107 | 12.1720 | 11.934–12.370 |
| pandas 3.1.2 | 0.3704 | 0.0000 | 0.0908 | 37.5559 | 38.0805 | 35.884–44.992 |
| Polars 2.2.0 | 0.1486 | 0.0000 | 0.0310 | 86.3262 | 86.5035 | 81.477–94.872 |
| DuckDB 2.0.1 | 1.3118 | 0.0000 | 0.8097 | 423.1165 | 424.8879 | 413.068–434.280 |
| Iceblood 0.2.2 | 331.1446 | 0.0000 | 2.0903 | 238.5370 | 571.0182 | 555.961–634.913 |
| Windowjoin 0.4.0 | 0.0021 | 11.4399 | 0.0004 | 0.3954 | 11.8320 | 11.793–12.600 |

## Compact codes · 10M rows · skew · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.5.0 | 0.0009 | 22.9817 | 0.0004 | 0.7881 | 23.7831 | 23.521–23.977 |
| pandas 3.1.2 | 0.3025 | 0.0000 | 0.0696 | 37.3884 | 37.8062 | 34.048–37.961 |
| Polars 2.2.0 | 0.1161 | 0.0000 | 0.0305 | 69.3274 | 69.4740 | 68.827–89.540 |
| DuckDB 2.0.1 | 0.9387 | 0.0000 | 0.6762 | 474.4720 | 476.0238 | 459.914–495.922 |
| Iceblood 0.2.2 | 308.1177 | 0.0000 | 1.4007 | 191.0799 | 499.6614 | 493.834–509.357 |
| Windowjoin 0.4.0 | 0.0016 | 23.4625 | 0.0004 | 0.7300 | 24.2357 | 23.859–24.745 |
