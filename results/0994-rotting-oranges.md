# 994. Rotting Oranges

`orangesRotting(grid: int[][]) -> int`

2026-12-26 13:28 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 5000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 415/415 | 6.82 | 6.80 - 6.88 | 1.4 | 1.0x | 1 | 2.3 | 2.3 | -0.0 | 5 |
| C++ | 415/415 | 8.94 | 8.93 - 9.10 | 1.8 | 1.3x | 2 | 4.2 | 4.1 | 0.1 | 5 |
| Rust | 415/415 | 11.52 | 11.41 - 11.69 | 2.3 | 1.7x | 1 | 2.2 | 2.2 | 0.0 | 5 |
| Go | 415/415 | 17.36 | 16.83 - 18.24 | 3.5 | 2.5x | 2 | 37.7 | 6.0 | 31.7 | 5 |
| TypeScript | 415/415 | 32.84 | 31.00 - 33.15 | 6.6 | 4.8x | 54 | 69.6 | 59.8 | 9.8 | 5 |
| Java | 415/415 | 33.39 | 28.36 - 38.08 | 6.7 | 4.9x | 47 | 104.7 | 42.9 | 61.8 | 5 |
| JavaScript | 415/415 | 33.40 | 31.06 - 33.75 | 6.7 | 4.9x | 50 | 70.7 | 59.8 | 10.9 | 5 |
| C# | 415/415 | 46.80 | 46.40 - 47.22 | 9.4 | 6.9x | 38 | 37.1 | 24.1 | 12.9 | 5 |
| Python3 | 415/415 | 318.92 | 317.31 - 324.31 | 63.8 | 46.8x | 162 | 22.6 | 22.6 | -0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
