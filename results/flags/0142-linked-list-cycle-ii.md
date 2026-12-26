# 142. Linked List Cycle II

`detectCycle(head: CycleList) -> ListIndex`

2026-12-26 16:12 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 150 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Go | 232/232 | 4.26 | 4.05 - 4.31 | 28.4 | 1.0x | 2 | 38.4 | 5.8 | 32.6 | 5 |
| Java | 232/232 | 4.98 | 4.71 - 5.00 | 33.2 | 1.2x | 46 | 100.3 | 46.4 | 53.9 | 5 |
| C++ | 232/232 | 7.05 | 7.04 - 7.09 | 47.0 | 1.7x | 2 | 6.8 | 4.2 | 2.6 | 5 |
| C | 232/232 | 7.06 | 7.03 - 7.15 | 47.1 | 1.7x | 1 | 3.7 | 2.3 | 1.4 | 5 |
| C# | 232/232 | 7.35 | 7.33 - 7.43 | 49.0 | 1.7x | 44 | 44.1 | 25.2 | 18.9 | 5 |
| TypeScript | 232/232 | 8.54 | 8.46 - 9.03 | 56.9 | 2.0x | 54 | 94.9 | 59.7 | 35.3 | 5 |
| JavaScript | 232/232 | 8.61 | 8.50 - 8.65 | 57.4 | 2.0x | 52 | 93.9 | 59.2 | 34.7 | 5 |
| Rust | 232/232 | 17.54 | 17.53 - 17.60 | 116.9 | 4.1x | 1 | 3.5 | 2.2 | 1.3 | 5 |
| Python3 | 232/232 | 39.20 | 39.05 - 39.38 | 261.4 | 9.2x | 161 | 42.3 | 22.7 | 19.6 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
