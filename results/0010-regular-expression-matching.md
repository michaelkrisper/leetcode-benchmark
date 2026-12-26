# 10. Regular Expression Matching

`isMatch(s: string, p: string) -> bool`

2026-12-26 13:27 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 6000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 282/282 | 4.63 | 4.60 - 4.70 | 0.8 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| Rust | 282/282 | 11.18 | 11.12 - 11.99 | 1.9 | 2.4x | 1 | 2.2 | 2.2 | 0.0 | 5 |
| Go | 282/282 | 11.64 | 11.52 - 11.94 | 1.9 | 2.5x | 2 | 37.4 | 6.2 | 31.2 | 5 |
| C++ | 282/282 | 19.42 | 19.41 - 19.84 | 3.2 | 4.2x | 2 | 4.2 | 4.2 | 0.0 | 5 |
| Java | 282/282 | 27.13 | 25.18 - 28.82 | 4.5 | 5.9x | 48 | 70.9 | 42.8 | 28.1 | 5 |
| JavaScript | 282/282 | 66.89 | 66.19 - 68.41 | 11.1 | 14.5x | 50 | 67.8 | 59.7 | 8.0 | 5 |
| TypeScript | 282/282 | 67.93 | 65.29 - 70.25 | 11.3 | 14.7x | 55 | 66.8 | 59.6 | 7.2 | 5 |
| C# | 282/282 | 77.48 | 77.43 - 79.00 | 12.9 | 16.7x | 38 | 33.6 | 24.1 | 9.5 | 5 |
| Python3 | 282/282 | 468.35 | 465.38 - 470.27 | 78.1 | 101.2x | 162 | 22.6 | 22.6 | -0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
