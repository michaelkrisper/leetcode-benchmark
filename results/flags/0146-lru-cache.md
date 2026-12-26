# 146. LRU Cache

`class LRUCache(capacity: int) { get(key: int) -> int; put(key: int, value: int) -> void }`

2026-12-26 11:00 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 2 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 208/208 | 6.52 | 3258.2 | 1.0x | 1 | 98.2 | 2.3 | 95.9 | 5 |
| Rust | 208/208 | 13.36 | 6681.5 | 2.1x | 1 | 57.5 | 2.1 | 55.5 | 5 |
| C++ | 208/208 | 13.60 | 6798.2 | 2.1x | 2 | 63.7 | 4.0 | 59.6 | 5 |
| C# | 208/208 | 19.69 | 9846.0 | 3.0x | 43 | 130.3 | 25.2 | 105.1 | 5 |
| Go | 208/208 | 23.62 | 11811.8 | 3.6x | 2 | 69.4 | 6.1 | 63.3 | 5 |
| Java | 208/208 | 31.49 | 15746.7 | 4.8x | 45 | 153.7 | 46.6 | 107.1 | 5 |
| JavaScript | 208/208 | 43.77 | 21887.3 | 6.7x | 51 | 278.9 | 59.6 | 219.2 | 5 |
| TypeScript | 208/208 | 44.12 | 22059.6 | 6.8x | 56 | 277.6 | 59.4 | 218.2 | 5 |
| Python3 | 208/208 | 211.84 | 105921.6 | 32.5x | 168 | 134.9 | 22.8 | 112.1 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
