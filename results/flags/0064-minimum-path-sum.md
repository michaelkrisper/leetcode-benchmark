# 64. Minimum Path Sum

`minPathSum(grid: int[][]) -> int`

2026-12-26 15:37 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 30 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 213/213 | 1.78 | 1.78 - 1.79 | 59.3 | 1.0x | 1 | 4.1 | 2.2 | 1.9 | 5 |
| Java | 213/213 | 3.01 | 2.89 - 3.15 | 100.2 | 1.7x | 45 | 64.7 | 46.4 | 18.3 | 5 |
| Go | 213/213 | 4.04 | 4.03 - 4.06 | 134.7 | 2.3x | 2 | 37.1 | 6.2 | 30.9 | 5 |
| C | 213/213 | 4.47 | 4.45 - 4.53 | 149.1 | 2.5x | 1 | 4.6 | 2.2 | 2.5 | 5 |
| C++ | 213/213 | 4.58 | 4.57 - 4.60 | 152.7 | 2.6x | 2 | 8.3 | 4.0 | 4.2 | 5 |
| C# | 213/213 | 6.20 | 6.17 - 6.21 | 206.6 | 3.5x | 44 | 41.4 | 25.2 | 16.2 | 5 |
| JavaScript | 213/213 | 9.95 | 9.93 - 10.11 | 331.7 | 5.6x | 52 | 76.9 | 59.1 | 17.8 | 5 |
| TypeScript | 213/213 | 9.96 | 9.89 - 10.03 | 332.1 | 5.6x | 55 | 77.9 | 59.7 | 18.2 | 5 |
| Python3 | 213/213 | 73.19 | 72.53 - 73.86 | 2439.7 | 41.1x | 163 | 23.5 | 22.7 | 0.8 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
