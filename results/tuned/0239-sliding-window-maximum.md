# 239. Sliding Window Maximum

`maxSlidingWindow(nums: int[], k: int) -> int[]`

2026-12-26 14:31 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 10 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 313/313 | 0.91 | 0.90 - 0.97 | 91.2 | 1.0x | 2 | 24.0 | 4.1 | 19.9 | 5 |
| C | 313/313 | 1.01 | 0.96 - 1.07 | 100.9 | 1.1x | 1 | 9.8 | 2.3 | 7.5 | 5 |
| Rust | 313/313 | 1.34 | 1.31 - 1.39 | 134.3 | 1.5x | 1 | 6.9 | 2.3 | 4.6 | 5 |
| Go | 313/313 | 1.73 | 1.71 - 1.86 | 173.0 | 1.9x | 2 | 37.2 | 6.2 | 31.1 | 5 |
| C# | 313/313 | 1.74 | 1.64 - 2.34 | 174.4 | 1.9x | 44 | 58.1 | 25.2 | 32.9 | 5 |
| Java | 313/313 | 3.48 | 2.78 - 3.56 | 348.1 | 3.8x | 46 | 86.9 | 46.5 | 40.4 | 5 |
| JavaScript | 313/313 | 6.04 | 5.84 - 6.87 | 603.9 | 6.6x | 52 | 108.4 | 59.0 | 49.4 | 5 |
| TypeScript | 313/313 | 6.05 | 5.99 - 6.92 | 604.9 | 6.6x | 53 | 110.8 | 59.4 | 51.4 | 5 |
| Python3 | 313/313 | 121.93 | 121.61 - 124.33 | 12192.9 | 133.7x | 161 | 33.5 | 22.7 | 10.8 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
