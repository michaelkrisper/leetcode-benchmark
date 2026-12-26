# 64. Minimum Path Sum

`minPathSum(grid: int[][]) -> int`

2026-12-25 23:45 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 30 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 213/213 | 1.78 | 59.3 | 1.0x | 1 | 4.1 | 2.1 | 2.0 | 5 |
| Java | 213/213 | 2.68 | 89.5 | 1.5x | 46 | 64.8 | 46.4 | 18.4 | 5 |
| Go | 213/213 | 4.07 | 135.8 | 2.3x | 2 | 37.1 | 6.3 | 30.8 | 5 |
| C | 213/213 | 4.47 | 149.0 | 2.5x | 1 | 4.6 | 2.3 | 2.3 | 5 |
| C++ | 213/213 | 4.57 | 152.4 | 2.6x | 2 | 8.3 | 4.0 | 4.2 | 5 |
| C# | 213/213 | 6.18 | 205.9 | 3.5x | 44 | 41.3 | 25.2 | 16.0 | 5 |
| TypeScript | 213/213 | 9.87 | 328.8 | 5.5x | 54 | 77.6 | 59.1 | 18.5 | 5 |
| JavaScript | 213/213 | 9.94 | 331.5 | 5.6x | 52 | 77.0 | 59.1 | 18.0 | 5 |
| Python3 | 213/213 | 72.75 | 2424.9 | 40.9x | 164 | 23.7 | 22.7 | 0.9 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
