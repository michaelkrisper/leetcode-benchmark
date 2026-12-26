# 55. Jump Game

`canJump(nums: int[]) -> bool`

2026-12-26 13:29 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 200 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 315/315 | 2.08 | 2.08 - 2.09 | 10.4 | 1.0x | 1 | 2.8 | 2.3 | 0.5 | 5 |
| Go | 315/315 | 2.18 | 2.11 - 2.31 | 10.9 | 1.0x | 2 | 36.8 | 6.1 | 30.8 | 5 |
| C++ | 315/315 | 2.32 | 2.32 - 2.34 | 11.6 | 1.1x | 2 | 6.2 | 4.1 | 2.1 | 5 |
| TypeScript | 315/315 | 2.69 | 2.67 - 2.90 | 13.4 | 1.3x | 55 | 65.9 | 59.3 | 6.6 | 5 |
| Rust | 315/315 | 2.78 | 2.77 - 2.80 | 13.9 | 1.3x | 1 | 2.7 | 2.2 | 0.5 | 5 |
| JavaScript | 315/315 | 2.82 | 2.59 - 2.98 | 14.1 | 1.4x | 53 | 65.6 | 59.4 | 6.2 | 5 |
| Java | 315/315 | 3.77 | 3.64 - 6.03 | 18.9 | 1.8x | 47 | 68.6 | 43.0 | 25.7 | 5 |
| C# | 315/315 | 7.76 | 7.47 - 8.10 | 38.8 | 3.7x | 38 | 37.6 | 24.1 | 13.5 | 5 |
| Python3 | 315/315 | 156.67 | 156.20 - 157.00 | 783.3 | 75.3x | 161 | 22.6 | 22.6 | -0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
