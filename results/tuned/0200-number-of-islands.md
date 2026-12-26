# 200. Number of Islands

`numIslands(grid: char[][]) -> int`

2026-12-26 14:26 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 6 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 265/265 | 1.16 | 1.12 - 1.17 | 194.0 | 1.0x | 1 | 11.4 | 2.3 | 9.1 | 5 |
| C++ | 265/265 | 1.20 | 1.18 - 1.22 | 199.3 | 1.0x | 2 | 13.4 | 4.2 | 9.3 | 5 |
| Rust | 265/265 | 1.33 | 1.33 - 1.36 | 222.0 | 1.1x | 1 | 10.2 | 2.3 | 7.8 | 5 |
| Go | 265/265 | 1.41 | 1.40 - 1.46 | 235.3 | 1.2x | 2 | 14.7 | 6.1 | 8.6 | 5 |
| C# | 265/265 | 1.76 | 1.74 - 1.78 | 293.6 | 1.5x | 44 | 46.4 | 25.2 | 21.2 | 5 |
| TypeScript | 265/265 | 4.18 | 4.15 - 4.23 | 696.9 | 3.6x | 55 | 101.0 | 60.1 | 40.9 | 5 |
| JavaScript | 265/265 | 4.23 | 4.14 - 4.31 | 704.2 | 3.6x | 52 | 101.8 | 59.9 | 42.0 | 5 |
| Java | 265/265 | 6.20 | 5.46 - 7.02 | 1033.0 | 5.3x | 45 | 85.5 | 46.3 | 39.2 | 5 |
| Python3 | 265/265 | 65.06 | 64.94 - 66.94 | 10842.9 | 55.9x | 162 | 26.9 | 22.7 | 4.2 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
