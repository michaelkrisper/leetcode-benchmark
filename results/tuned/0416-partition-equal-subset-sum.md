# 416. Partition Equal Subset Sum

`canPartition(nums: int[]) -> bool`

2026-12-26 14:22 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 4 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 316/316 | 0.03 | 0.03 - 0.04 | 8.7 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| C# | 316/316 | 0.04 | 0.04 - 0.04 | 9.6 | 1.1x | 44 | 31.1 | 25.2 | 5.9 | 5 |
| C++ | 316/316 | 0.11 | 0.09 - 0.12 | 26.3 | 3.0x | 2 | 4.2 | 4.2 | 0.0 | 5 |
| Rust | 316/316 | 0.11 | 0.10 - 0.12 | 27.0 | 3.1x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| Go | 316/316 | 0.13 | 0.13 - 0.18 | 32.2 | 3.7x | 2 | 6.2 | 4.2 | 2.1 | 5 |
| Python3 | 316/316 | 0.46 | 0.45 - 0.47 | 114.8 | 13.1x | 163 | 22.7 | 22.7 | -0.0 | 5 |
| Java | 316/316 | 0.66 | 0.62 - 1.10 | 164.2 | 18.8x | 45 | 48.1 | 46.4 | 1.8 | 5 |
| TypeScript | 316/316 | 0.91 | 0.81 - 1.23 | 226.5 | 25.9x | 50 | 60.8 | 59.9 | 0.8 | 5 |
| JavaScript | 316/316 | 0.97 | 0.79 - 0.99 | 243.7 | 27.9x | 51 | 60.7 | 59.3 | 1.4 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
