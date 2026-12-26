# 64. Minimum Path Sum

`minPathSum(grid: int[][]) -> int`

2026-12-26 13:27 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 30 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 213/213 | 1.68 | 1.66 - 1.69 | 55.9 | 1.0x | 1 | 4.7 | 2.3 | 2.4 | 5 |
| Java | 213/213 | 3.05 | 2.63 - 3.11 | 101.5 | 1.8x | 47 | 75.5 | 43.0 | 32.6 | 5 |
| Go | 213/213 | 4.07 | 4.03 - 4.14 | 135.8 | 2.4x | 2 | 37.1 | 4.2 | 32.9 | 5 |
| Rust | 213/213 | 4.14 | 4.13 - 4.14 | 137.8 | 2.5x | 1 | 4.2 | 2.2 | 2.0 | 5 |
| C++ | 213/213 | 4.61 | 4.58 - 4.63 | 153.8 | 2.8x | 2 | 8.3 | 4.1 | 4.1 | 5 |
| C# | 213/213 | 6.80 | 6.65 - 6.85 | 226.6 | 4.1x | 38 | 45.5 | 24.1 | 21.4 | 5 |
| TypeScript | 213/213 | 9.95 | 9.89 - 10.04 | 331.8 | 5.9x | 54 | 77.1 | 59.6 | 17.5 | 5 |
| JavaScript | 213/213 | 9.98 | 9.88 - 10.00 | 332.6 | 6.0x | 51 | 77.1 | 59.8 | 17.4 | 5 |
| Python3 | 213/213 | 102.15 | 101.74 - 102.76 | 3405.2 | 61.0x | 161 | 22.6 | 22.6 | -0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
