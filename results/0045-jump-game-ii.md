# 45. Jump Game II

`jump(nums: int[]) -> int`

2026-12-26 13:29 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 200 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 314/314 | 2.79 | 2.77 - 2.81 | 13.9 | 1.0x | 2 | 6.2 | 4.1 | 2.0 | 5 |
| C | 314/314 | 2.98 | 2.97 - 2.98 | 14.9 | 1.1x | 1 | 2.8 | 2.2 | 0.6 | 5 |
| Go | 314/314 | 3.09 | 3.03 - 3.15 | 15.5 | 1.1x | 2 | 36.9 | 6.1 | 30.8 | 5 |
| Rust | 314/314 | 3.30 | 3.29 - 3.30 | 16.5 | 1.2x | 1 | 2.7 | 2.2 | 0.5 | 5 |
| TypeScript | 314/314 | 4.43 | 4.34 - 4.69 | 22.2 | 1.6x | 54 | 65.7 | 59.5 | 6.2 | 5 |
| JavaScript | 314/314 | 4.48 | 4.28 - 4.53 | 22.4 | 1.6x | 53 | 65.7 | 59.6 | 6.1 | 5 |
| Java | 314/314 | 4.96 | 4.90 - 5.99 | 24.8 | 1.8x | 47 | 72.4 | 42.9 | 29.5 | 5 |
| C# | 314/314 | 7.77 | 7.70 - 7.80 | 38.8 | 2.8x | 38 | 38.6 | 24.1 | 14.5 | 5 |
| Python3 | 314/314 | 150.53 | 150.18 - 151.66 | 752.7 | 54.0x | 161 | 22.4 | 22.4 | -0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
