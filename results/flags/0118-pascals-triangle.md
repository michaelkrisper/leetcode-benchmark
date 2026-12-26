# 118. Pascal's Triangle

`generate(numRows: int) -> list<list<int>>`

2026-12-26 15:35 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 5000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 31/31 | 1.39 | 1.38 - 1.43 | 0.3 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| C++ | 31/31 | 2.56 | 2.54 - 2.57 | 0.5 | 1.8x | 2 | 4.2 | 4.2 | 0.0 | 5 |
| Rust | 31/31 | 4.01 | 4.01 - 4.10 | 0.8 | 2.9x | 1 | 2.1 | 2.1 | -0.0 | 5 |
| Go | 31/31 | 9.10 | 8.41 - 10.97 | 1.8 | 6.5x | 2 | 39.2 | 6.2 | 33.0 | 5 |
| C# | 31/31 | 20.91 | 20.54 - 22.61 | 4.2 | 15.0x | 44 | 33.3 | 25.2 | 8.1 | 5 |
| Java | 31/31 | 34.25 | 33.71 - 36.69 | 6.8 | 24.6x | 45 | 86.0 | 46.4 | 39.6 | 5 |
| TypeScript | 31/31 | 35.27 | 34.05 - 36.14 | 7.1 | 25.3x | 50 | 134.1 | 59.5 | 74.6 | 5 |
| JavaScript | 31/31 | 35.52 | 34.86 - 35.89 | 7.1 | 25.5x | 54 | 134.8 | 59.5 | 75.3 | 5 |
| Python3 | 31/31 | 158.68 | 157.39 - 164.58 | 31.7 | 113.9x | 162 | 23.9 | 22.8 | 1.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
