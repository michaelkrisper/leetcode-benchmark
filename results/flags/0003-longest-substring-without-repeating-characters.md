# 3. Longest Substring Without Repeating Characters

`lengthOfLongestSubstring(s: string) -> int`

2026-12-25 23:43 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 68 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 234/234 | 5.14 | 75.6 | 1.0x | 1 | 2.4 | 2.3 | 0.1 | 5 |
| Go | 234/234 | 5.47 | 80.4 | 1.1x | 2 | 36.8 | 4.1 | 32.7 | 5 |
| Rust | 234/234 | 6.63 | 97.5 | 1.3x | 1 | 2.3 | 2.1 | 0.2 | 5 |
| C++ | 234/234 | 6.83 | 100.5 | 1.3x | 2 | 4.3 | 4.0 | 0.2 | 5 |
| Java | 234/234 | 9.79 | 144.0 | 1.9x | 45 | 69.2 | 46.3 | 22.9 | 5 |
| C# | 234/234 | 10.91 | 160.4 | 2.1x | 44 | 35.1 | 25.2 | 9.9 | 5 |
| JavaScript | 234/234 | 13.10 | 192.6 | 2.5x | 53 | 62.8 | 59.9 | 3.0 | 5 |
| TypeScript | 234/234 | 13.10 | 192.6 | 2.5x | 53 | 62.4 | 59.8 | 2.5 | 5 |
| Python3 | 234/234 | 277.54 | 4081.5 | 54.0x | 162 | 23.7 | 22.7 | 1.0 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
