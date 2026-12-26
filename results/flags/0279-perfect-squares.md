# 279. Perfect Squares

`numSquares(n: int) -> int`

2026-12-26 15:31 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 3 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 228/228 | 2.30 | 2.29 - 2.32 | 766.4 | 1.0x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| C | 228/228 | 2.31 | 2.31 - 2.34 | 769.7 | 1.0x | 1 | 2.3 | 2.2 | 0.0 | 5 |
| Rust | 228/228 | 2.39 | 2.38 - 2.40 | 795.5 | 1.0x | 1 | 2.1 | 2.1 | -0.0 | 5 |
| Go | 228/228 | 2.85 | 2.83 - 2.86 | 951.1 | 1.2x | 2 | 6.4 | 6.2 | 0.2 | 5 |
| C# | 228/228 | 3.07 | 3.06 - 3.46 | 1024.0 | 1.3x | 44 | 31.6 | 25.2 | 6.3 | 5 |
| Java | 228/228 | 4.17 | 3.25 - 4.22 | 1388.7 | 1.8x | 45 | 47.2 | 46.5 | 0.7 | 5 |
| JavaScript | 228/228 | 9.57 | 9.56 - 9.63 | 3191.5 | 4.2x | 53 | 59.7 | 59.2 | 0.5 | 5 |
| TypeScript | 228/228 | 9.70 | 9.53 - 9.92 | 3232.5 | 4.2x | 54 | 59.6 | 59.9 | -0.2 | 5 |
| Python3 | 228/228 | 65.01 | 64.58 - 65.54 | 21670.1 | 28.3x | 163 | 23.7 | 22.7 | 0.9 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
