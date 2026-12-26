# 239. Sliding Window Maximum

`maxSlidingWindow(nums: int[], k: int) -> int[]`

2026-12-25 23:47 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 10 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 313/313 | 10.15 | 1015.4 | 1.0x | 1 | 9.1 | 2.3 | 6.8 | 5 |
| C++ | 313/313 | 13.26 | 1326.2 | 1.3x | 2 | 24.3 | 4.2 | 20.1 | 5 |
| Java | 313/313 | 13.87 | 1386.8 | 1.4x | 45 | 83.4 | 46.5 | 36.9 | 5 |
| Go | 313/313 | 13.93 | 1393.4 | 1.4x | 2 | 41.5 | 6.2 | 35.4 | 5 |
| C# | 313/313 | 14.95 | 1494.6 | 1.5x | 44 | 59.5 | 25.2 | 34.3 | 5 |
| Rust | 313/313 | 15.53 | 1552.7 | 1.5x | 1 | 8.3 | 2.1 | 6.3 | 5 |
| TypeScript | 313/313 | 26.91 | 2690.7 | 2.6x | 49 | 120.9 | 59.3 | 61.6 | 5 |
| JavaScript | 313/313 | 26.94 | 2694.3 | 2.7x | 51 | 121.7 | 59.0 | 62.7 | 5 |
| Python3 | 313/313 | 257.85 | 25785.0 | 25.4x | 161 | 32.2 | 22.7 | 9.4 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
