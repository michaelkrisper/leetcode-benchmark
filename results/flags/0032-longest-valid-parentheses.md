# 32. Longest Valid Parentheses

`longestValidParentheses(s: string) -> int`

2026-12-25 23:43 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 99 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 478/478 | 13.66 | 138.0 | 1.0x | 1 | 2.4 | 2.2 | 0.2 | 5 |
| Rust | 478/478 | 15.29 | 154.5 | 1.1x | 1 | 2.2 | 2.1 | 0.1 | 5 |
| Go | 478/478 | 16.85 | 170.2 | 1.2x | 2 | 36.8 | 6.1 | 30.7 | 5 |
| C++ | 478/478 | 17.48 | 176.6 | 1.3x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| Java | 478/478 | 18.87 | 190.6 | 1.4x | 45 | 73.0 | 46.4 | 26.6 | 5 |
| C# | 478/478 | 21.52 | 217.4 | 1.6x | 44 | 36.8 | 25.2 | 11.6 | 5 |
| TypeScript | 478/478 | 28.81 | 291.0 | 2.1x | 56 | 62.5 | 59.5 | 3.0 | 5 |
| JavaScript | 478/478 | 28.87 | 291.6 | 2.1x | 55 | 63.1 | 59.5 | 3.6 | 5 |
| Python3 | 478/478 | 225.21 | 2274.8 | 16.5x | 167 | 23.7 | 22.7 | 1.0 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
