# 347. Top K Frequent Elements

`topKFrequent(nums: int[], k: int) -> int[]`

2026-12-25 23:49 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 9 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 311/311 | 12.88 | 1430.9 | 1.0x | 1 | 10.5 | 2.3 | 8.2 | 5 |
| Rust | 311/311 | 25.61 | 2845.5 | 2.0x | 1 | 8.4 | 2.2 | 6.3 | 5 |
| C# | 311/311 | 32.81 | 3645.1 | 2.5x | 44 | 60.3 | 25.3 | 35.0 | 5 |
| C++ | 311/311 | 42.50 | 4721.8 | 3.3x | 2 | 24.0 | 4.0 | 20.0 | 5 |
| Go | 311/311 | 43.57 | 4841.6 | 3.4x | 2 | 41.8 | 4.2 | 37.5 | 5 |
| Java | 311/311 | 48.76 | 5417.7 | 3.8x | 47 | 109.5 | 46.5 | 63.0 | 5 |
| JavaScript | 311/311 | 62.94 | 6993.5 | 4.9x | 50 | 121.4 | 59.3 | 62.1 | 5 |
| TypeScript | 311/311 | 65.12 | 7236.0 | 5.1x | 57 | 122.3 | 59.8 | 62.4 | 5 |
| Python3 | 311/311 | 277.17 | 30796.3 | 21.5x | 171 | 34.8 | 22.8 | 12.0 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
