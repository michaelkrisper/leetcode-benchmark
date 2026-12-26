# 17. Letter Combinations of a Phone Number

`letterCombinations(digits: string) -> list<string>`

2026-12-26 13:23 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 4096 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 693/693 | 9.39 | 9.34 - 9.52 | 2.3 | 1.0x | 2 | 4.2 | 4.1 | 0.0 | 5 |
| C | 693/693 | 11.37 | 11.31 - 11.48 | 2.8 | 1.2x | 1 | 2.3 | 2.2 | 0.0 | 5 |
| Rust | 693/693 | 17.44 | 17.36 - 17.58 | 4.3 | 1.9x | 1 | 2.2 | 2.2 | -0.1 | 5 |
| Java | 693/693 | 18.67 | 18.31 - 19.88 | 4.6 | 2.0x | 49 | 128.2 | 42.9 | 85.4 | 5 |
| Go | 693/693 | 18.68 | 18.16 - 22.31 | 4.6 | 2.0x | 2 | 38.1 | 4.1 | 34.0 | 5 |
| TypeScript | 693/693 | 24.18 | 23.22 - 24.69 | 5.9 | 2.6x | 53 | 81.4 | 59.8 | 21.6 | 5 |
| JavaScript | 693/693 | 24.93 | 24.40 - 26.17 | 6.1 | 2.7x | 53 | 81.0 | 59.6 | 21.4 | 5 |
| C# | 693/693 | 35.22 | 34.61 - 35.87 | 8.6 | 3.7x | 38 | 38.6 | 24.1 | 14.5 | 5 |
| Python3 | 693/693 | 122.22 | 119.89 - 125.23 | 29.8 | 13.0x | 163 | 23.2 | 22.6 | 0.7 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
