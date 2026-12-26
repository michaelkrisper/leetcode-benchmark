# 153. Find Minimum in Rotated Sorted Array

`findMin(nums: int[]) -> int`

2026-12-26 15:54 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 800 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Go | 227/227 | 0.06 | 0.06 - 0.06 | 0.1 | 1.0x | 2 | 37.2 | 6.2 | 31.0 | 5 |
| Rust | 227/227 | 0.06 | 0.06 - 0.07 | 0.1 | 1.1x | 1 | 2.4 | 2.1 | 0.3 | 5 |
| C# | 227/227 | 0.08 | 0.07 - 0.08 | 0.1 | 1.3x | 44 | 37.8 | 25.2 | 12.6 | 5 |
| C | 227/227 | 0.08 | 0.08 - 0.09 | 0.1 | 1.4x | 1 | 2.5 | 2.3 | 0.3 | 5 |
| C++ | 227/227 | 0.11 | 0.10 - 0.12 | 0.1 | 1.8x | 2 | 5.2 | 4.1 | 1.0 | 5 |
| TypeScript | 227/227 | 0.12 | 0.10 - 0.13 | 0.2 | 2.0x | 53 | 74.8 | 59.4 | 15.4 | 5 |
| JavaScript | 227/227 | 0.14 | 0.12 - 0.14 | 0.2 | 2.3x | 53 | 74.9 | 59.2 | 15.7 | 5 |
| Java | 227/227 | 0.28 | 0.27 - 0.33 | 0.4 | 4.7x | 46 | 67.5 | 46.4 | 21.1 | 5 |
| Python3 | 227/227 | 1.80 | 1.75 - 1.81 | 2.3 | 30.3x | 163 | 23.6 | 22.7 | 0.9 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
