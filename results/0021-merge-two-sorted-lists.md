# 21. Merge Two Sorted Lists

`mergeTwoLists(list1: ListNode, list2: ListNode) -> ListNode`

2026-12-26 13:44 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 10000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 212/212 | 1.52 | 1.51 - 1.66 | 0.2 | 1.0x | 1 | 2.2 | 2.3 | -0.1 | 5 |
| Go | 212/212 | 3.76 | 3.64 - 3.97 | 0.4 | 2.5x | 2 | 39.0 | 4.1 | 34.9 | 5 |
| C++ | 212/212 | 3.88 | 3.80 - 4.01 | 0.4 | 2.5x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| Java | 212/212 | 5.31 | 5.02 - 5.46 | 0.5 | 3.5x | 48 | 99.1 | 42.9 | 56.3 | 5 |
| C# | 212/212 | 7.33 | 7.25 - 7.54 | 0.7 | 4.8x | 38 | 36.9 | 24.1 | 12.8 | 5 |
| JavaScript | 212/212 | 7.63 | 7.39 - 7.79 | 0.8 | 5.0x | 49 | 91.8 | 59.5 | 32.3 | 5 |
| TypeScript | 212/212 | 7.94 | 7.68 - 8.92 | 0.8 | 5.2x | 52 | 91.5 | 59.7 | 31.9 | 5 |
| Rust | 212/212 | 9.42 | 9.39 - 9.46 | 0.9 | 6.2x | 1 | 2.2 | 2.3 | -0.1 | 5 |
| Python3 | 212/212 | 75.06 | 74.21 - 75.39 | 7.5 | 49.3x | 163 | 22.6 | 22.6 | 0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
