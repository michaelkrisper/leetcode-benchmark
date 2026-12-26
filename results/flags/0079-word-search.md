# 79. Word Search

`exist(board: char[][], word: string) -> bool`

2026-12-26 15:32 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 150 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 315/315 | 5.20 | 5.17 - 5.23 | 34.6 | 1.0x | 1 | 2.3 | 2.3 | -0.0 | 5 |
| Rust | 315/315 | 5.43 | 5.36 - 5.57 | 36.2 | 1.0x | 1 | 2.1 | 2.1 | 0.0 | 5 |
| C# | 315/315 | 5.97 | 5.93 - 6.19 | 39.8 | 1.1x | 44 | 32.5 | 25.2 | 7.3 | 5 |
| Go | 315/315 | 6.32 | 6.29 - 6.51 | 42.1 | 1.2x | 2 | 4.1 | 4.1 | -0.0 | 5 |
| C++ | 315/315 | 6.34 | 6.32 - 6.42 | 42.3 | 1.2x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| Java | 315/315 | 8.41 | 8.02 - 10.61 | 56.0 | 1.6x | 46 | 51.7 | 46.4 | 5.3 | 5 |
| TypeScript | 315/315 | 18.97 | 18.72 - 19.49 | 126.5 | 3.7x | 53 | 60.3 | 59.9 | 0.4 | 5 |
| JavaScript | 315/315 | 21.24 | 21.04 - 21.52 | 141.6 | 4.1x | 52 | 60.8 | 59.4 | 1.4 | 5 |
| Python3 | 315/315 | 183.53 | 181.87 - 188.64 | 1223.6 | 35.3x | 162 | 24.2 | 22.9 | 1.3 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
