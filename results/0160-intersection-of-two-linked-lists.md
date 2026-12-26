# 160. Intersection of Two Linked Lists

`getIntersectionNode(headA: SharedList, headB: JoinList) -> ListIndex`

2026-12-26 14:11 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.02 cores

Bench: 40 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Go | 247/247 | 3.55 | 3.48 - 3.82 | 88.8 | 1.0x | 2 | 38.3 | 5.9 | 32.5 | 5 |
| Java | 247/247 | 3.91 | 3.81 - 4.13 | 97.8 | 1.1x | 48 | 139.8 | 42.9 | 96.9 | 5 |
| C# | 247/247 | 6.80 | 6.58 - 7.19 | 170.1 | 1.9x | 38 | 59.1 | 24.1 | 34.9 | 5 |
| C++ | 247/247 | 7.71 | 7.47 - 8.10 | 192.7 | 2.2x | 2 | 13.9 | 4.1 | 9.9 | 5 |
| C | 247/247 | 8.00 | 7.86 - 8.32 | 200.0 | 2.3x | 1 | 8.0 | 2.2 | 5.8 | 5 |
| TypeScript | 247/247 | 13.45 | 13.19 - 13.51 | 336.1 | 3.8x | 54 | 144.3 | 59.5 | 84.7 | 5 |
| JavaScript | 247/247 | 13.72 | 13.46 - 14.60 | 343.1 | 3.9x | 56 | 144.0 | 59.8 | 84.3 | 5 |
| Rust | 247/247 | 22.66 | 22.61 - 22.95 | 566.6 | 6.4x | 1 | 8.8 | 2.2 | 6.5 | 5 |
| Python3 | 247/247 | 110.13 | 109.89 - 127.09 | 2753.2 | 31.0x | 162 | 41.1 | 22.5 | 18.5 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
