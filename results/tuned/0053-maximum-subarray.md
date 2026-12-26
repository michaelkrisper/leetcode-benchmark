# 53. Maximum Subarray

`maxSubArray(nums: int[]) -> int`

2026-12-26 14:34 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 20 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 315/315 | 0.34 | 0.33 - 0.35 | 17.1 | 1.0x | 2 | 24.0 | 4.0 | 20.0 | 5 |
| C | 315/315 | 0.39 | 0.38 - 0.39 | 19.4 | 1.1x | 1 | 9.8 | 2.3 | 7.5 | 5 |
| Rust | 315/315 | 0.42 | 0.41 - 0.43 | 20.8 | 1.2x | 1 | 8.2 | 2.3 | 5.9 | 5 |
| C# | 315/315 | 0.54 | 0.53 - 0.54 | 26.8 | 1.6x | 44 | 55.3 | 25.2 | 30.0 | 5 |
| Go | 315/315 | 1.06 | 1.04 - 1.09 | 52.8 | 3.1x | 2 | 37.1 | 6.2 | 30.9 | 5 |
| Java | 315/315 | 1.53 | 1.51 - 1.59 | 76.6 | 4.5x | 46 | 78.8 | 46.5 | 32.4 | 5 |
| JavaScript | 315/315 | 3.54 | 3.24 - 3.98 | 176.8 | 10.3x | 50 | 79.7 | 59.9 | 19.8 | 5 |
| TypeScript | 315/315 | 3.67 | 3.67 - 3.84 | 183.4 | 10.7x | 52 | 79.4 | 59.6 | 19.8 | 5 |
| Python3 | 315/315 | 59.79 | 59.68 - 60.10 | 2989.5 | 175.0x | 163 | 30.8 | 22.7 | 8.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
