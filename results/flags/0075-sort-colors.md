# 75. Sort Colors

`sortColors(mut nums: int[]) -> void`

2026-12-26 15:42 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 6000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 471/471 | 2.88 | 2.87 - 2.90 | 0.5 | 1.0x | 1 | 2.2 | 2.1 | 0.1 | 5 |
| C | 471/471 | 3.23 | 3.19 - 5.28 | 0.5 | 1.1x | 1 | 2.5 | 2.3 | 0.2 | 5 |
| Go | 471/471 | 4.16 | 4.09 - 4.27 | 0.7 | 1.4x | 2 | 38.4 | 6.2 | 32.2 | 5 |
| C++ | 471/471 | 5.09 | 5.04 - 5.11 | 0.8 | 1.8x | 2 | 4.2 | 4.2 | 0.0 | 5 |
| Java | 471/471 | 5.52 | 5.26 - 5.77 | 0.9 | 1.9x | 45 | 69.0 | 46.5 | 22.5 | 5 |
| TypeScript | 471/471 | 5.93 | 5.83 - 6.02 | 1.0 | 2.1x | 55 | 90.3 | 59.7 | 30.5 | 5 |
| C# | 471/471 | 6.06 | 6.03 - 6.13 | 1.0 | 2.1x | 45 | 33.4 | 25.2 | 8.2 | 5 |
| JavaScript | 471/471 | 6.13 | 5.81 - 6.37 | 1.0 | 2.1x | 52 | 89.9 | 59.4 | 30.4 | 5 |
| Python3 | 471/471 | 86.82 | 86.33 - 90.61 | 14.5 | 30.1x | 166 | 23.9 | 22.7 | 1.2 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
