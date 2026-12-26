# 11. Container With Most Water

`maxArea(height: int[]) -> int`

2026-12-25 23:50 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 20 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 216/216 | 2.59 | 129.5 | 1.0x | 1 | 7.0 | 2.1 | 4.9 | 5 |
| C# | 216/216 | 2.81 | 140.6 | 1.1x | 44 | 45.0 | 25.3 | 19.7 | 5 |
| Go | 216/216 | 3.24 | 162.2 | 1.3x | 2 | 37.0 | 4.2 | 32.9 | 5 |
| Java | 216/216 | 3.61 | 180.3 | 1.4x | 45 | 70.6 | 46.5 | 24.1 | 5 |
| TypeScript | 216/216 | 5.93 | 296.6 | 2.3x | 49 | 88.2 | 59.2 | 29.1 | 5 |
| JavaScript | 216/216 | 6.09 | 304.3 | 2.3x | 51 | 87.6 | 59.3 | 28.3 | 5 |
| C | 216/216 | 7.79 | 389.5 | 3.0x | 1 | 8.8 | 2.3 | 6.5 | 5 |
| C++ | 216/216 | 7.96 | 398.1 | 3.1x | 2 | 23.3 | 4.0 | 19.3 | 5 |
| Python3 | 216/216 | 119.57 | 5978.4 | 46.2x | 163 | 30.6 | 22.7 | 7.9 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
