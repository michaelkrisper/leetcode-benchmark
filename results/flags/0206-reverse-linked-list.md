# 206. Reverse Linked List

`reverseList(head: ListNode) -> ListNode`

2026-12-26 11:16 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 500 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| Go | 67/67 | 4.70 | 9.4 | 1.0x | 2 | 39.2 | 6.2 | 33.1 | 5 |
| Rust | 67/67 | 5.33 | 10.7 | 1.1x | 1 | 2.6 | 2.1 | 0.4 | 5 |
| C++ | 67/67 | 5.67 | 11.3 | 1.2x | 2 | 5.7 | 4.0 | 1.6 | 5 |
| C | 67/67 | 5.89 | 11.8 | 1.3x | 1 | 3.0 | 2.3 | 0.7 | 5 |
| Java | 67/67 | 6.31 | 12.6 | 1.3x | 45 | 87.7 | 46.4 | 41.2 | 5 |
| C# | 67/67 | 7.29 | 14.6 | 1.5x | 44 | 39.6 | 25.2 | 14.4 | 5 |
| TypeScript | 67/67 | 8.12 | 16.2 | 1.7x | 59 | 176.3 | 59.9 | 116.4 | 5 |
| JavaScript | 67/67 | 8.29 | 16.6 | 1.8x | 49 | 176.2 | 59.5 | 116.7 | 5 |
| Python3 | 67/67 | 42.56 | 85.1 | 9.1x | 162 | 24.2 | 22.7 | 1.5 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
