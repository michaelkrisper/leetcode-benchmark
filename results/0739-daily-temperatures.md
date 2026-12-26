# 739. Daily Temperatures

`dailyTemperatures(temperatures: int[]) -> int[]`

2026-12-26 13:44 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 20 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 313/313 | 18.87 | 18.83 - 18.92 | 943.5 | 1.0x | 1 | 9.0 | 2.3 | 6.7 | 5 |
| C++ | 313/313 | 20.05 | 20.00 - 20.41 | 1002.7 | 1.1x | 2 | 23.3 | 4.2 | 19.2 | 5 |
| Rust | 313/313 | 21.21 | 21.17 - 21.35 | 1060.5 | 1.1x | 1 | 6.5 | 2.3 | 4.2 | 5 |
| Go | 313/313 | 23.03 | 22.32 - 23.85 | 1151.4 | 1.2x | 2 | 37.6 | 4.1 | 33.5 | 5 |
| Java | 313/313 | 25.47 | 25.04 - 25.68 | 1273.7 | 1.3x | 47 | 134.4 | 42.9 | 91.5 | 5 |
| C# | 313/313 | 32.12 | 32.01 - 32.73 | 1606.0 | 1.7x | 38 | 54.9 | 24.1 | 30.8 | 5 |
| JavaScript | 313/313 | 42.57 | 41.75 - 42.99 | 2128.3 | 2.3x | 55 | 120.2 | 59.9 | 60.3 | 5 |
| TypeScript | 313/313 | 42.73 | 41.75 - 45.01 | 2136.4 | 2.3x | 54 | 119.6 | 59.5 | 60.1 | 5 |
| Python3 | 313/313 | 380.52 | 377.99 - 381.90 | 19025.8 | 20.2x | 162 | 23.0 | 22.6 | 0.4 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
