# 198. House Robber

`rob(nums: int[]) -> int`

2026-12-26 15:43 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 20000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 312/312 | 1.88 | 1.87 - 1.95 | 0.1 | 1.0x | 1 | 2.4 | 2.3 | 0.1 | 5 |
| Rust | 312/312 | 2.08 | 2.07 - 2.09 | 0.1 | 1.1x | 1 | 2.2 | 2.1 | 0.1 | 5 |
| C++ | 312/312 | 2.26 | 2.15 - 2.31 | 0.1 | 1.2x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| Go | 312/312 | 2.45 | 2.38 - 2.61 | 0.1 | 1.3x | 2 | 37.7 | 6.2 | 31.6 | 5 |
| TypeScript | 312/312 | 2.67 | 2.63 - 2.76 | 0.1 | 1.4x | 51 | 68.5 | 59.4 | 9.1 | 5 |
| JavaScript | 312/312 | 2.77 | 2.66 - 2.87 | 0.1 | 1.5x | 54 | 68.4 | 59.3 | 9.0 | 5 |
| C# | 312/312 | 3.22 | 3.15 - 3.64 | 0.2 | 1.7x | 44 | 33.1 | 25.2 | 7.9 | 5 |
| Java | 312/312 | 3.63 | 3.47 - 3.83 | 0.2 | 1.9x | 45 | 65.5 | 46.5 | 19.0 | 5 |
| Python3 | 312/312 | 132.05 | 131.66 - 133.23 | 6.6 | 70.4x | 160 | 23.8 | 22.6 | 1.2 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
