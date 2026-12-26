# 128. Longest Consecutive Sequence

`longestConsecutive(nums: int[]) -> int`

2026-12-26 14:26 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 5 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 265/265 | 7.79 | 7.63 - 7.85 | 1558.4 | 1.0x | 2 | 24.1 | 4.0 | 20.1 | 5 |
| C | 265/265 | 7.80 | 7.73 - 7.85 | 1560.6 | 1.0x | 1 | 9.2 | 2.3 | 6.9 | 5 |
| Go | 265/265 | 7.98 | 7.96 - 8.01 | 1595.4 | 1.0x | 2 | 37.6 | 6.2 | 31.4 | 5 |
| Rust | 265/265 | 7.98 | 7.88 - 8.01 | 1596.4 | 1.0x | 1 | 8.3 | 2.3 | 6.0 | 5 |
| C# | 265/265 | 8.77 | 8.62 - 8.89 | 1754.5 | 1.1x | 44 | 58.4 | 25.2 | 33.2 | 5 |
| JavaScript | 265/265 | 12.09 | 11.97 - 13.18 | 2417.0 | 1.6x | 51 | 72.5 | 60.0 | 12.4 | 5 |
| TypeScript | 265/265 | 12.49 | 12.15 - 12.79 | 2498.0 | 1.6x | 52 | 72.3 | 59.8 | 12.5 | 5 |
| Java | 265/265 | 15.59 | 15.40 - 23.14 | 3118.8 | 2.0x | 47 | 70.5 | 46.5 | 24.0 | 5 |
| Python3 | 265/265 | 99.82 | 98.05 - 101.97 | 19963.3 | 12.8x | 162 | 38.5 | 22.7 | 15.8 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
