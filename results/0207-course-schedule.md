# 207. Course Schedule

`canFinish(numCourses: int, prerequisites: int[][]) -> bool`

2026-12-26 13:49 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 150 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 266/266 | 11.43 | 11.30 - 11.67 | 76.2 | 1.0x | 1 | 4.4 | 2.2 | 2.2 | 5 |
| C++ | 266/266 | 36.00 | 35.93 - 36.22 | 240.0 | 3.2x | 2 | 5.7 | 4.1 | 1.6 | 5 |
| C# | 266/266 | 36.06 | 35.50 - 37.68 | 240.4 | 3.2x | 38 | 44.6 | 24.1 | 20.5 | 5 |
| Go | 266/266 | 41.42 | 40.49 - 42.96 | 276.1 | 3.6x | 2 | 38.0 | 6.1 | 31.9 | 5 |
| Java | 266/266 | 44.52 | 39.04 - 47.65 | 296.8 | 3.9x | 47 | 137.3 | 42.9 | 94.4 | 5 |
| Rust | 266/266 | 46.31 | 46.11 - 46.91 | 308.7 | 4.1x | 1 | 3.5 | 2.2 | 1.2 | 5 |
| TypeScript | 266/266 | 62.77 | 61.79 - 63.90 | 418.5 | 5.5x | 56 | 126.1 | 59.7 | 66.4 | 5 |
| JavaScript | 266/266 | 63.75 | 62.96 - 65.64 | 425.0 | 5.6x | 53 | 126.6 | 59.5 | 67.1 | 5 |
| Python3 | 266/266 | 209.50 | 206.80 - 211.01 | 1396.7 | 18.3x | 162 | 22.6 | 22.6 | -0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
