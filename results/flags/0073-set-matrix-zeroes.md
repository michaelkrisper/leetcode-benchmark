# 73. Set Matrix Zeroes

`setZeroes(mut matrix: int[][]) -> void`

2026-12-25 23:51 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 25 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 318/318 | 0.62 | 24.8 | 1.0x | 1 | 5.1 | 2.3 | 2.8 | 5 |
| C++ | 318/318 | 0.65 | 26.0 | 1.1x | 2 | 8.7 | 4.1 | 4.6 | 5 |
| Java | 318/318 | 1.80 | 72.0 | 2.9x | 45 | 71.8 | 46.4 | 25.4 | 5 |
| Rust | 318/318 | 1.96 | 78.4 | 3.2x | 1 | 4.6 | 2.0 | 2.5 | 5 |
| Go | 318/318 | 2.03 | 81.1 | 3.3x | 2 | 37.6 | 4.2 | 33.4 | 5 |
| C# | 318/318 | 2.23 | 89.1 | 3.6x | 44 | 57.6 | 25.2 | 32.4 | 5 |
| JavaScript | 318/318 | 5.10 | 204.0 | 8.2x | 49 | 115.0 | 60.0 | 55.0 | 5 |
| TypeScript | 318/318 | 5.10 | 204.1 | 8.2x | 52 | 116.0 | 59.3 | 56.7 | 5 |
| Python3 | 318/318 | 141.10 | 5644.0 | 227.9x | 163 | 24.8 | 22.8 | 2.0 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
