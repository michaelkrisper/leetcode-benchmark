# 74. Search a 2D Matrix

`searchMatrix(matrix: int[][], target: int) -> bool`

2026-12-26 15:57 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 400 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 315/315 | 0.05 | 0.04 - 0.05 | 0.1 | 1.0x | 1 | 2.9 | 2.2 | 0.7 | 5 |
| C++ | 315/315 | 0.05 | 0.05 - 0.05 | 0.1 | 1.1x | 2 | 5.2 | 4.1 | 1.0 | 5 |
| C# | 315/315 | 0.06 | 0.06 - 0.07 | 0.2 | 1.4x | 44 | 39.2 | 25.3 | 13.9 | 5 |
| Go | 315/315 | 0.08 | 0.08 - 0.09 | 0.2 | 1.8x | 2 | 37.7 | 6.2 | 31.5 | 5 |
| TypeScript | 315/315 | 0.17 | 0.17 - 0.18 | 0.4 | 3.7x | 56 | 73.7 | 59.7 | 14.1 | 5 |
| JavaScript | 315/315 | 0.17 | 0.16 - 0.18 | 0.4 | 3.7x | 52 | 74.1 | 59.9 | 14.2 | 5 |
| Java | 315/315 | 0.23 | 0.21 - 0.25 | 0.6 | 5.1x | 46 | 69.5 | 46.5 | 22.9 | 5 |
| Rust | 315/315 | 0.73 | 0.72 - 0.74 | 1.8 | 15.8x | 1 | 2.6 | 2.1 | 0.5 | 5 |
| Python3 | 315/315 | 1.31 | 1.30 - 1.41 | 3.3 | 28.4x | 162 | 23.5 | 22.8 | 0.7 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
