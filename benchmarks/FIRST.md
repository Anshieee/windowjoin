# First call on a newly built snapshot

Five trials per cell in milliseconds. Median totals include conversion, construction and the first query. Phase medians need not add to the median total. See [methods](README.md) and [raw samples](first/).

## 65,536 irregular codes, sampling with replacement · 1M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.6.0 | 0.0010 | 11.4155 | 0.0004 | 0.1922 | 11.6186 | 10.207–13.624 |
| pandas 3.1.2 | 0.2246 | 0.0000 | 0.0852 | 28.1571 | 28.4716 | 25.206–35.080 |
| Polars 2.2.0 | 0.1026 | 0.0000 | 0.0349 | 16.4379 | 16.5664 | 16.175–22.316 |
| Windowjoin 0.5.0 | 0.0010 | 23.2853 | 0.0004 | 0.1717 | 23.4504 | 23.334–25.909 |

## 65,536 irregular codes, sampling with replacement · 1M rows · uniform · 1,000,000 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.6.0 | 0.0011 | 10.2345 | 0.0004 | 15.0844 | 25.3165 | 24.956–25.398 |
| pandas 3.1.2 | 0.2565 | 0.0000 | 0.0837 | 67.9564 | 68.3324 | 66.823–69.156 |
| Polars 2.2.0 | 0.1255 | 0.0000 | 0.0379 | 61.0707 | 61.2567 | 58.353–72.478 |
| Windowjoin 0.5.0 | 0.0012 | 23.5558 | 0.0004 | 45.1170 | 68.7163 | 68.477–69.343 |

## 65,536 irregular codes, sampling with replacement · 10M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.6.0 | 0.0007 | 52.0823 | 0.0005 | 0.5931 | 52.6599 | 51.179–55.490 |
| pandas 3.1.2 | 0.2773 | 0.0000 | 0.0975 | 105.4978 | 105.9496 | 103.623–108.884 |
| Polars 2.2.0 | 0.1141 | 0.0000 | 0.0397 | 106.2295 | 106.3752 | 101.884–128.194 |
| Windowjoin 0.5.0 | 0.0013 | 197.5989 | 0.0007 | 0.4905 | 198.0927 | 192.771–200.351 |

## 65,536 possible irregular codes, random from row zero · 1M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.6.0 | 0.0010 | 12.9179 | 0.0004 | 0.1684 | 13.0818 | 12.931–14.451 |
| pandas 3.1.2 | 0.2010 | 0.0000 | 0.0832 | 24.6935 | 25.0168 | 22.533–33.599 |
| Polars 2.2.0 | 0.0971 | 0.0000 | 0.0346 | 16.3641 | 16.4923 | 15.572–25.612 |
| Windowjoin 0.5.0 | 0.0009 | 20.7819 | 0.0004 | 0.1567 | 21.0239 | 20.827–23.610 |

## 65,536 possible irregular codes, random from row zero · 1M rows · uniform · 1,000,000 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.6.0 | 0.0011 | 13.0743 | 0.0004 | 15.1640 | 28.2529 | 28.068–30.402 |
| pandas 3.1.2 | 0.2991 | 0.0000 | 0.0852 | 70.7126 | 71.1079 | 69.511–72.257 |
| Polars 2.2.0 | 0.1364 | 0.0000 | 0.0355 | 61.4869 | 61.6602 | 60.942–72.284 |
| Windowjoin 0.5.0 | 0.0012 | 21.3811 | 0.0003 | 43.8611 | 65.2437 | 64.614–65.817 |

## 65,536 possible irregular codes, random from row zero · 10M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.6.0 | 0.0011 | 54.1746 | 0.0006 | 0.6037 | 54.7766 | 54.476–57.073 |
| pandas 3.1.2 | 0.3562 | 0.0000 | 0.0978 | 109.0114 | 109.4388 | 107.880–116.068 |
| Polars 2.2.0 | 0.1612 | 0.0000 | 0.0501 | 121.1969 | 121.3567 | 106.403–136.208 |
| Windowjoin 0.5.0 | 0.0010 | 190.9177 | 0.0006 | 0.4459 | 191.3262 | 189.806–202.181 |

## 65,536 irregular codes, shuffled visits · 1M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.6.0 | 0.0010 | 7.6111 | 0.0003 | 0.0544 | 7.6668 | 7.611–8.400 |
| pandas 3.1.2 | 0.2116 | 0.0000 | 0.0871 | 25.4792 | 25.7711 | 23.255–36.657 |
| Polars 2.2.0 | 0.1018 | 0.0000 | 0.0351 | 16.6795 | 16.8163 | 16.513–22.126 |
| Windowjoin 0.5.0 | 0.0009 | 7.8048 | 0.0003 | 0.0543 | 7.8589 | 7.769–8.294 |

## 65,536 irregular codes, shuffled visits · 1M rows · uniform · 1,000,000 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.6.0 | 0.0011 | 7.0187 | 0.0003 | 13.8761 | 20.8959 | 20.647–20.957 |
| pandas 3.1.2 | 0.2492 | 0.0000 | 0.0874 | 69.7370 | 70.0825 | 69.044–70.590 |
| Polars 2.2.0 | 0.1285 | 0.0000 | 0.0364 | 64.3401 | 64.4969 | 56.122–68.476 |
| Windowjoin 0.5.0 | 0.0014 | 7.6358 | 0.0003 | 14.3798 | 21.9824 | 21.896–22.191 |

## 65,536 irregular codes, shuffled visits · 10M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.6.0 | 0.0009 | 62.8575 | 0.0005 | 0.1164 | 62.9910 | 62.811–63.559 |
| pandas 3.1.2 | 0.2805 | 0.0000 | 0.0957 | 106.5809 | 106.9643 | 104.555–109.117 |
| Polars 2.2.0 | 0.1163 | 0.0000 | 0.0387 | 106.0243 | 106.1783 | 103.369–131.713 |
| Windowjoin 0.5.0 | 0.0008 | 63.6643 | 0.0005 | 0.1229 | 63.7903 | 62.674–64.646 |

## Irregular int64 codes · 1M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.6.0 | 0.0009 | 1.3096 | 0.0003 | 0.1352 | 1.4438 | 1.372–2.224 |
| pandas 3.1.2 | 0.2522 | 0.0000 | 0.1161 | 9.8477 | 10.1288 | 9.273–12.688 |
| Polars 2.2.0 | 0.0966 | 0.0000 | 0.0336 | 8.0990 | 8.2298 | 7.527–11.062 |
| Windowjoin 0.5.0 | 0.0010 | 1.2804 | 0.0003 | 0.1307 | 1.4344 | 1.354–2.137 |

## Irregular int64 codes · 1M rows · uniform · 1,000,000 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.6.0 | 0.0011 | 1.6659 | 0.0003 | 13.7237 | 15.3752 | 15.302–15.395 |
| pandas 3.1.2 | 0.2579 | 0.0000 | 0.0823 | 33.8428 | 34.1891 | 33.312–42.119 |
| Polars 2.2.0 | 0.1055 | 0.0000 | 0.0360 | 29.0337 | 29.2092 | 27.246–32.283 |
| Windowjoin 0.5.0 | 0.0012 | 1.6200 | 0.0004 | 12.2126 | 13.8559 | 13.799–13.920 |

## Irregular int64 codes · 1M rows · skew · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.6.0 | 0.0007 | 5.1047 | 0.0003 | 0.2704 | 5.3525 | 5.253–5.962 |
| pandas 3.1.2 | 0.3768 | 0.0000 | 0.1647 | 13.5491 | 14.0840 | 12.842–17.975 |
| Polars 2.2.0 | 0.1407 | 0.0000 | 0.0576 | 15.9962 | 16.1945 | 14.068–18.966 |
| Windowjoin 0.5.0 | 0.0010 | 5.0799 | 0.0003 | 0.3183 | 5.4594 | 5.191–6.394 |

## Irregular int64 codes · 1M rows · skew · 1,000,000 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.6.0 | 0.0018 | 5.2093 | 0.0006 | 19.3602 | 24.5539 | 24.304–24.722 |
| pandas 3.1.2 | 0.3430 | 0.0000 | 0.1437 | 39.0215 | 39.5081 | 38.667–47.999 |
| Polars 2.2.0 | 0.1616 | 0.0000 | 0.0581 | 30.5451 | 30.8012 | 27.731–33.796 |
| Windowjoin 0.5.0 | 0.0020 | 5.1685 | 0.0005 | 19.6529 | 24.8688 | 24.636–25.282 |

## Irregular int64 codes · 10M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.6.0 | 0.0008 | 11.7276 | 0.0007 | 0.4545 | 12.1760 | 12.083–12.253 |
| pandas 3.1.2 | 0.2754 | 0.0000 | 0.1025 | 56.8764 | 57.2011 | 55.817–57.567 |
| Polars 2.2.0 | 0.1358 | 0.0000 | 0.0421 | 99.4625 | 99.6487 | 93.089–112.304 |
| Windowjoin 0.5.0 | 0.0014 | 12.0495 | 0.0004 | 0.5409 | 12.5913 | 12.556–12.666 |

## Irregular int64 codes · 10M rows · skew · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.6.0 | 0.0013 | 36.8215 | 0.0008 | 0.6704 | 37.4961 | 37.268–37.586 |
| pandas 3.1.2 | 0.2987 | 0.0000 | 0.0798 | 46.5900 | 46.9859 | 46.126–47.112 |
| Polars 2.2.0 | 0.1353 | 0.0000 | 0.0336 | 131.6542 | 131.8041 | 125.155–155.983 |
| Windowjoin 0.5.0 | 0.0013 | 36.3390 | 0.0008 | 0.6298 | 36.9517 | 36.919–37.306 |

## 65,536 signed codes · 1M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.6.0 | 0.0011 | 1.7466 | 0.0003 | 0.0856 | 1.8459 | 1.809–2.692 |
| pandas 3.1.2 | 0.2302 | 0.0000 | 0.1149 | 28.0980 | 28.3986 | 26.300–36.192 |
| Polars 2.2.0 | 0.0960 | 0.0000 | 0.0349 | 16.6263 | 16.7568 | 16.110–22.142 |
| Windowjoin 0.5.0 | 0.0010 | 1.7667 | 0.0003 | 0.0873 | 1.8773 | 1.825–2.604 |

## 65,536 signed codes · 1M rows · uniform · 1,000,000 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.6.0 | 0.0010 | 2.0547 | 0.0003 | 8.9777 | 11.0438 | 10.830–11.125 |
| pandas 3.1.2 | 0.2478 | 0.0000 | 0.0837 | 58.4116 | 58.7431 | 58.519–61.270 |
| Polars 2.2.0 | 0.1355 | 0.0000 | 0.0368 | 60.4268 | 60.5978 | 57.465–63.941 |
| Windowjoin 0.5.0 | 0.0010 | 2.1566 | 0.0004 | 11.1200 | 13.2315 | 13.092–13.329 |

## 65,536 signed codes · 10M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.6.0 | 0.0007 | 11.4733 | 0.0008 | 0.2068 | 11.6735 | 11.633–11.775 |
| pandas 3.1.2 | 0.3295 | 0.0000 | 0.0959 | 105.8797 | 106.3212 | 102.495–113.488 |
| Polars 2.2.0 | 0.1178 | 0.0000 | 0.0403 | 90.9202 | 91.0770 | 84.440–116.067 |
| Windowjoin 0.5.0 | 0.0009 | 12.3187 | 0.0006 | 0.2256 | 12.5561 | 12.442–12.976 |

## Wide signed codes · 1M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.6.0 | 0.0008 | 1.3190 | 0.0003 | 0.1129 | 1.4322 | 1.376–2.013 |
| pandas 3.1.2 | 0.2133 | 0.0000 | 0.0847 | 9.6209 | 9.8966 | 9.326–11.794 |
| Polars 2.2.0 | 0.0963 | 0.0000 | 0.0343 | 8.6487 | 8.7749 | 7.730–11.598 |
| Windowjoin 0.5.0 | 0.0009 | 1.3100 | 0.0003 | 0.1413 | 1.4658 | 1.352–2.698 |

## Wide signed codes · 1M rows · uniform · 1,000,000 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.6.0 | 0.0011 | 1.5553 | 0.0003 | 6.9455 | 8.5212 | 8.362–8.656 |
| pandas 3.1.2 | 0.2298 | 0.0000 | 0.0828 | 33.4409 | 33.7310 | 33.150–37.380 |
| Polars 2.2.0 | 0.1057 | 0.0000 | 0.0348 | 28.7705 | 28.9092 | 27.240–32.358 |
| Windowjoin 0.5.0 | 0.0011 | 1.6416 | 0.0003 | 6.0655 | 7.6945 | 7.538–7.989 |

## Wide signed codes · 1M rows · skew · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.6.0 | 0.0008 | 4.2245 | 0.0003 | 0.2496 | 4.5111 | 4.381–4.618 |
| pandas 3.1.2 | 0.3535 | 0.0000 | 0.1702 | 12.4233 | 12.9471 | 12.631–17.199 |
| Polars 2.2.0 | 0.1289 | 0.0000 | 0.0558 | 18.1646 | 18.3474 | 15.258–20.228 |
| Windowjoin 0.5.0 | 0.0006 | 4.3846 | 0.0003 | 0.2502 | 4.6343 | 4.608–4.750 |

## Wide signed codes · 1M rows · skew · 1,000,000 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.6.0 | 0.0012 | 4.5118 | 0.0004 | 18.5865 | 23.0592 | 22.788–23.923 |
| pandas 3.1.2 | 0.3684 | 0.0000 | 0.1451 | 36.4961 | 36.9834 | 36.639–47.624 |
| Polars 2.2.0 | 0.1487 | 0.0000 | 0.0587 | 32.1156 | 32.3294 | 29.310–35.405 |
| Windowjoin 0.5.0 | 0.0015 | 4.5891 | 0.0003 | 18.8735 | 23.5242 | 23.172–23.607 |

## Wide signed codes · 10M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.6.0 | 0.0016 | 12.2317 | 0.0007 | 0.4579 | 12.6921 | 11.906–13.115 |
| pandas 3.1.2 | 0.3372 | 0.0000 | 0.0961 | 57.1894 | 57.6228 | 56.652–58.176 |
| Polars 2.2.0 | 0.1442 | 0.0000 | 0.0428 | 91.5793 | 91.7476 | 85.870–106.143 |
| Windowjoin 0.5.0 | 0.0020 | 11.8157 | 0.0006 | 0.5170 | 12.3250 | 12.079–12.572 |

## Wide signed codes · 10M rows · skew · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.6.0 | 0.0011 | 33.3440 | 0.0007 | 0.6191 | 33.9191 | 33.669–34.222 |
| pandas 3.1.2 | 0.2882 | 0.0000 | 0.0770 | 45.5362 | 45.9010 | 44.929–47.542 |
| Polars 2.2.0 | 0.1356 | 0.0000 | 0.0326 | 144.5921 | 144.7602 | 137.387–156.583 |
| Windowjoin 0.5.0 | 0.0012 | 34.4555 | 0.0008 | 0.6541 | 35.1117 | 34.695–35.224 |

## Compact codes · 1M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.6.0 | 0.0010 | 1.3230 | 0.0003 | 0.1149 | 1.4541 | 1.365–2.533 |
| pandas 3.1.2 | 0.2053 | 0.0000 | 0.0853 | 9.9526 | 10.2535 | 9.630–11.567 |
| Polars 2.2.0 | 0.0902 | 0.0000 | 0.0340 | 8.2844 | 8.4488 | 7.324–10.285 |
| DuckDB 2.0.1 | 0.9890 | 0.0000 | 0.5002 | 70.7366 | 72.1464 | 68.961–75.135 |
| Iceblood 0.2.2 | 57.6090 | 0.0000 | 1.3733 | 34.5540 | 93.5712 | 91.595–95.731 |
| Windowjoin 0.5.0 | 0.0011 | 1.3703 | 0.0002 | 0.1311 | 1.4757 | 1.446–3.204 |

## Compact codes · 1M rows · uniform · 1,000,000 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.6.0 | 0.0010 | 1.8539 | 0.0003 | 6.7508 | 8.6608 | 8.352–8.988 |
| pandas 3.1.2 | 0.2191 | 0.0000 | 0.0931 | 33.4358 | 33.7347 | 32.651–36.438 |
| Polars 2.2.0 | 0.1065 | 0.0000 | 0.0348 | 27.9284 | 28.0676 | 26.871–30.800 |
| DuckDB 2.0.1 | 0.9841 | 0.0000 | 0.5413 | 199.9411 | 201.4920 | 190.584–205.978 |
| Iceblood 0.2.2 | 58.0666 | 0.0000 | 60.2775 | 84.2972 | 202.3073 | 201.494–206.149 |
| Windowjoin 0.5.0 | 0.0011 | 1.8039 | 0.0003 | 5.4913 | 7.2616 | 7.128–7.632 |

## Compact codes · 1M rows · skew · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.6.0 | 0.0011 | 4.0572 | 0.0004 | 0.2373 | 4.2770 | 3.783–4.607 |
| pandas 3.1.2 | 0.3703 | 0.0000 | 0.1646 | 13.8860 | 14.5104 | 13.563–15.756 |
| Polars 2.2.0 | 0.1313 | 0.0000 | 0.0590 | 16.3431 | 16.5548 | 14.014–21.926 |
| DuckDB 2.0.1 | 1.0517 | 0.0000 | 0.5609 | 70.4074 | 71.8685 | 71.443–82.681 |
| Iceblood 0.2.2 | 59.0830 | 0.0000 | 1.5505 | 40.4939 | 101.1308 | 99.437–102.974 |
| Windowjoin 0.5.0 | 0.0009 | 4.0194 | 0.0003 | 0.2588 | 4.2679 | 4.260–4.471 |

## Compact codes · 1M rows · skew · 1,000,000 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.6.0 | 0.0020 | 4.5383 | 0.0004 | 16.8381 | 21.3299 | 20.634–21.499 |
| pandas 3.1.2 | 0.3551 | 0.0000 | 0.1462 | 37.6694 | 38.1496 | 38.034–40.652 |
| Polars 2.2.0 | 0.1459 | 0.0000 | 0.0585 | 27.8491 | 28.0596 | 27.046–32.824 |
| DuckDB 2.0.1 | 1.0231 | 0.0000 | 0.4904 | 186.2898 | 187.8035 | 184.583–190.434 |
| Iceblood 0.2.2 | 59.0374 | 0.0000 | 62.6400 | 95.5402 | 217.6455 | 215.597–219.264 |
| Windowjoin 0.5.0 | 0.0017 | 4.7574 | 0.0005 | 16.8714 | 21.5595 | 20.983–21.883 |

## Compact codes · 10M rows · uniform · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.6.0 | 0.0010 | 11.6513 | 0.0004 | 0.3991 | 12.0560 | 12.020–12.094 |
| pandas 3.1.2 | 0.3426 | 0.0000 | 0.0974 | 59.0208 | 59.4544 | 59.303–60.385 |
| Polars 2.2.0 | 0.1412 | 0.0000 | 0.0410 | 106.0139 | 106.2172 | 89.803–112.947 |
| DuckDB 2.0.1 | 0.9500 | 0.0000 | 0.5302 | 526.8996 | 528.5086 | 519.961–537.331 |
| Iceblood 0.2.2 | 442.4245 | 0.0000 | 1.5444 | 289.5348 | 731.9014 | 714.814–759.335 |
| Windowjoin 0.5.0 | 0.0015 | 11.6713 | 0.0005 | 0.4826 | 12.1568 | 12.138–12.268 |

## Compact codes · 10M rows · skew · 1,024 probes

| Engine | History conversion | Build | Probe conversion | First query | Total | Total range |
|---|---:|---:|---:|---:|---:|---:|
| Windowjoin 0.6.0 | 0.0012 | 31.2943 | 0.0004 | 0.5060 | 31.7540 | 30.892–32.396 |
| pandas 3.1.2 | 0.2578 | 0.0000 | 0.0748 | 45.4034 | 45.7183 | 45.342–47.129 |
| Polars 2.2.0 | 0.1353 | 0.0000 | 0.0325 | 144.9052 | 145.0714 | 139.917–197.419 |
| DuckDB 2.0.1 | 0.9773 | 0.0000 | 0.4207 | 624.9840 | 626.4718 | 618.122–644.827 |
| Iceblood 0.2.2 | 533.2926 | 0.0000 | 1.4745 | 353.1714 | 887.9384 | 878.346–924.759 |
| Windowjoin 0.5.0 | 0.0012 | 36.0680 | 0.0005 | 0.5415 | 36.6117 | 36.234–36.931 |
