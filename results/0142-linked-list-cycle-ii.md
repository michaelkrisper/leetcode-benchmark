# 142. Linked List Cycle II

`detectCycle(head: CycleList) -> ListIndex`

2026-12-26 14:05 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.02 cores

Bench: 150 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Go | 232/232 | 4.22 | 4.06 - 4.32 | 28.1 | 1.0x | 2 | 38.4 | 3.9 | 34.6 | 5 |
| Java | 232/232 | 4.89 | 4.69 - 5.29 | 32.6 | 1.2x | 48 | 131.7 | 42.9 | 88.8 | 5 |
| C | 232/232 | 7.10 | 6.99 - 7.15 | 47.3 | 1.7x | 1 | 3.6 | 2.3 | 1.3 | 5 |
| C++ | 232/232 | 7.14 | 7.05 - 7.29 | 47.6 | 1.7x | 2 | 6.8 | 4.1 | 2.7 | 5 |
| TypeScript | 232/232 | 8.59 | 8.57 - 8.74 | 57.3 | 2.0x | 56 | 94.5 | 59.2 | 35.4 | 5 |
| JavaScript | 232/232 | 8.74 | 8.54 - 8.83 | 58.3 | 2.1x | 52 | 94.4 | 59.2 | 35.2 | 5 |
| C# | 232/232 | 12.96 | 12.62 - 13.34 | 86.4 | 3.1x | 38 | 47.9 | 24.1 | 23.8 | 5 |
| Rust | 232/232 | 18.72 | 18.61 - 19.00 | 124.8 | 4.4x | 1 | 3.6 | 2.2 | 1.3 | 5 |
| Python3 | 232/232 | 83.11 | 82.74 - 83.28 | 554.1 | 19.7x | 168 | 41.2 | 22.6 | 18.6 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
