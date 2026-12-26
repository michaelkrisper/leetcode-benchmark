# 3. Longest Substring Without Repeating Characters

`lengthOfLongestSubstring(s: string) -> int`

2026-12-26 13:24 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 68 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 234/234 | 4.93 | 4.92 - 4.94 | 72.5 | 1.0x | 1 | 2.4 | 2.3 | 0.1 | 5 |
| C++ | 234/234 | 5.16 | 5.12 - 5.19 | 75.9 | 1.0x | 2 | 4.3 | 4.0 | 0.2 | 5 |
| Go | 234/234 | 5.49 | 5.46 - 5.97 | 80.7 | 1.1x | 2 | 34.8 | 4.1 | 30.7 | 5 |
| Rust | 234/234 | 6.61 | 6.60 - 6.65 | 97.2 | 1.3x | 1 | 2.3 | 2.2 | 0.1 | 5 |
| Java | 234/234 | 9.09 | 8.53 - 10.03 | 133.7 | 1.8x | 47 | 76.0 | 42.9 | 33.1 | 5 |
| C# | 234/234 | 11.68 | 11.61 - 11.82 | 171.8 | 2.4x | 38 | 32.4 | 24.1 | 8.3 | 5 |
| TypeScript | 234/234 | 12.77 | 12.50 - 13.10 | 187.8 | 2.6x | 54 | 62.0 | 60.0 | 2.1 | 5 |
| JavaScript | 234/234 | 12.81 | 12.78 - 13.35 | 188.4 | 2.6x | 52 | 62.5 | 59.8 | 2.7 | 5 |
| Python3 | 234/234 | 372.09 | 370.33 - 375.28 | 5471.9 | 75.5x | 164 | 22.6 | 22.6 | 0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
