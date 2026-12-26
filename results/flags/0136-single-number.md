# 136. Single Number

`singleNumber(nums: int[]) -> int`

2026-12-26 16:04 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 120 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 210/210 | 0.43 | 0.42 - 0.43 | 3.5 | 1.0x | 1 | 4.0 | 2.2 | 1.8 | 5 |
| Rust | 210/210 | 0.43 | 0.43 - 0.44 | 3.6 | 1.0x | 1 | 3.6 | 2.1 | 1.4 | 5 |
| C++ | 210/210 | 0.64 | 0.58 - 0.65 | 5.3 | 1.5x | 2 | 9.1 | 4.2 | 4.9 | 5 |
| Java | 210/210 | 0.94 | 0.85 - 1.05 | 7.8 | 2.2x | 47 | 70.8 | 46.5 | 24.4 | 5 |
| C# | 210/210 | 1.58 | 1.57 - 1.66 | 13.1 | 3.7x | 44 | 42.2 | 25.2 | 17.0 | 5 |
| Go | 210/210 | 1.77 | 1.74 - 1.78 | 14.8 | 4.2x | 2 | 37.0 | 6.2 | 30.8 | 5 |
| JavaScript | 210/210 | 2.44 | 2.38 - 2.52 | 20.3 | 5.7x | 54 | 76.9 | 59.3 | 17.6 | 5 |
| TypeScript | 210/210 | 2.54 | 2.52 - 2.59 | 21.2 | 6.0x | 52 | 77.0 | 59.7 | 17.3 | 5 |
| Python3 | 210/210 | 109.26 | 109.08 - 109.67 | 910.5 | 257.0x | 163 | 24.1 | 22.8 | 1.3 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
