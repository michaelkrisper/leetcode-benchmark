# 54. Spiral Matrix

`spiralOrder(matrix: int[][]) -> list<int>`

2026-12-26 14:35 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 10000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 105/105 | 1.05 | 1.01 - 1.05 | 0.1 | 1.0x | 1 | 2.4 | 2.3 | 0.1 | 5 |
| C++ | 105/105 | 1.26 | 1.23 - 1.44 | 0.1 | 1.2x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| Rust | 105/105 | 1.43 | 1.42 - 1.47 | 0.1 | 1.4x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| C# | 105/105 | 2.29 | 2.21 - 2.36 | 0.2 | 2.2x | 44 | 33.8 | 25.2 | 8.6 | 5 |
| Go | 105/105 | 2.44 | 2.42 - 2.51 | 0.2 | 2.3x | 2 | 38.2 | 6.2 | 32.0 | 5 |
| JavaScript | 105/105 | 3.81 | 3.66 - 4.16 | 0.4 | 3.6x | 53 | 92.1 | 59.8 | 32.3 | 5 |
| Java | 105/105 | 4.11 | 3.93 - 4.43 | 0.4 | 3.9x | 46 | 77.8 | 46.4 | 31.4 | 5 |
| TypeScript | 105/105 | 4.18 | 3.57 - 4.36 | 0.4 | 4.0x | 52 | 91.8 | 59.3 | 32.5 | 5 |
| Python3 | 105/105 | 59.81 | 58.96 - 61.86 | 6.0 | 57.1x | 162 | 24.2 | 22.7 | 1.4 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
