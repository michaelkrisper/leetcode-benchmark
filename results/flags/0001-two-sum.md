# 1. Two Sum

`twoSum(nums: int[], target: int) -> int[]`

2026-12-26 15:50 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 100 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 212/212 | 8.15 | 8.01 - 8.18 | 81.5 | 1.0x | 1 | 3.0 | 2.2 | 0.8 | 5 |
| Rust | 212/212 | 27.15 | 27.08 - 30.64 | 271.5 | 3.3x | 1 | 2.9 | 2.1 | 0.8 | 5 |
| C# | 212/212 | 36.80 | 36.60 - 38.23 | 368.0 | 4.5x | 44 | 38.0 | 25.2 | 12.8 | 5 |
| Java | 212/212 | 43.27 | 41.73 - 46.22 | 432.7 | 5.3x | 45 | 107.5 | 46.5 | 61.0 | 5 |
| Go | 212/212 | 44.56 | 38.72 - 45.92 | 445.6 | 5.5x | 2 | 39.0 | 6.2 | 32.8 | 5 |
| TypeScript | 212/212 | 91.78 | 91.48 - 92.69 | 917.8 | 11.3x | 51 | 101.3 | 59.1 | 42.1 | 5 |
| JavaScript | 212/212 | 92.30 | 91.46 - 94.19 | 923.0 | 11.3x | 51 | 101.3 | 59.9 | 41.4 | 5 |
| C++ | 212/212 | 114.40 | 113.89 - 114.93 | 1144.0 | 14.0x | 2 | 6.3 | 4.0 | 2.2 | 5 |
| Python3 | 212/212 | 142.31 | 141.55 - 142.80 | 1423.1 | 17.5x | 161 | 23.7 | 22.7 | 1.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
