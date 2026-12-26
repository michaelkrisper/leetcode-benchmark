# 560. Subarray Sum Equals K

`subarraySum(nums: int[], k: int) -> int`

2026-12-26 13:42 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 60 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 316/316 | 10.31 | 10.22 - 10.37 | 171.9 | 1.0x | 1 | 3.4 | 2.3 | 1.1 | 5 |
| Rust | 316/316 | 53.58 | 53.42 - 54.05 | 892.9 | 5.2x | 1 | 3.3 | 2.2 | 1.1 | 5 |
| Java | 316/316 | 61.41 | 59.75 - 65.71 | 1023.5 | 6.0x | 47 | 132.5 | 42.9 | 89.6 | 5 |
| C# | 316/316 | 64.92 | 61.94 - 71.20 | 1082.1 | 6.3x | 38 | 42.7 | 24.1 | 18.5 | 5 |
| Go | 316/316 | 86.45 | 85.10 - 90.82 | 1440.8 | 8.4x | 2 | 37.1 | 4.1 | 33.0 | 5 |
| JavaScript | 316/316 | 91.01 | 89.04 - 97.23 | 1516.9 | 8.8x | 51 | 106.5 | 59.5 | 47.1 | 5 |
| C++ | 316/316 | 91.57 | 91.29 - 93.63 | 1526.2 | 8.9x | 2 | 8.8 | 4.2 | 4.6 | 5 |
| TypeScript | 316/316 | 92.27 | 88.62 - 94.49 | 1537.9 | 8.9x | 53 | 112.9 | 59.7 | 53.2 | 5 |
| Python3 | 316/316 | 240.87 | 239.18 - 243.94 | 4014.5 | 23.4x | 161 | 22.6 | 22.6 | 0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
