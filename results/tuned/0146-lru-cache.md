# 146. LRU Cache

`class LRUCache(capacity: int) { get(key: int) -> int; put(key: int, value: int) -> void }`

2026-12-26 14:38 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 2 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 208/208 | 3.77 | 3.76 - 3.96 | 1884.3 | 1.0x | 1 | 98.8 | 2.3 | 96.4 | 5 |
| C++ | 208/208 | 3.77 | 3.76 - 3.79 | 1885.6 | 1.0x | 2 | 64.4 | 4.0 | 60.4 | 5 |
| Rust | 208/208 | 4.10 | 4.08 - 4.12 | 2048.5 | 1.1x | 1 | 57.7 | 2.3 | 55.4 | 5 |
| Go | 208/208 | 5.25 | 5.24 - 5.29 | 2626.7 | 1.4x | 2 | 121.8 | 6.1 | 115.7 | 5 |
| Java | 208/208 | 5.40 | 5.36 - 5.53 | 2700.0 | 1.4x | 46 | 146.3 | 46.5 | 99.8 | 5 |
| C# | 208/208 | 6.09 | 6.09 - 6.21 | 3046.4 | 1.6x | 44 | 135.6 | 25.3 | 110.4 | 5 |
| JavaScript | 208/208 | 12.67 | 12.53 - 13.85 | 6334.8 | 3.4x | 54 | 268.1 | 59.8 | 208.3 | 5 |
| TypeScript | 208/208 | 13.40 | 13.17 - 16.18 | 6698.3 | 3.6x | 53 | 272.0 | 59.7 | 212.3 | 5 |
| Python3 | 208/208 | 186.05 | 185.01 - 191.82 | 93027.3 | 49.4x | 164 | 134.4 | 22.9 | 111.5 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
