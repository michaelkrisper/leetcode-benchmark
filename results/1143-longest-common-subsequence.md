# 1143. Longest Common Subsequence

`longestCommonSubsequence(text1: string, text2: string) -> int`

2026-12-26 13:22 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 3 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 315/315 | 5.93 | 5.92 - 5.96 | 1976.6 | 1.0x | 1 | 2.2 | 2.3 | -0.1 | 5 |
| C | 315/315 | 6.04 | 6.02 - 6.08 | 2013.1 | 1.0x | 1 | 2.2 | 2.3 | -0.1 | 5 |
| C++ | 315/315 | 6.17 | 6.11 - 6.19 | 2055.9 | 1.0x | 2 | 4.2 | 4.1 | 0.0 | 5 |
| Java | 315/315 | 6.22 | 6.16 - 6.53 | 2073.0 | 1.0x | 48 | 44.4 | 43.0 | 1.5 | 5 |
| Go | 315/315 | 7.32 | 7.30 - 7.53 | 2439.0 | 1.2x | 2 | 4.3 | 4.1 | 0.2 | 5 |
| C# | 315/315 | 7.87 | 7.81 - 8.19 | 2621.7 | 1.3x | 38 | 28.1 | 24.1 | 4.0 | 5 |
| JavaScript | 315/315 | 18.37 | 17.81 - 18.45 | 6124.6 | 3.1x | 52 | 60.1 | 59.1 | 1.0 | 5 |
| TypeScript | 315/315 | 18.46 | 17.91 - 18.55 | 6152.2 | 3.1x | 55 | 61.0 | 59.2 | 1.7 | 5 |
| Python3 | 315/315 | 256.98 | 254.99 - 265.24 | 85658.6 | 43.3x | 161 | 22.6 | 22.6 | 0.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
