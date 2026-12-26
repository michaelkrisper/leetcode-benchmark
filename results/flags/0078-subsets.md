# 78. Subsets

`subsets(nums: int[]) -> list<list<int>>`

2026-12-26 15:34 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 300 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 105/105 | 6.75 | 6.73 - 6.82 | 22.5 | 1.0x | 1 | 2.3 | 2.2 | 0.0 | 5 |
| Rust | 105/105 | 7.71 | 7.64 - 7.72 | 25.7 | 1.1x | 1 | 2.1 | 2.1 | 0.0 | 5 |
| C++ | 105/105 | 8.91 | 8.86 - 9.24 | 29.7 | 1.3x | 2 | 4.2 | 4.2 | 0.0 | 5 |
| Java | 105/105 | 11.44 | 10.42 - 12.40 | 38.1 | 1.7x | 45 | 86.8 | 46.5 | 40.3 | 5 |
| TypeScript | 105/105 | 15.08 | 14.86 - 15.35 | 50.3 | 2.2x | 54 | 92.8 | 59.8 | 33.0 | 5 |
| JavaScript | 105/105 | 15.34 | 15.15 - 15.71 | 51.1 | 2.3x | 52 | 92.8 | 60.0 | 32.8 | 5 |
| Go | 105/105 | 15.70 | 14.96 - 16.04 | 52.3 | 2.3x | 2 | 38.6 | 6.2 | 32.4 | 5 |
| C# | 105/105 | 20.57 | 20.39 - 21.34 | 68.6 | 3.0x | 44 | 35.9 | 25.3 | 10.7 | 5 |
| Python3 | 105/105 | 151.03 | 149.52 - 159.34 | 503.4 | 22.4x | 162 | 24.6 | 22.7 | 1.9 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
