# 51. N-Queens

`solveNQueens(n: int) -> list<list<string>>`

2026-12-26 13:21 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 10 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 9/9 | 2.52 | 2.51 - 2.52 | 251.9 | 1.0x | 2 | 4.3 | 4.0 | 0.2 | 5 |
| C | 9/9 | 2.75 | 2.75 - 2.78 | 275.4 | 1.1x | 1 | 2.4 | 2.3 | 0.1 | 5 |
| Rust | 9/9 | 5.24 | 5.22 - 6.21 | 523.7 | 2.1x | 1 | 2.4 | 2.2 | 0.1 | 5 |
| Java | 9/9 | 7.11 | 6.31 - 7.61 | 711.0 | 2.8x | 48 | 64.4 | 43.0 | 21.4 | 5 |
| Go | 9/9 | 7.37 | 7.30 - 7.47 | 736.8 | 2.9x | 2 | 16.6 | 4.1 | 12.5 | 5 |
| JavaScript | 9/9 | 8.48 | 8.06 - 8.98 | 848.3 | 3.4x | 51 | 64.5 | 59.0 | 5.5 | 5 |
| TypeScript | 9/9 | 8.78 | 8.44 - 8.90 | 877.8 | 3.5x | 52 | 64.8 | 59.8 | 4.9 | 5 |
| C# | 9/9 | 12.23 | 12.19 - 12.43 | 1223.3 | 4.9x | 38 | 38.3 | 24.1 | 14.3 | 5 |
| Python3 | 9/9 | 76.49 | 76.16 - 78.84 | 7649.1 | 30.4x | 162 | 24.2 | 22.6 | 1.6 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
