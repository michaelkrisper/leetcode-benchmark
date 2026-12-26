# 51. N-Queens

`solveNQueens(n: int) -> list<list<string>>`

2026-12-26 15:31 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 10 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 9/9 | 2.35 | 2.33 - 2.48 | 235.3 | 1.0x | 2 | 4.3 | 4.2 | 0.1 | 5 |
| C | 9/9 | 2.77 | 2.73 - 2.79 | 277.2 | 1.2x | 1 | 2.4 | 2.3 | 0.1 | 5 |
| Rust | 9/9 | 4.26 | 4.25 - 4.30 | 426.2 | 1.8x | 1 | 2.3 | 2.2 | 0.1 | 5 |
| C# | 9/9 | 5.47 | 5.33 - 5.52 | 546.5 | 2.3x | 43 | 40.1 | 25.2 | 14.9 | 5 |
| Go | 9/9 | 7.34 | 7.22 - 7.48 | 733.7 | 3.1x | 2 | 16.6 | 4.2 | 12.5 | 5 |
| Java | 9/9 | 7.54 | 7.04 - 9.17 | 754.3 | 3.2x | 45 | 63.2 | 46.5 | 16.7 | 5 |
| JavaScript | 9/9 | 8.68 | 8.30 - 9.28 | 868.4 | 3.7x | 52 | 64.7 | 59.1 | 5.6 | 5 |
| TypeScript | 9/9 | 8.75 | 8.42 - 8.85 | 874.7 | 3.7x | 50 | 64.9 | 59.4 | 5.5 | 5 |
| Python3 | 9/9 | 65.44 | 65.00 - 65.88 | 6544.0 | 27.8x | 162 | 25.5 | 22.7 | 2.7 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
