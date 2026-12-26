# 206. Reverse Linked List

`reverseList(head: ListNode) -> ListNode`

2026-12-26 14:10 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.02 cores

Bench: 500 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Go | 67/67 | 4.90 | 4.69 - 5.36 | 9.8 | 1.0x | 2 | 39.0 | 6.1 | 32.9 | 5 |
| Rust | 67/67 | 5.26 | 5.22 - 5.33 | 10.5 | 1.1x | 1 | 2.7 | 2.2 | 0.5 | 5 |
| C++ | 67/67 | 5.71 | 5.67 - 5.77 | 11.4 | 1.2x | 2 | 5.7 | 4.1 | 1.5 | 5 |
| Java | 67/67 | 6.01 | 5.89 - 6.41 | 12.0 | 1.2x | 47 | 133.2 | 42.9 | 90.3 | 5 |
| C | 67/67 | 6.12 | 6.03 - 6.13 | 12.2 | 1.2x | 1 | 2.9 | 2.3 | 0.6 | 5 |
| C# | 67/67 | 7.70 | 7.65 - 7.84 | 15.4 | 1.6x | 38 | 41.8 | 24.1 | 17.7 | 5 |
| TypeScript | 67/67 | 8.15 | 7.95 - 8.33 | 16.3 | 1.7x | 50 | 176.5 | 59.9 | 116.5 | 5 |
| JavaScript | 67/67 | 8.19 | 8.07 - 8.30 | 16.4 | 1.7x | 51 | 177.0 | 59.6 | 117.4 | 5 |
| Python3 | 67/67 | 87.59 | 87.48 - 88.17 | 175.2 | 17.9x | 161 | 23.0 | 22.5 | 0.6 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
