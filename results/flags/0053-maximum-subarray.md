# 53. Maximum Subarray

`maxSubArray(nums: int[]) -> int`

2026-12-26 15:47 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 20 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 315/315 | 2.55 | 2.54 - 2.65 | 127.5 | 1.0x | 2 | 23.6 | 4.1 | 19.6 | 5 |
| Rust | 315/315 | 2.57 | 2.55 - 2.60 | 128.5 | 1.0x | 1 | 8.0 | 2.1 | 5.9 | 5 |
| C | 315/315 | 2.58 | 2.57 - 2.65 | 129.1 | 1.0x | 1 | 9.7 | 2.3 | 7.4 | 5 |
| C# | 315/315 | 2.87 | 2.76 - 2.91 | 143.7 | 1.1x | 44 | 58.6 | 25.2 | 33.3 | 5 |
| Go | 315/315 | 3.40 | 3.34 - 3.45 | 170.0 | 1.3x | 2 | 36.8 | 6.2 | 30.7 | 5 |
| Java | 315/315 | 3.96 | 3.43 - 3.98 | 198.1 | 1.6x | 45 | 70.6 | 46.3 | 24.3 | 5 |
| TypeScript | 315/315 | 3.99 | 3.93 - 4.50 | 199.6 | 1.6x | 50 | 88.1 | 59.5 | 28.6 | 5 |
| JavaScript | 315/315 | 3.99 | 3.77 - 4.50 | 199.7 | 1.6x | 52 | 87.5 | 60.1 | 27.4 | 5 |
| Python3 | 315/315 | 59.72 | 59.63 - 59.99 | 2986.1 | 23.4x | 162 | 30.0 | 22.6 | 7.4 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
