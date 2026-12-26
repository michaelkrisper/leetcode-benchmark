# 739. Daily Temperatures

`dailyTemperatures(temperatures: int[]) -> int[]`

2026-12-26 15:51 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 20 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 313/313 | 19.28 | 19.25 - 19.37 | 963.8 | 1.0x | 1 | 6.3 | 2.1 | 4.2 | 5 |
| C++ | 313/313 | 19.76 | 19.17 - 19.77 | 987.8 | 1.0x | 2 | 22.7 | 4.0 | 18.7 | 5 |
| C | 313/313 | 19.96 | 19.90 - 20.00 | 998.0 | 1.0x | 1 | 9.0 | 2.3 | 6.7 | 5 |
| Go | 313/313 | 23.47 | 23.12 - 24.72 | 1173.5 | 1.2x | 2 | 39.6 | 6.2 | 33.4 | 5 |
| Java | 313/313 | 24.54 | 24.21 - 24.97 | 1227.0 | 1.3x | 45 | 76.2 | 46.5 | 29.7 | 5 |
| C# | 313/313 | 31.96 | 30.55 - 32.62 | 1598.0 | 1.7x | 44 | 53.7 | 25.2 | 28.5 | 5 |
| JavaScript | 313/313 | 42.55 | 41.95 - 42.67 | 2127.7 | 2.2x | 53 | 119.7 | 59.5 | 60.2 | 5 |
| TypeScript | 313/313 | 42.58 | 41.72 - 42.64 | 2128.8 | 2.2x | 55 | 119.6 | 59.5 | 60.1 | 5 |
| Python3 | 313/313 | 278.47 | 278.16 - 279.95 | 13923.6 | 14.4x | 161 | 24.1 | 22.8 | 1.3 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
