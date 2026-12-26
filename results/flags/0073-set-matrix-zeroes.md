# 73. Set Matrix Zeroes

`setZeroes(mut matrix: int[][]) -> void`

2026-12-26 15:46 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 25 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 318/318 | 0.64 | 0.62 - 0.66 | 25.7 | 1.0x | 1 | 5.2 | 2.3 | 2.9 | 5 |
| C++ | 318/318 | 0.66 | 0.63 - 0.69 | 26.5 | 1.0x | 2 | 8.6 | 4.0 | 4.6 | 5 |
| Rust | 318/318 | 1.97 | 1.96 - 1.99 | 78.7 | 3.1x | 1 | 4.5 | 2.1 | 2.5 | 5 |
| Go | 318/318 | 2.03 | 2.01 - 2.05 | 81.3 | 3.2x | 2 | 37.5 | 6.2 | 31.3 | 5 |
| Java | 318/318 | 2.17 | 1.78 - 2.48 | 86.9 | 3.4x | 46 | 74.5 | 46.5 | 28.0 | 5 |
| C# | 318/318 | 2.22 | 2.21 - 2.24 | 88.9 | 3.5x | 44 | 57.5 | 25.2 | 32.3 | 5 |
| TypeScript | 318/318 | 5.09 | 4.91 - 5.17 | 203.7 | 7.9x | 52 | 115.4 | 59.1 | 56.3 | 5 |
| JavaScript | 318/318 | 5.12 | 5.02 - 5.25 | 205.0 | 8.0x | 53 | 114.9 | 59.5 | 55.4 | 5 |
| Python3 | 318/318 | 141.47 | 141.22 - 144.12 | 5658.6 | 220.0x | 163 | 25.3 | 22.8 | 2.5 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
