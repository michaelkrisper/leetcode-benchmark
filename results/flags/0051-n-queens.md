# 51. N-Queens

`solveNQueens(n: int) -> list<list<string>>`

2026-12-25 23:42 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 10 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 9/9 | 2.34 | 234.4 | 1.0x | 2 | 4.3 | 4.1 | 0.1 | 5 |
| C | 9/9 | 2.74 | 274.3 | 1.2x | 1 | 2.4 | 2.3 | 0.2 | 5 |
| Rust | 9/9 | 4.34 | 433.6 | 1.9x | 1 | 2.2 | 2.1 | 0.1 | 5 |
| C# | 9/9 | 5.40 | 539.6 | 2.3x | 44 | 40.2 | 25.2 | 15.1 | 5 |
| Java | 9/9 | 6.37 | 636.9 | 2.7x | 45 | 62.0 | 46.4 | 15.6 | 5 |
| Go | 9/9 | 7.21 | 721.2 | 3.1x | 2 | 16.5 | 6.1 | 10.3 | 5 |
| TypeScript | 9/9 | 8.76 | 876.1 | 3.7x | 51 | 63.5 | 59.2 | 4.3 | 5 |
| JavaScript | 9/9 | 8.88 | 887.8 | 3.8x | 52 | 64.2 | 59.4 | 4.8 | 5 |
| Python3 | 9/9 | 64.97 | 6497.1 | 27.7x | 165 | 25.3 | 22.8 | 2.5 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
