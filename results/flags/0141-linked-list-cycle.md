# 141. Linked List Cycle

`hasCycle(head: CycleList) -> bool`

2026-12-26 11:15 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 200 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| Go | 232/232 | 4.38 | 21.9 | 1.0x | 2 | 39.3 | 4.2 | 35.2 | 5 |
| Java | 232/232 | 5.04 | 25.2 | 1.2x | 46 | 88.7 | 46.4 | 42.3 | 5 |
| C | 232/232 | 7.77 | 38.8 | 1.8x | 1 | 3.7 | 2.2 | 1.5 | 5 |
| C++ | 232/232 | 7.77 | 38.9 | 1.8x | 2 | 6.8 | 4.0 | 2.8 | 5 |
| C# | 232/232 | 8.14 | 40.7 | 1.9x | 44 | 43.1 | 25.3 | 17.8 | 5 |
| TypeScript | 232/232 | 9.26 | 46.3 | 2.1x | 58 | 90.8 | 59.4 | 31.4 | 5 |
| JavaScript | 232/232 | 9.34 | 46.7 | 2.1x | 54 | 90.7 | 59.5 | 31.2 | 5 |
| Rust | 232/232 | 17.58 | 87.9 | 4.0x | 1 | 3.4 | 2.1 | 1.3 | 5 |
| Python3 | 232/232 | 42.44 | 212.2 | 9.7x | 161 | 42.4 | 22.8 | 19.6 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
