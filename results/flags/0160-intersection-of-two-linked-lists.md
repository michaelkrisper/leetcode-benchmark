# 160. Intersection of Two Linked Lists

`getIntersectionNode(headA: SharedList, headB: JoinList) -> ListIndex`

2026-12-26 11:12 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.02 cores

Bench: 40 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| Go | 247/247 | 3.63 | 90.8 | 1.0x | 2 | 38.3 | 3.8 | 34.5 | 5 |
| Java | 247/247 | 3.97 | 99.2 | 1.1x | 45 | 110.7 | 46.5 | 64.3 | 5 |
| C# | 247/247 | 6.26 | 156.5 | 1.7x | 44 | 55.1 | 25.2 | 29.9 | 5 |
| C | 247/247 | 7.23 | 180.7 | 2.0x | 1 | 8.2 | 2.2 | 5.9 | 5 |
| C++ | 247/247 | 7.80 | 194.9 | 2.1x | 2 | 14.0 | 4.1 | 9.9 | 5 |
| TypeScript | 247/247 | 13.35 | 333.7 | 3.7x | 58 | 144.4 | 59.9 | 84.5 | 5 |
| JavaScript | 247/247 | 13.38 | 334.5 | 3.7x | 56 | 143.7 | 59.4 | 84.3 | 5 |
| Rust | 247/247 | 21.74 | 543.5 | 6.0x | 1 | 8.7 | 2.1 | 6.5 | 5 |
| Python3 | 247/247 | 47.30 | 1182.4 | 13.0x | 161 | 41.7 | 22.7 | 19.0 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
