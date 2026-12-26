# 5. Longest Palindromic Substring

`longestPalindrome(s: string) -> string`

2026-12-26 15:31 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 106 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Go | 238/238 | 1.71 | 1.68 - 1.73 | 16.1 | 1.0x | 2 | 6.2 | 6.2 | 0.0 | 5 |
| C# | 238/238 | 1.89 | 1.89 - 1.94 | 17.9 | 1.1x | 44 | 35.4 | 25.3 | 10.1 | 5 |
| C | 238/238 | 1.96 | 1.95 - 1.99 | 18.5 | 1.2x | 1 | 2.3 | 2.3 | -0.0 | 5 |
| C++ | 238/238 | 2.12 | 2.10 - 2.21 | 20.0 | 1.2x | 2 | 4.2 | 4.2 | 0.0 | 5 |
| Rust | 238/238 | 2.99 | 2.95 - 3.02 | 28.2 | 1.8x | 1 | 2.1 | 2.1 | 0.0 | 5 |
| Java | 238/238 | 8.79 | 8.60 - 9.77 | 83.0 | 5.2x | 45 | 49.3 | 46.5 | 2.8 | 5 |
| TypeScript | 238/238 | 11.29 | 10.65 - 11.87 | 106.5 | 6.6x | 54 | 61.8 | 59.5 | 2.4 | 5 |
| JavaScript | 238/238 | 11.72 | 10.61 - 11.83 | 110.6 | 6.9x | 50 | 62.1 | 59.4 | 2.7 | 5 |
| Python3 | 238/238 | 103.14 | 102.21 - 106.11 | 973.0 | 60.5x | 164 | 23.7 | 22.7 | 1.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
