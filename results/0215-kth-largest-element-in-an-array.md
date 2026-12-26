# 215. Kth Largest Element in an Array

`findKthLargest(nums: int[], k: int) -> int`

2026-12-26 13:32 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 12 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 313/313 | 10.01 | 9.98 - 10.07 | 834.5 | 1.0x | 1 | 9.0 | 2.3 | 6.7 | 5 |
| C++ | 313/313 | 10.06 | 9.91 - 10.10 | 838.2 | 1.0x | 2 | 23.5 | 4.1 | 19.4 | 5 |
| C# | 313/313 | 10.85 | 10.77 - 10.88 | 904.5 | 1.1x | 38 | 61.6 | 24.1 | 37.4 | 5 |
| Rust | 313/313 | 10.93 | 10.90 - 10.98 | 911.0 | 1.1x | 1 | 8.1 | 2.2 | 5.9 | 5 |
| Go | 313/313 | 11.05 | 10.98 - 11.25 | 921.0 | 1.1x | 2 | 36.5 | 6.0 | 30.5 | 5 |
| Java | 313/313 | 11.61 | 11.19 - 13.23 | 967.1 | 1.2x | 47 | 83.5 | 43.1 | 40.4 | 5 |
| TypeScript | 313/313 | 12.53 | 12.40 - 12.90 | 1044.3 | 1.3x | 53 | 78.3 | 59.4 | 18.9 | 5 |
| JavaScript | 313/313 | 12.61 | 12.44 - 12.89 | 1050.6 | 1.3x | 51 | 76.9 | 59.4 | 17.5 | 5 |
| Python3 | 313/313 | 236.98 | 236.20 - 246.09 | 19748.7 | 23.7x | 161 | 29.4 | 22.6 | 6.8 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
