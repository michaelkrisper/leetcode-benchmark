# 56. Merge Intervals

`merge(intervals: int[][]) -> int[][]`

2026-12-26 13:35 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 24 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 314/314 | 20.74 | 20.64 - 20.82 | 864.0 | 1.0x | 2 | 7.4 | 4.1 | 3.3 | 5 |
| Rust | 314/314 | 21.69 | 21.65 - 21.92 | 903.7 | 1.0x | 1 | 4.8 | 2.2 | 2.6 | 5 |
| C | 314/314 | 30.12 | 30.08 - 30.34 | 1255.0 | 1.5x | 1 | 6.5 | 2.3 | 4.3 | 5 |
| Go | 314/314 | 36.27 | 35.40 - 37.14 | 1511.3 | 1.7x | 2 | 37.4 | 4.2 | 33.2 | 5 |
| C# | 314/314 | 48.11 | 40.04 - 49.56 | 2004.8 | 2.3x | 38 | 46.0 | 24.1 | 21.9 | 5 |
| TypeScript | 314/314 | 87.85 | 86.80 - 90.46 | 3660.6 | 4.2x | 55 | 98.2 | 59.1 | 39.1 | 5 |
| JavaScript | 314/314 | 88.83 | 87.79 - 91.37 | 3701.1 | 4.3x | 52 | 97.6 | 59.7 | 37.9 | 5 |
| Python3 | 314/314 | 111.38 | 110.38 - 111.85 | 4640.9 | 5.4x | 163 | 24.3 | 22.6 | 1.7 | 5 |
| Java | 314/314 | 135.53 | 127.32 - 146.75 | 5647.3 | 6.5x | 47 | 81.1 | 42.9 | 38.2 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
