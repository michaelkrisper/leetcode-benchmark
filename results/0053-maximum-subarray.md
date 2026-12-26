# 53. Maximum Subarray

`maxSubArray(nums: int[]) -> int`

2026-12-26 13:38 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 20 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 315/315 | 2.25 | 2.22 - 2.27 | 112.4 | 1.0x | 1 | 7.5 | 2.3 | 5.2 | 5 |
| C# | 315/315 | 2.91 | 2.84 - 3.00 | 145.6 | 1.3x | 38 | 60.1 | 24.1 | 36.0 | 5 |
| C | 315/315 | 3.40 | 3.38 - 3.41 | 169.8 | 1.5x | 1 | 9.6 | 2.3 | 7.3 | 5 |
| Go | 315/315 | 3.41 | 3.35 - 3.48 | 170.5 | 1.5x | 2 | 36.8 | 4.1 | 32.7 | 5 |
| C++ | 315/315 | 3.46 | 3.40 - 3.63 | 172.8 | 1.5x | 2 | 23.4 | 4.2 | 19.2 | 5 |
| Java | 315/315 | 3.96 | 3.45 - 4.12 | 197.9 | 1.8x | 47 | 84.3 | 42.8 | 41.5 | 5 |
| JavaScript | 315/315 | 3.97 | 3.94 - 4.49 | 198.5 | 1.8x | 52 | 89.6 | 59.2 | 30.4 | 5 |
| TypeScript | 315/315 | 4.03 | 3.74 - 4.20 | 201.5 | 1.8x | 56 | 86.8 | 59.2 | 27.6 | 5 |
| Python3 | 315/315 | 109.56 | 109.45 - 109.95 | 5477.8 | 48.7x | 162 | 29.8 | 22.6 | 7.3 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
