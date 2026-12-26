# 24. Swap Nodes in Pairs

`swapPairs(head: ListNode) -> ListNode`

2026-12-25 23:53 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 10000 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 107/107 | 2.84 | 0.3 | 1.0x | 1 | 2.2 | 2.3 | -0.1 | 5 |
| C++ | 107/107 | 2.97 | 0.3 | 1.0x | 2 | 4.2 | 4.2 | -0.0 | 5 |
| Go | 107/107 | 3.19 | 0.3 | 1.1x | 2 | 39.1 | 6.2 | 33.0 | 5 |
| C# | 107/107 | 3.36 | 0.3 | 1.2x | 44 | 33.3 | 25.2 | 8.1 | 5 |
| Java | 107/107 | 3.61 | 0.4 | 1.3x | 50 | 80.3 | 46.4 | 33.8 | 5 |
| TypeScript | 107/107 | 3.66 | 0.4 | 1.3x | 56 | 89.9 | 59.6 | 30.3 | 5 |
| JavaScript | 107/107 | 3.75 | 0.4 | 1.3x | 57 | 89.8 | 60.0 | 29.8 | 5 |
| Rust | 107/107 | 4.17 | 0.4 | 1.5x | 1 | 2.0 | 2.1 | -0.1 | 5 |
| Python3 | 107/107 | 30.49 | 3.0 | 10.8x | 161 | 23.9 | 22.7 | 1.2 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
