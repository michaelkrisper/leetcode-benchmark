# 45. Jump Game II

`jump(nums: int[]) -> int`

2026-12-26 15:40 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 200 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 314/314 | 2.64 | 2.64 - 2.65 | 13.2 | 1.0x | 1 | 2.7 | 2.2 | 0.5 | 5 |
| C++ | 314/314 | 2.65 | 2.65 - 2.66 | 13.3 | 1.0x | 2 | 6.2 | 4.0 | 2.1 | 5 |
| Go | 314/314 | 3.13 | 3.03 - 3.23 | 15.7 | 1.2x | 2 | 35.0 | 6.2 | 28.8 | 5 |
| TypeScript | 314/314 | 4.31 | 4.30 - 4.46 | 21.6 | 1.6x | 51 | 65.4 | 59.8 | 5.6 | 5 |
| JavaScript | 314/314 | 4.57 | 4.42 - 4.78 | 22.8 | 1.7x | 53 | 65.6 | 59.6 | 6.0 | 5 |
| Rust | 314/314 | 4.67 | 4.63 - 4.69 | 23.3 | 1.8x | 1 | 2.6 | 2.1 | 0.6 | 5 |
| Java | 314/314 | 5.27 | 4.97 - 5.45 | 26.4 | 2.0x | 45 | 66.0 | 46.5 | 19.5 | 5 |
| C# | 314/314 | 7.39 | 7.32 - 7.46 | 36.9 | 2.8x | 44 | 38.0 | 25.2 | 12.8 | 5 |
| Python3 | 314/314 | 110.11 | 109.46 - 114.95 | 550.6 | 41.7x | 162 | 23.6 | 22.6 | 0.9 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
