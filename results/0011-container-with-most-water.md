# 11. Container With Most Water

`maxArea(height: int[]) -> int`

2026-12-26 13:36 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 20 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 216/216 | 2.59 | 2.58 - 2.63 | 129.6 | 1.0x | 1 | 9.4 | 2.3 | 7.2 | 5 |
| Rust | 216/216 | 2.59 | 2.57 - 2.62 | 129.6 | 1.0x | 1 | 7.2 | 2.2 | 4.9 | 5 |
| C# | 216/216 | 3.20 | 3.02 - 3.32 | 159.9 | 1.2x | 38 | 47.1 | 24.1 | 23.0 | 5 |
| Go | 216/216 | 3.23 | 3.20 - 3.28 | 161.7 | 1.2x | 2 | 36.9 | 6.0 | 30.9 | 5 |
| Java | 216/216 | 3.47 | 2.96 - 4.11 | 173.4 | 1.3x | 48 | 77.6 | 42.9 | 34.7 | 5 |
| JavaScript | 216/216 | 6.13 | 5.92 - 6.35 | 306.4 | 2.4x | 55 | 88.4 | 59.0 | 29.3 | 5 |
| TypeScript | 216/216 | 6.29 | 6.25 - 6.69 | 314.6 | 2.4x | 53 | 89.2 | 59.2 | 30.0 | 5 |
| C++ | 216/216 | 7.44 | 7.40 - 7.63 | 371.9 | 2.9x | 2 | 23.3 | 4.0 | 19.3 | 5 |
| Python3 | 216/216 | 221.15 | 220.46 - 221.78 | 11057.6 | 85.3x | 162 | 29.4 | 22.6 | 6.8 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
