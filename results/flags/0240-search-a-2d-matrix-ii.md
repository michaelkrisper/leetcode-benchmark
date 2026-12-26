# 240. Search a 2D Matrix II

`searchMatrix(matrix: int[][], target: int) -> bool`

2026-12-26 16:13 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 60 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Go | 250/250 | 0.17 | 0.13 - 0.19 | 2.9 | 1.0x | 2 | 35.7 | 6.2 | 29.6 | 5 |
| C# | 250/250 | 0.20 | 0.17 - 0.23 | 3.3 | 1.1x | 44 | 52.1 | 25.3 | 26.9 | 5 |
| TypeScript | 250/250 | 0.31 | 0.30 - 0.33 | 5.1 | 1.7x | 52 | 99.9 | 60.0 | 39.9 | 5 |
| JavaScript | 250/250 | 0.31 | 0.29 - 0.32 | 5.2 | 1.8x | 51 | 100.3 | 59.4 | 40.8 | 5 |
| Java | 250/250 | 0.55 | 0.54 - 0.57 | 9.1 | 3.1x | 45 | 72.9 | 46.5 | 26.5 | 5 |
| C | 250/250 | 1.15 | 1.15 - 1.19 | 19.2 | 6.6x | 1 | 9.2 | 2.2 | 6.9 | 5 |
| C++ | 250/250 | 1.25 | 1.24 - 1.34 | 20.8 | 7.1x | 2 | 12.9 | 4.2 | 8.7 | 5 |
| Rust | 250/250 | 1.70 | 1.69 - 1.71 | 28.4 | 9.7x | 1 | 7.7 | 2.1 | 5.6 | 5 |
| Python3 | 250/250 | 2.08 | 2.00 - 2.21 | 34.7 | 11.9x | 161 | 23.7 | 22.7 | 0.9 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
