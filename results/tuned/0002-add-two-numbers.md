# 2. Add Two Numbers

`addTwoNumbers(l1: ListNode, l2: ListNode) -> ListNode`

2026-12-26 14:42 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 10000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 219/219 | 0.22 | 0.21 - 0.26 | 0.0 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| Rust | 219/219 | 0.27 | 0.23 - 0.45 | 0.0 | 1.2x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| C++ | 219/219 | 0.36 | 0.36 - 0.36 | 0.0 | 1.6x | 2 | 4.1 | 4.0 | 0.1 | 5 |
| C# | 219/219 | 0.94 | 0.89 - 1.04 | 0.1 | 4.3x | 44 | 33.8 | 25.2 | 8.6 | 5 |
| Go | 219/219 | 1.07 | 0.88 - 1.19 | 0.1 | 4.9x | 2 | 39.1 | 6.3 | 32.8 | 5 |
| Java | 219/219 | 2.26 | 1.64 - 2.42 | 0.2 | 10.3x | 46 | 92.2 | 46.4 | 45.8 | 5 |
| TypeScript | 219/219 | 8.28 | 8.01 - 8.47 | 0.8 | 37.7x | 51 | 88.7 | 59.5 | 29.2 | 5 |
| JavaScript | 219/219 | 8.30 | 8.17 - 9.11 | 0.8 | 37.8x | 53 | 89.4 | 58.9 | 30.5 | 5 |
| Python3 | 219/219 | 23.11 | 23.00 - 24.76 | 2.3 | 105.3x | 161 | 23.9 | 22.7 | 1.2 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
