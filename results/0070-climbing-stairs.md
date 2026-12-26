# 70. Climbing Stairs

`climbStairs(n: int) -> int`

2026-12-26 13:22 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 50000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 47/47 | 0.27 | 0.23 - 0.28 | 0.0 | 1.0x | 1 | 2.3 | 2.2 | 0.1 | 5 |
| C++ | 47/47 | 0.56 | 0.21 - 0.56 | 0.0 | 2.1x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| C | 47/47 | 1.11 | 0.98 - 1.29 | 0.0 | 4.1x | 1 | 2.3 | 2.2 | 0.1 | 5 |
| Go | 47/47 | 1.19 | 1.08 - 1.37 | 0.0 | 4.4x | 2 | 14.5 | 6.1 | 8.4 | 5 |
| JavaScript | 47/47 | 2.73 | 2.66 - 3.09 | 0.1 | 10.1x | 50 | 70.7 | 59.6 | 11.1 | 5 |
| TypeScript | 47/47 | 2.94 | 2.70 - 3.38 | 0.1 | 10.9x | 61 | 71.3 | 59.3 | 12.0 | 5 |
| Java | 47/47 | 3.88 | 1.70 - 4.65 | 0.1 | 14.4x | 48 | 62.3 | 42.9 | 19.4 | 5 |
| C# | 47/47 | 6.05 | 6.02 - 6.07 | 0.1 | 22.5x | 38 | 32.2 | 24.1 | 8.0 | 5 |
| Python3 | 47/47 | 73.41 | 72.47 - 74.27 | 1.5 | 273.0x | 163 | 22.5 | 22.5 | 0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
