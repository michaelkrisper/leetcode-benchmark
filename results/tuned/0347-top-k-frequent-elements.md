# 347. Top K Frequent Elements

`topKFrequent(nums: int[], k: int) -> int[]`

2026-12-26 14:27 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 9 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 311/311 | 1.65 | 1.61 - 1.79 | 183.1 | 1.0x | 2 | 23.5 | 4.2 | 19.3 | 5 |
| C | 311/311 | 1.74 | 1.73 - 1.76 | 193.3 | 1.1x | 1 | 9.8 | 2.3 | 7.4 | 5 |
| Rust | 311/311 | 1.76 | 1.71 - 1.83 | 195.7 | 1.1x | 1 | 8.5 | 2.3 | 6.1 | 5 |
| C# | 311/311 | 1.85 | 1.81 - 1.90 | 205.7 | 1.1x | 44 | 55.8 | 25.2 | 30.7 | 5 |
| Go | 311/311 | 1.95 | 1.90 - 1.97 | 216.7 | 1.2x | 2 | 37.0 | 4.2 | 32.8 | 5 |
| JavaScript | 311/311 | 2.45 | 2.24 - 2.77 | 271.8 | 1.5x | 53 | 75.8 | 59.2 | 16.6 | 5 |
| TypeScript | 311/311 | 2.52 | 2.26 - 2.74 | 280.0 | 1.5x | 54 | 75.3 | 59.6 | 15.8 | 5 |
| Java | 311/311 | 3.36 | 3.15 - 3.67 | 373.5 | 2.0x | 46 | 69.3 | 46.4 | 22.9 | 5 |
| Python3 | 311/311 | 47.77 | 47.63 - 48.39 | 5308.0 | 29.0x | 161 | 31.4 | 22.7 | 8.7 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
