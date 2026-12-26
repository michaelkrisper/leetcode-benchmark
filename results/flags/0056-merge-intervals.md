# 56. Merge Intervals

`merge(intervals: int[][]) -> int[][]`

2026-12-25 23:58 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 24 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 314/314 | 20.22 | 842.5 | 1.0x | 2 | 7.4 | 4.0 | 3.4 | 5 |
| Rust | 314/314 | 21.44 | 893.3 | 1.1x | 1 | 4.7 | 2.1 | 2.6 | 5 |
| C | 314/314 | 29.78 | 1240.8 | 1.5x | 1 | 6.5 | 2.3 | 4.2 | 5 |
| Go | 314/314 | 35.64 | 1485.0 | 1.8x | 2 | 37.6 | 6.2 | 31.4 | 5 |
| C# | 314/314 | 38.21 | 1591.9 | 1.9x | 44 | 43.3 | 25.2 | 18.1 | 5 |
| TypeScript | 314/314 | 86.80 | 3616.6 | 4.3x | 51 | 97.4 | 59.8 | 37.6 | 5 |
| JavaScript | 314/314 | 90.70 | 3779.1 | 4.5x | 52 | 97.7 | 59.1 | 38.6 | 5 |
| Python3 | 314/314 | 102.44 | 4268.2 | 5.1x | 161 | 25.3 | 22.7 | 2.6 | 5 |
| Java | 314/314 | 140.76 | 5864.9 | 7.0x | 46 | 71.7 | 46.5 | 25.2 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
