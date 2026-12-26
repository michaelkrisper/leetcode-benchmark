# 416. Partition Equal Subset Sum

`canPartition(nums: int[]) -> bool`

2026-12-26 13:21 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 4 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 316/316 | 3.55 | 3.54 - 3.72 | 888.0 | 1.0x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| C | 316/316 | 3.71 | 3.69 - 3.81 | 927.4 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| Go | 316/316 | 4.42 | 4.41 - 4.43 | 1104.9 | 1.2x | 2 | 6.3 | 6.1 | 0.2 | 5 |
| C# | 316/316 | 5.04 | 5.02 - 5.06 | 1259.6 | 1.4x | 38 | 28.2 | 24.1 | 4.0 | 5 |
| Rust | 316/316 | 5.31 | 5.15 - 5.41 | 1327.7 | 1.5x | 1 | 2.2 | 2.2 | 0.0 | 5 |
| Java | 316/316 | 6.19 | 6.15 - 8.46 | 1546.9 | 1.7x | 47 | 45.1 | 43.0 | 2.2 | 5 |
| TypeScript | 316/316 | 9.93 | 9.85 - 10.06 | 2482.1 | 2.8x | 58 | 60.9 | 59.4 | 1.4 | 5 |
| JavaScript | 316/316 | 9.96 | 9.92 - 10.06 | 2489.1 | 2.8x | 57 | 60.3 | 59.5 | 0.8 | 5 |
| Python3 | 316/316 | 237.29 | 236.72 - 241.14 | 59323.5 | 66.8x | 165 | 22.6 | 22.6 | -0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
