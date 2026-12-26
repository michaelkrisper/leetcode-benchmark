# 322. Coin Change

`coinChange(coins: int[], amount: int) -> int`

2026-12-26 13:21 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 20 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 316/316 | 1.77 | 1.77 - 1.80 | 88.7 | 1.0x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| Rust | 316/316 | 2.28 | 2.26 - 2.30 | 113.8 | 1.3x | 1 | 2.2 | 2.3 | -0.0 | 5 |
| C | 316/316 | 3.11 | 3.08 - 3.14 | 155.4 | 1.8x | 1 | 2.3 | 2.2 | 0.1 | 5 |
| Go | 316/316 | 3.12 | 3.02 - 3.17 | 156.2 | 1.8x | 2 | 14.4 | 4.3 | 10.1 | 5 |
| Java | 316/316 | 4.93 | 4.90 - 6.95 | 246.7 | 2.8x | 47 | 49.6 | 42.8 | 6.8 | 5 |
| C# | 316/316 | 5.52 | 5.46 - 5.67 | 275.9 | 3.1x | 38 | 29.8 | 24.1 | 5.7 | 5 |
| JavaScript | 316/316 | 6.70 | 6.60 - 7.11 | 335.0 | 3.8x | 51 | 60.3 | 59.6 | 0.7 | 5 |
| TypeScript | 316/316 | 6.85 | 6.58 - 7.10 | 342.5 | 3.9x | 55 | 60.5 | 59.7 | 0.8 | 5 |
| Python3 | 316/316 | 168.36 | 168.13 - 171.07 | 8418.1 | 94.9x | 166 | 22.6 | 22.6 | 0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
