# 5. Longest Palindromic Substring

`longestPalindrome(s: string) -> string`

2026-12-26 14:23 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 106 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 238/238 | 1.04 | 1.04 - 1.04 | 9.8 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| C++ | 238/238 | 1.12 | 1.09 - 1.15 | 10.5 | 1.1x | 2 | 4.2 | 4.2 | 0.0 | 5 |
| Rust | 238/238 | 1.14 | 1.13 - 1.18 | 10.7 | 1.1x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| C# | 238/238 | 1.20 | 1.19 - 1.22 | 11.3 | 1.2x | 44 | 35.4 | 25.3 | 10.2 | 5 |
| Go | 238/238 | 1.23 | 1.23 - 1.26 | 11.6 | 1.2x | 2 | 6.1 | 6.1 | 0.0 | 5 |
| JavaScript | 238/238 | 3.41 | 3.40 - 3.94 | 32.2 | 3.3x | 56 | 60.8 | 59.2 | 1.5 | 5 |
| TypeScript | 238/238 | 3.53 | 3.39 - 4.04 | 33.3 | 3.4x | 53 | 61.5 | 59.5 | 2.0 | 5 |
| Java | 238/238 | 4.27 | 4.13 - 5.48 | 40.3 | 4.1x | 45 | 51.0 | 46.3 | 4.7 | 5 |
| Python3 | 238/238 | 19.78 | 19.71 - 20.02 | 186.6 | 19.0x | 162 | 23.8 | 22.7 | 1.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
