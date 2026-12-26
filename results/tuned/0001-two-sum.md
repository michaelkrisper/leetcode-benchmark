# 1. Two Sum

`twoSum(nums: int[], target: int) -> int[]`

2026-12-26 14:30 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 100 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 212/212 | 2.92 | 2.91 - 2.95 | 29.2 | 1.0x | 1 | 3.2 | 2.3 | 0.8 | 5 |
| Rust | 212/212 | 3.03 | 3.01 - 3.05 | 30.3 | 1.0x | 1 | 2.8 | 2.3 | 0.5 | 5 |
| C++ | 212/212 | 3.06 | 2.99 - 3.10 | 30.6 | 1.0x | 2 | 6.3 | 4.2 | 2.1 | 5 |
| Go | 212/212 | 3.42 | 3.36 - 3.50 | 34.2 | 1.2x | 2 | 37.0 | 4.2 | 32.8 | 5 |
| C# | 212/212 | 3.90 | 3.86 - 3.94 | 39.0 | 1.3x | 44 | 39.0 | 25.3 | 13.8 | 5 |
| JavaScript | 212/212 | 6.02 | 5.89 - 6.52 | 60.2 | 2.1x | 51 | 70.9 | 59.3 | 11.6 | 5 |
| TypeScript | 212/212 | 6.41 | 5.94 - 7.77 | 64.1 | 2.2x | 54 | 71.1 | 59.2 | 11.9 | 5 |
| Java | 212/212 | 7.96 | 6.92 - 8.49 | 79.6 | 2.7x | 46 | 69.6 | 46.4 | 23.2 | 5 |
| Python3 | 212/212 | 90.46 | 89.56 - 91.68 | 904.6 | 30.9x | 161 | 22.8 | 22.7 | 0.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
