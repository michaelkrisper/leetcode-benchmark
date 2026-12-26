# 1143. Longest Common Subsequence

`longestCommonSubsequence(text1: string, text2: string) -> int`

2026-12-25 23:42 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 3 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 315/315 | 5.65 | 1884.1 | 1.0x | 1 | 2.2 | 2.3 | -0.1 | 5 |
| Rust | 315/315 | 5.71 | 1903.6 | 1.0x | 1 | 2.1 | 2.1 | -0.0 | 5 |
| C++ | 315/315 | 5.82 | 1939.0 | 1.0x | 2 | 4.1 | 4.2 | -0.0 | 5 |
| Java | 315/315 | 6.09 | 2028.7 | 1.1x | 45 | 47.9 | 46.4 | 1.5 | 5 |
| Go | 315/315 | 7.31 | 2437.6 | 1.3x | 2 | 6.3 | 6.1 | 0.1 | 5 |
| C# | 315/315 | 9.08 | 3026.5 | 1.6x | 44 | 31.0 | 25.3 | 5.7 | 5 |
| JavaScript | 315/315 | 18.39 | 6129.0 | 3.3x | 51 | 60.6 | 59.1 | 1.5 | 5 |
| TypeScript | 315/315 | 18.43 | 6142.6 | 3.3x | 54 | 60.7 | 59.9 | 0.8 | 5 |
| Python3 | 315/315 | 166.73 | 55577.4 | 29.5x | 166 | 23.6 | 22.7 | 0.9 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
