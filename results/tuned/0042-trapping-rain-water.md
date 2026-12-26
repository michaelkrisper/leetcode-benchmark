# 42. Trapping Rain Water

`trap(height: int[]) -> int`

2026-12-26 14:34 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 100 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 218/218 | 1.55 | 1.54 - 1.56 | 15.5 | 1.0x | 1 | 3.2 | 2.3 | 0.8 | 5 |
| C | 218/218 | 1.55 | 1.54 - 1.57 | 15.5 | 1.0x | 1 | 3.5 | 2.3 | 1.2 | 5 |
| C++ | 218/218 | 2.02 | 1.98 - 2.05 | 20.2 | 1.3x | 2 | 8.8 | 4.1 | 4.7 | 5 |
| C# | 218/218 | 2.06 | 2.04 - 2.14 | 20.6 | 1.3x | 44 | 40.0 | 25.3 | 14.8 | 5 |
| Go | 218/218 | 3.03 | 2.99 - 3.05 | 30.3 | 2.0x | 2 | 37.0 | 6.2 | 30.8 | 5 |
| Java | 218/218 | 4.67 | 4.19 - 5.08 | 46.7 | 3.0x | 46 | 74.1 | 46.4 | 27.6 | 5 |
| TypeScript | 218/218 | 5.24 | 5.14 - 5.26 | 52.4 | 3.4x | 54 | 69.5 | 59.4 | 10.1 | 5 |
| JavaScript | 218/218 | 5.25 | 5.18 - 5.36 | 52.5 | 3.4x | 53 | 69.5 | 59.2 | 10.3 | 5 |
| Python3 | 218/218 | 125.44 | 125.31 - 126.29 | 1254.4 | 81.1x | 161 | 23.7 | 22.7 | 0.9 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
