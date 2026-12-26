# 53. Maximum Subarray

`maxSubArray(nums: int[]) -> int`

2026-12-25 23:52 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 20 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 315/315 | 2.58 | 128.9 | 1.0x | 1 | 9.5 | 2.3 | 7.3 | 5 |
| Rust | 315/315 | 2.61 | 130.4 | 1.0x | 1 | 8.0 | 2.1 | 5.9 | 5 |
| C++ | 315/315 | 2.62 | 131.2 | 1.0x | 2 | 24.1 | 4.0 | 20.1 | 5 |
| C# | 315/315 | 2.82 | 140.9 | 1.1x | 44 | 58.6 | 25.2 | 33.4 | 5 |
| Go | 315/315 | 3.37 | 168.4 | 1.3x | 2 | 38.9 | 6.2 | 32.7 | 5 |
| JavaScript | 315/315 | 3.97 | 198.6 | 1.5x | 53 | 88.3 | 59.4 | 28.8 | 5 |
| TypeScript | 315/315 | 3.99 | 199.7 | 1.5x | 52 | 87.1 | 59.4 | 27.7 | 5 |
| Java | 315/315 | 4.11 | 205.7 | 1.6x | 46 | 68.7 | 46.6 | 22.1 | 5 |
| Python3 | 315/315 | 59.67 | 2983.7 | 23.1x | 161 | 30.8 | 22.6 | 8.2 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
