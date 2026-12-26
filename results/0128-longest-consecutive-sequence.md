# 128. Longest Consecutive Sequence

`longestConsecutive(nums: int[]) -> int`

2026-12-26 13:32 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 5 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 265/265 | 15.91 | 15.18 - 16.61 | 3182.2 | 1.0x | 1 | 9.9 | 2.3 | 7.6 | 5 |
| C# | 265/265 | 29.75 | 27.73 - 30.37 | 5949.5 | 1.9x | 38 | 56.2 | 24.1 | 32.2 | 5 |
| Rust | 265/265 | 31.45 | 31.31 - 31.68 | 6289.8 | 2.0x | 1 | 8.6 | 2.2 | 6.4 | 5 |
| Go | 265/265 | 49.19 | 48.74 - 50.11 | 9838.1 | 3.1x | 2 | 38.9 | 6.1 | 32.8 | 5 |
| TypeScript | 265/265 | 85.57 | 84.35 - 87.79 | 17114.6 | 5.4x | 53 | 157.2 | 59.6 | 97.6 | 5 |
| JavaScript | 265/265 | 86.56 | 81.66 - 87.61 | 17312.2 | 5.4x | 51 | 157.0 | 59.5 | 97.5 | 5 |
| Java | 265/265 | 95.55 | 83.83 - 98.06 | 19110.7 | 6.0x | 48 | 219.6 | 42.9 | 176.8 | 5 |
| C++ | 265/265 | 117.74 | 117.50 - 121.26 | 23547.8 | 7.4x | 2 | 24.4 | 4.1 | 20.4 | 5 |
| Python3 | 265/265 | 136.94 | 135.34 - 141.12 | 27387.3 | 8.6x | 162 | 37.4 | 22.6 | 14.9 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
