# 118. Pascal's Triangle

`generate(numRows: int) -> list<list<int>>`

2026-12-26 13:27 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 5000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 31/31 | 2.22 | 2.16 - 2.29 | 0.4 | 1.0x | 1 | 2.2 | 2.3 | -0.0 | 5 |
| C++ | 31/31 | 2.34 | 2.30 - 2.34 | 0.5 | 1.1x | 2 | 4.2 | 4.2 | 0.0 | 5 |
| Rust | 31/31 | 4.71 | 4.63 - 5.24 | 0.9 | 2.1x | 1 | 2.3 | 2.2 | 0.1 | 5 |
| Go | 31/31 | 9.44 | 8.82 - 9.68 | 1.9 | 4.3x | 2 | 39.0 | 6.1 | 32.9 | 5 |
| JavaScript | 31/31 | 35.52 | 34.31 - 37.19 | 7.1 | 16.0x | 49 | 133.9 | 59.1 | 74.8 | 5 |
| TypeScript | 31/31 | 36.19 | 34.77 - 36.78 | 7.2 | 16.3x | 55 | 134.5 | 59.9 | 74.6 | 5 |
| Java | 31/31 | 39.14 | 38.34 - 39.88 | 7.8 | 17.6x | 47 | 141.7 | 42.8 | 98.9 | 5 |
| C# | 31/31 | 57.52 | 55.21 - 67.02 | 11.5 | 25.9x | 37 | 34.9 | 24.1 | 10.8 | 5 |
| Python3 | 31/31 | 206.15 | 205.55 - 207.07 | 41.2 | 93.0x | 162 | 22.6 | 22.6 | 0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
