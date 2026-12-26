# 75. Sort Colors

`sortColors(mut nums: int[]) -> void`

2026-12-26 13:34 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 6000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 471/471 | 2.97 | 2.97 - 3.04 | 0.5 | 1.0x | 1 | 2.3 | 2.2 | 0.1 | 5 |
| C | 471/471 | 3.84 | 3.80 - 4.05 | 0.6 | 1.3x | 1 | 2.5 | 2.3 | 0.2 | 5 |
| Go | 471/471 | 4.33 | 4.23 - 4.48 | 0.7 | 1.5x | 2 | 38.2 | 4.1 | 34.1 | 5 |
| Java | 471/471 | 5.35 | 5.01 - 5.65 | 0.9 | 1.8x | 48 | 73.6 | 42.9 | 30.8 | 5 |
| C++ | 471/471 | 5.93 | 5.91 - 5.97 | 1.0 | 2.0x | 2 | 4.2 | 4.2 | 0.0 | 5 |
| JavaScript | 471/471 | 6.11 | 5.82 - 6.43 | 1.0 | 2.1x | 56 | 90.2 | 59.4 | 30.9 | 5 |
| TypeScript | 471/471 | 6.11 | 5.98 - 6.14 | 1.0 | 2.1x | 56 | 88.8 | 59.1 | 29.7 | 5 |
| C# | 471/471 | 10.73 | 10.47 - 11.13 | 1.8 | 3.6x | 38 | 37.1 | 24.1 | 13.1 | 5 |
| Python3 | 471/471 | 154.05 | 153.01 - 155.84 | 25.7 | 51.9x | 161 | 22.6 | 22.6 | -0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
