# 153. Find Minimum in Rotated Sorted Array

`findMin(nums: int[]) -> int`

2026-12-26 11:01 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 800 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| Go | 227/227 | 0.06 | 0.1 | 1.0x | 2 | 37.1 | 6.1 | 31.0 | 5 |
| Rust | 227/227 | 0.07 | 0.1 | 1.2x | 1 | 2.4 | 2.0 | 0.4 | 5 |
| C | 227/227 | 0.08 | 0.1 | 1.4x | 1 | 2.5 | 2.3 | 0.2 | 5 |
| C# | 227/227 | 0.08 | 0.1 | 1.4x | 44 | 37.8 | 25.2 | 12.6 | 5 |
| JavaScript | 227/227 | 0.12 | 0.1 | 2.1x | 56 | 75.0 | 60.0 | 15.0 | 5 |
| C++ | 227/227 | 0.12 | 0.1 | 2.1x | 2 | 5.2 | 4.1 | 1.1 | 5 |
| TypeScript | 227/227 | 0.14 | 0.2 | 2.5x | 49 | 75.1 | 59.8 | 15.3 | 5 |
| Java | 227/227 | 0.29 | 0.4 | 5.1x | 48 | 65.8 | 46.4 | 19.3 | 5 |
| Python3 | 227/227 | 1.80 | 2.2 | 31.5x | 165 | 23.6 | 22.6 | 1.0 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
