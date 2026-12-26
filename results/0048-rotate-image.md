# 48. Rotate Image

`rotate(mut matrix: int[][]) -> void`

2026-12-26 13:43 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 5000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 105/105 | 1.97 | 1.95 - 1.99 | 0.4 | 1.0x | 1 | 2.3 | 2.3 | -0.0 | 5 |
| C++ | 105/105 | 2.05 | 2.04 - 2.06 | 0.4 | 1.0x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| Rust | 105/105 | 2.31 | 2.29 - 2.34 | 0.5 | 1.2x | 1 | 2.2 | 2.2 | 0.0 | 5 |
| Go | 105/105 | 2.79 | 2.74 - 2.81 | 0.6 | 1.4x | 2 | 38.6 | 6.1 | 32.4 | 5 |
| Java | 105/105 | 6.57 | 5.45 - 7.24 | 1.3 | 3.3x | 48 | 80.2 | 42.9 | 37.3 | 5 |
| C# | 105/105 | 7.37 | 7.04 - 7.47 | 1.5 | 3.7x | 38 | 37.9 | 24.1 | 13.8 | 5 |
| JavaScript | 105/105 | 7.78 | 7.72 - 7.80 | 1.6 | 3.9x | 53 | 127.1 | 59.1 | 68.0 | 5 |
| TypeScript | 105/105 | 7.82 | 7.65 - 8.06 | 1.6 | 4.0x | 55 | 126.7 | 60.0 | 66.6 | 5 |
| Python3 | 105/105 | 104.86 | 104.19 - 105.33 | 21.0 | 53.2x | 162 | 22.6 | 22.5 | 0.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
