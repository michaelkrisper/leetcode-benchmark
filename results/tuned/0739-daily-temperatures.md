# 739. Daily Temperatures

`dailyTemperatures(temperatures: int[]) -> int[]`

2026-12-26 14:35 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 20 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 313/313 | 9.88 | 9.84 - 9.93 | 493.9 | 1.0x | 1 | 9.0 | 2.3 | 6.6 | 5 |
| C++ | 313/313 | 10.04 | 10.01 - 10.05 | 502.0 | 1.0x | 2 | 22.8 | 4.0 | 18.8 | 5 |
| Go | 313/313 | 10.24 | 10.10 - 10.54 | 511.9 | 1.0x | 2 | 39.5 | 6.2 | 33.4 | 5 |
| Java | 313/313 | 10.40 | 9.05 - 11.06 | 519.9 | 1.1x | 46 | 86.1 | 46.5 | 39.6 | 5 |
| Rust | 313/313 | 10.68 | 10.67 - 10.73 | 534.2 | 1.1x | 1 | 7.7 | 2.3 | 5.4 | 5 |
| C# | 313/313 | 11.70 | 11.02 - 11.75 | 585.1 | 1.2x | 44 | 53.8 | 25.2 | 28.6 | 5 |
| TypeScript | 313/313 | 23.67 | 23.59 - 24.15 | 1183.4 | 2.4x | 54 | 137.3 | 60.1 | 77.2 | 5 |
| JavaScript | 313/313 | 23.67 | 23.37 - 24.32 | 1183.7 | 2.4x | 56 | 138.1 | 59.7 | 78.4 | 5 |
| Python3 | 313/313 | 204.37 | 203.82 - 204.58 | 10218.6 | 20.7x | 161 | 24.5 | 22.7 | 1.7 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
