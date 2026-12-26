# 234. Palindrome Linked List

`isPalindrome(head: ListNode) -> bool`

2026-12-26 13:53 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.02 cores

Bench: 15 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Go | 315/315 | 5.55 | 5.28 - 5.75 | 370.2 | 1.0x | 2 | 39.2 | 4.1 | 35.1 | 5 |
| Java | 315/315 | 7.09 | 6.85 - 7.31 | 472.9 | 1.3x | 48 | 126.4 | 42.9 | 83.5 | 5 |
| C++ | 315/315 | 11.43 | 11.03 - 11.49 | 761.9 | 2.1x | 2 | 30.5 | 4.1 | 26.4 | 5 |
| C | 315/315 | 12.05 | 11.90 - 12.71 | 803.2 | 2.2x | 1 | 14.6 | 2.3 | 12.4 | 5 |
| TypeScript | 315/315 | 15.85 | 15.68 - 15.99 | 1056.6 | 2.9x | 55 | 151.4 | 59.7 | 91.7 | 5 |
| JavaScript | 315/315 | 16.14 | 15.77 - 16.56 | 1075.8 | 2.9x | 54 | 152.8 | 59.0 | 93.8 | 5 |
| C# | 315/315 | 18.10 | 17.37 - 18.44 | 1206.8 | 3.3x | 38 | 61.0 | 24.1 | 36.9 | 5 |
| Rust | 315/315 | 62.31 | 61.90 - 62.81 | 4153.8 | 11.2x | 1 | 11.4 | 2.2 | 9.1 | 5 |
| Python3 | 315/315 | 131.17 | 130.96 - 133.24 | 8744.9 | 23.6x | 161 | 40.7 | 22.6 | 18.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
