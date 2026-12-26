# 51. N-Queens

`solveNQueens(n: int) -> list<list<string>>`

2026-12-26 14:23 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 10 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 9/9 | 0.41 | 0.40 - 0.41 | 40.5 | 1.0x | 1 | 2.4 | 2.3 | 0.1 | 5 |
| C++ | 9/9 | 0.48 | 0.48 - 0.49 | 48.2 | 1.2x | 2 | 4.4 | 4.0 | 0.3 | 5 |
| Rust | 9/9 | 0.50 | 0.50 - 0.52 | 50.5 | 1.2x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| Go | 9/9 | 0.59 | 0.57 - 0.60 | 59.1 | 1.5x | 2 | 12.5 | 4.1 | 8.4 | 5 |
| C# | 9/9 | 0.65 | 0.65 - 0.67 | 64.9 | 1.6x | 44 | 40.7 | 25.2 | 15.5 | 5 |
| JavaScript | 9/9 | 1.08 | 1.04 - 1.18 | 107.6 | 2.7x | 52 | 64.5 | 59.2 | 5.3 | 5 |
| TypeScript | 9/9 | 1.14 | 1.09 - 1.25 | 113.6 | 2.8x | 53 | 64.3 | 59.4 | 4.9 | 5 |
| Java | 9/9 | 1.80 | 1.78 - 1.88 | 179.6 | 4.4x | 46 | 56.4 | 46.5 | 9.9 | 5 |
| Python3 | 9/9 | 38.74 | 38.68 - 38.94 | 3873.8 | 95.6x | 163 | 23.8 | 22.7 | 1.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
