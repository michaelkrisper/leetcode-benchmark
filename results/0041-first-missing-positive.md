# 41. First Missing Positive

`firstMissingPositive(nums: int[]) -> int`

2026-12-26 13:32 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 10 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Java | 318/318 | 13.68 | 13.19 - 13.93 | 1368.1 | 1.0x | 48 | 80.8 | 42.8 | 38.0 | 5 |
| Go | 318/318 | 14.26 | 14.03 - 14.59 | 1425.8 | 1.0x | 2 | 36.5 | 6.2 | 30.4 | 5 |
| C++ | 318/318 | 14.66 | 14.48 - 16.87 | 1466.1 | 1.1x | 2 | 23.8 | 4.2 | 19.7 | 5 |
| C | 318/318 | 15.65 | 14.99 - 16.42 | 1565.4 | 1.1x | 1 | 10.4 | 2.3 | 8.1 | 5 |
| Rust | 318/318 | 15.71 | 14.99 - 16.95 | 1571.0 | 1.1x | 1 | 9.1 | 2.2 | 6.8 | 5 |
| C# | 318/318 | 15.92 | 14.46 - 16.78 | 1591.9 | 1.2x | 38 | 52.8 | 24.1 | 28.7 | 5 |
| TypeScript | 318/318 | 17.42 | 16.68 - 17.54 | 1742.5 | 1.3x | 54 | 76.5 | 59.9 | 16.5 | 5 |
| JavaScript | 318/318 | 17.78 | 17.54 - 18.82 | 1777.7 | 1.3x | 51 | 76.1 | 59.4 | 16.6 | 5 |
| Python3 | 318/318 | 327.90 | 326.00 - 337.47 | 32790.1 | 24.0x | 164 | 29.9 | 22.6 | 7.3 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
