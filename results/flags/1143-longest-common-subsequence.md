# 1143. Longest Common Subsequence

`longestCommonSubsequence(text1: string, text2: string) -> int`

2026-12-26 15:32 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 3 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 315/315 | 5.67 | 5.64 - 5.70 | 1888.3 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| Rust | 315/315 | 5.73 | 5.70 - 5.73 | 1908.6 | 1.0x | 1 | 2.1 | 2.1 | 0.0 | 5 |
| C++ | 315/315 | 5.82 | 5.80 - 5.83 | 1939.1 | 1.0x | 2 | 4.2 | 4.2 | -0.0 | 5 |
| Java | 315/315 | 6.07 | 6.04 - 7.67 | 2023.1 | 1.1x | 45 | 48.0 | 46.4 | 1.6 | 5 |
| Go | 315/315 | 7.36 | 7.30 - 7.37 | 2452.2 | 1.3x | 2 | 6.3 | 6.0 | 0.3 | 5 |
| C# | 315/315 | 9.07 | 9.06 - 9.33 | 3023.4 | 1.6x | 44 | 31.0 | 25.3 | 5.8 | 5 |
| TypeScript | 315/315 | 18.38 | 18.35 - 19.03 | 6125.4 | 3.2x | 51 | 60.5 | 59.3 | 1.1 | 5 |
| JavaScript | 315/315 | 18.49 | 17.76 - 18.62 | 6163.1 | 3.3x | 52 | 60.7 | 60.0 | 0.7 | 5 |
| Python3 | 315/315 | 166.35 | 166.02 - 166.87 | 55450.2 | 29.4x | 162 | 23.7 | 22.7 | 0.9 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
