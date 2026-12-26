# 78. Subsets

`subsets(nums: int[]) -> list<list<int>>`

2026-12-26 14:25 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 300 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 105/105 | 0.32 | 0.31 - 0.32 | 1.1 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| Rust | 105/105 | 0.35 | 0.35 - 0.35 | 1.2 | 1.1x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| C++ | 105/105 | 0.41 | 0.41 - 0.41 | 1.4 | 1.3x | 2 | 4.3 | 4.2 | 0.1 | 5 |
| Go | 105/105 | 0.85 | 0.80 - 0.92 | 2.8 | 2.7x | 2 | 38.7 | 4.2 | 34.5 | 5 |
| C# | 105/105 | 1.26 | 1.08 - 1.31 | 4.2 | 4.0x | 44 | 34.8 | 25.2 | 9.6 | 5 |
| JavaScript | 105/105 | 1.55 | 1.54 - 1.63 | 5.2 | 4.9x | 50 | 93.5 | 59.2 | 34.4 | 5 |
| TypeScript | 105/105 | 1.55 | 1.53 - 1.73 | 5.2 | 4.9x | 53 | 93.8 | 59.4 | 34.5 | 5 |
| Java | 105/105 | 2.49 | 1.86 - 2.65 | 8.3 | 7.9x | 47 | 86.0 | 46.4 | 39.6 | 5 |
| Python3 | 105/105 | 11.63 | 11.56 - 11.88 | 38.8 | 36.7x | 163 | 23.8 | 22.7 | 1.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
