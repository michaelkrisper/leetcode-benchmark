# 300. Longest Increasing Subsequence

`lengthOfLIS(nums: int[]) -> int`

2026-12-26 15:33 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 150 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 315/315 | 10.31 | 10.31 - 10.37 | 68.8 | 1.0x | 1 | 2.2 | 2.1 | 0.1 | 5 |
| C | 315/315 | 10.91 | 10.90 - 10.94 | 72.7 | 1.1x | 1 | 2.3 | 2.2 | 0.1 | 5 |
| JavaScript | 315/315 | 11.39 | 11.36 - 11.52 | 75.9 | 1.1x | 53 | 62.0 | 59.1 | 3.0 | 5 |
| TypeScript | 315/315 | 11.64 | 11.48 - 11.66 | 77.6 | 1.1x | 52 | 61.9 | 59.8 | 2.1 | 5 |
| C++ | 315/315 | 11.76 | 11.73 - 11.81 | 78.4 | 1.1x | 2 | 4.7 | 4.0 | 0.6 | 5 |
| C# | 315/315 | 14.69 | 14.61 - 14.82 | 97.9 | 1.4x | 44 | 35.8 | 25.2 | 10.6 | 5 |
| Go | 315/315 | 15.08 | 15.03 - 15.14 | 100.5 | 1.5x | 2 | 26.6 | 4.2 | 22.4 | 5 |
| Java | 315/315 | 16.14 | 16.00 - 16.90 | 107.6 | 1.6x | 46 | 59.9 | 46.4 | 13.4 | 5 |
| Python3 | 315/315 | 145.14 | 143.79 - 146.11 | 967.6 | 14.1x | 161 | 23.7 | 22.7 | 1.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
