# 155. Min Stack

`class MinStack() { push(val: int) -> void; pop() -> void; top() -> int; getMin() -> int }`

2026-12-26 11:03 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.02 cores

Bench: 24 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 206/206 | 6.77 | 282.0 | 1.0x | 1 | 7.9 | 2.1 | 5.8 | 5 |
| C | 206/206 | 7.02 | 292.6 | 1.0x | 1 | 11.5 | 2.3 | 9.3 | 5 |
| C++ | 206/206 | 7.26 | 302.4 | 1.1x | 2 | 10.3 | 4.0 | 6.3 | 5 |
| Go | 206/206 | 8.38 | 349.1 | 1.2x | 3 | 39.6 | 6.1 | 33.4 | 5 |
| C# | 206/206 | 9.58 | 399.0 | 1.4x | 44 | 74.3 | 25.3 | 49.1 | 5 |
| Java | 206/206 | 15.20 | 633.4 | 2.2x | 44 | 145.4 | 46.5 | 98.9 | 5 |
| TypeScript | 206/206 | 24.27 | 1011.3 | 3.6x | 58 | 198.6 | 59.1 | 139.5 | 5 |
| JavaScript | 206/206 | 24.58 | 1024.3 | 3.6x | 50 | 197.3 | 59.7 | 137.5 | 5 |
| Python3 | 206/206 | 167.93 | 6997.1 | 24.8x | 168 | 35.1 | 22.7 | 12.4 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
