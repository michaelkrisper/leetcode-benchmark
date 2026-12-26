# 300. Longest Increasing Subsequence

`lengthOfLIS(nums: int[]) -> int`

2026-12-25 23:43 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 150 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 315/315 | 10.31 | 68.7 | 1.0x | 1 | 2.2 | 2.1 | 0.1 | 5 |
| C | 315/315 | 10.93 | 72.9 | 1.1x | 1 | 2.4 | 2.3 | 0.1 | 5 |
| JavaScript | 315/315 | 11.41 | 76.1 | 1.1x | 56 | 62.3 | 59.2 | 3.1 | 5 |
| TypeScript | 315/315 | 11.51 | 76.7 | 1.1x | 55 | 62.4 | 60.0 | 2.3 | 5 |
| C++ | 315/315 | 11.75 | 78.4 | 1.1x | 2 | 4.7 | 4.1 | 0.5 | 5 |
| C# | 315/315 | 14.60 | 97.3 | 1.4x | 44 | 35.7 | 25.2 | 10.5 | 5 |
| Go | 315/315 | 15.09 | 100.6 | 1.5x | 2 | 26.7 | 6.2 | 20.6 | 5 |
| Java | 315/315 | 16.41 | 109.4 | 1.6x | 46 | 57.8 | 46.5 | 11.4 | 5 |
| Python3 | 315/315 | 144.91 | 966.1 | 14.1x | 165 | 23.8 | 22.7 | 1.1 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
