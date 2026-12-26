# 78. Subsets

`subsets(nums: int[]) -> list<list<int>>`

2026-12-26 13:25 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 300 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 105/105 | 6.67 | 6.62 - 6.74 | 22.2 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| Rust | 105/105 | 8.62 | 8.57 - 8.77 | 28.7 | 1.3x | 1 | 2.2 | 2.3 | -0.1 | 5 |
| C++ | 105/105 | 8.84 | 8.80 - 8.96 | 29.5 | 1.3x | 2 | 4.2 | 4.1 | 0.0 | 5 |
| Java | 105/105 | 13.10 | 12.74 - 13.46 | 43.7 | 2.0x | 47 | 130.2 | 42.9 | 87.3 | 5 |
| TypeScript | 105/105 | 15.10 | 14.60 - 15.34 | 50.3 | 2.3x | 53 | 94.0 | 59.5 | 34.4 | 5 |
| JavaScript | 105/105 | 15.50 | 15.40 - 16.00 | 51.7 | 2.3x | 52 | 93.0 | 59.6 | 33.4 | 5 |
| Go | 105/105 | 15.71 | 14.84 - 17.44 | 52.4 | 2.4x | 2 | 38.5 | 6.1 | 32.4 | 5 |
| C# | 105/105 | 48.31 | 25.81 - 48.56 | 161.0 | 7.2x | 38 | 38.1 | 24.1 | 14.0 | 5 |
| Python3 | 105/105 | 160.88 | 156.48 - 163.69 | 536.3 | 24.1x | 163 | 23.4 | 22.6 | 0.8 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
