# 4. Median of Two Sorted Arrays

`findMedianSortedArrays(nums1: int[], nums2: int[]) -> double`

2026-12-26 11:14 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.09 cores

Bench: 4000 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 248/248 | 0.16 | 0.0 | 1.0x | 1 | 2.3 | 2.3 | 0.1 | 5 |
| C++ | 248/248 | 0.20 | 0.0 | 1.2x | 2 | 4.4 | 4.1 | 0.3 | 5 |
| Rust | 248/248 | 0.32 | 0.1 | 2.0x | 1 | 2.2 | 2.1 | 0.2 | 5 |
| Go | 248/248 | 0.35 | 0.1 | 2.2x | 2 | 38.2 | 6.2 | 32.0 | 5 |
| C# | 248/248 | 0.36 | 0.1 | 2.3x | 44 | 35.0 | 25.2 | 9.8 | 5 |
| TypeScript | 248/248 | 0.45 | 0.1 | 2.8x | 57 | 75.7 | 60.2 | 15.5 | 5 |
| JavaScript | 248/248 | 0.46 | 0.1 | 2.9x | 50 | 76.0 | 59.2 | 16.8 | 5 |
| Java | 248/248 | 0.78 | 0.2 | 4.9x | 45 | 78.3 | 46.4 | 31.9 | 5 |
| Python3 | 248/248 | 10.54 | 2.6 | 66.3x | 164 | 23.9 | 22.9 | 1.0 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
