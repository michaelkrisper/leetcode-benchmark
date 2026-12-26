# 23. Merge k Sorted Lists

`mergeKLists(lists: ListNode[]) -> ListNode`

2026-12-26 13:26 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 20 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Go | 214/214 | 10.97 | 10.97 - 10.98 | 548.5 | 1.0x | 2 | 32.8 | 4.1 | 28.7 | 5 |
| C | 214/214 | 11.19 | 11.17 - 11.22 | 559.3 | 1.0x | 1 | 6.7 | 2.3 | 4.4 | 5 |
| C++ | 214/214 | 11.27 | 11.21 - 11.31 | 563.5 | 1.0x | 2 | 7.1 | 4.1 | 3.1 | 5 |
| Java | 214/214 | 16.02 | 15.74 - 18.21 | 801.0 | 1.5x | 49 | 74.1 | 42.9 | 31.2 | 5 |
| JavaScript | 214/214 | 19.92 | 19.33 - 20.22 | 996.2 | 1.8x | 53 | 80.1 | 59.3 | 20.7 | 5 |
| Rust | 214/214 | 20.32 | 20.27 - 20.33 | 1016.2 | 1.9x | 1 | 4.9 | 2.2 | 2.7 | 5 |
| TypeScript | 214/214 | 20.57 | 20.51 - 20.67 | 1028.5 | 1.9x | 56 | 80.1 | 59.8 | 20.3 | 5 |
| C# | 214/214 | 25.37 | 25.13 - 25.80 | 1268.7 | 2.3x | 38 | 43.3 | 24.1 | 19.2 | 5 |
| Python3 | 214/214 | 156.79 | 155.99 - 160.04 | 7839.4 | 14.3x | 162 | 25.4 | 22.6 | 2.8 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
