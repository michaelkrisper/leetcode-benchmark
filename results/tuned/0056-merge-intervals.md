# 56. Merge Intervals

`merge(intervals: int[][]) -> int[][]`

2026-12-26 14:28 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 24 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 314/314 | 1.35 | 1.34 - 1.36 | 56.4 | 1.0x | 1 | 4.6 | 2.3 | 2.3 | 5 |
| C | 314/314 | 1.37 | 1.35 - 1.38 | 57.1 | 1.0x | 1 | 6.6 | 2.3 | 4.2 | 5 |
| C++ | 314/314 | 1.53 | 1.52 - 1.65 | 63.7 | 1.1x | 2 | 7.4 | 4.2 | 3.2 | 5 |
| Go | 314/314 | 2.03 | 1.87 - 2.12 | 84.4 | 1.5x | 2 | 37.4 | 6.2 | 31.2 | 5 |
| TypeScript | 314/314 | 2.66 | 2.61 - 2.93 | 110.9 | 2.0x | 53 | 92.2 | 59.1 | 33.0 | 5 |
| JavaScript | 314/314 | 2.67 | 2.62 - 2.78 | 111.4 | 2.0x | 56 | 91.8 | 59.8 | 32.0 | 5 |
| C# | 314/314 | 2.81 | 2.80 - 2.87 | 117.2 | 2.1x | 45 | 43.5 | 25.3 | 18.2 | 5 |
| Java | 314/314 | 4.73 | 4.13 - 4.99 | 197.0 | 3.5x | 46 | 76.7 | 46.5 | 30.2 | 5 |
| Python3 | 314/314 | 36.11 | 34.96 - 36.48 | 1504.4 | 26.7x | 162 | 25.5 | 22.7 | 2.8 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
