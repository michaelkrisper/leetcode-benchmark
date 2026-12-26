# 160. Intersection of Two Linked Lists

`getIntersectionNode(headA: SharedList, headB: JoinList) -> ListIndex`

2026-12-26 16:18 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.02 cores

Bench: 40 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Go | 247/247 | 3.40 | 3.38 - 3.59 | 85.0 | 1.0x | 2 | 38.2 | 3.8 | 34.4 | 5 |
| Java | 247/247 | 3.86 | 3.74 - 4.83 | 96.4 | 1.1x | 46 | 110.8 | 46.4 | 64.4 | 5 |
| C# | 247/247 | 6.35 | 6.24 - 7.38 | 158.9 | 1.9x | 44 | 54.7 | 25.2 | 29.5 | 5 |
| C | 247/247 | 7.65 | 7.12 - 7.88 | 191.1 | 2.2x | 1 | 8.2 | 2.2 | 5.9 | 5 |
| C++ | 247/247 | 7.66 | 7.51 - 7.80 | 191.6 | 2.3x | 2 | 14.0 | 4.1 | 9.9 | 5 |
| TypeScript | 247/247 | 13.52 | 12.98 - 14.23 | 337.9 | 4.0x | 56 | 143.8 | 60.0 | 83.9 | 5 |
| JavaScript | 247/247 | 13.57 | 13.20 - 14.03 | 339.1 | 4.0x | 56 | 143.9 | 59.2 | 84.7 | 5 |
| Rust | 247/247 | 21.88 | 21.86 - 21.90 | 546.9 | 6.4x | 1 | 8.6 | 2.1 | 6.5 | 5 |
| Python3 | 247/247 | 47.29 | 47.15 - 47.50 | 1182.3 | 13.9x | 162 | 42.2 | 22.7 | 19.5 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
