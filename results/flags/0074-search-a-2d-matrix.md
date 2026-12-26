# 74. Search a 2D Matrix

`searchMatrix(matrix: int[][], target: int) -> bool`

2026-12-26 11:01 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 400 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 315/315 | 0.04 | 0.1 | 1.0x | 1 | 2.9 | 2.3 | 0.6 | 5 |
| C++ | 315/315 | 0.05 | 0.1 | 1.1x | 2 | 5.2 | 4.2 | 1.0 | 5 |
| C# | 315/315 | 0.06 | 0.2 | 1.4x | 44 | 39.1 | 25.2 | 13.9 | 5 |
| Go | 315/315 | 0.08 | 0.2 | 1.8x | 2 | 37.8 | 6.2 | 31.6 | 5 |
| TypeScript | 315/315 | 0.16 | 0.4 | 3.6x | 51 | 74.2 | 59.3 | 14.9 | 5 |
| JavaScript | 315/315 | 0.17 | 0.4 | 3.9x | 52 | 74.5 | 59.2 | 15.3 | 5 |
| Java | 315/315 | 0.22 | 0.6 | 5.0x | 45 | 70.2 | 46.3 | 23.9 | 5 |
| Rust | 315/315 | 0.72 | 1.8 | 16.0x | 1 | 2.6 | 2.1 | 0.5 | 1 |
| Python3 | 315/315 | 1.34 | 3.3 | 29.8x | 161 | 23.5 | 22.7 | 0.7 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
