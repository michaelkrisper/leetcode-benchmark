# 70. Climbing Stairs

`climbStairs(n: int) -> int`

2026-12-25 23:42 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 50000 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 47/47 | 0.25 | 0.0 | 1.0x | 1 | 2.2 | 2.2 | -0.0 | 5 |
| Rust | 47/47 | 0.30 | 0.0 | 1.2x | 1 | 2.1 | 2.1 | 0.1 | 5 |
| C++ | 47/47 | 0.55 | 0.0 | 2.2x | 2 | 4.0 | 4.2 | -0.2 | 1 |
| Go | 47/47 | 1.30 | 0.0 | 5.1x | 18 | 14.6 | 6.1 | 8.5 | 1 |
| Java | 47/47 | 2.15 | 0.0 | 8.4x | 55 | 62.0 | 46.2 | 15.8 | 1 |
| C# | 47/47 | 2.70 | 0.1 | 10.6x | 43 | 32.8 | 25.2 | 7.5 | 1 |
| JavaScript | 47/47 | 3.14 | 0.1 | 12.3x | 56 | 70.4 | 59.5 | 10.9 | 1 |
| TypeScript | 47/47 | 3.43 | 0.1 | 13.4x | 56 | 70.1 | 59.1 | 11.0 | 1 |
| Python3 | 47/47 | 61.18 | 1.2 | 240.2x | 168 | 23.8 | 22.6 | 1.2 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
