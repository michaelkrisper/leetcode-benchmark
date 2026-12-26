# 23. Merge k Sorted Lists

`mergeKLists(lists: ListNode[]) -> ListNode`

2026-12-26 14:27 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 20 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 214/214 | 0.59 | 0.59 - 0.62 | 29.6 | 1.0x | 2 | 7.2 | 4.2 | 3.0 | 5 |
| C | 214/214 | 0.60 | 0.58 - 0.64 | 30.0 | 1.0x | 1 | 6.7 | 2.3 | 4.3 | 5 |
| Rust | 214/214 | 0.85 | 0.85 - 0.87 | 42.7 | 1.4x | 1 | 4.4 | 2.3 | 2.1 | 5 |
| Go | 214/214 | 1.01 | 0.96 - 1.12 | 50.3 | 1.7x | 2 | 37.8 | 6.3 | 31.6 | 5 |
| Java | 214/214 | 2.28 | 2.09 - 2.73 | 113.9 | 3.8x | 46 | 397.5 | 46.5 | 351.0 | 5 |
| JavaScript | 214/214 | 2.29 | 2.14 - 2.70 | 114.4 | 3.9x | 56 | 100.3 | 59.8 | 40.6 | 5 |
| TypeScript | 214/214 | 2.45 | 2.07 - 2.48 | 122.4 | 4.1x | 54 | 97.4 | 59.8 | 37.6 | 5 |
| C# | 214/214 | 2.62 | 2.61 - 2.64 | 131.1 | 4.4x | 44 | 44.2 | 25.2 | 18.9 | 5 |
| Python3 | 214/214 | 27.34 | 27.27 - 27.47 | 1366.9 | 46.2x | 161 | 25.5 | 22.7 | 2.8 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
