# 739. Daily Temperatures

`dailyTemperatures(temperatures: int[]) -> int[]`

2026-12-25 23:55 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.02 cores

Bench: 20 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 313/313 | 19.21 | 960.3 | 1.0x | 2 | 24.1 | 4.2 | 19.9 | 5 |
| Rust | 313/313 | 19.28 | 963.9 | 1.0x | 1 | 7.7 | 2.1 | 5.6 | 5 |
| C | 313/313 | 19.94 | 997.2 | 1.0x | 1 | 9.0 | 2.2 | 6.7 | 5 |
| Go | 313/313 | 23.20 | 1160.2 | 1.2x | 2 | 39.5 | 6.2 | 33.3 | 5 |
| Java | 313/313 | 24.76 | 1237.8 | 1.3x | 49 | 78.1 | 46.4 | 31.7 | 5 |
| C# | 313/313 | 30.58 | 1528.8 | 1.6x | 44 | 61.0 | 25.3 | 35.7 | 5 |
| JavaScript | 313/313 | 41.73 | 2086.4 | 2.2x | 50 | 119.8 | 58.9 | 60.9 | 5 |
| TypeScript | 313/313 | 42.41 | 2120.4 | 2.2x | 58 | 120.2 | 59.1 | 61.1 | 5 |
| Python3 | 313/313 | 279.13 | 13956.4 | 14.5x | 161 | 24.6 | 22.7 | 1.8 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
