# 560. Subarray Sum Equals K

`subarraySum(nums: int[], k: int) -> int`

2026-12-26 15:50 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 60 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 316/316 | 8.51 | 8.47 - 8.57 | 141.8 | 1.0x | 1 | 3.4 | 2.3 | 1.1 | 5 |
| Rust | 316/316 | 49.51 | 49.12 - 49.82 | 825.1 | 5.8x | 1 | 3.2 | 2.2 | 1.0 | 5 |
| C# | 316/316 | 57.01 | 56.94 - 57.37 | 950.1 | 6.7x | 44 | 40.8 | 25.2 | 15.6 | 5 |
| Java | 316/316 | 57.28 | 56.16 - 59.32 | 954.6 | 6.7x | 46 | 107.3 | 46.4 | 60.9 | 5 |
| Go | 316/316 | 84.93 | 81.91 - 87.41 | 1415.5 | 10.0x | 2 | 37.2 | 6.2 | 31.0 | 5 |
| C++ | 316/316 | 91.27 | 89.69 - 92.19 | 1521.2 | 10.7x | 2 | 8.8 | 4.0 | 4.7 | 5 |
| TypeScript | 316/316 | 93.19 | 90.60 - 93.60 | 1553.2 | 11.0x | 54 | 114.0 | 59.2 | 54.8 | 5 |
| JavaScript | 316/316 | 94.06 | 90.38 - 95.75 | 1567.6 | 11.1x | 55 | 114.9 | 59.7 | 55.2 | 5 |
| Python3 | 316/316 | 204.28 | 201.78 - 205.48 | 3404.7 | 24.0x | 161 | 23.7 | 22.7 | 1.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
