# 234. Palindrome Linked List

`isPalindrome(head: ListNode) -> bool`

2026-12-26 15:55 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 15 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Go | 315/315 | 5.64 | 5.56 - 6.48 | 375.9 | 1.0x | 2 | 41.0 | 4.2 | 36.8 | 5 |
| Java | 315/315 | 6.40 | 6.28 - 7.07 | 426.9 | 1.1x | 46 | 90.6 | 46.6 | 44.0 | 5 |
| C# | 315/315 | 11.01 | 10.82 - 11.32 | 734.1 | 2.0x | 44 | 53.9 | 25.3 | 28.7 | 5 |
| C++ | 315/315 | 11.32 | 11.12 - 11.45 | 754.7 | 2.0x | 2 | 31.1 | 4.1 | 27.0 | 5 |
| C | 315/315 | 11.69 | 11.51 - 11.96 | 779.2 | 2.1x | 1 | 14.8 | 2.3 | 12.5 | 5 |
| TypeScript | 315/315 | 15.72 | 15.62 - 16.22 | 1047.8 | 2.8x | 52 | 151.4 | 60.0 | 91.4 | 5 |
| JavaScript | 315/315 | 16.23 | 16.05 - 16.86 | 1081.9 | 2.9x | 53 | 152.6 | 59.7 | 93.0 | 5 |
| Rust | 315/315 | 58.14 | 58.02 - 58.35 | 3876.1 | 10.3x | 1 | 10.2 | 2.0 | 8.1 | 5 |
| Python3 | 315/315 | 79.68 | 79.03 - 80.04 | 5311.7 | 14.1x | 161 | 41.7 | 22.7 | 19.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
