# 75. Sort Colors

`sortColors(mut nums: int[]) -> void`

2026-12-26 14:31 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 6000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 471/471 | 0.44 | 0.40 - 0.48 | 0.1 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| C | 471/471 | 0.69 | 0.68 - 0.70 | 0.1 | 1.6x | 1 | 2.6 | 2.3 | 0.2 | 5 |
| C# | 471/471 | 0.75 | 0.74 - 0.77 | 0.1 | 1.7x | 44 | 33.5 | 25.2 | 8.3 | 5 |
| C++ | 471/471 | 0.76 | 0.76 - 0.76 | 0.1 | 1.7x | 2 | 4.1 | 4.0 | 0.1 | 5 |
| Go | 471/471 | 2.17 | 2.15 - 2.24 | 0.4 | 5.0x | 2 | 38.3 | 6.2 | 32.1 | 5 |
| JavaScript | 471/471 | 3.84 | 3.81 - 3.93 | 0.6 | 8.8x | 55 | 89.1 | 60.0 | 29.1 | 5 |
| TypeScript | 471/471 | 4.00 | 3.79 - 4.08 | 0.7 | 9.1x | 57 | 89.7 | 60.0 | 29.7 | 5 |
| Java | 471/471 | 4.57 | 3.47 - 5.02 | 0.8 | 10.4x | 46 | 84.9 | 46.4 | 38.5 | 5 |
| Python3 | 471/471 | 65.48 | 64.98 - 66.79 | 10.9 | 149.4x | 162 | 23.9 | 22.7 | 1.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
