# 300. Longest Increasing Subsequence

`lengthOfLIS(nums: int[]) -> int`

2026-12-26 14:24 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 150 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 315/315 | 6.29 | 6.24 - 6.32 | 42.0 | 1.0x | 2 | 2.3 | 2.3 | 0.0 | 5 |
| C# | 315/315 | 7.37 | 7.28 - 7.44 | 49.2 | 1.2x | 44 | 35.4 | 25.2 | 10.2 | 5 |
| C | 315/315 | 8.11 | 8.10 - 8.16 | 54.1 | 1.3x | 1 | 2.4 | 2.3 | 0.0 | 5 |
| C++ | 315/315 | 8.13 | 8.12 - 8.16 | 54.2 | 1.3x | 2 | 4.6 | 4.0 | 0.6 | 5 |
| TypeScript | 315/315 | 10.32 | 10.29 - 10.36 | 68.8 | 1.6x | 56 | 63.8 | 59.6 | 4.3 | 5 |
| JavaScript | 315/315 | 10.35 | 10.21 - 10.89 | 69.0 | 1.6x | 49 | 63.4 | 59.9 | 3.4 | 5 |
| Java | 315/315 | 11.40 | 11.08 - 13.95 | 76.0 | 1.8x | 46 | 61.9 | 46.4 | 15.4 | 5 |
| Go | 315/315 | 11.50 | 11.49 - 11.52 | 76.7 | 1.8x | 2 | 30.6 | 6.2 | 24.4 | 5 |
| Python3 | 315/315 | 58.46 | 58.30 - 58.55 | 389.7 | 9.3x | 163 | 23.8 | 22.7 | 1.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
