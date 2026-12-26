# 78. Subsets

`subsets(nums: int[]) -> list<list<int>>`

2026-12-25 23:43 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 300 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 105/105 | 6.75 | 22.5 | 1.0x | 1 | 2.2 | 2.3 | -0.1 | 5 |
| Rust | 105/105 | 7.67 | 25.6 | 1.1x | 1 | 2.1 | 2.1 | -0.0 | 5 |
| C++ | 105/105 | 8.88 | 29.6 | 1.3x | 2 | 4.2 | 4.2 | 0.0 | 5 |
| Java | 105/105 | 10.65 | 35.5 | 1.6x | 45 | 84.5 | 46.4 | 38.1 | 5 |
| TypeScript | 105/105 | 15.01 | 50.0 | 2.2x | 57 | 92.8 | 60.0 | 32.8 | 5 |
| JavaScript | 105/105 | 15.62 | 52.1 | 2.3x | 54 | 92.7 | 58.3 | 34.4 | 5 |
| Go | 105/105 | 15.62 | 52.1 | 2.3x | 2 | 38.6 | 4.2 | 34.5 | 5 |
| C# | 105/105 | 20.96 | 69.9 | 3.1x | 43 | 36.0 | 25.2 | 10.8 | 5 |
| Python3 | 105/105 | 151.98 | 506.6 | 22.5x | 161 | 24.6 | 22.7 | 1.8 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
