# 141. Linked List Cycle

`hasCycle(head: CycleList) -> bool`

2026-12-26 16:16 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 200 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Go | 232/232 | 4.42 | 4.40 - 4.46 | 22.1 | 1.0x | 2 | 39.2 | 6.2 | 33.0 | 5 |
| Java | 232/232 | 4.97 | 4.94 - 5.57 | 24.9 | 1.1x | 45 | 87.0 | 46.5 | 40.4 | 5 |
| C++ | 232/232 | 7.76 | 7.70 - 7.81 | 38.8 | 1.8x | 2 | 6.8 | 4.0 | 2.8 | 5 |
| C | 232/232 | 7.77 | 7.68 - 7.80 | 38.8 | 1.8x | 1 | 3.6 | 2.2 | 1.4 | 5 |
| C# | 232/232 | 8.15 | 8.14 - 8.17 | 40.8 | 1.8x | 44 | 43.1 | 25.2 | 17.9 | 5 |
| TypeScript | 232/232 | 9.28 | 9.22 - 9.41 | 46.4 | 2.1x | 54 | 90.8 | 59.6 | 31.2 | 5 |
| JavaScript | 232/232 | 9.43 | 9.30 - 9.46 | 47.1 | 2.1x | 60 | 91.2 | 59.3 | 31.9 | 5 |
| Rust | 232/232 | 17.58 | 17.57 - 17.66 | 87.9 | 4.0x | 1 | 3.3 | 2.1 | 1.2 | 5 |
| Python3 | 232/232 | 42.39 | 42.32 - 42.50 | 212.0 | 9.6x | 164 | 42.4 | 22.8 | 19.6 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
