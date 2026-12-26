# 148. Sort List

`sortList(head: ListNode) -> ListNode`

2026-12-25 23:44 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 3 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 230/230 | 15.72 | 5240.6 | 1.0x | 2 | 16.7 | 4.1 | 12.7 | 5 |
| Go | 230/230 | 16.35 | 5448.6 | 1.0x | 2 | 28.7 | 6.2 | 22.6 | 5 |
| C | 230/230 | 16.39 | 5464.0 | 1.0x | 1 | 8.6 | 2.3 | 6.3 | 5 |
| Java | 230/230 | 18.33 | 6111.0 | 1.2x | 47 | 64.7 | 46.5 | 18.2 | 5 |
| C# | 230/230 | 23.10 | 7698.7 | 1.5x | 44 | 48.5 | 25.2 | 23.3 | 5 |
| Rust | 230/230 | 25.31 | 8438.1 | 1.6x | 1 | 7.1 | 2.1 | 5.0 | 5 |
| JavaScript | 230/230 | 34.04 | 11347.7 | 2.2x | 50 | 103.3 | 59.4 | 43.9 | 5 |
| TypeScript | 230/230 | 34.89 | 11630.6 | 2.2x | 54 | 102.4 | 59.9 | 42.6 | 5 |
| Python3 | 230/230 | 161.13 | 53709.6 | 10.2x | 164 | 39.7 | 22.7 | 16.9 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
