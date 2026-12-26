# 136. Single Number

`singleNumber(nums: int[]) -> int`

2026-12-26 14:41 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 120 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Go | 210/210 | 0.26 | 0.25 - 0.28 | 2.2 | 1.0x | 2 | 37.1 | 6.2 | 30.9 | 5 |
| C | 210/210 | 0.26 | 0.26 - 0.29 | 2.2 | 1.0x | 1 | 3.9 | 2.3 | 1.6 | 5 |
| Rust | 210/210 | 0.28 | 0.27 - 0.29 | 2.3 | 1.1x | 1 | 3.6 | 2.3 | 1.2 | 5 |
| C++ | 210/210 | 0.34 | 0.29 - 0.38 | 2.8 | 1.3x | 2 | 9.1 | 4.1 | 5.0 | 5 |
| C# | 210/210 | 0.36 | 0.35 - 0.37 | 3.0 | 1.4x | 44 | 37.9 | 25.2 | 12.7 | 5 |
| Java | 210/210 | 0.87 | 0.84 - 0.96 | 7.3 | 3.4x | 46 | 74.9 | 46.5 | 28.4 | 5 |
| TypeScript | 210/210 | 2.49 | 2.40 - 2.55 | 20.7 | 9.6x | 50 | 77.2 | 59.7 | 17.4 | 5 |
| JavaScript | 210/210 | 2.50 | 2.36 - 2.53 | 20.8 | 9.6x | 50 | 77.1 | 59.0 | 18.2 | 5 |
| Python3 | 210/210 | 23.24 | 23.13 - 23.43 | 193.7 | 89.7x | 162 | 23.8 | 22.8 | 1.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
