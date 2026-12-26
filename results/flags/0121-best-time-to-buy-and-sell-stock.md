# 121. Best Time to Buy and Sell Stock

`maxProfit(prices: int[]) -> int`

2026-12-26 15:52 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 30 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 266/266 | 3.27 | 3.26 - 3.28 | 109.0 | 1.0x | 1 | 7.0 | 2.1 | 4.9 | 5 |
| C# | 266/266 | 3.31 | 3.22 - 3.44 | 110.4 | 1.0x | 44 | 45.1 | 25.2 | 19.9 | 5 |
| C | 266/266 | 3.33 | 3.31 - 3.34 | 111.1 | 1.0x | 1 | 9.5 | 2.3 | 7.2 | 5 |
| C++ | 266/266 | 4.15 | 4.14 - 4.31 | 138.4 | 1.3x | 2 | 23.5 | 4.1 | 19.4 | 5 |
| Go | 266/266 | 4.17 | 4.11 - 4.28 | 138.9 | 1.3x | 2 | 36.9 | 6.2 | 30.7 | 5 |
| Java | 266/266 | 4.60 | 4.59 - 5.19 | 153.4 | 1.4x | 45 | 70.6 | 46.4 | 24.1 | 5 |
| JavaScript | 266/266 | 5.50 | 5.06 - 5.63 | 183.2 | 1.7x | 54 | 93.8 | 59.6 | 34.2 | 5 |
| TypeScript | 266/266 | 5.63 | 5.37 - 5.86 | 187.8 | 1.7x | 54 | 92.9 | 59.6 | 33.3 | 5 |
| Python3 | 266/266 | 86.53 | 86.35 - 87.00 | 2884.4 | 26.5x | 161 | 30.6 | 22.7 | 7.9 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
