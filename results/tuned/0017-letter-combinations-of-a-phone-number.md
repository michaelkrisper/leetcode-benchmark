# 17. Letter Combinations of a Phone Number

`letterCombinations(digits: string) -> list<string>`

2026-12-26 14:24 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 4096 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 693/693 | 0.43 | 0.42 - 0.50 | 0.1 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| C++ | 693/693 | 0.44 | 0.43 - 0.45 | 0.1 | 1.0x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| Rust | 693/693 | 0.54 | 0.53 - 0.58 | 0.1 | 1.2x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| C# | 693/693 | 0.96 | 0.94 - 0.98 | 0.2 | 2.2x | 44 | 36.8 | 25.2 | 11.6 | 5 |
| Go | 693/693 | 1.14 | 1.08 - 1.26 | 0.3 | 2.7x | 2 | 37.8 | 4.1 | 33.7 | 5 |
| Java | 693/693 | 3.63 | 3.32 - 4.23 | 0.9 | 8.4x | 47 | 69.1 | 46.6 | 22.5 | 5 |
| JavaScript | 693/693 | 4.94 | 4.59 - 5.24 | 1.2 | 11.5x | 55 | 82.8 | 59.2 | 23.6 | 5 |
| TypeScript | 693/693 | 5.23 | 4.58 - 5.31 | 1.3 | 12.2x | 57 | 83.5 | 59.9 | 23.6 | 5 |
| Python3 | 693/693 | 33.82 | 33.21 - 60.39 | 8.3 | 78.7x | 162 | 23.9 | 22.7 | 1.2 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
