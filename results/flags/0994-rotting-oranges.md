# 994. Rotting Oranges

`orangesRotting(grid: int[][]) -> int`

2026-12-26 15:36 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 5000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 415/415 | 5.38 | 5.37 - 5.39 | 1.1 | 1.0x | 1 | 2.3 | 2.3 | -0.0 | 5 |
| C++ | 415/415 | 8.72 | 8.64 - 8.81 | 1.7 | 1.6x | 2 | 4.2 | 4.1 | 0.0 | 5 |
| Rust | 415/415 | 10.20 | 10.14 - 10.34 | 2.0 | 1.9x | 1 | 2.1 | 2.2 | -0.1 | 5 |
| C# | 415/415 | 15.86 | 15.84 - 15.94 | 3.2 | 2.9x | 44 | 33.0 | 25.2 | 7.8 | 5 |
| Go | 415/415 | 18.09 | 16.80 - 18.31 | 3.6 | 3.4x | 2 | 38.1 | 6.3 | 31.8 | 5 |
| Java | 415/415 | 27.45 | 25.31 - 39.71 | 5.5 | 5.1x | 45 | 83.4 | 46.5 | 36.8 | 5 |
| JavaScript | 415/415 | 31.12 | 30.77 - 33.24 | 6.2 | 5.8x | 52 | 70.3 | 59.5 | 10.9 | 5 |
| TypeScript | 415/415 | 32.75 | 31.61 - 33.16 | 6.5 | 6.1x | 56 | 70.7 | 59.2 | 11.4 | 5 |
| Python3 | 415/415 | 243.27 | 238.92 - 250.83 | 48.7 | 45.2x | 161 | 24.0 | 22.7 | 1.3 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
