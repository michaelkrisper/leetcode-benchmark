# 239. Sliding Window Maximum

`maxSlidingWindow(nums: int[], k: int) -> int[]`

2026-12-26 13:34 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 10 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 313/313 | 10.12 | 10.10 - 10.13 | 1012.5 | 1.0x | 1 | 9.1 | 2.3 | 6.8 | 5 |
| C++ | 313/313 | 13.28 | 13.28 - 13.37 | 1328.3 | 1.3x | 2 | 23.9 | 4.0 | 19.9 | 5 |
| Go | 313/313 | 13.96 | 13.66 - 14.31 | 1396.1 | 1.4x | 2 | 41.6 | 6.1 | 35.5 | 5 |
| Java | 313/313 | 14.53 | 14.37 - 14.82 | 1453.4 | 1.4x | 48 | 82.8 | 43.0 | 39.8 | 5 |
| C# | 313/313 | 15.05 | 14.62 - 15.37 | 1504.8 | 1.5x | 38 | 65.9 | 24.1 | 41.8 | 5 |
| Rust | 313/313 | 17.91 | 17.91 - 18.00 | 1791.0 | 1.8x | 1 | 8.3 | 2.3 | 6.1 | 5 |
| JavaScript | 313/313 | 26.93 | 26.87 - 29.31 | 2692.9 | 2.7x | 52 | 120.6 | 60.0 | 60.6 | 5 |
| TypeScript | 313/313 | 26.93 | 26.88 - 27.15 | 2693.1 | 2.7x | 57 | 120.0 | 59.8 | 60.2 | 5 |
| Python3 | 313/313 | 328.10 | 327.71 - 340.69 | 32810.4 | 32.4x | 162 | 30.7 | 22.6 | 8.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
