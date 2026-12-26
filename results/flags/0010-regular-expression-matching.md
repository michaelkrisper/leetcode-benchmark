# 10. Regular Expression Matching

`isMatch(s: string, p: string) -> bool`

2026-12-26 15:36 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 6000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 282/282 | 3.93 | 3.91 - 4.08 | 0.7 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| Rust | 282/282 | 10.42 | 9.53 - 11.46 | 1.7 | 2.7x | 1 | 2.1 | 2.1 | -0.0 | 5 |
| C# | 282/282 | 11.26 | 11.19 - 11.81 | 1.9 | 2.9x | 44 | 32.7 | 25.2 | 7.5 | 5 |
| Go | 282/282 | 11.96 | 11.36 - 13.44 | 2.0 | 3.0x | 2 | 37.3 | 4.1 | 33.1 | 5 |
| C++ | 282/282 | 17.84 | 17.76 - 18.69 | 3.0 | 4.5x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| Java | 282/282 | 26.10 | 24.82 - 32.89 | 4.4 | 6.6x | 46 | 62.4 | 46.4 | 15.9 | 5 |
| JavaScript | 282/282 | 68.67 | 67.24 - 69.68 | 11.4 | 17.5x | 58 | 67.7 | 59.6 | 8.1 | 5 |
| TypeScript | 282/282 | 68.90 | 67.69 - 71.77 | 11.5 | 17.5x | 51 | 67.6 | 59.7 | 7.8 | 5 |
| Python3 | 282/282 | 362.42 | 359.59 - 371.94 | 60.4 | 92.2x | 163 | 24.0 | 22.7 | 1.2 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
