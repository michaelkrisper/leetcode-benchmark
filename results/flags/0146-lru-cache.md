# 146. LRU Cache

`class LRUCache(capacity: int) { get(key: int) -> int; put(key: int, value: int) -> void }`

2026-12-26 16:02 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 2 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 208/208 | 6.48 | 6.44 - 6.67 | 3242.4 | 1.0x | 1 | 99.0 | 2.3 | 96.7 | 5 |
| Rust | 208/208 | 13.53 | 13.32 - 13.57 | 6762.9 | 2.1x | 1 | 57.8 | 2.2 | 55.6 | 5 |
| C++ | 208/208 | 13.89 | 13.64 - 14.08 | 6946.9 | 2.1x | 2 | 64.2 | 4.0 | 60.1 | 5 |
| C# | 208/208 | 19.71 | 19.48 - 20.11 | 9856.3 | 3.0x | 43 | 130.3 | 25.2 | 105.1 | 5 |
| Go | 208/208 | 22.21 | 22.09 - 24.30 | 11107.1 | 3.4x | 2 | 117.5 | 6.1 | 111.4 | 5 |
| Java | 208/208 | 29.22 | 23.90 - 43.69 | 14611.5 | 4.5x | 46 | 158.9 | 46.4 | 112.6 | 5 |
| TypeScript | 208/208 | 44.81 | 40.92 - 46.90 | 22405.4 | 6.9x | 52 | 277.0 | 59.6 | 217.3 | 5 |
| JavaScript | 208/208 | 45.85 | 43.16 - 47.35 | 22922.8 | 7.1x | 54 | 277.6 | 59.9 | 217.7 | 5 |
| Python3 | 208/208 | 210.96 | 208.95 - 218.12 | 105479.5 | 32.5x | 163 | 134.9 | 22.9 | 112.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
