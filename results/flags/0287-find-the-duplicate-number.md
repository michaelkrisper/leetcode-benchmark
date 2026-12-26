# 287. Find the Duplicate Number

`findDuplicate(nums: int[]) -> int`

2026-12-26 15:39 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 12 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Java | 315/315 | 13.83 | 13.69 - 14.10 | 1152.6 | 1.0x | 45 | 69.4 | 46.5 | 22.9 | 5 |
| C# | 315/315 | 16.53 | 16.51 - 16.59 | 1377.2 | 1.2x | 45 | 50.6 | 25.2 | 25.4 | 5 |
| Rust | 315/315 | 18.13 | 17.92 - 20.01 | 1511.1 | 1.3x | 1 | 8.1 | 2.1 | 6.1 | 5 |
| C | 315/315 | 18.94 | 18.21 - 20.81 | 1578.7 | 1.4x | 1 | 9.3 | 2.3 | 7.0 | 5 |
| Go | 315/315 | 19.40 | 19.38 - 19.99 | 1616.3 | 1.4x | 2 | 36.5 | 6.2 | 30.3 | 5 |
| C++ | 315/315 | 21.11 | 20.75 - 22.47 | 1758.9 | 1.5x | 2 | 23.6 | 4.1 | 19.4 | 5 |
| JavaScript | 315/315 | 23.51 | 23.46 - 23.94 | 1959.4 | 1.7x | 51 | 76.2 | 59.3 | 16.9 | 5 |
| TypeScript | 315/315 | 23.77 | 23.39 - 25.97 | 1980.7 | 1.7x | 55 | 76.5 | 59.6 | 16.9 | 5 |
| Python3 | 315/315 | 150.53 | 148.48 - 157.48 | 12544.1 | 10.9x | 164 | 31.1 | 22.7 | 8.3 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
