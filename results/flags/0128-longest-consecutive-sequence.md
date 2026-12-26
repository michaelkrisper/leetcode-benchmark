# 128. Longest Consecutive Sequence

`longestConsecutive(nums: int[]) -> int`

2026-12-26 15:40 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 5 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 265/265 | 16.74 | 15.61 - 17.15 | 3347.4 | 1.0x | 1 | 9.5 | 2.3 | 7.2 | 5 |
| Rust | 265/265 | 25.92 | 25.85 - 26.01 | 5184.7 | 1.5x | 1 | 8.3 | 2.1 | 6.2 | 5 |
| C# | 265/265 | 34.49 | 34.15 - 36.20 | 6897.1 | 2.1x | 44 | 58.5 | 25.2 | 33.3 | 5 |
| Go | 265/265 | 50.59 | 48.74 - 68.74 | 10118.2 | 3.0x | 2 | 38.9 | 4.2 | 34.7 | 5 |
| Java | 265/265 | 64.51 | 60.19 - 68.55 | 12901.7 | 3.9x | 45 | 122.2 | 46.5 | 75.8 | 5 |
| TypeScript | 265/265 | 85.52 | 81.25 - 91.22 | 17103.6 | 5.1x | 56 | 157.4 | 59.2 | 98.2 | 5 |
| JavaScript | 265/265 | 86.02 | 81.64 - 88.83 | 17203.9 | 5.1x | 56 | 156.9 | 59.2 | 97.7 | 5 |
| C++ | 265/265 | 117.39 | 114.98 - 124.01 | 23477.3 | 7.0x | 2 | 24.4 | 4.2 | 20.3 | 5 |
| Python3 | 265/265 | 122.57 | 121.18 - 124.74 | 24513.5 | 7.3x | 162 | 38.5 | 22.7 | 15.8 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
