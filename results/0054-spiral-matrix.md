# 54. Spiral Matrix

`spiralOrder(matrix: int[][]) -> list<int>`

2026-12-26 13:30 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 10000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 105/105 | 1.02 | 1.02 - 1.06 | 0.1 | 1.0x | 1 | 2.4 | 2.2 | 0.1 | 5 |
| C++ | 105/105 | 1.64 | 1.62 - 1.66 | 0.2 | 1.6x | 2 | 4.2 | 4.2 | 0.0 | 5 |
| Rust | 105/105 | 2.58 | 2.57 - 2.68 | 0.3 | 2.5x | 1 | 2.4 | 2.2 | 0.1 | 5 |
| Go | 105/105 | 2.98 | 2.84 - 3.12 | 0.3 | 2.9x | 2 | 38.1 | 6.1 | 31.9 | 5 |
| C# | 105/105 | 8.01 | 7.86 - 9.20 | 0.8 | 7.8x | 38 | 37.5 | 24.1 | 13.4 | 5 |
| TypeScript | 105/105 | 8.27 | 8.18 - 8.46 | 0.8 | 8.1x | 53 | 91.0 | 59.6 | 31.4 | 5 |
| JavaScript | 105/105 | 8.39 | 8.18 - 8.66 | 0.8 | 8.2x | 51 | 90.6 | 59.0 | 31.6 | 5 |
| Java | 105/105 | 20.25 | 19.68 - 23.47 | 2.0 | 19.8x | 48 | 77.9 | 42.8 | 35.1 | 5 |
| Python3 | 105/105 | 79.92 | 79.45 - 81.28 | 8.0 | 78.3x | 161 | 22.6 | 22.6 | -0.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
