# 121. Best Time to Buy and Sell Stock

`maxProfit(prices: int[]) -> int`

2026-12-26 13:42 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 30 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C# | 266/266 | 3.15 | 2.89 - 3.20 | 104.9 | 1.0x | 38 | 47.9 | 24.1 | 23.8 | 5 |
| Rust | 266/266 | 3.29 | 3.27 - 3.31 | 109.8 | 1.0x | 1 | 7.8 | 2.2 | 5.6 | 5 |
| C++ | 266/266 | 4.13 | 4.11 - 4.25 | 137.8 | 1.3x | 2 | 23.8 | 4.1 | 19.8 | 5 |
| C | 266/266 | 4.21 | 4.19 - 4.22 | 140.4 | 1.3x | 1 | 8.6 | 2.2 | 6.4 | 5 |
| Go | 266/266 | 4.22 | 4.17 - 4.32 | 140.8 | 1.3x | 2 | 36.9 | 6.1 | 30.8 | 5 |
| Java | 266/266 | 4.70 | 4.10 - 4.82 | 156.7 | 1.5x | 47 | 76.2 | 42.9 | 33.3 | 5 |
| TypeScript | 266/266 | 5.47 | 5.13 - 5.68 | 182.4 | 1.7x | 56 | 92.3 | 60.0 | 32.3 | 5 |
| JavaScript | 266/266 | 5.52 | 5.42 - 5.84 | 184.0 | 1.8x | 52 | 93.2 | 59.3 | 33.8 | 5 |
| Python3 | 266/266 | 132.49 | 132.25 - 135.93 | 4416.4 | 42.1x | 163 | 29.8 | 22.6 | 7.2 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
