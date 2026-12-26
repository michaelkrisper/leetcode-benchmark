# 155. Min Stack

`class MinStack() { push(val: int) -> void; pop() -> void; top() -> int; getMin() -> int }`

2026-12-26 14:01 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.02 cores

Bench: 24 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 206/206 | 6.35 | 6.31 - 6.55 | 264.5 | 1.0x | 1 | 11.5 | 2.3 | 9.3 | 5 |
| Rust | 206/206 | 6.87 | 6.86 - 6.95 | 286.2 | 1.1x | 1 | 8.1 | 2.2 | 5.9 | 5 |
| C++ | 206/206 | 7.89 | 7.84 - 7.92 | 328.9 | 1.2x | 2 | 10.3 | 4.2 | 6.1 | 5 |
| Go | 206/206 | 8.71 | 7.98 - 9.39 | 363.0 | 1.4x | 2 | 37.6 | 4.1 | 33.5 | 5 |
| C# | 206/206 | 13.46 | 12.97 - 14.77 | 561.0 | 2.1x | 38 | 68.3 | 24.1 | 44.2 | 5 |
| Java | 206/206 | 16.97 | 14.85 - 18.87 | 707.2 | 2.7x | 48 | 291.3 | 42.9 | 248.4 | 5 |
| JavaScript | 206/206 | 23.74 | 22.97 - 29.83 | 989.0 | 3.7x | 53 | 196.6 | 59.1 | 137.5 | 5 |
| TypeScript | 206/206 | 24.77 | 23.41 - 25.41 | 1032.2 | 3.9x | 55 | 198.8 | 59.6 | 139.2 | 5 |
| Python3 | 206/206 | 183.24 | 182.37 - 185.55 | 7634.9 | 28.9x | 165 | 33.4 | 22.6 | 10.8 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
