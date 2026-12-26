# 207. Course Schedule

`canFinish(numCourses: int, prerequisites: int[][]) -> bool`

2026-12-26 15:58 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 150 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 266/266 | 11.11 | 11.01 - 11.30 | 74.0 | 1.0x | 1 | 4.3 | 2.3 | 2.1 | 5 |
| C++ | 266/266 | 36.17 | 36.09 - 36.55 | 241.1 | 3.3x | 2 | 5.7 | 4.0 | 1.6 | 5 |
| C# | 266/266 | 36.61 | 35.67 - 36.94 | 244.1 | 3.3x | 44 | 43.3 | 25.2 | 18.1 | 5 |
| Go | 266/266 | 40.66 | 39.10 - 42.51 | 271.1 | 3.7x | 2 | 38.1 | 6.2 | 31.9 | 5 |
| Rust | 266/266 | 43.70 | 43.51 - 44.44 | 291.3 | 3.9x | 1 | 3.3 | 2.1 | 1.2 | 5 |
| Java | 266/266 | 43.91 | 38.62 - 44.85 | 292.8 | 4.0x | 45 | 89.2 | 46.4 | 42.8 | 5 |
| JavaScript | 266/266 | 62.11 | 61.78 - 63.35 | 414.0 | 5.6x | 55 | 126.3 | 59.3 | 67.0 | 5 |
| TypeScript | 266/266 | 62.81 | 62.15 - 63.53 | 418.7 | 5.7x | 55 | 126.4 | 60.0 | 66.4 | 5 |
| Python3 | 266/266 | 168.67 | 163.89 - 170.65 | 1124.4 | 15.2x | 162 | 23.7 | 22.7 | 1.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
