# 17. Letter Combinations of a Phone Number

`letterCombinations(digits: string) -> list<string>`

2026-12-26 15:33 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 4096 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 693/693 | 9.38 | 9.35 - 9.54 | 2.3 | 1.0x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| C | 693/693 | 11.53 | 11.49 - 11.69 | 2.8 | 1.2x | 1 | 2.3 | 2.3 | -0.0 | 5 |
| Rust | 693/693 | 14.32 | 14.21 - 14.72 | 3.5 | 1.5x | 1 | 2.2 | 2.1 | 0.1 | 5 |
| C# | 693/693 | 16.14 | 16.07 - 16.29 | 3.9 | 1.7x | 44 | 36.5 | 25.2 | 11.3 | 5 |
| Go | 693/693 | 17.40 | 16.21 - 19.27 | 4.2 | 1.9x | 2 | 38.2 | 4.1 | 34.0 | 5 |
| Java | 693/693 | 18.38 | 17.01 - 18.53 | 4.5 | 2.0x | 45 | 86.2 | 46.4 | 39.8 | 5 |
| TypeScript | 693/693 | 23.80 | 23.37 - 25.62 | 5.8 | 2.5x | 57 | 81.4 | 59.5 | 21.9 | 5 |
| JavaScript | 693/693 | 24.65 | 24.47 - 24.84 | 6.0 | 2.6x | 51 | 80.7 | 59.1 | 21.6 | 5 |
| Python3 | 693/693 | 113.54 | 111.36 - 115.65 | 27.7 | 12.1x | 163 | 24.5 | 22.9 | 1.6 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
