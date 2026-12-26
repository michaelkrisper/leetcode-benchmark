# 25. Reverse Nodes in k-Group

`reverseKGroup(head: ListNode, k: int) -> ListNode`

2026-12-25 23:51 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 180 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| Go | 222/222 | 3.02 | 16.8 | 1.0x | 2 | 38.7 | 6.2 | 32.5 | 5 |
| C++ | 222/222 | 3.67 | 20.4 | 1.2x | 2 | 5.2 | 4.1 | 1.2 | 5 |
| Java | 222/222 | 3.71 | 20.6 | 1.2x | 45 | 84.3 | 46.4 | 37.8 | 5 |
| C | 222/222 | 3.75 | 20.8 | 1.2x | 1 | 2.9 | 2.3 | 0.6 | 5 |
| Rust | 222/222 | 4.26 | 23.6 | 1.4x | 1 | 2.6 | 2.0 | 0.5 | 5 |
| TypeScript | 222/222 | 4.96 | 27.5 | 1.6x | 51 | 105.3 | 59.4 | 45.8 | 5 |
| JavaScript | 222/222 | 5.04 | 28.0 | 1.7x | 51 | 105.2 | 59.7 | 45.5 | 5 |
| C# | 222/222 | 5.80 | 32.2 | 1.9x | 43 | 39.1 | 25.2 | 13.8 | 5 |
| Python3 | 222/222 | 60.56 | 336.5 | 20.1x | 163 | 24.2 | 22.7 | 1.5 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
