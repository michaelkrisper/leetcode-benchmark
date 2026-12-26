# 131. Palindrome Partitioning

`partition(s: string) -> list<list<string>>`

2026-12-26 13:25 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 51 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 213/213 | 14.02 | 14.00 - 14.93 | 274.8 | 1.0x | 2 | 17.0 | 4.1 | 12.9 | 5 |
| Go | 213/213 | 17.04 | 15.52 - 17.52 | 334.2 | 1.2x | 2 | 50.1 | 6.1 | 44.0 | 5 |
| TypeScript | 213/213 | 22.37 | 21.87 - 22.54 | 438.7 | 1.6x | 55 | 111.7 | 59.2 | 52.5 | 5 |
| JavaScript | 213/213 | 22.61 | 21.94 - 23.56 | 443.3 | 1.6x | 51 | 111.8 | 59.2 | 52.6 | 5 |
| C | 213/213 | 28.82 | 28.80 - 28.89 | 565.2 | 2.1x | 1 | 13.6 | 2.3 | 11.3 | 5 |
| Java | 213/213 | 35.77 | 33.13 - 46.32 | 701.3 | 2.6x | 48 | 118.7 | 42.9 | 75.8 | 5 |
| Rust | 213/213 | 37.54 | 37.40 - 37.73 | 736.1 | 2.7x | 1 | 19.7 | 2.2 | 17.4 | 5 |
| C# | 213/213 | 61.15 | 56.46 - 65.81 | 1199.0 | 4.4x | 38 | 61.5 | 24.1 | 37.4 | 5 |
| Python3 | 213/213 | 122.27 | 121.75 - 122.98 | 2397.4 | 8.7x | 162 | 57.7 | 22.6 | 35.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
