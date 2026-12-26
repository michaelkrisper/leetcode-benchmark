# 200. Number of Islands

`numIslands(grid: char[][]) -> int`

2026-12-25 23:44 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 6 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 265/265 | 5.17 | 862.3 | 1.0x | 2 | 13.4 | 4.0 | 9.4 | 5 |
| Rust | 265/265 | 6.06 | 1010.5 | 1.2x | 1 | 10.3 | 2.1 | 8.1 | 5 |
| C | 265/265 | 6.82 | 1136.7 | 1.3x | 1 | 11.4 | 2.3 | 9.1 | 5 |
| Go | 265/265 | 10.00 | 1666.9 | 1.9x | 2 | 32.6 | 6.1 | 26.5 | 5 |
| C# | 265/265 | 10.40 | 1732.5 | 2.0x | 44 | 46.6 | 25.3 | 21.3 | 5 |
| Java | 265/265 | 20.20 | 3366.9 | 3.9x | 45 | 84.7 | 46.4 | 38.3 | 5 |
| TypeScript | 265/265 | 28.61 | 4767.9 | 5.5x | 52 | 101.1 | 59.5 | 41.6 | 5 |
| JavaScript | 265/265 | 29.99 | 4998.1 | 5.8x | 52 | 101.5 | 59.4 | 42.1 | 5 |
| Python3 | 265/265 | 174.19 | 29031.0 | 33.7x | 161 | 24.2 | 22.5 | 1.7 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
