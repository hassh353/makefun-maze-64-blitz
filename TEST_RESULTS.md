# Test results — maze-64-blitz
Verified 2026-12-10 01:27 WIB with sample input.

Input:
```
2
3 3
S..
##.
..E
3 3
S#E
###
...
```
Expected:
```
4
-1
```
Got:
```
4
-1
```
hand-checked: open maze shortest path = 4 steps; walled maze = -1. Official public sample at build time: 8 / -1 exact.
- Result: PASS

## Verifikasi 2026-12-10 malam (persiapan submit)
- LICENSE: baris pertama kini `SPDX-License-Identifier: MIT`; README memuat 3 badge live make.fun (kompetisi, rank.svg, reward.svg) untuk slug kompetisi + repo hassh353/makefun-maze-64-blitz.
- Tes ulang main.py (stdin): batch 2 maze — 5x5 terbuka S(0,0)->E(4,4) (jarak Manhattan 8) dan 3x3 terhalang dinding — output persis `8` / `-1`, exit 0. Sampel tangan sebelumnya (3x3 terbuka + 3x3 terhalang) tetap `4` / `-1`, exit 0.
- Result: PASS
