# 994. Rotting Oranges

`orangesRotting(grid: int[][]) -> int`

2026-12-26 14:25 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 5000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 415/415 | 0.73 | 0.73 - 0.75 | 0.1 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| C++ | 415/415 | 0.86 | 0.85 - 0.86 | 0.2 | 1.2x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| Rust | 415/415 | 1.19 | 1.19 - 1.22 | 0.2 | 1.6x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| C# | 415/415 | 1.27 | 1.26 - 1.29 | 0.3 | 1.7x | 44 | 33.0 | 25.2 | 7.8 | 5 |
| Go | 415/415 | 1.31 | 1.29 - 1.34 | 0.3 | 1.8x | 2 | 33.0 | 6.2 | 26.8 | 5 |
| Java | 415/415 | 3.31 | 2.78 - 5.07 | 0.7 | 4.5x | 46 | 60.7 | 46.5 | 14.2 | 5 |
| JavaScript | 415/415 | 4.38 | 4.33 - 4.64 | 0.9 | 6.0x | 53 | 64.5 | 60.0 | 4.5 | 5 |
| TypeScript | 415/415 | 4.58 | 4.26 - 4.68 | 0.9 | 6.3x | 53 | 64.2 | 59.3 | 4.9 | 5 |
| Python3 | 415/415 | 125.89 | 123.89 - 126.43 | 25.2 | 172.2x | 161 | 23.9 | 22.7 | 1.2 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
