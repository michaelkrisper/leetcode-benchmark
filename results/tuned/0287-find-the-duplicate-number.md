# 287. Find the Duplicate Number

`findDuplicate(nums: int[]) -> int`

2026-12-26 14:29 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 12 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 315/315 | 1.00 | 1.00 - 1.03 | 83.7 | 1.0x | 2 | 24.2 | 4.2 | 20.1 | 5 |
| Go | 315/315 | 1.05 | 1.04 - 1.10 | 87.3 | 1.0x | 2 | 36.8 | 4.2 | 32.7 | 5 |
| Rust | 315/315 | 1.06 | 1.00 - 1.12 | 88.0 | 1.1x | 1 | 8.4 | 2.3 | 6.1 | 5 |
| C# | 315/315 | 1.11 | 1.08 - 1.27 | 92.2 | 1.1x | 44 | 50.8 | 25.2 | 25.6 | 5 |
| C | 315/315 | 1.66 | 1.64 - 1.78 | 138.5 | 1.7x | 1 | 9.3 | 2.3 | 7.0 | 5 |
| Java | 315/315 | 1.93 | 1.90 - 2.13 | 160.8 | 1.9x | 46 | 80.3 | 46.5 | 33.8 | 5 |
| TypeScript | 315/315 | 1.95 | 1.85 - 2.02 | 162.6 | 1.9x | 55 | 78.6 | 60.1 | 18.5 | 5 |
| JavaScript | 315/315 | 1.98 | 1.96 - 2.04 | 164.6 | 2.0x | 56 | 78.6 | 59.6 | 19.0 | 5 |
| Python3 | 315/315 | 39.37 | 39.22 - 39.59 | 3280.5 | 39.2x | 165 | 31.0 | 22.7 | 8.3 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
