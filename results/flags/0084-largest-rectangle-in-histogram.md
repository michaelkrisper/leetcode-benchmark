# 84. Largest Rectangle in Histogram

`largestRectangleArea(heights: int[]) -> int`

2026-12-26 15:37 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 10 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 317/317 | 10.37 | 10.16 - 10.58 | 1037.4 | 1.0x | 2 | 22.6 | 4.1 | 18.5 | 5 |
| C | 317/317 | 11.19 | 11.13 - 11.22 | 1118.8 | 1.1x | 1 | 9.1 | 2.3 | 6.9 | 5 |
| Go | 317/317 | 11.58 | 11.45 - 11.82 | 1157.6 | 1.1x | 2 | 36.7 | 4.2 | 32.6 | 5 |
| Rust | 317/317 | 11.91 | 11.86 - 11.96 | 1190.5 | 1.1x | 1 | 7.1 | 2.1 | 5.0 | 5 |
| Java | 317/317 | 14.07 | 13.22 - 17.21 | 1406.8 | 1.4x | 45 | 70.0 | 46.5 | 23.6 | 5 |
| C# | 317/317 | 18.02 | 17.96 - 18.08 | 1801.7 | 1.7x | 44 | 45.5 | 25.2 | 20.2 | 5 |
| TypeScript | 317/317 | 21.47 | 21.46 - 22.80 | 2147.5 | 2.1x | 51 | 72.8 | 60.0 | 12.9 | 5 |
| JavaScript | 317/317 | 21.72 | 21.53 - 22.78 | 2172.0 | 2.1x | 54 | 73.4 | 59.9 | 13.5 | 5 |
| Python3 | 317/317 | 205.57 | 204.20 - 207.05 | 20556.8 | 19.8x | 161 | 30.8 | 22.7 | 8.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
