# 48. Rotate Image

`rotate(mut matrix: int[][]) -> void`

2026-12-26 15:53 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 5000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 105/105 | 1.81 | 1.80 - 1.83 | 0.4 | 1.0x | 1 | 2.3 | 2.3 | -0.0 | 5 |
| C++ | 105/105 | 2.16 | 2.14 - 2.23 | 0.4 | 1.2x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| C# | 105/105 | 2.24 | 2.21 - 2.27 | 0.4 | 1.2x | 43 | 33.8 | 25.2 | 8.6 | 5 |
| Rust | 105/105 | 2.48 | 2.46 - 2.49 | 0.5 | 1.4x | 1 | 2.1 | 2.1 | 0.0 | 5 |
| Go | 105/105 | 2.75 | 2.67 - 2.82 | 0.5 | 1.5x | 2 | 38.5 | 6.2 | 32.3 | 5 |
| Java | 105/105 | 5.30 | 4.86 - 6.32 | 1.1 | 2.9x | 47 | 66.8 | 46.5 | 20.3 | 5 |
| JavaScript | 105/105 | 7.74 | 7.70 - 7.80 | 1.5 | 4.3x | 52 | 126.7 | 58.8 | 67.9 | 5 |
| TypeScript | 105/105 | 7.76 | 7.72 - 7.87 | 1.6 | 4.3x | 53 | 126.8 | 59.9 | 66.9 | 5 |
| Python3 | 105/105 | 76.07 | 75.85 - 76.74 | 15.2 | 42.0x | 163 | 23.9 | 22.7 | 1.2 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
