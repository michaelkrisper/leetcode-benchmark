# 10. Regular Expression Matching

`isMatch(s: string, p: string) -> bool`

2026-12-26 14:23 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 6000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 282/282 | 0.47 | 0.47 - 0.50 | 0.1 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| C++ | 282/282 | 0.56 | 0.55 - 0.57 | 0.1 | 1.2x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| Rust | 282/282 | 0.59 | 0.55 - 0.60 | 0.1 | 1.3x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| C# | 282/282 | 0.73 | 0.71 - 0.76 | 0.1 | 1.5x | 44 | 32.8 | 25.2 | 7.6 | 5 |
| Go | 282/282 | 0.78 | 0.76 - 0.78 | 0.1 | 1.7x | 2 | 8.3 | 4.1 | 4.1 | 5 |
| TypeScript | 282/282 | 2.47 | 2.25 - 2.76 | 0.4 | 5.2x | 57 | 66.7 | 59.8 | 6.9 | 5 |
| JavaScript | 282/282 | 2.64 | 2.32 - 2.99 | 0.4 | 5.6x | 51 | 66.8 | 59.1 | 7.7 | 5 |
| Java | 282/282 | 4.18 | 3.93 - 5.22 | 0.7 | 8.8x | 46 | 55.7 | 46.4 | 9.3 | 5 |
| Python3 | 282/282 | 49.44 | 49.06 - 52.28 | 8.2 | 104.7x | 161 | 24.0 | 22.7 | 1.3 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
