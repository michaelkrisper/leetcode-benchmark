# 136. Single Number

`singleNumber(nums: int[]) -> int`

2026-12-26 13:51 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 120 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 210/210 | 0.50 | 0.50 - 0.50 | 4.2 | 1.0x | 1 | 3.8 | 2.2 | 1.5 | 5 |
| C++ | 210/210 | 0.74 | 0.70 - 0.76 | 6.1 | 1.5x | 2 | 9.2 | 4.0 | 5.1 | 5 |
| Java | 210/210 | 0.90 | 0.78 - 1.07 | 7.5 | 1.8x | 48 | 78.7 | 42.9 | 35.8 | 5 |
| C | 210/210 | 1.26 | 1.26 - 1.26 | 10.5 | 2.5x | 1 | 4.0 | 2.3 | 1.7 | 5 |
| Go | 210/210 | 1.73 | 1.72 - 1.76 | 14.4 | 3.5x | 2 | 36.9 | 6.1 | 30.8 | 5 |
| C# | 210/210 | 1.98 | 1.95 - 2.00 | 16.5 | 4.0x | 38 | 41.2 | 24.1 | 17.1 | 5 |
| JavaScript | 210/210 | 2.39 | 2.36 - 2.55 | 20.0 | 4.8x | 51 | 77.2 | 59.3 | 17.9 | 5 |
| TypeScript | 210/210 | 2.43 | 2.37 - 2.53 | 20.3 | 4.9x | 55 | 77.3 | 59.7 | 17.5 | 5 |
| Python3 | 210/210 | 120.83 | 120.54 - 120.93 | 1006.9 | 241.9x | 161 | 23.1 | 22.5 | 0.6 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
