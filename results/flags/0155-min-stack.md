# 155. Min Stack

`class MinStack() { push(val: int) -> void; pop() -> void; top() -> int; getMin() -> int }`

2026-12-26 16:09 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 24 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 206/206 | 6.75 | 6.72 - 6.77 | 281.3 | 1.0x | 1 | 8.0 | 2.1 | 6.0 | 5 |
| C | 206/206 | 7.07 | 7.04 - 7.10 | 294.6 | 1.0x | 1 | 11.5 | 2.3 | 9.2 | 5 |
| C++ | 206/206 | 7.30 | 7.24 - 7.31 | 304.1 | 1.1x | 2 | 10.3 | 4.1 | 6.2 | 5 |
| Go | 206/206 | 8.53 | 8.24 - 9.16 | 355.4 | 1.3x | 2 | 39.5 | 6.0 | 33.4 | 5 |
| C# | 206/206 | 12.40 | 9.42 - 12.63 | 516.7 | 1.8x | 44 | 74.3 | 25.2 | 49.1 | 5 |
| Java | 206/206 | 16.22 | 14.83 - 16.69 | 675.7 | 2.4x | 46 | 145.0 | 46.5 | 98.5 | 5 |
| JavaScript | 206/206 | 23.71 | 23.38 - 25.52 | 988.1 | 3.5x | 54 | 197.0 | 59.9 | 137.1 | 5 |
| TypeScript | 206/206 | 25.73 | 23.37 - 28.81 | 1072.1 | 3.8x | 53 | 196.3 | 59.5 | 136.8 | 5 |
| Python3 | 206/206 | 166.45 | 164.75 - 168.19 | 6935.5 | 24.7x | 162 | 35.2 | 22.7 | 12.5 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
