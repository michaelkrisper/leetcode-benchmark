# 19. Remove Nth Node From End of List

`removeNthFromEnd(head: ListNode, n: int) -> ListNode`

2026-12-26 13:40 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 30000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 472/472 | 1.16 | 1.13 - 1.30 | 0.0 | 1.0x | 1 | 2.3 | 2.2 | 0.0 | 5 |
| C++ | 472/472 | 1.39 | 1.38 - 1.41 | 0.0 | 1.2x | 2 | 4.1 | 4.1 | 0.1 | 5 |
| Go | 472/472 | 1.40 | 1.21 - 1.49 | 0.0 | 1.2x | 2 | 39.1 | 6.1 | 33.0 | 5 |
| Java | 472/472 | 1.67 | 1.56 - 2.49 | 0.1 | 1.4x | 47 | 94.3 | 42.9 | 51.4 | 5 |
| Rust | 472/472 | 2.64 | 2.60 - 2.73 | 0.1 | 2.3x | 1 | 2.2 | 2.3 | -0.1 | 5 |
| C# | 472/472 | 3.46 | 3.45 - 3.60 | 0.1 | 3.0x | 38 | 36.7 | 24.1 | 12.5 | 5 |
| JavaScript | 472/472 | 3.57 | 3.08 - 3.87 | 0.1 | 3.1x | 50 | 90.0 | 59.3 | 30.7 | 5 |
| TypeScript | 472/472 | 3.72 | 3.54 - 4.02 | 0.1 | 3.2x | 55 | 90.4 | 60.1 | 30.3 | 5 |
| Python3 | 472/472 | 41.00 | 40.43 - 41.96 | 1.4 | 35.2x | 162 | 22.6 | 22.6 | 0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
