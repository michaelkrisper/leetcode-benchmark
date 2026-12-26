# 322. Coin Change

`coinChange(coins: int[], amount: int) -> int`

2026-12-26 14:22 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 20 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 316/316 | 0.30 | 0.26 - 0.37 | 14.9 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| C | 316/316 | 0.32 | 0.27 - 0.37 | 16.0 | 1.1x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| C++ | 316/316 | 0.32 | 0.26 - 0.36 | 16.2 | 1.1x | 2 | 4.0 | 4.2 | -0.1 | 5 |
| Go | 316/316 | 0.95 | 0.92 - 0.95 | 47.6 | 3.2x | 2 | 4.3 | 6.2 | -1.9 | 5 |
| C# | 316/316 | 1.10 | 1.10 - 1.11 | 55.2 | 3.7x | 44 | 31.2 | 25.3 | 5.9 | 5 |
| Python3 | 316/316 | 2.47 | 2.47 - 2.53 | 123.6 | 8.3x | 162 | 23.5 | 22.7 | 0.8 | 5 |
| Java | 316/316 | 2.91 | 2.78 - 4.37 | 145.3 | 9.7x | 46 | 48.2 | 46.5 | 1.7 | 5 |
| TypeScript | 316/316 | 5.79 | 5.69 - 6.22 | 289.5 | 19.4x | 53 | 60.7 | 59.1 | 1.6 | 5 |
| JavaScript | 316/316 | 6.22 | 5.78 - 6.26 | 310.9 | 20.8x | 51 | 60.8 | 59.3 | 1.5 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
