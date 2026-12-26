# 84. Largest Rectangle in Histogram

`largestRectangleArea(heights: int[]) -> int`

2026-12-25 23:45 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 10 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 317/317 | 10.44 | 1044.0 | 1.0x | 2 | 24.2 | 4.0 | 20.1 | 5 |
| C | 317/317 | 11.15 | 1115.4 | 1.1x | 1 | 8.8 | 2.3 | 6.4 | 5 |
| Go | 317/317 | 11.71 | 1170.7 | 1.1x | 2 | 36.8 | 4.2 | 32.5 | 5 |
| Rust | 317/317 | 11.87 | 1187.2 | 1.1x | 1 | 7.1 | 2.1 | 5.0 | 5 |
| Java | 317/317 | 13.78 | 1378.4 | 1.3x | 47 | 68.5 | 46.4 | 22.0 | 5 |
| C# | 317/317 | 18.08 | 1808.0 | 1.7x | 44 | 45.4 | 25.2 | 20.2 | 5 |
| TypeScript | 317/317 | 21.49 | 2149.1 | 2.1x | 55 | 73.5 | 59.4 | 14.1 | 5 |
| JavaScript | 317/317 | 22.62 | 2262.0 | 2.2x | 52 | 73.0 | 60.2 | 12.8 | 5 |
| Python3 | 317/317 | 205.15 | 20515.2 | 19.7x | 162 | 30.0 | 22.8 | 7.2 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
