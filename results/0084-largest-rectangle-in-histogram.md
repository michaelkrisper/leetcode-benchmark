# 84. Largest Rectangle in Histogram

`largestRectangleArea(heights: int[]) -> int`

2026-12-26 13:29 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 10 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 317/317 | 9.40 | 9.36 - 9.42 | 939.8 | 1.0x | 1 | 9.6 | 2.2 | 7.4 | 5 |
| C++ | 317/317 | 11.46 | 11.30 - 11.50 | 1145.9 | 1.2x | 2 | 23.1 | 4.0 | 19.0 | 5 |
| Go | 317/317 | 11.51 | 11.44 - 11.97 | 1151.0 | 1.2x | 2 | 36.7 | 6.1 | 30.6 | 5 |
| Rust | 317/317 | 12.59 | 12.57 - 12.68 | 1259.5 | 1.3x | 1 | 8.1 | 2.2 | 5.9 | 5 |
| Java | 317/317 | 15.73 | 14.57 - 16.45 | 1572.6 | 1.7x | 48 | 76.0 | 42.8 | 33.2 | 5 |
| C# | 317/317 | 16.03 | 15.97 - 17.24 | 1603.0 | 1.7x | 38 | 45.8 | 24.1 | 21.6 | 5 |
| TypeScript | 317/317 | 21.60 | 21.41 - 22.70 | 2160.4 | 2.3x | 53 | 73.2 | 60.1 | 13.1 | 5 |
| JavaScript | 317/317 | 22.70 | 21.57 - 22.80 | 2269.8 | 2.4x | 52 | 72.7 | 59.5 | 13.2 | 5 |
| Python3 | 317/317 | 289.26 | 288.21 - 290.87 | 28926.5 | 30.8x | 161 | 29.7 | 22.6 | 7.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
