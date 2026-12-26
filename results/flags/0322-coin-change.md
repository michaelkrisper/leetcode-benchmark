# 322. Coin Change

`coinChange(coins: int[], amount: int) -> int`

2026-12-26 15:31 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 20 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 316/316 | 1.72 | 1.70 - 1.72 | 85.9 | 1.0x | 2 | 4.1 | 4.2 | -0.1 | 5 |
| C | 316/316 | 1.73 | 1.72 - 1.74 | 86.6 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| Rust | 316/316 | 2.29 | 2.27 - 2.31 | 114.7 | 1.3x | 1 | 2.1 | 2.1 | 0.1 | 5 |
| Go | 316/316 | 3.14 | 3.05 - 3.15 | 157.1 | 1.8x | 2 | 14.4 | 6.2 | 8.2 | 5 |
| C# | 316/316 | 5.21 | 5.20 - 5.23 | 260.5 | 3.0x | 44 | 32.6 | 25.2 | 7.4 | 5 |
| Java | 316/316 | 5.57 | 4.77 - 6.23 | 278.5 | 3.2x | 45 | 52.9 | 46.4 | 6.5 | 5 |
| TypeScript | 316/316 | 6.66 | 6.61 - 6.86 | 332.8 | 3.9x | 53 | 60.1 | 59.6 | 0.5 | 5 |
| JavaScript | 316/316 | 6.89 | 6.62 - 7.06 | 344.6 | 4.0x | 52 | 60.1 | 59.5 | 0.6 | 5 |
| Python3 | 316/316 | 129.10 | 128.36 - 130.17 | 6455.1 | 75.2x | 162 | 23.6 | 22.8 | 0.8 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
