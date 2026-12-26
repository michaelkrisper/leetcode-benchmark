# 25. Reverse Nodes in k-Group

`reverseKGroup(head: ListNode, k: int) -> ListNode`

2026-12-26 15:47 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 180 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Go | 222/222 | 3.05 | 2.98 - 3.68 | 17.0 | 1.0x | 2 | 39.0 | 6.2 | 32.9 | 5 |
| C++ | 222/222 | 3.69 | 3.66 - 3.70 | 20.5 | 1.2x | 2 | 5.4 | 4.1 | 1.3 | 5 |
| Java | 222/222 | 3.79 | 3.58 - 3.95 | 21.1 | 1.2x | 46 | 86.1 | 46.4 | 39.6 | 5 |
| C | 222/222 | 3.80 | 3.74 - 3.85 | 21.1 | 1.2x | 1 | 2.9 | 2.3 | 0.6 | 5 |
| Rust | 222/222 | 4.26 | 4.20 - 4.29 | 23.7 | 1.4x | 1 | 2.6 | 2.1 | 0.5 | 5 |
| JavaScript | 222/222 | 5.06 | 4.99 - 5.12 | 28.1 | 1.7x | 55 | 104.4 | 59.6 | 44.7 | 5 |
| TypeScript | 222/222 | 5.06 | 4.89 - 5.13 | 28.1 | 1.7x | 52 | 105.1 | 59.4 | 45.7 | 5 |
| C# | 222/222 | 6.08 | 5.75 - 6.32 | 33.8 | 2.0x | 44 | 39.1 | 25.3 | 13.8 | 5 |
| Python3 | 222/222 | 58.72 | 58.24 - 58.85 | 326.2 | 19.2x | 165 | 24.2 | 22.7 | 1.5 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
