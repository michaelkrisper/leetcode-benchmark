# 1143. Longest Common Subsequence

`longestCommonSubsequence(text1: string, text2: string) -> int`

2026-12-26 14:22 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 3 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 315/315 | 0.07 | 0.07 - 0.07 | 22.4 | 1.0x | 2 | 4.1 | 4.1 | -0.0 | 5 |
| C | 315/315 | 0.07 | 0.07 - 0.07 | 23.5 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| Rust | 315/315 | 0.08 | 0.08 - 0.08 | 26.2 | 1.2x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| Go | 315/315 | 0.09 | 0.08 - 0.11 | 29.0 | 1.3x | 2 | 6.3 | 4.1 | 2.1 | 5 |
| C# | 315/315 | 0.09 | 0.09 - 0.09 | 30.8 | 1.4x | 44 | 31.0 | 25.2 | 5.8 | 5 |
| Java | 315/315 | 0.63 | 0.61 - 0.67 | 209.9 | 9.4x | 45 | 47.4 | 46.6 | 0.8 | 5 |
| TypeScript | 315/315 | 0.97 | 0.80 - 1.61 | 323.4 | 14.5x | 53 | 60.7 | 59.5 | 1.2 | 5 |
| JavaScript | 315/315 | 1.12 | 0.80 - 1.32 | 374.6 | 16.7x | 51 | 59.9 | 59.5 | 0.4 | 5 |
| Python3 | 315/315 | 1.67 | 1.65 - 1.72 | 557.9 | 24.9x | 163 | 23.7 | 22.7 | 0.9 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
