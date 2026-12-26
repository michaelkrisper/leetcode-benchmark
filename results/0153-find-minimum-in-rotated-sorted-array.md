# 153. Find Minimum in Rotated Sorted Array

`findMin(nums: int[]) -> int`

2026-12-26 13:45 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 800 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 227/227 | 0.05 | 0.04 - 0.05 | 0.1 | 1.0x | 1 | 2.5 | 2.2 | 0.3 | 5 |
| Go | 227/227 | 0.05 | 0.05 - 0.05 | 0.1 | 1.1x | 2 | 37.1 | 6.1 | 31.0 | 5 |
| C | 227/227 | 0.05 | 0.05 - 0.06 | 0.1 | 1.2x | 1 | 2.5 | 2.3 | 0.3 | 5 |
| TypeScript | 227/227 | 0.11 | 0.11 - 0.13 | 0.1 | 2.4x | 53 | 75.4 | 59.5 | 15.9 | 5 |
| C++ | 227/227 | 0.12 | 0.11 - 0.12 | 0.1 | 2.6x | 2 | 5.2 | 4.0 | 1.1 | 5 |
| JavaScript | 227/227 | 0.13 | 0.11 - 0.14 | 0.2 | 2.9x | 52 | 74.9 | 59.8 | 15.1 | 5 |
| C# | 227/227 | 0.16 | 0.16 - 0.16 | 0.2 | 3.5x | 38 | 37.8 | 24.1 | 13.7 | 5 |
| Java | 227/227 | 0.28 | 0.26 - 0.33 | 0.4 | 6.2x | 47 | 73.1 | 42.9 | 30.2 | 5 |
| Python3 | 227/227 | 1.81 | 1.80 - 1.88 | 2.3 | 39.9x | 163 | 22.6 | 22.6 | 0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
