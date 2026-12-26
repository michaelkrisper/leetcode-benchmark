# 34. Find First and Last Position of Element in Sorted Array

`searchRange(nums: int[], target: int) -> int[]`

2026-12-26 13:46 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 500 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 318/318 | 0.05 | 0.05 - 0.05 | 0.1 | 1.0x | 1 | 2.8 | 2.3 | 0.5 | 5 |
| Rust | 318/318 | 0.06 | 0.05 - 0.06 | 0.1 | 1.1x | 1 | 2.8 | 2.2 | 0.5 | 5 |
| C++ | 318/318 | 0.09 | 0.06 - 0.09 | 0.2 | 1.8x | 2 | 6.2 | 4.1 | 2.0 | 5 |
| Go | 318/318 | 0.09 | 0.09 - 0.10 | 0.2 | 2.0x | 2 | 37.1 | 6.1 | 31.0 | 5 |
| C# | 318/318 | 0.16 | 0.15 - 0.16 | 0.3 | 3.2x | 38 | 42.6 | 24.1 | 18.5 | 5 |
| TypeScript | 318/318 | 0.18 | 0.18 - 0.21 | 0.4 | 3.8x | 56 | 75.4 | 59.5 | 15.9 | 5 |
| JavaScript | 318/318 | 0.19 | 0.19 - 0.20 | 0.4 | 4.0x | 53 | 75.0 | 59.5 | 15.4 | 5 |
| Java | 318/318 | 0.23 | 0.22 - 0.27 | 0.5 | 4.8x | 48 | 75.8 | 42.8 | 33.0 | 5 |
| Python3 | 318/318 | 1.77 | 1.75 - 1.84 | 3.5 | 36.6x | 162 | 22.7 | 22.6 | 0.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
