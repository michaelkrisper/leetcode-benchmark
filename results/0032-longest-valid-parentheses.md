# 32. Longest Valid Parentheses

`longestValidParentheses(s: string) -> int`

2026-12-26 13:23 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 99 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 478/478 | 14.01 | 13.98 - 14.10 | 141.5 | 1.0x | 1 | 2.4 | 2.3 | 0.1 | 5 |
| Rust | 478/478 | 15.44 | 15.42 - 15.48 | 155.9 | 1.1x | 1 | 2.3 | 2.2 | 0.1 | 5 |
| Go | 478/478 | 16.67 | 16.56 - 16.96 | 168.4 | 1.2x | 2 | 36.8 | 6.1 | 30.7 | 5 |
| C++ | 478/478 | 17.41 | 17.39 - 17.44 | 175.9 | 1.2x | 2 | 4.1 | 4.0 | 0.1 | 5 |
| Java | 478/478 | 20.83 | 20.51 - 21.16 | 210.4 | 1.5x | 48 | 74.2 | 42.8 | 31.4 | 5 |
| C# | 478/478 | 20.86 | 20.74 - 20.96 | 210.8 | 1.5x | 38 | 35.3 | 24.1 | 11.3 | 5 |
| JavaScript | 478/478 | 28.76 | 28.55 - 29.05 | 290.5 | 2.1x | 51 | 62.9 | 59.5 | 3.3 | 5 |
| TypeScript | 478/478 | 28.88 | 28.70 - 29.39 | 291.8 | 2.1x | 54 | 63.0 | 59.8 | 3.2 | 5 |
| Python3 | 478/478 | 291.63 | 289.65 - 294.27 | 2945.8 | 20.8x | 165 | 22.6 | 22.6 | 0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
