# 5. Longest Palindromic Substring

`longestPalindrome(s: string) -> string`

2026-12-26 13:21 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 106 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Go | 238/238 | 1.72 | 1.70 - 1.75 | 16.2 | 1.0x | 2 | 6.1 | 6.1 | 0.0 | 5 |
| C | 238/238 | 1.74 | 1.73 - 1.77 | 16.4 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| C++ | 238/238 | 2.25 | 2.23 - 2.27 | 21.2 | 1.3x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| Rust | 238/238 | 2.72 | 2.68 - 2.74 | 25.7 | 1.6x | 1 | 2.2 | 2.3 | -0.1 | 5 |
| Java | 238/238 | 8.58 | 8.38 - 9.66 | 80.9 | 5.0x | 48 | 45.7 | 42.9 | 2.8 | 5 |
| TypeScript | 238/238 | 11.16 | 10.67 - 11.37 | 105.3 | 6.5x | 53 | 61.2 | 59.8 | 1.4 | 5 |
| JavaScript | 238/238 | 11.21 | 11.12 - 11.48 | 105.7 | 6.5x | 56 | 61.5 | 59.2 | 2.4 | 5 |
| C# | 238/238 | 21.05 | 20.83 - 21.21 | 198.6 | 12.2x | 38 | 33.1 | 24.1 | 9.0 | 5 |
| Python3 | 238/238 | 159.92 | 159.62 - 160.11 | 1508.7 | 93.0x | 161 | 22.6 | 22.6 | -0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
