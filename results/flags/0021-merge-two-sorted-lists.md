# 21. Merge Two Sorted Lists

`mergeTwoLists(list1: ListNode, list2: ListNode) -> ListNode`

2026-12-25 23:56 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 10000 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 212/212 | 2.69 | 0.3 | 1.0x | 1 | 2.3 | 2.3 | -0.0 | 5 |
| C++ | 212/212 | 3.14 | 0.3 | 1.2x | 2 | 4.2 | 4.2 | 0.0 | 5 |
| Go | 212/212 | 3.60 | 0.4 | 1.3x | 2 | 39.1 | 6.2 | 33.0 | 5 |
| C# | 212/212 | 4.60 | 0.5 | 1.7x | 44 | 33.4 | 25.2 | 8.1 | 5 |
| Java | 212/212 | 5.09 | 0.5 | 1.9x | 45 | 83.8 | 46.6 | 37.2 | 5 |
| JavaScript | 212/212 | 7.42 | 0.7 | 2.8x | 53 | 92.3 | 59.9 | 32.4 | 5 |
| Rust | 212/212 | 7.83 | 0.8 | 2.9x | 1 | 2.1 | 2.0 | 0.1 | 5 |
| TypeScript | 212/212 | 8.60 | 0.9 | 3.2x | 53 | 92.5 | 59.3 | 33.2 | 5 |
| Python3 | 212/212 | 41.44 | 4.1 | 15.4x | 161 | 24.2 | 22.8 | 1.4 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
