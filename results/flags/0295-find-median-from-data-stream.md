# 295. Find Median from Data Stream

`class MedianFinder() { addNum(num: int) -> void; findMedian() -> double }`

2026-12-26 15:48 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 5 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 211/211 | 10.39 | 10.30 - 10.57 | 2077.3 | 1.0x | 1 | 12.9 | 2.1 | 10.8 | 5 |
| C | 211/211 | 12.60 | 12.51 - 12.63 | 2519.4 | 1.2x | 1 | 18.8 | 2.3 | 16.5 | 5 |
| C++ | 211/211 | 13.25 | 13.11 - 13.29 | 2650.9 | 1.3x | 2 | 15.9 | 4.2 | 11.7 | 5 |
| C# | 211/211 | 22.76 | 21.73 - 22.91 | 4552.0 | 2.2x | 44 | 77.8 | 25.2 | 52.6 | 5 |
| Java | 211/211 | 33.97 | 31.63 - 41.90 | 6793.9 | 3.3x | 45 | 121.4 | 46.5 | 74.9 | 5 |
| TypeScript | 211/211 | 45.62 | 40.30 - 46.90 | 9124.9 | 4.4x | 52 | 193.0 | 59.9 | 133.1 | 5 |
| JavaScript | 211/211 | 45.70 | 44.16 - 45.95 | 9140.9 | 4.4x | 52 | 190.9 | 59.0 | 131.9 | 5 |
| Go | 211/211 | 55.00 | 51.74 - 56.72 | 11000.5 | 5.3x | 2 | 39.7 | 6.2 | 33.5 | 5 |
| Python3 | 211/211 | 192.76 | 190.80 - 193.65 | 38553.0 | 18.6x | 163 | 45.8 | 22.7 | 23.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
