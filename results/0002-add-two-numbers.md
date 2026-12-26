# 2. Add Two Numbers

`addTwoNumbers(l1: ListNode, l2: ListNode) -> ListNode`

2026-12-26 14:04 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 10000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Java | 219/219 | 7.93 | 7.38 - 8.17 | 0.8 | 1.0x | 48 | 129.6 | 42.9 | 86.7 | 5 |
| C# | 219/219 | 15.74 | 15.63 - 16.86 | 1.6 | 2.0x | 38 | 36.5 | 24.1 | 12.4 | 5 |
| C | 219/219 | 17.37 | 17.07 - 17.76 | 1.7 | 2.2x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| TypeScript | 219/219 | 18.92 | 18.29 - 19.21 | 1.9 | 2.4x | 55 | 88.1 | 59.3 | 28.8 | 5 |
| JavaScript | 219/219 | 19.10 | 18.41 - 19.42 | 1.9 | 2.4x | 55 | 87.4 | 59.2 | 28.2 | 5 |
| C++ | 219/219 | 19.89 | 19.77 - 20.07 | 2.0 | 2.5x | 2 | 4.2 | 4.2 | 0.0 | 5 |
| Go | 219/219 | 22.64 | 21.91 - 23.53 | 2.3 | 2.9x | 2 | 39.6 | 6.1 | 33.5 | 5 |
| Rust | 219/219 | 25.71 | 25.53 - 26.18 | 2.6 | 3.2x | 1 | 2.2 | 2.3 | -0.0 | 5 |
| Python3 | 219/219 | 231.12 | 229.27 - 233.96 | 23.1 | 29.1x | 161 | 22.6 | 22.5 | 0.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
