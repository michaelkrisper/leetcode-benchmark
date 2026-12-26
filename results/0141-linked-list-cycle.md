# 141. Linked List Cycle

`hasCycle(head: CycleList) -> bool`

2026-12-26 14:08 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.02 cores

Bench: 200 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Go | 232/232 | 4.36 | 4.27 - 4.63 | 21.8 | 1.0x | 2 | 39.2 | 4.1 | 35.1 | 5 |
| Java | 232/232 | 5.07 | 5.01 - 5.16 | 25.3 | 1.2x | 47 | 131.7 | 42.8 | 88.9 | 5 |
| C++ | 232/232 | 7.77 | 7.69 - 7.96 | 38.8 | 1.8x | 2 | 6.8 | 4.1 | 2.7 | 5 |
| C | 232/232 | 7.84 | 7.80 - 7.86 | 39.2 | 1.8x | 1 | 3.6 | 2.3 | 1.4 | 5 |
| TypeScript | 232/232 | 9.35 | 9.31 - 9.44 | 46.7 | 2.1x | 54 | 90.7 | 59.6 | 31.1 | 5 |
| JavaScript | 232/232 | 9.39 | 9.23 - 9.45 | 47.0 | 2.2x | 54 | 90.7 | 59.6 | 31.1 | 5 |
| C# | 232/232 | 11.38 | 11.34 - 11.88 | 56.9 | 2.6x | 38 | 44.3 | 24.1 | 20.2 | 5 |
| Rust | 232/232 | 18.93 | 18.91 - 19.09 | 94.6 | 4.3x | 1 | 3.5 | 2.2 | 1.3 | 5 |
| Python3 | 232/232 | 86.02 | 85.80 - 87.38 | 430.1 | 19.7x | 161 | 41.4 | 22.6 | 18.8 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
