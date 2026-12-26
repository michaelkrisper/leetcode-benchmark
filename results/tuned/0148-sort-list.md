# 148. Sort List

`sortList(head: ListNode) -> ListNode`

2026-12-26 14:25 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 3 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Go | 230/230 | 1.52 | 1.52 - 1.54 | 508.2 | 1.0x | 2 | 29.1 | 6.2 | 23.0 | 5 |
| C# | 230/230 | 1.77 | 1.75 - 1.84 | 590.3 | 1.2x | 44 | 48.9 | 25.3 | 23.6 | 5 |
| Rust | 230/230 | 1.80 | 1.79 - 1.82 | 600.4 | 1.2x | 1 | 6.3 | 2.3 | 4.0 | 5 |
| C++ | 230/230 | 1.87 | 1.84 - 1.99 | 623.3 | 1.2x | 2 | 17.2 | 4.0 | 13.2 | 5 |
| C | 230/230 | 2.02 | 1.88 - 2.06 | 674.3 | 1.3x | 1 | 8.9 | 2.3 | 6.6 | 5 |
| Java | 230/230 | 2.17 | 2.15 - 2.23 | 724.8 | 1.4x | 47 | 60.9 | 46.6 | 14.3 | 5 |
| TypeScript | 230/230 | 3.09 | 2.95 - 3.37 | 1028.5 | 2.0x | 52 | 97.4 | 60.1 | 37.3 | 5 |
| JavaScript | 230/230 | 3.89 | 2.89 - 4.09 | 1295.3 | 2.5x | 51 | 98.2 | 59.3 | 38.9 | 5 |
| Python3 | 230/230 | 40.95 | 40.65 - 41.58 | 13649.4 | 26.9x | 162 | 40.6 | 22.7 | 17.8 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
