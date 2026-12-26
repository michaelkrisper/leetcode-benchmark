# 4. Median of Two Sorted Arrays

`findMedianSortedArrays(nums1: int[], nums2: int[]) -> double`

2026-12-26 14:09 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 4000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 248/248 | 0.18 | 0.17 - 0.20 | 0.0 | 1.0x | 1 | 2.4 | 2.2 | 0.2 | 5 |
| C++ | 248/248 | 0.23 | 0.20 - 0.23 | 0.1 | 1.2x | 2 | 4.4 | 4.0 | 0.4 | 5 |
| Rust | 248/248 | 0.35 | 0.35 - 0.37 | 0.1 | 1.9x | 1 | 2.2 | 2.2 | 0.0 | 5 |
| Go | 248/248 | 0.40 | 0.40 - 0.42 | 0.1 | 2.2x | 2 | 38.2 | 6.2 | 32.0 | 5 |
| TypeScript | 248/248 | 0.46 | 0.44 - 0.46 | 0.1 | 2.5x | 58 | 76.2 | 59.5 | 16.8 | 5 |
| JavaScript | 248/248 | 0.47 | 0.46 - 0.50 | 0.1 | 2.5x | 56 | 75.8 | 59.4 | 16.3 | 5 |
| C# | 248/248 | 0.56 | 0.55 - 0.58 | 0.1 | 3.0x | 38 | 39.3 | 24.1 | 15.2 | 5 |
| Java | 248/248 | 0.87 | 0.85 - 0.93 | 0.2 | 4.7x | 48 | 74.6 | 42.9 | 31.7 | 5 |
| Python3 | 248/248 | 11.37 | 11.26 - 11.43 | 2.8 | 61.6x | 162 | 22.6 | 22.6 | 0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
