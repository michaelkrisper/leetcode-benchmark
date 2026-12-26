# 121. Best Time to Buy and Sell Stock

`maxProfit(prices: int[]) -> int`

2026-12-25 23:57 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 30 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 266/266 | 3.27 | 109.0 | 1.0x | 1 | 7.0 | 2.1 | 5.0 | 5 |
| C | 266/266 | 3.32 | 110.7 | 1.0x | 1 | 9.8 | 2.2 | 7.6 | 5 |
| C# | 266/266 | 3.33 | 111.1 | 1.0x | 44 | 45.2 | 25.2 | 20.0 | 5 |
| C++ | 266/266 | 4.11 | 137.1 | 1.3x | 2 | 23.8 | 4.0 | 19.8 | 5 |
| Go | 266/266 | 4.21 | 140.2 | 1.3x | 2 | 36.8 | 4.2 | 32.7 | 5 |
| Java | 266/266 | 4.63 | 154.3 | 1.4x | 45 | 72.3 | 46.3 | 26.0 | 5 |
| JavaScript | 266/266 | 5.41 | 180.4 | 1.7x | 53 | 92.9 | 59.6 | 33.4 | 5 |
| TypeScript | 266/266 | 5.65 | 188.4 | 1.7x | 53 | 92.4 | 60.3 | 32.1 | 5 |
| Python3 | 266/266 | 86.66 | 2888.7 | 26.5x | 163 | 30.7 | 22.7 | 8.0 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
