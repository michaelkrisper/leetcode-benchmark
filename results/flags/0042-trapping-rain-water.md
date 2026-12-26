# 42. Trapping Rain Water

`trap(height: int[]) -> int`

2026-12-25 23:51 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 100 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 218/218 | 2.54 | 25.4 | 1.0x | 1 | 3.6 | 2.3 | 1.3 | 5 |
| C++ | 218/218 | 2.58 | 25.8 | 1.0x | 2 | 8.3 | 4.1 | 4.1 | 5 |
| Rust | 218/218 | 2.66 | 26.6 | 1.0x | 1 | 3.3 | 2.1 | 1.1 | 5 |
| Go | 218/218 | 3.01 | 30.1 | 1.2x | 2 | 36.9 | 4.2 | 32.8 | 5 |
| C# | 218/218 | 3.48 | 34.8 | 1.4x | 44 | 38.3 | 25.2 | 13.1 | 5 |
| Java | 218/218 | 5.19 | 51.9 | 2.0x | 45 | 64.3 | 46.4 | 17.9 | 5 |
| JavaScript | 218/218 | 5.83 | 58.3 | 2.3x | 52 | 76.2 | 59.1 | 17.1 | 5 |
| TypeScript | 218/218 | 5.99 | 59.9 | 2.4x | 52 | 76.5 | 59.2 | 17.3 | 5 |
| Python3 | 218/218 | 125.44 | 1254.4 | 49.4x | 166 | 23.5 | 22.7 | 0.8 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
