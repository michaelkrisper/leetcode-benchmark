# 234. Palindrome Linked List

`isPalindrome(head: ListNode) -> bool`

2026-12-25 23:55 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 15 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| Go | 315/315 | 5.71 | 380.7 | 1.0x | 2 | 39.4 | 6.2 | 33.2 | 5 |
| Java | 315/315 | 6.80 | 453.2 | 1.2x | 46 | 90.4 | 46.5 | 43.9 | 5 |
| C# | 315/315 | 11.12 | 741.2 | 1.9x | 44 | 54.0 | 25.3 | 28.7 | 5 |
| C++ | 315/315 | 11.36 | 757.0 | 2.0x | 2 | 29.8 | 4.0 | 25.8 | 5 |
| C | 315/315 | 11.94 | 796.0 | 2.1x | 1 | 14.2 | 2.3 | 11.9 | 5 |
| TypeScript | 315/315 | 15.86 | 1057.6 | 2.8x | 64 | 151.0 | 59.9 | 91.1 | 5 |
| JavaScript | 315/315 | 16.23 | 1082.2 | 2.8x | 52 | 152.2 | 59.3 | 92.9 | 5 |
| Rust | 315/315 | 57.89 | 3859.0 | 10.1x | 1 | 10.1 | 2.0 | 8.1 | 1 |
| Python3 | 315/315 | 79.88 | 5325.5 | 14.0x | 162 | 41.6 | 22.8 | 18.8 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
