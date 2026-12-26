# 19. Remove Nth Node From End of List

`removeNthFromEnd(head: ListNode, n: int) -> ListNode`

2026-12-26 15:49 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 30000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 472/472 | 0.96 | 0.96 - 1.02 | 0.0 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| C++ | 472/472 | 1.34 | 1.21 - 1.39 | 0.0 | 1.4x | 2 | 4.1 | 4.1 | -0.0 | 5 |
| Go | 472/472 | 1.42 | 1.40 - 1.52 | 0.0 | 1.5x | 2 | 39.2 | 6.2 | 33.1 | 5 |
| Java | 472/472 | 1.77 | 1.69 - 2.33 | 0.1 | 1.8x | 46 | 88.6 | 46.5 | 42.1 | 5 |
| C# | 472/472 | 1.91 | 1.84 - 2.01 | 0.1 | 2.0x | 44 | 33.2 | 25.2 | 7.9 | 5 |
| Rust | 472/472 | 2.55 | 2.53 - 2.68 | 0.1 | 2.6x | 1 | 2.1 | 2.1 | -0.0 | 5 |
| JavaScript | 472/472 | 3.54 | 3.40 - 3.79 | 0.1 | 3.7x | 57 | 89.6 | 59.8 | 29.7 | 5 |
| TypeScript | 472/472 | 3.93 | 3.57 - 4.45 | 0.1 | 4.1x | 55 | 89.5 | 60.3 | 29.2 | 5 |
| Python3 | 472/472 | 34.14 | 32.95 - 35.51 | 1.1 | 35.4x | 162 | 23.9 | 22.7 | 1.2 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
