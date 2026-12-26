# 118. Pascal's Triangle

`generate(numRows: int) -> list<list<int>>`

2026-12-26 14:26 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 5000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 31/31 | 0.91 | 0.89 - 0.92 | 0.2 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| C++ | 31/31 | 0.97 | 0.96 - 0.97 | 0.2 | 1.1x | 2 | 4.2 | 4.2 | 0.0 | 5 |
| Rust | 31/31 | 1.49 | 1.48 - 1.50 | 0.3 | 1.6x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| C# | 31/31 | 3.39 | 3.37 - 3.52 | 0.7 | 3.7x | 44 | 33.2 | 25.2 | 8.0 | 5 |
| Go | 31/31 | 3.80 | 3.61 - 4.00 | 0.8 | 4.2x | 2 | 38.5 | 4.2 | 34.3 | 5 |
| Java | 31/31 | 7.82 | 6.89 - 11.47 | 1.6 | 8.6x | 46 | 87.0 | 46.5 | 40.5 | 5 |
| TypeScript | 31/31 | 9.34 | 9.05 - 9.87 | 1.9 | 10.2x | 50 | 142.1 | 59.6 | 82.5 | 5 |
| JavaScript | 31/31 | 9.37 | 9.10 - 9.42 | 1.9 | 10.3x | 54 | 141.6 | 59.7 | 82.0 | 5 |
| Python3 | 31/31 | 87.15 | 86.59 - 90.08 | 17.4 | 95.4x | 162 | 24.0 | 22.9 | 1.2 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
