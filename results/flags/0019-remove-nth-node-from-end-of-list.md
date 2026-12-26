# 19. Remove Nth Node From End of List

`removeNthFromEnd(head: ListNode, n: int) -> ListNode`

2026-12-25 23:52 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 30000 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 472/472 | 0.96 | 0.0 | 1.0x | 1 | 2.3 | 2.2 | 0.0 | 5 |
| Go | 472/472 | 1.36 | 0.0 | 1.4x | 2 | 39.2 | 6.2 | 33.1 | 5 |
| C++ | 472/472 | 1.42 | 0.0 | 1.5x | 2 | 4.2 | 4.2 | 0.0 | 5 |
| Java | 472/472 | 1.66 | 0.1 | 1.7x | 47 | 85.4 | 46.4 | 39.0 | 5 |
| C# | 472/472 | 1.82 | 0.1 | 1.9x | 44 | 33.1 | 25.2 | 7.9 | 5 |
| Rust | 472/472 | 2.57 | 0.1 | 2.7x | 1 | 2.1 | 2.1 | 0.0 | 5 |
| JavaScript | 472/472 | 3.48 | 0.1 | 3.6x | 52 | 89.8 | 59.2 | 30.6 | 5 |
| TypeScript | 472/472 | 3.77 | 0.1 | 3.9x | 56 | 90.5 | 59.5 | 30.9 | 5 |
| Python3 | 472/472 | 32.25 | 1.1 | 33.4x | 165 | 23.9 | 22.8 | 1.1 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
