# 23. Merge k Sorted Lists

`mergeKLists(lists: ListNode[]) -> ListNode`

2026-12-25 23:48 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 20 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| Go | 214/214 | 10.97 | 548.7 | 1.0x | 2 | 33.0 | 4.2 | 28.8 | 5 |
| C | 214/214 | 11.11 | 555.5 | 1.0x | 1 | 6.6 | 2.3 | 4.3 | 5 |
| C++ | 214/214 | 11.28 | 564.2 | 1.0x | 2 | 7.2 | 4.0 | 3.1 | 5 |
| Java | 214/214 | 14.96 | 748.2 | 1.4x | 45 | 61.1 | 46.5 | 14.6 | 5 |
| C# | 214/214 | 16.90 | 844.9 | 1.5x | 44 | 42.9 | 25.3 | 17.6 | 5 |
| Rust | 214/214 | 17.53 | 876.5 | 1.6x | 1 | 4.5 | 2.0 | 2.5 | 5 |
| JavaScript | 214/214 | 19.95 | 997.3 | 1.8x | 51 | 79.2 | 59.8 | 19.4 | 5 |
| TypeScript | 214/214 | 20.59 | 1029.5 | 1.9x | 55 | 79.7 | 59.7 | 20.0 | 5 |
| Python3 | 214/214 | 91.65 | 4582.5 | 8.4x | 162 | 26.6 | 22.8 | 3.9 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
