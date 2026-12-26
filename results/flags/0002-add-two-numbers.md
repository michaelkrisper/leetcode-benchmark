# 2. Add Two Numbers

`addTwoNumbers(l1: ListNode, l2: ListNode) -> ListNode`

2026-12-26 11:10 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.03 cores

Bench: 10000 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| Java | 219/219 | 7.75 | 0.8 | 1.0x | 46 | 85.7 | 46.5 | 39.2 | 5 |
| C# | 219/219 | 12.52 | 1.3 | 1.6x | 44 | 33.4 | 25.2 | 8.2 | 5 |
| C | 219/219 | 17.60 | 1.8 | 2.3x | 1 | 2.2 | 2.3 | -0.0 | 5 |
| JavaScript | 219/219 | 18.73 | 1.9 | 2.4x | 52 | 87.3 | 59.8 | 27.5 | 5 |
| TypeScript | 219/219 | 19.08 | 1.9 | 2.5x | 52 | 87.7 | 60.0 | 27.6 | 5 |
| C++ | 219/219 | 21.50 | 2.1 | 2.8x | 2 | 4.2 | 4.1 | 0.0 | 5 |
| Go | 219/219 | 21.87 | 2.2 | 2.8x | 2 | 39.9 | 6.2 | 33.7 | 5 |
| Rust | 219/219 | 22.27 | 2.2 | 2.9x | 1 | 2.1 | 2.1 | -0.0 | 5 |
| Python3 | 219/219 | 184.92 | 18.5 | 23.9x | 166 | 24.1 | 22.7 | 1.4 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
