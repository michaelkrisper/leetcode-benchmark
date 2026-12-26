# 25. Reverse Nodes in k-Group

`reverseKGroup(head: ListNode, k: int) -> ListNode`

2026-12-26 13:39 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 180 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Go | 222/222 | 3.13 | 3.07 - 3.37 | 17.4 | 1.0x | 2 | 38.8 | 6.1 | 32.7 | 5 |
| C++ | 222/222 | 3.67 | 3.65 - 3.71 | 20.4 | 1.2x | 2 | 5.4 | 4.0 | 1.4 | 5 |
| C | 222/222 | 3.99 | 3.97 - 4.00 | 22.1 | 1.3x | 1 | 2.9 | 2.2 | 0.7 | 5 |
| Java | 222/222 | 4.40 | 4.08 - 5.26 | 24.4 | 1.4x | 49 | 91.3 | 42.8 | 48.5 | 5 |
| TypeScript | 222/222 | 4.95 | 4.90 - 5.11 | 27.5 | 1.6x | 61 | 105.4 | 60.1 | 45.4 | 5 |
| Rust | 222/222 | 5.01 | 4.97 - 5.03 | 27.9 | 1.6x | 1 | 2.7 | 2.2 | 0.5 | 5 |
| JavaScript | 222/222 | 5.23 | 4.89 - 5.51 | 29.0 | 1.7x | 50 | 105.2 | 59.6 | 45.6 | 5 |
| C# | 222/222 | 7.26 | 7.18 - 7.74 | 40.3 | 2.3x | 38 | 41.1 | 24.1 | 16.9 | 5 |
| Python3 | 222/222 | 87.96 | 87.43 - 89.25 | 488.7 | 28.1x | 164 | 23.1 | 22.6 | 0.5 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
