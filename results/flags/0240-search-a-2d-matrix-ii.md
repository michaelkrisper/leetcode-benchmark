# 240. Search a 2D Matrix II

`searchMatrix(matrix: int[][], target: int) -> bool`

2026-12-25 23:57 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 60 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| Go | 250/250 | 0.16 | 2.7 | 1.0x | 2 | 39.7 | 4.2 | 35.6 | 5 |
| C# | 250/250 | 0.17 | 2.8 | 1.1x | 44 | 53.2 | 25.2 | 28.0 | 5 |
| JavaScript | 250/250 | 0.30 | 5.1 | 1.9x | 58 | 99.8 | 59.4 | 40.4 | 5 |
| TypeScript | 250/250 | 0.31 | 5.2 | 1.9x | 51 | 99.6 | 59.7 | 39.9 | 5 |
| Java | 250/250 | 0.55 | 9.2 | 3.4x | 46 | 72.8 | 46.5 | 26.3 | 5 |
| C | 250/250 | 1.14 | 19.0 | 7.2x | 1 | 9.1 | 2.2 | 6.8 | 1 |
| C++ | 250/250 | 1.26 | 21.0 | 7.9x | 2 | 12.9 | 4.0 | 8.9 | 1 |
| Rust | 250/250 | 1.70 | 28.3 | 10.7x | 1 | 7.8 | 2.0 | 5.7 | 1 |
| Python3 | 250/250 | 2.19 | 36.4 | 13.7x | 163 | 23.7 | 22.7 | 1.0 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
