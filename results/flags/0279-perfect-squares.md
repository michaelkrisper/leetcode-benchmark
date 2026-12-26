# 279. Perfect Squares

`numSquares(n: int) -> int`

2026-12-25 23:42 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 3 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 228/228 | 2.30 | 766.2 | 1.0x | 2 | 4.2 | 4.2 | 0.0 | 5 |
| C | 228/228 | 2.31 | 770.0 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| Rust | 228/228 | 2.39 | 795.4 | 1.0x | 1 | 2.1 | 2.1 | 0.0 | 5 |
| Go | 228/228 | 2.84 | 947.9 | 1.2x | 2 | 6.4 | 4.2 | 2.2 | 5 |
| Java | 228/228 | 3.27 | 1089.2 | 1.4x | 45 | 47.1 | 46.6 | 0.5 | 5 |
| C# | 228/228 | 3.28 | 1094.2 | 1.4x | 44 | 31.5 | 25.3 | 6.3 | 5 |
| TypeScript | 228/228 | 9.59 | 3197.7 | 4.2x | 51 | 59.7 | 59.2 | 0.5 | 5 |
| JavaScript | 228/228 | 9.62 | 3205.8 | 4.2x | 48 | 59.4 | 59.8 | -0.4 | 5 |
| Python3 | 228/228 | 64.58 | 21527.5 | 28.1x | 161 | 23.6 | 22.7 | 0.8 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
