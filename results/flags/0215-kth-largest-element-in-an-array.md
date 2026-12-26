# 215. Kth Largest Element in an Array

`findKthLargest(nums: int[], k: int) -> int`

2026-12-25 23:46 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 12 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 313/313 | 9.80 | 816.5 | 1.0x | 1 | 9.1 | 2.3 | 6.9 | 5 |
| C++ | 313/313 | 10.02 | 835.4 | 1.0x | 2 | 23.8 | 4.2 | 19.7 | 5 |
| C# | 313/313 | 10.28 | 856.8 | 1.0x | 44 | 57.4 | 25.3 | 32.2 | 5 |
| Rust | 313/313 | 10.64 | 886.8 | 1.1x | 1 | 7.9 | 2.0 | 5.8 | 5 |
| Go | 313/313 | 11.09 | 924.1 | 1.1x | 2 | 36.6 | 6.2 | 30.4 | 5 |
| Java | 313/313 | 11.75 | 979.5 | 1.2x | 45 | 65.2 | 46.5 | 18.7 | 5 |
| JavaScript | 313/313 | 12.62 | 1051.7 | 1.3x | 51 | 77.5 | 59.3 | 18.2 | 5 |
| TypeScript | 313/313 | 12.65 | 1054.2 | 1.3x | 57 | 77.6 | 59.4 | 18.2 | 5 |
| Python3 | 313/313 | 160.84 | 13403.7 | 16.4x | 162 | 30.0 | 22.7 | 7.2 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
