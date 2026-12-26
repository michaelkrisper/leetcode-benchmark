# 73. Set Matrix Zeroes

`setZeroes(mut matrix: int[][]) -> void`

2026-12-26 13:36 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 25 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 318/318 | 1.37 | 1.32 - 1.41 | 55.0 | 1.0x | 2 | 8.7 | 4.2 | 4.5 | 5 |
| Java | 318/318 | 1.84 | 1.70 - 2.20 | 73.6 | 1.3x | 48 | 84.8 | 42.9 | 42.0 | 5 |
| C | 318/318 | 1.93 | 1.90 - 1.97 | 77.1 | 1.4x | 1 | 5.2 | 2.3 | 2.8 | 5 |
| Go | 318/318 | 2.05 | 2.03 - 2.10 | 82.2 | 1.5x | 2 | 37.7 | 6.1 | 31.6 | 5 |
| Rust | 318/318 | 2.22 | 2.22 - 2.23 | 88.9 | 1.6x | 1 | 4.7 | 2.3 | 2.5 | 5 |
| C# | 318/318 | 2.65 | 2.54 - 2.67 | 106.1 | 1.9x | 38 | 56.0 | 24.1 | 31.9 | 5 |
| JavaScript | 318/318 | 5.10 | 5.00 - 5.17 | 204.0 | 3.7x | 50 | 115.8 | 59.3 | 56.4 | 5 |
| TypeScript | 318/318 | 5.17 | 5.04 - 5.38 | 206.7 | 3.8x | 55 | 115.8 | 59.3 | 56.5 | 5 |
| Python3 | 318/318 | 159.79 | 157.77 - 160.23 | 6391.6 | 116.2x | 164 | 24.4 | 22.5 | 1.9 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
