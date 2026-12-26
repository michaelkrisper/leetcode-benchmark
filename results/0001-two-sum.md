# 1. Two Sum

`twoSum(nums: int[], target: int) -> int[]`

2026-12-26 13:41 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 100 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 212/212 | 9.29 | 9.24 - 9.35 | 92.9 | 1.0x | 1 | 3.0 | 2.2 | 0.8 | 5 |
| Rust | 212/212 | 29.71 | 29.60 - 30.17 | 297.1 | 3.2x | 1 | 3.1 | 2.2 | 0.9 | 5 |
| Go | 212/212 | 37.79 | 37.37 - 40.60 | 377.9 | 4.1x | 2 | 37.1 | 6.1 | 31.0 | 5 |
| C# | 212/212 | 42.09 | 40.28 - 43.56 | 420.9 | 4.5x | 38 | 39.9 | 24.1 | 15.8 | 5 |
| Java | 212/212 | 44.86 | 43.25 - 49.34 | 448.6 | 4.8x | 47 | 134.6 | 42.9 | 91.8 | 5 |
| TypeScript | 212/212 | 92.05 | 91.22 - 92.76 | 920.5 | 9.9x | 58 | 102.0 | 59.4 | 42.7 | 5 |
| JavaScript | 212/212 | 92.08 | 91.61 - 93.23 | 920.8 | 9.9x | 55 | 101.3 | 59.4 | 41.8 | 5 |
| C++ | 212/212 | 115.19 | 114.93 - 115.70 | 1151.9 | 12.4x | 2 | 6.3 | 4.0 | 2.2 | 5 |
| Python3 | 212/212 | 162.11 | 160.21 - 165.09 | 1621.1 | 17.5x | 163 | 22.6 | 22.6 | 0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
