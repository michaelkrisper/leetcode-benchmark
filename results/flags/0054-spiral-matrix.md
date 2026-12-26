# 54. Spiral Matrix

`spiralOrder(matrix: int[][]) -> list<int>`

2026-12-26 15:39 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 10000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 105/105 | 1.12 | 1.11 - 1.15 | 0.1 | 1.0x | 1 | 2.4 | 2.3 | 0.1 | 5 |
| C++ | 105/105 | 1.81 | 1.77 - 1.85 | 0.2 | 1.6x | 2 | 4.2 | 4.1 | 0.0 | 5 |
| Rust | 105/105 | 2.30 | 2.27 - 2.32 | 0.2 | 2.1x | 1 | 2.2 | 2.1 | 0.1 | 5 |
| Go | 105/105 | 3.01 | 2.89 - 3.36 | 0.3 | 2.7x | 2 | 38.3 | 4.2 | 34.2 | 5 |
| C# | 105/105 | 3.34 | 3.25 - 3.39 | 0.3 | 3.0x | 44 | 33.3 | 25.2 | 8.1 | 5 |
| TypeScript | 105/105 | 8.20 | 7.95 - 8.40 | 0.8 | 7.3x | 50 | 90.5 | 59.4 | 31.2 | 5 |
| JavaScript | 105/105 | 8.47 | 8.06 - 8.72 | 0.8 | 7.6x | 52 | 91.2 | 59.5 | 31.7 | 5 |
| Java | 105/105 | 17.92 | 15.23 - 20.14 | 1.8 | 16.0x | 48 | 70.7 | 46.3 | 24.4 | 5 |
| Python3 | 105/105 | 67.27 | 66.72 - 73.15 | 6.7 | 60.1x | 161 | 23.9 | 22.7 | 1.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
