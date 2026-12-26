# 240. Search a 2D Matrix II

`searchMatrix(matrix: int[][], target: int) -> bool`

2026-12-26 13:57 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 60 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Go | 250/250 | 0.12 | 0.11 - 0.12 | 2.0 | 1.0x | 2 | 37.8 | 4.1 | 33.7 | 5 |
| C | 250/250 | 0.22 | 0.21 - 0.23 | 3.7 | 1.9x | 1 | 9.2 | 2.3 | 6.9 | 5 |
| TypeScript | 250/250 | 0.30 | 0.29 - 0.40 | 5.0 | 2.6x | 53 | 100.5 | 60.1 | 40.5 | 5 |
| JavaScript | 250/250 | 0.33 | 0.30 - 0.47 | 5.5 | 2.8x | 54 | 99.4 | 59.4 | 40.1 | 5 |
| C# | 250/250 | 0.40 | 0.35 - 0.45 | 6.7 | 3.4x | 38 | 54.3 | 24.1 | 30.2 | 5 |
| Java | 250/250 | 0.56 | 0.54 - 0.58 | 9.4 | 4.8x | 47 | 80.5 | 42.9 | 37.6 | 5 |
| C++ | 250/250 | 1.26 | 1.18 - 1.27 | 21.0 | 10.7x | 2 | 12.9 | 4.1 | 8.9 | 5 |
| Rust | 250/250 | 1.81 | 1.79 - 1.88 | 30.2 | 15.4x | 1 | 7.8 | 2.2 | 5.5 | 5 |
| Python3 | 250/250 | 3.04 | 2.94 - 3.13 | 50.6 | 25.9x | 163 | 22.6 | 22.6 | 0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
