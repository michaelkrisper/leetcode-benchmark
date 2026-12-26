# 239. Sliding Window Maximum

`maxSlidingWindow(nums: int[], k: int) -> int[]`

2026-12-26 15:42 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 10 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 313/313 | 10.16 | 10.15 - 10.18 | 1016.4 | 1.0x | 1 | 9.2 | 2.2 | 7.0 | 5 |
| C++ | 313/313 | 13.29 | 13.24 - 13.50 | 1329.4 | 1.3x | 2 | 23.7 | 4.2 | 19.6 | 5 |
| Java | 313/313 | 13.38 | 12.89 - 13.68 | 1337.9 | 1.3x | 46 | 82.5 | 46.3 | 36.2 | 5 |
| Go | 313/313 | 14.13 | 13.61 - 14.51 | 1413.1 | 1.4x | 2 | 41.6 | 6.2 | 35.4 | 5 |
| C# | 313/313 | 14.95 | 14.85 - 15.25 | 1494.7 | 1.5x | 44 | 59.4 | 25.2 | 34.2 | 5 |
| Rust | 313/313 | 15.53 | 15.46 - 15.57 | 1553.5 | 1.5x | 1 | 8.1 | 2.1 | 6.0 | 5 |
| JavaScript | 313/313 | 28.03 | 27.13 - 29.13 | 2802.5 | 2.8x | 55 | 121.4 | 59.6 | 61.8 | 5 |
| TypeScript | 313/313 | 28.11 | 26.92 - 28.39 | 2811.0 | 2.8x | 55 | 120.9 | 59.4 | 61.5 | 5 |
| Python3 | 313/313 | 259.42 | 258.87 - 260.81 | 25942.1 | 25.5x | 162 | 32.2 | 22.7 | 9.5 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
