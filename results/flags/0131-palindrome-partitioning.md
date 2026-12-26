# 131. Palindrome Partitioning

`partition(s: string) -> list<list<string>>`

2026-12-26 15:34 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 51 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 213/213 | 14.05 | 13.97 - 14.17 | 275.4 | 1.0x | 2 | 17.1 | 4.2 | 12.9 | 5 |
| Go | 213/213 | 17.07 | 14.78 - 18.04 | 334.7 | 1.2x | 2 | 51.8 | 6.1 | 45.7 | 5 |
| TypeScript | 213/213 | 22.96 | 21.61 - 23.68 | 450.2 | 1.6x | 58 | 114.6 | 59.3 | 55.3 | 5 |
| JavaScript | 213/213 | 23.33 | 22.74 - 23.45 | 457.4 | 1.7x | 51 | 114.4 | 59.3 | 55.2 | 5 |
| C | 213/213 | 29.13 | 29.06 - 29.42 | 571.2 | 2.1x | 1 | 13.7 | 2.2 | 11.4 | 5 |
| Rust | 213/213 | 29.85 | 29.68 - 30.00 | 585.4 | 2.1x | 1 | 19.5 | 2.1 | 17.4 | 5 |
| Java | 213/213 | 36.05 | 29.56 - 38.32 | 706.8 | 2.6x | 45 | 113.6 | 46.5 | 67.1 | 5 |
| C# | 213/213 | 36.78 | 36.56 - 37.53 | 721.1 | 2.6x | 44 | 61.6 | 25.3 | 36.3 | 5 |
| Python3 | 213/213 | 115.84 | 115.01 - 128.76 | 2271.3 | 8.2x | 165 | 58.9 | 22.7 | 36.2 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
