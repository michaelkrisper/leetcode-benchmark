# 79. Word Search

`exist(board: char[][], word: string) -> bool`

2026-12-26 13:22 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 150 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 315/315 | 5.22 | 5.19 - 5.25 | 34.8 | 1.0x | 1 | 2.3 | 2.2 | 0.0 | 5 |
| Rust | 315/315 | 5.67 | 5.61 - 5.72 | 37.8 | 1.1x | 1 | 2.3 | 2.2 | 0.0 | 5 |
| Go | 315/315 | 6.25 | 6.22 - 6.27 | 41.6 | 1.2x | 2 | 6.3 | 6.1 | 0.2 | 5 |
| C++ | 315/315 | 6.41 | 6.34 - 6.69 | 42.7 | 1.2x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| Java | 315/315 | 9.14 | 8.05 - 10.67 | 60.9 | 1.8x | 48 | 47.5 | 42.9 | 4.6 | 5 |
| C# | 315/315 | 10.07 | 10.04 - 10.41 | 67.1 | 1.9x | 38 | 29.4 | 24.1 | 5.3 | 5 |
| TypeScript | 315/315 | 19.04 | 18.90 - 19.46 | 126.9 | 3.6x | 56 | 60.5 | 59.6 | 0.9 | 5 |
| JavaScript | 315/315 | 21.38 | 21.00 - 21.52 | 142.5 | 4.1x | 52 | 60.0 | 59.4 | 0.7 | 5 |
| Python3 | 315/315 | 219.77 | 219.50 - 221.84 | 1465.1 | 42.1x | 161 | 22.7 | 22.7 | -0.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
