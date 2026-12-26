# 215. Kth Largest Element in an Array

`findKthLargest(nums: int[], k: int) -> int`

2026-12-26 14:30 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 12 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 313/313 | 1.39 | 1.34 - 1.42 | 115.5 | 1.0x | 1 | 9.5 | 2.3 | 7.1 | 5 |
| C++ | 313/313 | 1.72 | 1.72 - 1.77 | 143.5 | 1.2x | 2 | 23.3 | 4.0 | 19.3 | 5 |
| Rust | 313/313 | 1.74 | 1.72 - 1.76 | 145.4 | 1.3x | 1 | 8.4 | 2.3 | 6.1 | 5 |
| Go | 313/313 | 1.88 | 1.84 - 1.93 | 156.5 | 1.4x | 2 | 37.0 | 4.2 | 32.8 | 5 |
| C# | 313/313 | 2.01 | 2.00 - 2.06 | 167.7 | 1.5x | 44 | 50.8 | 25.2 | 25.6 | 5 |
| TypeScript | 313/313 | 2.18 | 2.17 - 2.41 | 181.9 | 1.6x | 55 | 79.8 | 59.8 | 20.0 | 5 |
| JavaScript | 313/313 | 2.24 | 2.19 - 2.38 | 186.9 | 1.6x | 55 | 79.6 | 59.7 | 20.0 | 5 |
| Java | 313/313 | 2.29 | 2.24 - 2.37 | 191.2 | 1.7x | 47 | 73.2 | 46.5 | 26.7 | 5 |
| Python3 | 313/313 | 44.25 | 44.16 - 47.19 | 3687.9 | 31.9x | 163 | 31.4 | 22.7 | 8.6 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
