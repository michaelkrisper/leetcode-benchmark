# 23. Merge k Sorted Lists

`mergeKLists(lists: ListNode[]) -> ListNode`

2026-12-26 15:36 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 20 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Go | 214/214 | 10.96 | 10.95 - 10.98 | 547.8 | 1.0x | 2 | 32.9 | 6.2 | 26.7 | 5 |
| C | 214/214 | 11.12 | 11.07 - 11.16 | 556.1 | 1.0x | 1 | 6.7 | 2.3 | 4.4 | 5 |
| C++ | 214/214 | 11.27 | 11.19 - 11.41 | 563.3 | 1.0x | 2 | 7.2 | 4.0 | 3.1 | 5 |
| C# | 214/214 | 16.97 | 16.91 - 17.14 | 848.7 | 1.5x | 44 | 42.9 | 25.2 | 17.7 | 5 |
| Java | 214/214 | 17.24 | 15.20 - 18.39 | 862.2 | 1.6x | 46 | 63.4 | 46.5 | 16.9 | 5 |
| Rust | 214/214 | 17.55 | 17.51 - 17.63 | 877.3 | 1.6x | 1 | 4.6 | 2.1 | 2.5 | 5 |
| JavaScript | 214/214 | 19.82 | 19.17 - 20.23 | 990.8 | 1.8x | 53 | 79.8 | 59.4 | 20.4 | 5 |
| TypeScript | 214/214 | 20.47 | 20.08 - 20.62 | 1023.5 | 1.9x | 56 | 79.6 | 59.5 | 20.1 | 5 |
| Python3 | 214/214 | 93.62 | 92.55 - 98.14 | 4681.0 | 8.5x | 163 | 26.6 | 22.7 | 3.9 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
