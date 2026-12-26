# 76. Minimum Window Substring

`minWindow(s: string, t: string) -> string`

2026-12-26 13:25 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 10 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 318/318 | 2.34 | 2.33 - 2.36 | 234.3 | 1.0x | 1 | 2.8 | 2.3 | 0.5 | 5 |
| C++ | 318/318 | 2.67 | 2.66 - 2.68 | 267.2 | 1.1x | 2 | 4.7 | 4.0 | 0.6 | 5 |
| Rust | 318/318 | 3.15 | 3.15 - 3.16 | 315.4 | 1.3x | 1 | 2.6 | 2.2 | 0.4 | 5 |
| C# | 318/318 | 3.31 | 3.24 - 6.79 | 330.5 | 1.4x | 38 | 36.7 | 24.1 | 12.6 | 5 |
| Go | 318/318 | 4.16 | 4.15 - 4.27 | 415.8 | 1.8x | 2 | 12.4 | 6.1 | 6.2 | 5 |
| Java | 318/318 | 7.92 | 7.70 - 10.02 | 792.4 | 3.4x | 47 | 56.5 | 42.8 | 13.7 | 5 |
| JavaScript | 318/318 | 10.32 | 10.01 - 10.89 | 1032.2 | 4.4x | 56 | 63.9 | 59.3 | 4.6 | 5 |
| TypeScript | 318/318 | 10.88 | 10.28 - 11.00 | 1087.8 | 4.6x | 55 | 63.7 | 59.6 | 4.1 | 5 |
| Python3 | 318/318 | 484.71 | 478.37 - 489.26 | 48471.3 | 206.9x | 165 | 22.6 | 22.6 | 0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
