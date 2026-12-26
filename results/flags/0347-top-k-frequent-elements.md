# 347. Top K Frequent Elements

`topKFrequent(nums: int[], k: int) -> int[]`

2026-12-26 15:44 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 9 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 311/311 | 12.39 | 12.34 - 12.99 | 1376.9 | 1.0x | 1 | 10.3 | 2.3 | 8.0 | 5 |
| Rust | 311/311 | 25.69 | 25.45 - 25.84 | 2854.1 | 2.1x | 1 | 7.6 | 2.1 | 5.5 | 5 |
| C# | 311/311 | 32.39 | 31.28 - 33.06 | 3598.8 | 2.6x | 44 | 53.8 | 25.3 | 28.6 | 5 |
| C++ | 311/311 | 41.69 | 41.05 - 42.00 | 4632.2 | 3.4x | 2 | 24.3 | 4.0 | 20.3 | 5 |
| Go | 311/311 | 43.63 | 39.79 - 44.26 | 4847.8 | 3.5x | 2 | 41.7 | 6.3 | 35.5 | 5 |
| Java | 311/311 | 48.52 | 46.86 - 51.64 | 5391.6 | 3.9x | 46 | 112.6 | 46.5 | 66.1 | 5 |
| JavaScript | 311/311 | 63.75 | 60.81 - 66.07 | 7083.4 | 5.1x | 51 | 120.9 | 59.3 | 61.7 | 5 |
| TypeScript | 311/311 | 66.72 | 63.15 - 67.66 | 7413.1 | 5.4x | 51 | 119.7 | 60.2 | 59.6 | 5 |
| Python3 | 311/311 | 283.24 | 280.27 - 286.37 | 31471.4 | 22.9x | 161 | 34.3 | 22.7 | 11.6 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
