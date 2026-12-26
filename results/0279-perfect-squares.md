# 279. Perfect Squares

`numSquares(n: int) -> int`

2026-12-26 13:20 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 3 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 228/228 | 2.30 | 2.30 - 2.31 | 767.5 | 1.0x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| C | 228/228 | 2.34 | 2.32 - 2.37 | 781.2 | 1.0x | 1 | 2.2 | 2.3 | -0.0 | 5 |
| Rust | 228/228 | 2.39 | 2.37 - 2.41 | 795.8 | 1.0x | 1 | 2.2 | 2.2 | -0.0 | 5 |
| C# | 228/228 | 2.69 | 2.69 - 2.70 | 898.0 | 1.2x | 38 | 28.7 | 24.1 | 4.6 | 5 |
| Go | 228/228 | 2.87 | 2.85 - 2.96 | 957.8 | 1.2x | 2 | 6.3 | 4.1 | 2.2 | 5 |
| Java | 228/228 | 3.27 | 3.26 - 3.31 | 1088.7 | 1.4x | 47 | 43.6 | 42.9 | 0.7 | 5 |
| TypeScript | 228/228 | 9.56 | 9.54 - 9.60 | 3187.7 | 4.2x | 55 | 60.0 | 59.1 | 0.9 | 5 |
| JavaScript | 228/228 | 9.58 | 9.57 - 9.61 | 3195.0 | 4.2x | 53 | 59.5 | 59.8 | -0.3 | 5 |
| Python3 | 228/228 | 102.37 | 102.20 - 102.38 | 34123.4 | 44.5x | 162 | 22.6 | 22.6 | 0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
