# 79. Word Search

`exist(board: char[][], word: string) -> bool`

2026-12-25 23:42 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 150 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 315/315 | 5.18 | 34.6 | 1.0x | 1 | 2.3 | 2.2 | 0.0 | 5 |
| Rust | 315/315 | 5.50 | 36.7 | 1.1x | 1 | 2.1 | 2.1 | -0.0 | 5 |
| C# | 315/315 | 5.91 | 39.4 | 1.1x | 44 | 32.4 | 25.2 | 7.2 | 5 |
| Go | 315/315 | 6.33 | 42.2 | 1.2x | 2 | 6.0 | 4.1 | 1.9 | 5 |
| C++ | 315/315 | 6.34 | 42.3 | 1.2x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| Java | 315/315 | 8.03 | 53.5 | 1.5x | 45 | 51.0 | 46.4 | 4.6 | 5 |
| TypeScript | 315/315 | 18.95 | 126.4 | 3.7x | 57 | 60.9 | 59.4 | 1.5 | 5 |
| JavaScript | 315/315 | 20.97 | 139.8 | 4.0x | 53 | 60.4 | 59.9 | 0.5 | 5 |
| Python3 | 315/315 | 202.76 | 1351.8 | 39.1x | 163 | 24.0 | 22.7 | 1.3 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
