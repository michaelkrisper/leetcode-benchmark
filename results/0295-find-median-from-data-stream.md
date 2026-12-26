# 295. Find Median from Data Stream

`class MedianFinder() { addNum(num: int) -> void; findMedian() -> double }`

2026-12-26 13:40 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 5 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 211/211 | 10.31 | 10.31 - 10.42 | 2062.6 | 1.0x | 1 | 13.0 | 2.3 | 10.8 | 5 |
| C++ | 211/211 | 13.32 | 13.26 - 13.79 | 2664.3 | 1.3x | 2 | 15.9 | 4.0 | 11.8 | 5 |
| C | 211/211 | 14.72 | 14.45 - 14.80 | 2944.4 | 1.4x | 1 | 18.8 | 2.3 | 16.5 | 5 |
| C# | 211/211 | 27.01 | 22.73 - 29.41 | 5402.3 | 2.6x | 38 | 84.5 | 24.1 | 60.4 | 5 |
| TypeScript | 211/211 | 45.21 | 39.71 - 46.36 | 9042.3 | 4.4x | 54 | 191.9 | 59.5 | 132.3 | 5 |
| JavaScript | 211/211 | 45.54 | 42.49 - 46.09 | 9108.3 | 4.4x | 54 | 191.9 | 59.3 | 132.6 | 5 |
| Java | 211/211 | 48.72 | 36.70 - 51.39 | 9744.0 | 4.7x | 47 | 150.6 | 42.8 | 107.8 | 5 |
| Go | 211/211 | 53.50 | 52.57 - 55.26 | 10700.3 | 5.2x | 2 | 37.8 | 4.3 | 33.5 | 5 |
| Python3 | 211/211 | 198.89 | 198.14 - 201.58 | 39778.4 | 19.3x | 164 | 45.5 | 22.6 | 22.9 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
