# 2. Add Two Numbers

`addTwoNumbers(l1: ListNode, l2: ListNode) -> ListNode`

2026-12-26 16:13 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 10000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Java | 219/219 | 7.77 | 6.95 - 8.05 | 0.8 | 1.0x | 47 | 87.0 | 46.5 | 40.5 | 5 |
| C# | 219/219 | 12.30 | 12.16 - 12.70 | 1.2 | 1.6x | 44 | 33.4 | 25.2 | 8.2 | 5 |
| C | 219/219 | 17.44 | 17.37 - 18.10 | 1.7 | 2.2x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| JavaScript | 219/219 | 18.41 | 18.14 - 18.98 | 1.8 | 2.4x | 52 | 88.3 | 59.7 | 28.7 | 5 |
| TypeScript | 219/219 | 18.97 | 18.26 - 19.73 | 1.9 | 2.4x | 53 | 87.7 | 59.3 | 28.4 | 5 |
| C++ | 219/219 | 21.46 | 21.28 - 21.71 | 2.1 | 2.8x | 2 | 4.2 | 4.2 | 0.0 | 5 |
| Go | 219/219 | 21.87 | 21.10 - 27.87 | 2.2 | 2.8x | 2 | 39.8 | 6.2 | 33.6 | 5 |
| Rust | 219/219 | 22.17 | 22.15 - 22.55 | 2.2 | 2.9x | 1 | 2.1 | 2.1 | 0.0 | 5 |
| Python3 | 219/219 | 186.79 | 184.20 - 188.28 | 18.7 | 24.0x | 163 | 24.1 | 22.7 | 1.4 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
