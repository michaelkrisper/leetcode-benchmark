# 79. Word Search

`exist(board: char[][], word: string) -> bool`

2026-12-26 14:23 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 150 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 315/315 | 1.26 | 1.25 - 1.30 | 8.4 | 1.0x | 2 | 4.2 | 4.1 | 0.0 | 5 |
| C# | 315/315 | 1.38 | 1.38 - 1.39 | 9.2 | 1.1x | 44 | 32.4 | 25.3 | 7.2 | 5 |
| Go | 315/315 | 1.49 | 1.45 - 1.51 | 9.9 | 1.2x | 2 | 6.1 | 4.1 | 2.0 | 5 |
| C | 315/315 | 1.53 | 1.51 - 1.57 | 10.2 | 1.2x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| Rust | 315/315 | 1.61 | 1.57 - 1.65 | 10.7 | 1.3x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| Java | 315/315 | 2.18 | 2.01 - 2.96 | 14.5 | 1.7x | 46 | 51.5 | 46.5 | 5.0 | 5 |
| TypeScript | 315/315 | 4.44 | 4.32 - 4.61 | 29.6 | 3.5x | 51 | 59.7 | 59.1 | 0.5 | 5 |
| JavaScript | 315/315 | 4.63 | 4.41 - 4.72 | 30.8 | 3.7x | 53 | 59.8 | 59.8 | -0.0 | 5 |
| Python3 | 315/315 | 122.23 | 119.16 - 125.41 | 814.9 | 97.2x | 163 | 23.9 | 22.7 | 1.2 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
