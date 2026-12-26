# 55. Jump Game

`canJump(nums: int[]) -> bool`

2026-12-26 15:39 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 200 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Go | 315/315 | 2.23 | 2.13 - 2.29 | 11.1 | 1.0x | 2 | 36.9 | 6.2 | 30.7 | 5 |
| C++ | 315/315 | 2.32 | 2.32 - 2.33 | 11.6 | 1.0x | 2 | 6.2 | 4.2 | 2.0 | 5 |
| C | 315/315 | 2.44 | 2.44 - 2.44 | 12.2 | 1.1x | 1 | 2.8 | 2.3 | 0.5 | 5 |
| TypeScript | 315/315 | 2.72 | 2.57 - 2.79 | 13.6 | 1.2x | 52 | 64.7 | 59.6 | 5.1 | 5 |
| JavaScript | 315/315 | 2.72 | 2.64 - 2.87 | 13.6 | 1.2x | 50 | 65.3 | 59.2 | 6.1 | 5 |
| Rust | 315/315 | 2.78 | 2.78 - 2.78 | 13.9 | 1.2x | 1 | 2.6 | 2.1 | 0.5 | 5 |
| Java | 315/315 | 3.77 | 3.55 - 4.05 | 18.8 | 1.7x | 46 | 67.5 | 46.5 | 21.1 | 5 |
| C# | 315/315 | 7.66 | 7.62 - 7.71 | 38.3 | 3.4x | 44 | 37.5 | 25.2 | 12.2 | 5 |
| Python3 | 315/315 | 120.56 | 118.92 - 123.27 | 602.8 | 54.1x | 162 | 23.6 | 22.7 | 0.9 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
