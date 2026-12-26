# 11. Container With Most Water

`maxArea(height: int[]) -> int`

2026-12-26 14:32 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 20 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 216/216 | 0.31 | 0.30 - 0.43 | 15.6 | 1.0x | 2 | 24.2 | 4.2 | 20.0 | 5 |
| Rust | 216/216 | 0.34 | 0.31 - 0.38 | 16.8 | 1.1x | 1 | 8.2 | 2.3 | 5.9 | 5 |
| C | 216/216 | 0.37 | 0.34 - 0.39 | 18.6 | 1.2x | 1 | 9.2 | 2.3 | 6.8 | 5 |
| C# | 216/216 | 0.50 | 0.49 - 0.50 | 24.9 | 1.6x | 44 | 48.3 | 25.2 | 23.1 | 5 |
| Go | 216/216 | 0.76 | 0.74 - 0.78 | 37.9 | 2.4x | 2 | 37.1 | 6.2 | 30.9 | 5 |
| Java | 216/216 | 1.33 | 1.18 - 1.58 | 66.7 | 4.3x | 46 | 82.4 | 46.4 | 36.0 | 5 |
| JavaScript | 216/216 | 1.86 | 1.83 - 1.88 | 93.0 | 6.0x | 53 | 80.5 | 59.3 | 21.2 | 5 |
| TypeScript | 216/216 | 1.86 | 1.83 - 1.88 | 93.1 | 6.0x | 55 | 80.8 | 59.4 | 21.4 | 5 |
| Python3 | 216/216 | 59.38 | 59.17 - 59.55 | 2968.9 | 190.6x | 162 | 30.3 | 22.7 | 7.6 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
