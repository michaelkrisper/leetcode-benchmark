# 207. Course Schedule

`canFinish(numCourses: int, prerequisites: int[][]) -> bool`

2026-12-26 14:37 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 150 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 266/266 | 5.11 | 5.10 - 5.11 | 34.1 | 1.0x | 1 | 4.4 | 2.3 | 2.1 | 5 |
| C++ | 266/266 | 5.13 | 5.06 - 5.51 | 34.2 | 1.0x | 2 | 5.8 | 4.2 | 1.6 | 5 |
| Rust | 266/266 | 6.36 | 6.32 - 6.50 | 42.4 | 1.2x | 1 | 3.3 | 2.3 | 1.0 | 5 |
| Go | 266/266 | 9.13 | 8.82 - 9.25 | 60.8 | 1.8x | 2 | 37.9 | 6.2 | 31.7 | 5 |
| C# | 266/266 | 9.54 | 9.50 - 9.57 | 63.6 | 1.9x | 44 | 43.6 | 25.3 | 18.4 | 5 |
| Java | 266/266 | 12.52 | 11.38 - 14.61 | 83.5 | 2.5x | 46 | 99.1 | 46.4 | 52.6 | 5 |
| JavaScript | 266/266 | 14.64 | 14.59 - 14.96 | 97.6 | 2.9x | 51 | 93.1 | 59.6 | 33.6 | 5 |
| TypeScript | 266/266 | 14.70 | 14.53 - 14.87 | 98.0 | 2.9x | 50 | 93.3 | 59.3 | 34.0 | 5 |
| Python3 | 266/266 | 169.03 | 168.17 - 170.56 | 1126.9 | 33.1x | 161 | 23.8 | 22.8 | 1.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
