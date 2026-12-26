# 11. Container With Most Water

`maxArea(height: int[]) -> int`

2026-12-26 15:46 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 20 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 216/216 | 2.57 | 2.55 - 2.60 | 128.4 | 1.0x | 1 | 8.4 | 2.1 | 6.3 | 5 |
| C# | 216/216 | 2.81 | 2.80 - 2.94 | 140.7 | 1.1x | 44 | 45.0 | 25.3 | 19.7 | 5 |
| Java | 216/216 | 3.04 | 2.95 - 3.60 | 151.8 | 1.2x | 45 | 70.4 | 46.5 | 23.9 | 5 |
| Go | 216/216 | 3.15 | 3.10 - 3.23 | 157.6 | 1.2x | 2 | 36.8 | 6.2 | 30.7 | 5 |
| JavaScript | 216/216 | 5.92 | 5.87 - 6.57 | 296.1 | 2.3x | 56 | 87.9 | 59.6 | 28.3 | 5 |
| TypeScript | 216/216 | 6.26 | 5.85 - 6.50 | 312.9 | 2.4x | 53 | 88.4 | 59.3 | 29.1 | 5 |
| C | 216/216 | 7.78 | 7.78 - 7.82 | 389.0 | 3.0x | 1 | 9.3 | 2.3 | 7.0 | 5 |
| C++ | 216/216 | 8.00 | 7.83 - 8.04 | 400.2 | 3.1x | 2 | 23.9 | 4.0 | 19.9 | 5 |
| Python3 | 216/216 | 119.70 | 118.77 - 126.25 | 5985.0 | 46.6x | 164 | 29.4 | 22.7 | 6.6 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
