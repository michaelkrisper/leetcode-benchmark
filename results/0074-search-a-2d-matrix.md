# 74. Search a 2D Matrix

`searchMatrix(matrix: int[][], target: int) -> bool`

2026-12-26 13:47 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 400 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 315/315 | 0.05 | 0.05 - 0.07 | 0.1 | 1.0x | 1 | 2.8 | 2.3 | 0.5 | 5 |
| C++ | 315/315 | 0.06 | 0.05 - 0.06 | 0.1 | 1.1x | 2 | 5.2 | 4.1 | 1.1 | 5 |
| Go | 315/315 | 0.09 | 0.09 - 0.10 | 0.2 | 1.8x | 2 | 37.7 | 6.1 | 31.6 | 5 |
| C# | 315/315 | 0.14 | 0.13 - 0.15 | 0.3 | 2.6x | 38 | 41.2 | 24.1 | 17.1 | 5 |
| TypeScript | 315/315 | 0.17 | 0.17 - 0.17 | 0.4 | 3.2x | 52 | 74.0 | 59.4 | 14.6 | 5 |
| JavaScript | 315/315 | 0.17 | 0.16 - 0.18 | 0.4 | 3.2x | 56 | 74.4 | 59.8 | 14.6 | 5 |
| Java | 315/315 | 0.22 | 0.21 - 0.25 | 0.5 | 4.1x | 47 | 79.6 | 42.9 | 36.7 | 5 |
| Rust | 315/315 | 0.75 | 0.74 - 0.78 | 1.9 | 14.4x | 1 | 2.8 | 2.3 | 0.5 | 5 |
| Python3 | 315/315 | 1.37 | 1.33 - 1.38 | 3.4 | 26.2x | 162 | 22.5 | 22.6 | -0.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
