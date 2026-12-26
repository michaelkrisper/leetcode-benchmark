# 300. Longest Increasing Subsequence

`lengthOfLIS(nums: int[]) -> int`

2026-12-26 13:24 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.02 cores

Bench: 150 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 315/315 | 10.56 | 10.50 - 10.60 | 70.4 | 1.0x | 1 | 2.3 | 2.2 | 0.1 | 5 |
| C++ | 315/315 | 10.80 | 10.79 - 10.88 | 72.0 | 1.0x | 2 | 4.6 | 4.1 | 0.5 | 5 |
| JavaScript | 315/315 | 11.48 | 11.41 - 11.56 | 76.5 | 1.1x | 56 | 62.1 | 58.9 | 3.2 | 5 |
| TypeScript | 315/315 | 11.54 | 11.49 - 11.60 | 76.9 | 1.1x | 54 | 62.0 | 59.6 | 2.4 | 5 |
| C | 315/315 | 12.25 | 12.22 - 12.52 | 81.6 | 1.2x | 1 | 2.3 | 2.2 | 0.1 | 5 |
| Go | 315/315 | 14.93 | 14.79 - 14.95 | 99.5 | 1.4x | 2 | 26.6 | 6.2 | 20.4 | 5 |
| C# | 315/315 | 16.56 | 15.91 - 17.42 | 110.4 | 1.6x | 38 | 34.4 | 24.1 | 10.3 | 5 |
| Java | 315/315 | 16.59 | 16.30 - 17.59 | 110.6 | 1.6x | 47 | 59.5 | 42.9 | 16.6 | 5 |
| Python3 | 315/315 | 217.39 | 216.54 - 222.15 | 1449.3 | 20.6x | 161 | 22.6 | 22.6 | 0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
