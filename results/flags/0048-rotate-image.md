# 48. Rotate Image

`rotate(mut matrix: int[][]) -> void`

2026-12-25 23:59 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 5000 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 105/105 | 1.81 | 0.4 | 1.0x | 1 | 2.3 | 2.2 | 0.1 | 5 |
| C++ | 105/105 | 2.17 | 0.4 | 1.2x | 2 | 4.2 | 4.1 | 0.0 | 5 |
| C# | 105/105 | 2.24 | 0.4 | 1.2x | 44 | 33.9 | 25.2 | 8.7 | 5 |
| Rust | 105/105 | 2.46 | 0.5 | 1.4x | 1 | 2.2 | 2.1 | 0.1 | 5 |
| Go | 105/105 | 2.77 | 0.6 | 1.5x | 2 | 38.5 | 4.2 | 34.3 | 5 |
| Java | 105/105 | 5.61 | 1.1 | 3.1x | 45 | 66.4 | 46.4 | 20.0 | 5 |
| JavaScript | 105/105 | 7.74 | 1.5 | 4.3x | 51 | 126.6 | 59.6 | 66.9 | 5 |
| TypeScript | 105/105 | 7.95 | 1.6 | 4.4x | 54 | 126.3 | 59.7 | 66.6 | 5 |
| Python3 | 105/105 | 78.36 | 15.7 | 43.3x | 161 | 23.9 | 22.8 | 1.1 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
