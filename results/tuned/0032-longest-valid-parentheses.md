# 32. Longest Valid Parentheses

`longestValidParentheses(s: string) -> int`

2026-12-26 14:25 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 99 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 478/478 | 12.04 | 12.00 - 12.12 | 121.6 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| Rust | 478/478 | 12.15 | 12.13 - 12.38 | 122.7 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| Go | 478/478 | 12.25 | 12.23 - 12.32 | 123.7 | 1.0x | 2 | 24.5 | 6.0 | 18.4 | 5 |
| Java | 478/478 | 12.26 | 11.40 - 12.94 | 123.8 | 1.0x | 45 | 62.7 | 46.5 | 16.1 | 5 |
| C++ | 478/478 | 12.36 | 12.32 - 12.38 | 124.8 | 1.0x | 2 | 4.1 | 4.2 | -0.1 | 5 |
| C# | 478/478 | 17.96 | 17.79 - 17.98 | 181.5 | 1.5x | 44 | 36.2 | 25.2 | 11.0 | 5 |
| TypeScript | 478/478 | 27.97 | 27.71 - 28.90 | 282.5 | 2.3x | 53 | 63.3 | 59.4 | 3.9 | 5 |
| JavaScript | 478/478 | 28.29 | 27.83 - 28.62 | 285.7 | 2.3x | 55 | 63.9 | 59.3 | 4.6 | 5 |
| Python3 | 478/478 | 224.57 | 224.34 - 246.20 | 2268.4 | 18.7x | 165 | 23.7 | 22.7 | 1.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
