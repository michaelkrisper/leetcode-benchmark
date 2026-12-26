# 994. Rotting Oranges

`orangesRotting(grid: int[][]) -> int`

2026-12-25 23:44 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 5000 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 415/415 | 5.38 | 1.1 | 1.0x | 1 | 2.3 | 2.3 | -0.1 | 5 |
| C++ | 415/415 | 8.63 | 1.7 | 1.6x | 2 | 4.2 | 4.2 | 0.0 | 5 |
| Rust | 415/415 | 10.20 | 2.0 | 1.9x | 1 | 2.1 | 2.1 | 0.0 | 5 |
| C# | 415/415 | 15.84 | 3.2 | 2.9x | 44 | 32.9 | 25.2 | 7.7 | 5 |
| Go | 415/415 | 17.01 | 3.4 | 3.2x | 2 | 38.1 | 4.2 | 33.8 | 5 |
| Java | 415/415 | 31.95 | 6.4 | 5.9x | 45 | 74.8 | 46.5 | 28.3 | 5 |
| JavaScript | 415/415 | 32.26 | 6.5 | 6.0x | 54 | 70.9 | 59.2 | 11.7 | 5 |
| TypeScript | 415/415 | 32.36 | 6.5 | 6.0x | 52 | 70.7 | 59.4 | 11.2 | 5 |
| Python3 | 415/415 | 240.29 | 48.1 | 44.7x | 162 | 24.1 | 22.7 | 1.4 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
