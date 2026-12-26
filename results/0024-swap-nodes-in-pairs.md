# 24. Swap Nodes in Pairs

`swapPairs(head: ListNode) -> ListNode`

2026-12-26 13:41 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 10000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 107/107 | 2.91 | 2.86 - 2.91 | 0.3 | 1.0x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| C | 107/107 | 3.06 | 3.03 - 3.10 | 0.3 | 1.1x | 1 | 2.3 | 2.2 | 0.1 | 5 |
| Go | 107/107 | 3.16 | 3.07 - 3.23 | 0.3 | 1.1x | 2 | 39.1 | 4.1 | 35.0 | 5 |
| TypeScript | 107/107 | 3.60 | 3.56 - 3.78 | 0.4 | 1.2x | 52 | 90.1 | 59.5 | 30.6 | 5 |
| JavaScript | 107/107 | 3.62 | 3.57 - 3.79 | 0.4 | 1.2x | 53 | 89.4 | 59.2 | 30.2 | 5 |
| Java | 107/107 | 3.92 | 3.71 - 4.18 | 0.4 | 1.3x | 47 | 97.5 | 42.8 | 54.7 | 5 |
| Rust | 107/107 | 4.01 | 3.99 - 4.06 | 0.4 | 1.4x | 1 | 2.2 | 2.2 | -0.0 | 5 |
| C# | 107/107 | 6.58 | 6.50 - 6.69 | 0.7 | 2.3x | 38 | 36.7 | 24.1 | 12.6 | 5 |
| Python3 | 107/107 | 49.74 | 49.42 - 50.23 | 5.0 | 17.1x | 161 | 22.6 | 22.6 | -0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
