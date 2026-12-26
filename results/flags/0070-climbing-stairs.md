# 70. Climbing Stairs

`climbStairs(n: int) -> int`

2026-12-26 15:32 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 50000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 47/47 | 0.14 | 0.05 - 0.34 | 0.0 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| Rust | 47/47 | 0.28 | 0.19 - 0.39 | 0.0 | 2.0x | 1 | 2.1 | 2.1 | -0.0 | 5 |
| C++ | 47/47 | 0.51 | 0.30 - 0.55 | 0.0 | 3.7x | 2 | 4.1 | 4.1 | -0.0 | 5 |
| Go | 47/47 | 1.36 | 1.30 - 1.44 | 0.0 | 9.8x | 2 | 14.6 | 6.2 | 8.4 | 5 |
| C# | 47/47 | 2.64 | 2.60 - 2.79 | 0.1 | 18.9x | 44 | 32.8 | 25.3 | 7.6 | 5 |
| JavaScript | 47/47 | 2.83 | 2.74 - 3.09 | 0.1 | 20.3x | 52 | 71.0 | 60.0 | 11.0 | 5 |
| TypeScript | 47/47 | 3.21 | 2.64 - 3.44 | 0.1 | 23.1x | 56 | 70.9 | 59.6 | 11.3 | 5 |
| Java | 47/47 | 3.90 | 1.52 - 4.07 | 0.1 | 28.0x | 45 | 63.4 | 46.5 | 16.9 | 5 |
| Python3 | 47/47 | 60.90 | 59.54 - 73.28 | 1.2 | 437.0x | 165 | 23.9 | 22.7 | 1.2 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
