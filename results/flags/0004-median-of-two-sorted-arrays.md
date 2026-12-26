# 4. Median of Two Sorted Arrays

`findMedianSortedArrays(nums1: int[], nums2: int[]) -> double`

2026-12-26 16:20 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 4000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 248/248 | 0.15 | 0.15 - 0.18 | 0.0 | 1.0x | 1 | 2.4 | 2.3 | 0.1 | 5 |
| C++ | 248/248 | 0.20 | 0.19 - 0.28 | 0.1 | 1.3x | 2 | 4.4 | 4.0 | 0.4 | 5 |
| Rust | 248/248 | 0.32 | 0.31 - 0.34 | 0.1 | 2.1x | 1 | 2.2 | 2.1 | 0.1 | 5 |
| Go | 248/248 | 0.34 | 0.34 - 0.35 | 0.1 | 2.3x | 2 | 38.1 | 6.2 | 31.9 | 5 |
| C# | 248/248 | 0.35 | 0.34 - 0.64 | 0.1 | 2.3x | 44 | 35.0 | 25.2 | 9.7 | 5 |
| TypeScript | 248/248 | 0.44 | 0.43 - 0.49 | 0.1 | 2.9x | 51 | 75.6 | 59.2 | 16.4 | 5 |
| JavaScript | 248/248 | 0.46 | 0.43 - 0.47 | 0.1 | 3.0x | 51 | 75.8 | 59.5 | 16.3 | 5 |
| Java | 248/248 | 0.84 | 0.76 - 0.85 | 0.2 | 5.5x | 46 | 78.3 | 46.4 | 31.9 | 5 |
| Python3 | 248/248 | 10.29 | 10.01 - 11.17 | 2.6 | 67.2x | 165 | 23.9 | 22.7 | 1.2 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
