# 54. Spiral Matrix

`spiralOrder(matrix: int[][]) -> list<int>`

2026-12-25 23:46 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 10000 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 105/105 | 1.13 | 0.1 | 1.0x | 1 | 2.4 | 2.2 | 0.2 | 5 |
| C++ | 105/105 | 1.77 | 0.2 | 1.6x | 2 | 4.2 | 4.0 | 0.2 | 5 |
| Rust | 105/105 | 2.28 | 0.2 | 2.0x | 1 | 2.3 | 2.1 | 0.2 | 5 |
| Go | 105/105 | 3.11 | 0.3 | 2.7x | 2 | 38.2 | 4.2 | 34.0 | 5 |
| C# | 105/105 | 3.29 | 0.3 | 2.9x | 44 | 33.4 | 25.2 | 8.1 | 5 |
| TypeScript | 105/105 | 8.16 | 0.8 | 7.2x | 53 | 91.2 | 59.8 | 31.3 | 5 |
| JavaScript | 105/105 | 8.26 | 0.8 | 7.3x | 53 | 91.4 | 59.8 | 31.7 | 5 |
| Java | 105/105 | 17.94 | 1.8 | 15.9x | 59 | 72.9 | 46.3 | 26.6 | 1 |
| Python3 | 105/105 | 66.71 | 6.7 | 58.9x | 162 | 23.9 | 22.8 | 1.1 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
