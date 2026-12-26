# 322. Coin Change

`coinChange(coins: int[], amount: int) -> int`

2026-12-25 23:42 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 20 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 316/316 | 1.82 | 90.9 | 1.0x | 2 | 4.2 | 4.1 | 0.1 | 5 |
| C | 316/316 | 1.92 | 95.8 | 1.1x | 1 | 2.3 | 2.3 | -0.0 | 5 |
| Rust | 316/316 | 2.66 | 133.2 | 1.5x | 1 | 2.1 | 2.1 | -0.1 | 5 |
| Go | 316/316 | 3.06 | 153.1 | 1.7x | 2 | 12.4 | 6.2 | 6.2 | 5 |
| C# | 316/316 | 5.22 | 261.2 | 2.9x | 44 | 32.6 | 25.2 | 7.5 | 5 |
| JavaScript | 316/316 | 6.71 | 335.4 | 3.7x | 55 | 60.1 | 59.4 | 0.8 | 5 |
| TypeScript | 316/316 | 6.73 | 336.7 | 3.7x | 52 | 60.6 | 60.0 | 0.6 | 5 |
| Java | 316/316 | 7.65 | 382.4 | 4.2x | 47 | 53.0 | 46.6 | 6.4 | 5 |
| Python3 | 316/316 | 127.96 | 6397.8 | 70.4x | 174 | 23.5 | 22.7 | 0.7 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
