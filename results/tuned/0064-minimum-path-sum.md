# 64. Minimum Path Sum

`minPathSum(grid: int[][]) -> int`

2026-12-26 14:28 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 30 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 213/213 | 0.79 | 0.79 - 0.80 | 26.5 | 1.0x | 1 | 4.6 | 2.3 | 2.3 | 5 |
| C++ | 213/213 | 0.82 | 0.79 - 0.83 | 27.2 | 1.0x | 2 | 8.3 | 4.2 | 4.1 | 5 |
| Go | 213/213 | 0.86 | 0.85 - 0.87 | 28.7 | 1.1x | 2 | 37.1 | 6.2 | 30.9 | 5 |
| Rust | 213/213 | 0.97 | 0.97 - 0.98 | 32.4 | 1.2x | 1 | 4.1 | 2.3 | 1.7 | 5 |
| Java | 213/213 | 1.88 | 1.86 - 2.21 | 62.8 | 2.4x | 46 | 64.8 | 46.5 | 18.3 | 5 |
| JavaScript | 213/213 | 2.43 | 2.39 - 2.52 | 81.1 | 3.1x | 52 | 76.9 | 59.1 | 17.7 | 5 |
| TypeScript | 213/213 | 2.44 | 2.43 - 2.67 | 81.3 | 3.1x | 49 | 77.2 | 59.1 | 18.0 | 5 |
| C# | 213/213 | 4.23 | 4.19 - 4.24 | 141.2 | 5.3x | 44 | 41.1 | 25.3 | 15.9 | 5 |
| Python3 | 213/213 | 63.36 | 63.02 - 63.84 | 2111.9 | 79.8x | 161 | 23.7 | 22.7 | 1.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
