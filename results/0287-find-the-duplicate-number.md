# 287. Find the Duplicate Number

`findDuplicate(nums: int[]) -> int`

2026-12-26 13:30 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 12 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Java | 315/315 | 14.66 | 14.31 - 14.77 | 1221.8 | 1.0x | 47 | 80.4 | 42.9 | 37.5 | 5 |
| Rust | 315/315 | 17.95 | 17.53 - 19.86 | 1495.9 | 1.2x | 1 | 8.5 | 2.2 | 6.3 | 5 |
| C# | 315/315 | 18.33 | 17.85 - 19.81 | 1527.5 | 1.3x | 38 | 52.1 | 24.1 | 28.0 | 5 |
| C | 315/315 | 18.63 | 18.43 - 20.01 | 1552.6 | 1.3x | 1 | 9.8 | 2.2 | 7.5 | 5 |
| Go | 315/315 | 19.82 | 19.38 - 19.94 | 1651.8 | 1.4x | 2 | 36.5 | 6.1 | 30.4 | 5 |
| C++ | 315/315 | 20.75 | 20.66 - 21.56 | 1729.3 | 1.4x | 2 | 23.2 | 4.2 | 19.1 | 5 |
| JavaScript | 315/315 | 23.58 | 23.46 - 23.86 | 1965.4 | 1.6x | 54 | 76.2 | 59.9 | 16.4 | 5 |
| TypeScript | 315/315 | 23.75 | 23.42 - 24.42 | 1979.2 | 1.6x | 56 | 77.0 | 59.1 | 17.9 | 5 |
| Python3 | 315/315 | 196.20 | 192.58 - 218.73 | 16350.3 | 13.4x | 162 | 30.2 | 22.6 | 7.6 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
