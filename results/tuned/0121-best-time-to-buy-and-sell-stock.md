# 121. Best Time to Buy and Sell Stock

`maxProfit(prices: int[]) -> int`

2026-12-26 14:36 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 30 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 266/266 | 0.57 | 0.55 - 0.70 | 18.8 | 1.0x | 1 | 7.3 | 2.3 | 5.0 | 5 |
| C++ | 266/266 | 0.71 | 0.70 - 0.88 | 23.6 | 1.3x | 2 | 24.1 | 4.2 | 20.0 | 5 |
| C | 266/266 | 0.80 | 0.61 - 0.82 | 26.7 | 1.4x | 1 | 9.8 | 2.3 | 7.5 | 5 |
| C# | 266/266 | 0.89 | 0.87 - 1.03 | 29.5 | 1.6x | 44 | 46.8 | 25.2 | 21.6 | 5 |
| Go | 266/266 | 1.04 | 1.03 - 1.07 | 34.6 | 1.8x | 2 | 37.1 | 6.2 | 30.9 | 5 |
| Java | 266/266 | 3.07 | 2.85 - 3.22 | 102.4 | 5.4x | 46 | 76.6 | 46.6 | 30.1 | 5 |
| JavaScript | 266/266 | 3.62 | 3.38 - 4.02 | 120.7 | 6.4x | 53 | 81.7 | 59.6 | 22.1 | 5 |
| TypeScript | 266/266 | 3.95 | 3.44 - 4.31 | 131.8 | 7.0x | 55 | 82.3 | 60.0 | 22.3 | 5 |
| Python3 | 266/266 | 86.42 | 86.34 - 87.14 | 2880.6 | 152.9x | 161 | 29.4 | 22.7 | 6.7 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
