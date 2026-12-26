# 200. Number of Islands

`numIslands(grid: char[][]) -> int`

2026-12-26 13:26 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 6 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 265/265 | 6.19 | 6.14 - 6.20 | 1032.0 | 1.0x | 1 | 10.3 | 2.2 | 8.1 | 5 |
| C++ | 265/265 | 6.39 | 6.35 - 6.46 | 1064.6 | 1.0x | 2 | 13.4 | 4.0 | 9.4 | 5 |
| C | 265/265 | 8.10 | 8.07 - 8.11 | 1350.2 | 1.3x | 1 | 11.4 | 2.3 | 9.1 | 5 |
| C# | 265/265 | 9.77 | 9.71 - 9.91 | 1628.3 | 1.6x | 38 | 47.6 | 24.1 | 23.5 | 5 |
| Go | 265/265 | 9.99 | 9.90 - 10.11 | 1664.3 | 1.6x | 2 | 32.5 | 4.1 | 28.4 | 5 |
| Java | 265/265 | 20.60 | 20.45 - 22.84 | 3433.3 | 3.3x | 48 | 131.7 | 42.8 | 88.8 | 5 |
| TypeScript | 265/265 | 30.59 | 28.51 - 43.69 | 5098.9 | 4.9x | 56 | 101.3 | 59.8 | 41.5 | 5 |
| JavaScript | 265/265 | 36.03 | 28.64 - 48.44 | 6005.4 | 5.8x | 54 | 105.9 | 59.1 | 46.7 | 5 |
| Python3 | 265/265 | 241.41 | 239.72 - 242.06 | 40234.2 | 39.0x | 166 | 23.0 | 22.5 | 0.5 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
