# 34. Find First and Last Position of Element in Sorted Array

`searchRange(nums: int[], target: int) -> int[]`

2026-12-26 16:00 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 500 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 318/318 | 0.05 | 0.05 - 0.06 | 0.1 | 1.0x | 1 | 2.9 | 2.3 | 0.6 | 5 |
| Rust | 318/318 | 0.06 | 0.05 - 0.07 | 0.1 | 1.2x | 1 | 2.6 | 2.1 | 0.6 | 5 |
| C# | 318/318 | 0.07 | 0.07 - 0.07 | 0.1 | 1.5x | 44 | 39.4 | 25.2 | 14.2 | 5 |
| C++ | 318/318 | 0.10 | 0.08 - 0.15 | 0.2 | 2.1x | 2 | 6.2 | 4.1 | 2.0 | 5 |
| Go | 318/318 | 0.10 | 0.10 - 0.11 | 0.2 | 2.1x | 2 | 37.2 | 6.2 | 31.0 | 5 |
| JavaScript | 318/318 | 0.19 | 0.18 - 0.20 | 0.4 | 3.8x | 52 | 75.7 | 59.3 | 16.4 | 5 |
| TypeScript | 318/318 | 0.19 | 0.18 - 0.19 | 0.4 | 3.9x | 53 | 75.7 | 59.5 | 16.2 | 5 |
| Java | 318/318 | 0.23 | 0.22 - 0.24 | 0.5 | 4.8x | 46 | 69.2 | 46.4 | 22.8 | 5 |
| Python3 | 318/318 | 1.77 | 1.75 - 1.87 | 3.5 | 36.4x | 162 | 23.7 | 22.7 | 0.9 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
