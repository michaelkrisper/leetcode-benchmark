# 56. Merge Intervals

`merge(intervals: int[][]) -> int[][]`

2026-12-26 15:44 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 24 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 314/314 | 20.14 | 20.05 - 20.31 | 839.3 | 1.0x | 2 | 7.4 | 4.1 | 3.3 | 5 |
| Rust | 314/314 | 21.25 | 21.19 - 21.46 | 885.2 | 1.1x | 1 | 4.7 | 2.1 | 2.6 | 5 |
| C | 314/314 | 30.60 | 30.32 - 30.76 | 1275.0 | 1.5x | 1 | 6.5 | 2.3 | 4.2 | 5 |
| Go | 314/314 | 34.96 | 34.89 - 37.12 | 1456.7 | 1.7x | 2 | 37.6 | 6.3 | 31.3 | 5 |
| C# | 314/314 | 38.58 | 38.11 - 39.19 | 1607.4 | 1.9x | 44 | 43.4 | 25.2 | 18.2 | 5 |
| TypeScript | 314/314 | 87.13 | 86.34 - 87.98 | 3630.4 | 4.3x | 52 | 98.3 | 59.4 | 38.9 | 5 |
| JavaScript | 314/314 | 90.63 | 86.84 - 92.18 | 3776.3 | 4.5x | 54 | 98.0 | 59.4 | 38.6 | 5 |
| Python3 | 314/314 | 105.25 | 103.07 - 107.03 | 4385.5 | 5.2x | 161 | 25.4 | 22.7 | 2.7 | 5 |
| Java | 314/314 | 138.78 | 130.71 - 145.71 | 5782.4 | 6.9x | 46 | 68.5 | 46.6 | 22.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
