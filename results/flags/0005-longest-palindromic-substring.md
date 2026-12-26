# 5. Longest Palindromic Substring

`longestPalindrome(s: string) -> string`

2026-12-25 23:42 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 106 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| Go | 238/238 | 1.71 | 16.1 | 1.0x | 2 | 6.1 | 6.1 | -0.0 | 5 |
| C# | 238/238 | 1.89 | 17.9 | 1.1x | 44 | 35.5 | 25.2 | 10.3 | 5 |
| C | 238/238 | 2.12 | 20.0 | 1.2x | 1 | 2.2 | 2.3 | -0.1 | 5 |
| C++ | 238/238 | 2.32 | 21.9 | 1.4x | 2 | 4.1 | 4.0 | 0.1 | 5 |
| Rust | 238/238 | 3.20 | 30.2 | 1.9x | 1 | 2.1 | 2.0 | 0.1 | 5 |
| Java | 238/238 | 8.83 | 83.3 | 5.2x | 46 | 48.7 | 46.4 | 2.4 | 5 |
| TypeScript | 238/238 | 11.16 | 105.3 | 6.5x | 53 | 62.1 | 59.1 | 2.9 | 5 |
| JavaScript | 238/238 | 11.19 | 105.5 | 6.5x | 48 | 61.4 | 59.2 | 2.2 | 5 |
| Python3 | 238/238 | 103.08 | 972.5 | 60.3x | 163 | 23.6 | 22.7 | 0.9 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
