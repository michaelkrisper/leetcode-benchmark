# 42. Trapping Rain Water

`trap(height: int[]) -> int`

2026-12-26 13:38 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 100 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 218/218 | 2.55 | 2.54 - 2.56 | 25.5 | 1.0x | 1 | 3.5 | 2.3 | 1.2 | 5 |
| Rust | 218/218 | 2.66 | 2.65 - 2.67 | 26.6 | 1.0x | 1 | 3.4 | 2.2 | 1.2 | 5 |
| C++ | 218/218 | 2.74 | 2.74 - 2.79 | 27.4 | 1.1x | 2 | 8.3 | 4.0 | 4.2 | 5 |
| Go | 218/218 | 3.06 | 2.93 - 3.14 | 30.6 | 1.2x | 2 | 36.9 | 6.0 | 30.9 | 5 |
| C# | 218/218 | 3.65 | 3.64 - 3.71 | 36.5 | 1.4x | 38 | 41.5 | 24.1 | 17.4 | 5 |
| Java | 218/218 | 5.00 | 4.87 - 5.77 | 50.0 | 2.0x | 47 | 75.9 | 42.8 | 33.0 | 5 |
| TypeScript | 218/218 | 5.65 | 5.63 - 5.90 | 56.5 | 2.2x | 57 | 75.7 | 59.4 | 16.3 | 5 |
| JavaScript | 218/218 | 6.01 | 5.72 - 6.16 | 60.1 | 2.4x | 52 | 75.5 | 59.7 | 15.8 | 5 |
| Python3 | 218/218 | 224.06 | 223.41 - 225.14 | 2240.6 | 88.0x | 162 | 22.6 | 22.6 | -0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
