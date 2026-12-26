# 295. Find Median from Data Stream

`class MedianFinder() { addNum(num: int) -> void; findMedian() -> double }`

2026-12-26 14:32 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 5 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 211/211 | 2.49 | 1.77 - 2.53 | 498.6 | 1.0x | 1 | 12.8 | 2.3 | 10.5 | 5 |
| C | 211/211 | 2.62 | 2.53 - 2.64 | 524.9 | 1.1x | 1 | 18.8 | 2.3 | 16.5 | 5 |
| C++ | 211/211 | 2.75 | 1.86 - 2.79 | 549.1 | 1.1x | 2 | 15.9 | 4.1 | 11.7 | 5 |
| Go | 211/211 | 2.94 | 2.73 - 3.22 | 588.4 | 1.2x | 2 | 41.4 | 6.1 | 35.2 | 5 |
| C# | 211/211 | 3.41 | 3.21 - 3.71 | 681.1 | 1.4x | 44 | 77.7 | 25.3 | 52.4 | 5 |
| Java | 211/211 | 5.07 | 3.53 - 7.40 | 1014.1 | 2.0x | 46 | 118.6 | 46.4 | 72.2 | 5 |
| JavaScript | 211/211 | 11.05 | 10.22 - 11.45 | 2209.0 | 4.4x | 53 | 225.3 | 59.8 | 165.5 | 5 |
| TypeScript | 211/211 | 11.40 | 10.56 - 12.36 | 2279.2 | 4.6x | 52 | 225.1 | 60.0 | 165.1 | 5 |
| Python3 | 211/211 | 170.07 | 167.93 - 174.89 | 34013.3 | 68.2x | 164 | 48.0 | 22.9 | 25.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
