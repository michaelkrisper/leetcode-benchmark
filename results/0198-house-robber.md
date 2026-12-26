# 198. House Robber

`rob(nums: int[]) -> int`

2026-12-26 13:33 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 20000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 312/312 | 2.08 | 2.06 - 2.11 | 0.1 | 1.0x | 1 | 2.4 | 2.3 | 0.1 | 5 |
| Rust | 312/312 | 2.14 | 2.07 - 2.24 | 0.1 | 1.0x | 1 | 2.4 | 2.2 | 0.1 | 5 |
| C++ | 312/312 | 2.20 | 2.14 - 2.28 | 0.1 | 1.1x | 2 | 4.2 | 4.1 | 0.0 | 5 |
| Go | 312/312 | 2.41 | 2.36 - 2.52 | 0.1 | 1.2x | 2 | 37.7 | 4.1 | 33.6 | 5 |
| JavaScript | 312/312 | 2.72 | 2.67 - 2.94 | 0.1 | 1.3x | 52 | 68.1 | 59.4 | 8.6 | 5 |
| TypeScript | 312/312 | 2.74 | 2.67 - 2.76 | 0.1 | 1.3x | 50 | 68.4 | 59.4 | 8.9 | 5 |
| Java | 312/312 | 3.60 | 3.56 - 3.80 | 0.2 | 1.7x | 47 | 74.9 | 42.9 | 32.0 | 5 |
| C# | 312/312 | 5.54 | 4.28 - 7.90 | 0.3 | 2.7x | 38 | 36.4 | 24.1 | 12.3 | 5 |
| Python3 | 312/312 | 158.40 | 158.10 - 160.28 | 7.9 | 76.1x | 162 | 22.5 | 22.4 | 0.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
