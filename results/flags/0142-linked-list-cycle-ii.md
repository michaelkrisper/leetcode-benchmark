# 142. Linked List Cycle II

`detectCycle(head: CycleList) -> ListIndex`

2026-12-26 11:14 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 150 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| Go | 232/232 | 4.17 | 27.8 | 1.0x | 2 | 38.4 | 5.8 | 32.6 | 5 |
| Java | 232/232 | 4.99 | 33.3 | 1.2x | 47 | 92.4 | 46.4 | 46.0 | 5 |
| C | 232/232 | 7.11 | 47.4 | 1.7x | 1 | 3.7 | 2.3 | 1.4 | 5 |
| C++ | 232/232 | 7.19 | 47.9 | 1.7x | 2 | 6.8 | 4.1 | 2.7 | 5 |
| C# | 232/232 | 7.35 | 49.0 | 1.8x | 44 | 44.1 | 25.3 | 18.9 | 5 |
| JavaScript | 232/232 | 8.54 | 56.9 | 2.0x | 52 | 93.7 | 59.5 | 34.1 | 5 |
| TypeScript | 232/232 | 8.60 | 57.3 | 2.1x | 51 | 94.6 | 60.1 | 34.6 | 5 |
| Rust | 232/232 | 17.55 | 117.0 | 4.2x | 1 | 3.4 | 2.1 | 1.4 | 5 |
| Python3 | 232/232 | 39.13 | 260.8 | 9.4x | 162 | 42.4 | 22.7 | 19.7 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
