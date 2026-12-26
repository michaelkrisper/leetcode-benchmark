# 32. Longest Valid Parentheses

`longestValidParentheses(s: string) -> int`

2026-12-26 15:33 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 99 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 478/478 | 13.70 | 13.68 - 13.74 | 138.4 | 1.0x | 1 | 2.4 | 2.2 | 0.2 | 5 |
| Rust | 478/478 | 15.24 | 15.20 - 15.32 | 153.9 | 1.1x | 1 | 2.3 | 2.1 | 0.1 | 5 |
| Go | 478/478 | 16.70 | 16.63 - 17.42 | 168.7 | 1.2x | 2 | 35.0 | 6.0 | 28.9 | 5 |
| C++ | 478/478 | 17.46 | 17.44 - 17.51 | 176.3 | 1.3x | 2 | 4.2 | 4.1 | 0.0 | 5 |
| Java | 478/478 | 19.06 | 18.64 - 20.67 | 192.5 | 1.4x | 45 | 73.0 | 46.5 | 26.5 | 5 |
| C# | 478/478 | 21.51 | 21.43 - 21.62 | 217.3 | 1.6x | 44 | 36.8 | 25.2 | 11.6 | 5 |
| TypeScript | 478/478 | 28.71 | 28.67 - 28.92 | 290.0 | 2.1x | 52 | 62.9 | 59.4 | 3.5 | 5 |
| JavaScript | 478/478 | 28.84 | 28.41 - 29.10 | 291.4 | 2.1x | 55 | 62.6 | 58.9 | 3.7 | 5 |
| Python3 | 478/478 | 225.47 | 225.32 - 226.57 | 2277.5 | 16.5x | 162 | 23.7 | 22.7 | 1.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
