# 234. Palindrome Linked List

`isPalindrome(head: ListNode) -> bool`

2026-12-26 14:39 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 15 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 315/315 | 0.21 | 0.19 - 0.21 | 13.7 | 1.0x | 2 | 26.7 | 4.2 | 22.6 | 5 |
| C# | 315/315 | 0.29 | 0.29 - 0.31 | 19.3 | 1.4x | 44 | 54.3 | 25.2 | 29.1 | 5 |
| C | 315/315 | 0.49 | 0.48 - 0.50 | 32.8 | 2.4x | 1 | 14.9 | 2.3 | 12.5 | 5 |
| Go | 315/315 | 0.60 | 0.55 - 0.70 | 39.9 | 2.9x | 2 | 48.3 | 6.3 | 42.1 | 5 |
| Rust | 315/315 | 0.65 | 0.59 - 0.66 | 43.2 | 3.1x | 1 | 11.3 | 2.3 | 8.9 | 5 |
| JavaScript | 315/315 | 1.11 | 1.09 - 1.13 | 73.8 | 5.4x | 54 | 168.8 | 59.7 | 109.1 | 5 |
| TypeScript | 315/315 | 1.13 | 1.10 - 1.14 | 75.1 | 5.5x | 52 | 168.9 | 59.7 | 109.2 | 5 |
| Java | 315/315 | 1.25 | 1.21 - 1.53 | 83.5 | 6.1x | 47 | 106.5 | 46.4 | 60.1 | 5 |
| Python3 | 315/315 | 4.36 | 4.30 - 4.49 | 291.0 | 21.2x | 161 | 32.6 | 22.6 | 9.9 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
