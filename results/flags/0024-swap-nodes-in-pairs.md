# 24. Swap Nodes in Pairs

`swapPairs(head: ListNode) -> ListNode`

2026-12-26 15:48 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 10000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 107/107 | 2.85 | 2.83 - 2.88 | 0.3 | 1.0x | 1 | 2.3 | 2.3 | -0.0 | 5 |
| C++ | 107/107 | 2.96 | 2.89 - 2.96 | 0.3 | 1.0x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| Go | 107/107 | 3.19 | 3.08 - 3.39 | 0.3 | 1.1x | 2 | 39.0 | 6.2 | 32.8 | 5 |
| C# | 107/107 | 3.41 | 3.32 - 3.43 | 0.3 | 1.2x | 44 | 33.2 | 25.3 | 7.9 | 5 |
| TypeScript | 107/107 | 3.63 | 3.57 - 3.74 | 0.4 | 1.3x | 53 | 89.5 | 59.7 | 29.8 | 5 |
| JavaScript | 107/107 | 3.71 | 3.52 - 3.73 | 0.4 | 1.3x | 53 | 89.2 | 59.6 | 29.6 | 5 |
| Java | 107/107 | 3.72 | 3.56 - 3.78 | 0.4 | 1.3x | 46 | 85.8 | 46.6 | 39.2 | 5 |
| Rust | 107/107 | 4.14 | 4.13 - 4.19 | 0.4 | 1.5x | 1 | 2.1 | 2.0 | 0.0 | 5 |
| Python3 | 107/107 | 30.61 | 30.53 - 31.21 | 3.1 | 10.8x | 161 | 23.9 | 22.7 | 1.2 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
