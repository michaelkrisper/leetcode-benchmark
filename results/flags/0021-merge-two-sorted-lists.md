# 21. Merge Two Sorted Lists

`mergeTwoLists(list1: ListNode, list2: ListNode) -> ListNode`

2026-12-26 15:51 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 10000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 212/212 | 2.63 | 2.56 - 2.75 | 0.3 | 1.0x | 1 | 2.3 | 2.3 | -0.0 | 5 |
| C++ | 212/212 | 3.07 | 2.99 - 3.20 | 0.3 | 1.2x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| Go | 212/212 | 3.76 | 3.52 - 3.83 | 0.4 | 1.4x | 2 | 39.0 | 6.2 | 32.9 | 5 |
| C# | 212/212 | 4.54 | 4.15 - 5.17 | 0.5 | 1.7x | 44 | 33.2 | 25.3 | 8.0 | 5 |
| Java | 212/212 | 4.89 | 4.61 - 5.58 | 0.5 | 1.9x | 47 | 81.9 | 46.5 | 35.4 | 5 |
| JavaScript | 212/212 | 7.41 | 7.20 - 7.89 | 0.7 | 2.8x | 52 | 91.7 | 60.0 | 31.7 | 5 |
| Rust | 212/212 | 7.85 | 7.79 - 7.85 | 0.8 | 3.0x | 1 | 2.1 | 2.1 | -0.1 | 5 |
| TypeScript | 212/212 | 8.76 | 7.86 - 9.64 | 0.9 | 3.3x | 49 | 91.3 | 59.9 | 31.4 | 5 |
| Python3 | 212/212 | 41.59 | 41.26 - 42.82 | 4.2 | 15.8x | 164 | 23.9 | 22.7 | 1.2 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
