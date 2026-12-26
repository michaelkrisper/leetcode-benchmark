# 200. Number of Islands

`numIslands(grid: char[][]) -> int`

2026-12-26 15:35 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 6 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 265/265 | 5.27 | 5.16 - 5.38 | 878.2 | 1.0x | 2 | 13.5 | 4.0 | 9.5 | 5 |
| Rust | 265/265 | 5.93 | 5.92 - 6.02 | 988.7 | 1.1x | 1 | 10.2 | 2.1 | 8.1 | 5 |
| C | 265/265 | 6.84 | 6.82 - 6.88 | 1139.6 | 1.3x | 1 | 11.4 | 2.3 | 9.1 | 5 |
| Go | 265/265 | 10.04 | 10.00 - 10.06 | 1672.9 | 1.9x | 2 | 32.5 | 6.1 | 26.5 | 5 |
| C# | 265/265 | 10.53 | 10.29 - 10.74 | 1754.7 | 2.0x | 44 | 46.4 | 25.2 | 21.2 | 5 |
| Java | 265/265 | 20.94 | 19.64 - 22.14 | 3490.8 | 4.0x | 46 | 86.3 | 46.6 | 39.7 | 5 |
| TypeScript | 265/265 | 29.02 | 27.17 - 40.08 | 4836.4 | 5.5x | 52 | 100.8 | 59.7 | 41.1 | 5 |
| JavaScript | 265/265 | 29.41 | 27.31 - 43.30 | 4901.0 | 5.6x | 51 | 101.7 | 59.6 | 42.1 | 5 |
| Python3 | 265/265 | 175.84 | 173.71 - 176.25 | 29306.3 | 33.4x | 161 | 24.3 | 22.9 | 1.4 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
