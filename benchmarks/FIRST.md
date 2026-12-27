# First call on a newly built snapshot

Five trials per cell in milliseconds. Median totals include conversion, construction and the first query. Phase medians need not add to the median total. See [methods](README.md) and [raw samples](first/).

## Irregular int64 codes · 1M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.4.0 | 0.0008 | 1.2184 | 0.0003 | 0.1340 | 1.3541 | 1.340–1.852 |
| pandas 3.1.2 | 0.2032 | 0.0000 | 0.0794 | 8.0352 | 8.3269 | 7.714–9.584 |
| Polars 2.2.0 | 0.0848 | 0.0000 | 0.0312 | 9.4302 | 9.5546 | 6.955–9.715 |
| Windowjoin 0.3.0 | 0.0009 | 4.8319 | 0.0003 | 0.1286 | 4.9591 | 4.890–5.540 |

## Irregular int64 codes · 1M rows · uniform · 1,000,000 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.4.0 | 0.0010 | 1.5116 | 0.0003 | 11.4831 | 13.1964 | 12.807–13.310 |
| pandas 3.1.2 | 0.1955 | 0.0000 | 0.0756 | 28.8842 | 29.1540 | 28.829–32.048 |
| Polars 2.2.0 | 0.0884 | 0.0000 | 0.0319 | 27.4539 | 27.5898 | 24.496–29.454 |
| Windowjoin 0.3.0 | 0.0010 | 4.4526 | 0.0003 | 17.7771 | 22.2399 | 22.139–22.382 |

## Irregular int64 codes · 1M rows · skew · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.4.0 | 0.0006 | 3.4512 | 0.0002 | 0.2446 | 3.6970 | 3.670–4.593 |
| pandas 3.1.2 | 0.3486 | 0.0000 | 0.0995 | 9.2490 | 9.6972 | 9.269–12.993 |
| Polars 2.2.0 | 0.1092 | 0.0000 | 0.0404 | 12.7757 | 12.9494 | 12.182–14.977 |
| Windowjoin 0.3.0 | 0.0004 | 3.1700 | 0.0003 | 0.2152 | 3.3862 | 3.285–4.324 |

## Irregular int64 codes · 1M rows · skew · 1,000,000 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.4.0 | 0.0014 | 3.5521 | 0.0004 | 16.2259 | 19.7937 | 19.675–19.970 |
| pandas 3.1.2 | 0.3181 | 0.0000 | 0.0980 | 30.2279 | 30.6434 | 30.481–36.791 |
| Polars 2.2.0 | 0.1292 | 0.0000 | 0.0403 | 22.5922 | 22.7676 | 21.270–24.949 |
| Windowjoin 0.3.0 | 0.0017 | 3.2615 | 0.0004 | 15.1044 | 18.3924 | 18.206–18.487 |

## Irregular int64 codes · 10M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.4.0 | 0.0016 | 11.6384 | 0.0005 | 0.4400 | 12.0804 | 11.999–12.474 |
| pandas 3.1.2 | 0.2886 | 0.0000 | 0.0745 | 46.0820 | 46.4192 | 41.878–47.613 |
| Polars 2.2.0 | 0.1250 | 0.0000 | 0.0309 | 67.8917 | 68.0491 | 65.898–92.398 |
| Windowjoin 0.3.0 | 0.0005 | 38.4314 | 0.0007 | 0.4098 | 38.8476 | 38.674–39.368 |

## Irregular int64 codes · 10M rows · skew · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.4.0 | 0.0013 | 35.8940 | 0.0006 | 0.6363 | 36.5324 | 36.182–37.214 |
| pandas 3.1.2 | 0.3326 | 0.0000 | 0.0776 | 44.8476 | 45.2708 | 44.747–45.747 |
| Polars 2.2.0 | 0.1305 | 0.0000 | 0.0340 | 149.8870 | 150.0479 | 142.007–155.410 |
| Windowjoin 0.3.0 | 0.0013 | 37.2587 | 0.0015 | 0.6626 | 37.8948 | 37.477–38.357 |

## 65,536 signed codes · 1M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.4.0 | 0.0008 | 1.7671 | 0.0003 | 0.0681 | 1.8364 | 1.791–2.335 |
| pandas 3.1.2 | 0.1894 | 0.0000 | 0.0826 | 21.7820 | 22.0458 | 19.615–27.716 |
| Polars 2.2.0 | 0.0909 | 0.0000 | 0.0321 | 15.3056 | 15.4192 | 15.198–19.127 |
| Windowjoin 0.3.0 | 0.0009 | 53.8792 | 0.0003 | 0.2702 | 54.1503 | 53.672–56.047 |

## 65,536 signed codes · 1M rows · uniform · 1,000,000 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.4.0 | 0.0009 | 1.9539 | 0.0003 | 10.0649 | 12.0461 | 11.974–12.126 |
| pandas 3.1.2 | 0.2417 | 0.0000 | 0.0779 | 57.3264 | 57.6798 | 56.046–58.194 |
| Polars 2.2.0 | 0.1125 | 0.0000 | 0.0324 | 50.6602 | 50.8142 | 50.436–58.712 |
| Windowjoin 0.3.0 | 0.0014 | 58.4275 | 0.0005 | 206.9649 | 265.3593 | 263.314–270.617 |

## 65,536 signed codes · 10M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.4.0 | 0.0016 | 12.4509 | 0.0004 | 0.2054 | 12.6647 | 12.420–12.826 |
| pandas 3.1.2 | 0.2658 | 0.0000 | 0.0724 | 78.5519 | 78.8679 | 77.690–79.973 |
| Polars 2.2.0 | 0.1041 | 0.0000 | 0.0306 | 66.7335 | 66.8642 | 64.041–96.803 |
| Windowjoin 0.3.0 | 0.0016 | 558.1836 | 0.0009 | 0.6545 | 558.8450 | 555.836–595.642 |

## 65,536 irregular codes, shuffled visits · 1M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.4.0 | 0.0009 | 17.5032 | 0.0003 | 0.1378 | 17.6461 | 17.600–19.052 |
| pandas 3.1.2 | 0.1957 | 0.0000 | 0.0799 | 22.5285 | 22.8437 | 20.330–27.365 |
| Polars 2.2.0 | 0.0893 | 0.0000 | 0.0312 | 14.6165 | 14.7317 | 14.450–18.581 |
| Windowjoin 0.3.0 | 0.0009 | 101.6938 | 0.0005 | 0.3107 | 101.9940 | 98.856–108.723 |

## 65,536 irregular codes, shuffled visits · 1M rows · uniform · 1,000,000 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.4.0 | 0.0010 | 17.7684 | 0.0003 | 38.6593 | 56.4480 | 56.307–56.470 |
| pandas 3.1.2 | 0.2069 | 0.0000 | 0.0751 | 57.0469 | 57.3281 | 55.866–62.950 |
| Polars 2.2.0 | 0.1066 | 0.0000 | 0.0320 | 53.2756 | 53.4309 | 48.285–56.297 |
| Windowjoin 0.3.0 | 0.0013 | 104.7976 | 0.0005 | 205.9197 | 310.7194 | 304.340–312.195 |

## 65,536 irregular codes, shuffled visits · 10M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.4.0 | 0.0014 | 135.8031 | 0.0005 | 0.3334 | 136.1191 | 133.613–137.415 |
| pandas 3.1.2 | 0.3281 | 0.0000 | 0.0817 | 85.5010 | 85.8983 | 83.467–95.694 |
| Polars 2.2.0 | 0.1349 | 0.0000 | 0.0311 | 81.7262 | 81.8923 | 79.609–115.642 |
| Windowjoin 0.3.0 | 0.0006 | 1308.1386 | 0.0007 | 0.6894 | 1308.8372 | 1294.385–1381.619 |

## Wide signed codes · 1M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.4.0 | 0.0010 | 1.4989 | 0.0004 | 0.1224 | 1.6294 | 1.327–1.724 |
| pandas 3.1.2 | 0.2282 | 0.0000 | 0.0899 | 8.3302 | 8.5784 | 8.260–9.739 |
| Polars 2.2.0 | 0.0887 | 0.0000 | 0.0320 | 7.9474 | 8.0657 | 7.030–11.296 |
| Windowjoin 0.3.0 | 0.0010 | 3.4140 | 0.0004 | 0.1365 | 3.5367 | 3.450–4.022 |

## Wide signed codes · 1M rows · uniform · 1,000,000 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.4.0 | 0.0010 | 1.2834 | 0.0003 | 5.5551 | 7.0383 | 6.769–9.246 |
| pandas 3.1.2 | 0.1965 | 0.0000 | 0.0730 | 29.2377 | 29.5049 | 29.085–35.221 |
| Polars 2.2.0 | 0.0951 | 0.0000 | 0.0316 | 25.0193 | 25.1375 | 24.841–28.745 |
| Windowjoin 0.3.0 | 0.0009 | 3.4789 | 0.0003 | 16.8788 | 20.2725 | 20.144–20.604 |

## Wide signed codes · 1M rows · skew · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.4.0 | 0.0004 | 3.0110 | 0.0003 | 0.1876 | 3.1992 | 3.177–3.290 |
| pandas 3.1.2 | 0.3606 | 0.0000 | 0.1007 | 9.3535 | 9.7806 | 9.566–10.962 |
| Polars 2.2.0 | 0.1053 | 0.0000 | 0.0390 | 11.6130 | 11.7511 | 10.193–14.130 |
| Windowjoin 0.3.0 | 0.0005 | 3.0661 | 0.0004 | 0.2110 | 3.2765 | 3.255–3.302 |

## Wide signed codes · 1M rows · skew · 1,000,000 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.4.0 | 0.0011 | 3.1459 | 0.0003 | 15.4459 | 18.5857 | 18.503–18.853 |
| pandas 3.1.2 | 0.3157 | 0.0000 | 0.0993 | 29.1346 | 29.5611 | 29.474–36.822 |
| Polars 2.2.0 | 0.1230 | 0.0000 | 0.0388 | 21.9114 | 22.0687 | 21.187–28.606 |
| Windowjoin 0.3.0 | 0.0013 | 3.1786 | 0.0003 | 14.2415 | 17.4674 | 17.358–17.534 |

## Wide signed codes · 10M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.4.0 | 0.0014 | 11.9749 | 0.0005 | 0.4225 | 12.3793 | 12.258–12.487 |
| pandas 3.1.2 | 0.2634 | 0.0000 | 0.0773 | 46.8793 | 47.1971 | 46.743–47.329 |
| Polars 2.2.0 | 0.1324 | 0.0000 | 0.0323 | 69.9499 | 70.0981 | 67.292–89.404 |
| Windowjoin 0.3.0 | 0.0011 | 26.9726 | 0.0008 | 0.4285 | 27.4030 | 26.103–27.732 |

## Wide signed codes · 10M rows · skew · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.4.0 | 0.0011 | 34.0161 | 0.0006 | 0.6437 | 34.6629 | 34.498–34.678 |
| pandas 3.1.2 | 0.3089 | 0.0000 | 0.0847 | 45.0902 | 45.4771 | 45.066–47.188 |
| Polars 2.2.0 | 0.1441 | 0.0000 | 0.0339 | 150.6324 | 150.8084 | 141.788–161.598 |
| Windowjoin 0.3.0 | 0.0011 | 35.2414 | 0.0012 | 0.6677 | 35.9466 | 35.807–36.418 |

## Compact codes · 1M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.4.0 | 0.0008 | 1.2253 | 0.0003 | 0.1074 | 1.3361 | 1.309–1.901 |
| pandas 3.1.2 | 0.1949 | 0.0000 | 0.0794 | 9.5652 | 9.8368 | 8.522–12.075 |
| Polars 2.2.0 | 0.0831 | 0.0000 | 0.0316 | 7.3301 | 7.4416 | 6.642–13.751 |
| DuckDB 2.0.1 | 0.6886 | 0.0000 | 0.3947 | 61.4265 | 62.4586 | 61.760–64.104 |
| Iceblood 0.2.2 | 49.3595 | 0.0000 | 1.0583 | 30.5852 | 80.7944 | 77.297–82.401 |
| Windowjoin 0.3.0 | 0.0010 | 2.7034 | 0.0004 | 0.1255 | 2.8212 | 2.693–3.502 |

## Compact codes · 1M rows · uniform · 1,000,000 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.4.0 | 0.0009 | 1.5824 | 0.0003 | 4.6524 | 6.2959 | 6.074–6.364 |
| pandas 3.1.2 | 0.2081 | 0.0000 | 0.0757 | 30.6478 | 30.9093 | 30.496–34.232 |
| Polars 2.2.0 | 0.0935 | 0.0000 | 0.0310 | 27.3667 | 27.4997 | 26.576–28.936 |
| DuckDB 2.0.1 | 0.8613 | 0.0000 | 0.4048 | 173.1484 | 174.4204 | 172.101–181.170 |
| Iceblood 0.2.2 | 51.4672 | 0.0000 | 52.1759 | 75.6587 | 178.6616 | 177.016–181.580 |
| Windowjoin 0.3.0 | 0.0009 | 2.8506 | 0.0004 | 16.1003 | 19.0089 | 18.925–19.277 |

## Compact codes · 1M rows · skew · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.4.0 | 0.0007 | 2.5983 | 0.0002 | 0.1939 | 2.7873 | 2.696–3.918 |
| pandas 3.1.2 | 0.3279 | 0.0000 | 0.0963 | 10.0694 | 10.4932 | 10.031–15.859 |
| Polars 2.2.0 | 0.1218 | 0.0000 | 0.0395 | 10.2725 | 10.4362 | 9.762–16.323 |
| DuckDB 2.0.1 | 0.8597 | 0.0000 | 0.4218 | 56.4402 | 57.6782 | 56.614–60.818 |
| Iceblood 0.2.2 | 45.4266 | 0.0000 | 1.2572 | 28.1280 | 74.6949 | 74.418–75.147 |
| Windowjoin 0.3.0 | 0.0007 | 2.4482 | 0.0003 | 0.2075 | 2.6479 | 2.615–3.425 |

## Compact codes · 1M rows · skew · 1,000,000 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.4.0 | 0.0014 | 2.6558 | 0.0003 | 14.6535 | 17.2684 | 17.241–17.399 |
| pandas 3.1.2 | 0.3301 | 0.0000 | 0.0980 | 30.5454 | 30.9569 | 30.734–32.798 |
| Polars 2.2.0 | 0.1301 | 0.0000 | 0.0405 | 24.5752 | 24.7433 | 22.080–25.972 |
| DuckDB 2.0.1 | 0.9530 | 0.0000 | 0.4528 | 147.2989 | 148.7231 | 147.158–150.758 |
| Iceblood 0.2.2 | 45.9064 | 0.0000 | 49.4087 | 70.5904 | 165.2712 | 164.410–171.329 |
| Windowjoin 0.3.0 | 0.0013 | 2.5689 | 0.0003 | 13.7521 | 16.2936 | 16.179–16.402 |

## Compact codes · 10M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.4.0 | 0.0016 | 12.4056 | 0.0006 | 0.4005 | 12.9747 | 12.515–13.309 |
| pandas 3.1.2 | 0.3168 | 0.0000 | 0.0796 | 43.2435 | 43.8899 | 41.561–53.164 |
| Polars 2.2.0 | 0.1356 | 0.0000 | 0.0330 | 70.9048 | 71.0738 | 68.565–88.504 |
| DuckDB 2.0.1 | 1.0444 | 0.0000 | 0.6266 | 418.1922 | 419.6727 | 416.296–426.680 |
| Iceblood 0.2.2 | 328.5188 | 0.0000 | 1.7848 | 233.1342 | 563.6386 | 556.714–570.494 |
| Windowjoin 0.3.0 | 0.0005 | 17.4727 | 0.0008 | 0.3768 | 17.8509 | 16.880–18.347 |

## Compact codes · 10M rows · skew · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.4.0 | 0.0012 | 40.3460 | 0.0008 | 0.7576 | 41.1058 | 40.225–41.969 |
| pandas 3.1.2 | 0.3227 | 0.0000 | 0.0779 | 47.2256 | 47.6355 | 44.995–78.031 |
| Polars 2.2.0 | 0.1548 | 0.0000 | 0.0319 | 155.6982 | 155.8899 | 139.296–187.473 |
| DuckDB 2.0.1 | 0.9374 | 0.0000 | 0.4278 | 625.4179 | 626.8025 | 612.765–678.502 |
| Iceblood 0.2.2 | 533.6536 | 0.0000 | 1.4703 | 343.2530 | 881.4110 | 870.166–937.780 |
| Windowjoin 0.3.0 | 0.0013 | 39.9400 | 0.0013 | 0.7939 | 40.7254 | 40.661–40.926 |
