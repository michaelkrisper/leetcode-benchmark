# 131. Palindrome Partitioning

`partition(s: string) -> list<list<string>>`

2026-12-26 14:24 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 51 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 213/213 | 0.31 | 0.30 - 0.32 | 6.0 | 1.0x | 1 | 16.6 | 2.3 | 14.3 | 5 |
| Rust | 213/213 | 0.39 | 0.38 - 0.39 | 7.6 | 1.3x | 1 | 23.2 | 2.3 | 20.9 | 5 |
| C# | 213/213 | 0.70 | 0.69 - 0.72 | 13.8 | 2.3x | 44 | 64.4 | 25.3 | 39.2 | 5 |
| Go | 213/213 | 1.19 | 1.02 - 1.24 | 23.3 | 3.9x | 2 | 104.1 | 6.1 | 98.0 | 5 |
| C++ | 213/213 | 1.37 | 1.34 - 1.37 | 26.8 | 4.5x | 2 | 21.5 | 4.2 | 17.4 | 5 |
| Java | 213/213 | 1.78 | 1.67 - 2.93 | 34.8 | 5.8x | 46 | 98.5 | 46.4 | 52.0 | 5 |
| JavaScript | 213/213 | 2.87 | 2.80 - 2.95 | 56.2 | 9.4x | 55 | 128.0 | 59.5 | 68.5 | 5 |
| TypeScript | 213/213 | 2.92 | 2.90 - 3.02 | 57.3 | 9.5x | 51 | 97.8 | 59.6 | 38.2 | 5 |
| Python3 | 213/213 | 40.27 | 39.65 - 40.43 | 789.6 | 131.5x | 164 | 32.3 | 22.7 | 9.6 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
