# 146. LRU Cache

`class LRUCache(capacity: int) { get(key: int) -> int; put(key: int, value: int) -> void }`

2026-12-26 13:55 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.02 cores

Bench: 2 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 208/208 | 6.62 | 6.58 - 6.79 | 3310.5 | 1.0x | 1 | 98.4 | 2.3 | 96.1 | 5 |
| Rust | 208/208 | 13.66 | 13.64 - 13.84 | 6828.0 | 2.1x | 1 | 57.8 | 2.2 | 55.7 | 5 |
| C++ | 208/208 | 15.02 | 14.86 - 15.24 | 7511.8 | 2.3x | 2 | 63.3 | 4.1 | 59.2 | 5 |
| Go | 208/208 | 23.85 | 23.14 - 25.38 | 11927.4 | 3.6x | 2 | 67.4 | 6.1 | 61.3 | 5 |
| C# | 208/208 | 24.54 | 24.25 - 28.26 | 12267.6 | 3.7x | 37 | 136.6 | 24.1 | 112.6 | 5 |
| Java | 208/208 | 34.24 | 31.43 - 37.72 | 17121.2 | 5.2x | 48 | 245.1 | 42.9 | 202.2 | 5 |
| JavaScript | 208/208 | 43.30 | 42.97 - 47.18 | 21650.8 | 6.5x | 53 | 277.6 | 59.6 | 218.0 | 5 |
| TypeScript | 208/208 | 43.93 | 43.48 - 45.01 | 21963.9 | 6.6x | 53 | 279.5 | 59.8 | 219.7 | 5 |
| Python3 | 208/208 | 237.32 | 235.98 - 238.72 | 118660.9 | 35.8x | 162 | 133.7 | 22.7 | 111.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
