# 3. Longest Substring Without Repeating Characters

`lengthOfLongestSubstring(s: string) -> int`

2026-12-26 15:34 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 68 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 234/234 | 5.15 | 5.13 - 5.47 | 75.7 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| Go | 234/234 | 5.47 | 5.43 - 5.83 | 80.4 | 1.1x | 2 | 36.7 | 4.2 | 32.5 | 5 |
| Rust | 234/234 | 6.60 | 6.59 - 7.39 | 97.1 | 1.3x | 1 | 2.3 | 2.1 | 0.1 | 5 |
| C++ | 234/234 | 6.91 | 6.84 - 7.51 | 101.7 | 1.3x | 2 | 4.3 | 4.2 | 0.1 | 5 |
| Java | 234/234 | 9.97 | 9.31 - 10.35 | 146.7 | 1.9x | 45 | 70.8 | 46.4 | 24.4 | 5 |
| C# | 234/234 | 10.86 | 10.84 - 11.09 | 159.7 | 2.1x | 44 | 35.0 | 25.2 | 9.8 | 5 |
| JavaScript | 234/234 | 12.78 | 12.76 - 13.79 | 187.9 | 2.5x | 55 | 62.4 | 59.3 | 3.1 | 5 |
| TypeScript | 234/234 | 13.02 | 12.76 - 13.18 | 191.5 | 2.5x | 54 | 62.3 | 59.4 | 2.9 | 5 |
| Python3 | 234/234 | 284.14 | 275.44 - 290.18 | 4178.6 | 55.2x | 163 | 23.7 | 22.7 | 1.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
