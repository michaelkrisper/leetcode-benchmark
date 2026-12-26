# 206. Reverse Linked List

`reverseList(head: ListNode) -> ListNode`

2026-12-26 16:17 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 500 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Go | 67/67 | 4.88 | 4.63 - 5.32 | 9.8 | 1.0x | 2 | 39.2 | 6.2 | 33.0 | 5 |
| Rust | 67/67 | 5.30 | 5.28 - 5.33 | 10.6 | 1.1x | 1 | 2.6 | 2.1 | 0.5 | 5 |
| C++ | 67/67 | 5.69 | 5.62 - 5.78 | 11.4 | 1.2x | 2 | 5.7 | 4.0 | 1.6 | 5 |
| C | 67/67 | 5.82 | 5.78 - 5.98 | 11.6 | 1.2x | 1 | 2.9 | 2.2 | 0.7 | 5 |
| Java | 67/67 | 6.08 | 5.87 - 6.16 | 12.2 | 1.2x | 45 | 93.7 | 46.4 | 47.3 | 5 |
| C# | 67/67 | 6.57 | 6.52 - 6.57 | 13.1 | 1.3x | 44 | 39.6 | 25.3 | 14.4 | 5 |
| TypeScript | 67/67 | 8.13 | 8.02 - 8.41 | 16.3 | 1.7x | 51 | 175.9 | 59.5 | 116.4 | 5 |
| JavaScript | 67/67 | 8.22 | 8.06 - 8.37 | 16.4 | 1.7x | 55 | 176.3 | 59.1 | 117.2 | 5 |
| Python3 | 67/67 | 42.44 | 42.29 - 42.97 | 84.9 | 8.7x | 162 | 24.2 | 22.7 | 1.5 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
