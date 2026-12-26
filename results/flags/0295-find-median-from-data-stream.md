# 295. Find Median from Data Stream

`class MedianFinder() { addNum(num: int) -> void; findMedian() -> double }`

2026-12-25 23:50 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 5 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 211/211 | 10.37 | 2073.5 | 1.0x | 1 | 12.9 | 2.2 | 10.7 | 5 |
| C | 211/211 | 12.16 | 2431.9 | 1.2x | 1 | 18.8 | 2.3 | 16.5 | 5 |
| C++ | 211/211 | 13.22 | 2643.5 | 1.3x | 2 | 15.9 | 4.2 | 11.7 | 5 |
| C# | 211/211 | 22.70 | 4540.4 | 2.2x | 44 | 77.8 | 25.3 | 52.6 | 5 |
| Java | 211/211 | 31.39 | 6278.8 | 3.0x | 46 | 117.0 | 46.5 | 70.5 | 5 |
| TypeScript | 211/211 | 45.54 | 9108.0 | 4.4x | 60 | 192.7 | 58.8 | 133.9 | 5 |
| JavaScript | 211/211 | 45.81 | 9161.2 | 4.4x | 52 | 191.7 | 59.2 | 132.6 | 5 |
| Go | 211/211 | 53.94 | 10788.2 | 5.2x | 2 | 38.9 | 6.1 | 32.9 | 5 |
| Python3 | 211/211 | 191.53 | 38305.9 | 18.5x | 161 | 46.7 | 22.7 | 24.0 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
