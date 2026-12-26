# 215. Kth Largest Element in an Array

`findKthLargest(nums: int[], k: int) -> int`

2026-12-26 15:41 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 12 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 313/313 | 9.80 | 9.78 - 9.84 | 817.0 | 1.0x | 1 | 9.3 | 2.2 | 7.0 | 5 |
| C++ | 313/313 | 9.85 | 9.82 - 10.10 | 820.7 | 1.0x | 2 | 24.0 | 4.0 | 20.0 | 5 |
| C# | 313/313 | 10.31 | 10.28 - 10.35 | 859.6 | 1.1x | 44 | 57.4 | 25.2 | 32.2 | 5 |
| Rust | 313/313 | 10.62 | 10.61 - 10.66 | 885.1 | 1.1x | 1 | 6.4 | 2.1 | 4.4 | 5 |
| Go | 313/313 | 11.07 | 11.03 - 11.28 | 922.6 | 1.1x | 2 | 36.5 | 6.2 | 30.3 | 5 |
| Java | 313/313 | 11.69 | 11.10 - 12.40 | 973.9 | 1.2x | 45 | 66.5 | 46.5 | 20.1 | 5 |
| JavaScript | 313/313 | 12.44 | 12.38 - 12.74 | 1036.8 | 1.3x | 53 | 77.4 | 59.2 | 18.2 | 5 |
| TypeScript | 313/313 | 12.64 | 12.43 - 12.71 | 1053.5 | 1.3x | 55 | 77.7 | 59.3 | 18.4 | 5 |
| Python3 | 313/313 | 162.04 | 158.62 - 163.89 | 13503.7 | 16.5x | 161 | 30.3 | 22.7 | 7.6 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
