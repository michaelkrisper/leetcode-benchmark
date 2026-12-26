# 34. Find First and Last Position of Element in Sorted Array

`searchRange(nums: int[], target: int) -> int[]`

2026-12-26 11:06 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 500 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 318/318 | 0.05 | 0.1 | 1.0x | 1 | 2.9 | 2.3 | 0.6 | 5 |
| Rust | 318/318 | 0.06 | 0.1 | 1.2x | 1 | 2.5 | 2.1 | 0.5 | 5 |
| C# | 318/318 | 0.07 | 0.1 | 1.5x | 44 | 39.4 | 25.3 | 14.1 | 5 |
| C++ | 318/318 | 0.10 | 0.2 | 2.1x | 2 | 6.2 | 4.1 | 2.1 | 5 |
| Go | 318/318 | 0.10 | 0.2 | 2.3x | 2 | 37.1 | 4.2 | 32.9 | 5 |
| TypeScript | 318/318 | 0.19 | 0.4 | 4.1x | 60 | 75.8 | 59.7 | 16.1 | 5 |
| JavaScript | 318/318 | 0.19 | 0.4 | 4.1x | 54 | 75.2 | 59.9 | 15.3 | 5 |
| Java | 318/318 | 0.23 | 0.5 | 4.9x | 45 | 71.2 | 46.5 | 24.8 | 5 |
| Python3 | 318/318 | 1.81 | 3.6 | 39.1x | 166 | 23.5 | 22.5 | 1.0 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
