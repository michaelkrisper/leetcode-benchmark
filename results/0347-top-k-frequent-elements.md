# 347. Top K Frequent Elements

`topKFrequent(nums: int[], k: int) -> int[]`

2026-12-26 13:37 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 9 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 311/311 | 15.17 | 15.07 - 15.20 | 1685.5 | 1.0x | 1 | 10.4 | 2.2 | 8.2 | 5 |
| Rust | 311/311 | 27.66 | 27.49 - 28.39 | 3073.9 | 1.8x | 1 | 7.7 | 2.2 | 5.4 | 5 |
| C# | 311/311 | 39.92 | 38.88 - 44.19 | 4435.1 | 2.6x | 38 | 60.2 | 24.1 | 36.2 | 5 |
| C++ | 311/311 | 41.76 | 41.52 - 42.07 | 4640.2 | 2.8x | 2 | 24.8 | 4.1 | 20.7 | 5 |
| Go | 311/311 | 45.72 | 42.03 - 46.86 | 5079.8 | 3.0x | 2 | 41.6 | 6.1 | 35.5 | 5 |
| Java | 311/311 | 51.80 | 49.92 - 59.45 | 5755.9 | 3.4x | 47 | 138.6 | 42.9 | 95.6 | 5 |
| JavaScript | 311/311 | 66.57 | 66.31 - 69.01 | 7396.2 | 4.4x | 51 | 124.0 | 59.6 | 64.4 | 5 |
| TypeScript | 311/311 | 66.60 | 64.73 - 68.23 | 7400.1 | 4.4x | 53 | 122.9 | 59.3 | 63.6 | 5 |
| Python3 | 311/311 | 293.38 | 290.83 - 302.36 | 32597.8 | 19.3x | 164 | 33.2 | 22.6 | 10.6 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
