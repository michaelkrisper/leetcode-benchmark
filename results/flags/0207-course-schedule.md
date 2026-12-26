# 207. Course Schedule

`canFinish(numCourses: int, prerequisites: int[][]) -> bool`

2026-12-26 11:05 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 150 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 266/266 | 11.29 | 75.2 | 1.0x | 1 | 4.4 | 2.2 | 2.2 | 5 |
| C++ | 266/266 | 36.36 | 242.4 | 3.2x | 2 | 5.6 | 4.2 | 1.5 | 5 |
| C# | 266/266 | 36.66 | 244.4 | 3.2x | 44 | 43.3 | 25.3 | 18.0 | 5 |
| Go | 266/266 | 39.63 | 264.2 | 3.5x | 2 | 37.9 | 6.2 | 31.7 | 5 |
| Java | 266/266 | 43.40 | 289.3 | 3.8x | 47 | 89.1 | 46.6 | 42.4 | 5 |
| Rust | 266/266 | 43.96 | 293.1 | 3.9x | 1 | 3.3 | 2.1 | 1.3 | 5 |
| TypeScript | 266/266 | 62.94 | 419.6 | 5.6x | 51 | 126.5 | 60.1 | 66.4 | 5 |
| JavaScript | 266/266 | 64.44 | 429.6 | 5.7x | 50 | 126.6 | 59.5 | 67.1 | 5 |
| Python3 | 266/266 | 170.33 | 1135.5 | 15.1x | 162 | 23.7 | 22.8 | 1.0 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
