# 42. Trapping Rain Water

`trap(height: int[]) -> int`

2026-12-26 15:45 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 100 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 218/218 | 2.54 | 2.54 - 2.55 | 25.4 | 1.0x | 1 | 3.5 | 2.3 | 1.2 | 5 |
| C++ | 218/218 | 2.56 | 2.55 - 2.59 | 25.6 | 1.0x | 2 | 8.8 | 4.0 | 4.8 | 5 |
| Rust | 218/218 | 2.67 | 2.66 - 2.71 | 26.7 | 1.0x | 1 | 3.2 | 2.1 | 1.2 | 5 |
| Go | 218/218 | 3.02 | 2.99 - 3.06 | 30.2 | 1.2x | 2 | 36.8 | 4.2 | 32.7 | 5 |
| C# | 218/218 | 3.50 | 3.43 - 3.55 | 35.0 | 1.4x | 44 | 38.2 | 25.3 | 12.9 | 5 |
| Java | 218/218 | 5.16 | 5.05 - 6.00 | 51.6 | 2.0x | 45 | 66.7 | 46.5 | 20.2 | 5 |
| JavaScript | 218/218 | 5.73 | 5.64 - 6.02 | 57.3 | 2.3x | 51 | 75.5 | 59.6 | 15.9 | 5 |
| TypeScript | 218/218 | 6.03 | 5.89 - 6.44 | 60.3 | 2.4x | 54 | 75.8 | 59.7 | 16.1 | 5 |
| Python3 | 218/218 | 125.55 | 125.03 - 125.83 | 1255.5 | 49.4x | 161 | 23.7 | 22.7 | 0.9 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
