# 17. Letter Combinations of a Phone Number

`letterCombinations(digits: string) -> list<string>`

2026-12-25 23:43 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 4096 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 693/693 | 9.40 | 2.3 | 1.0x | 2 | 4.1 | 4.0 | 0.1 | 5 |
| C | 693/693 | 11.53 | 2.8 | 1.2x | 1 | 2.3 | 2.3 | -0.0 | 5 |
| Rust | 693/693 | 14.29 | 3.5 | 1.5x | 1 | 2.1 | 2.2 | -0.0 | 5 |
| C# | 693/693 | 16.11 | 3.9 | 1.7x | 44 | 36.6 | 25.3 | 11.3 | 5 |
| Java | 693/693 | 16.57 | 4.0 | 1.8x | 45 | 84.8 | 46.5 | 38.2 | 5 |
| Go | 693/693 | 18.84 | 4.6 | 2.0x | 2 | 38.0 | 6.2 | 31.8 | 5 |
| JavaScript | 693/693 | 24.44 | 6.0 | 2.6x | 52 | 80.3 | 59.9 | 20.4 | 5 |
| TypeScript | 693/693 | 24.45 | 6.0 | 2.6x | 53 | 81.2 | 59.6 | 21.7 | 5 |
| Python3 | 693/693 | 114.86 | 28.0 | 12.2x | 168 | 24.5 | 22.9 | 1.7 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
