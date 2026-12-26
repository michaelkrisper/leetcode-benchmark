# 236. Lowest Common Ancestor of a Binary Tree

`lowestCommonAncestor(root: TreeNode, p: TreeRef, q: TreeRef) -> TreeVal`

2026-12-26 16:15 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 6 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 447/447 | 8.99 | 8.97 - 9.21 | 1499.0 | 1.0x | 2 | 52.3 | 4.1 | 48.3 | 5 |
| C | 447/447 | 9.10 | 9.07 - 9.12 | 1516.0 | 1.0x | 1 | 28.1 | 2.3 | 25.8 | 5 |
| Go | 447/447 | 11.79 | 11.26 - 11.88 | 1964.5 | 1.3x | 2 | 70.3 | 5.9 | 64.5 | 5 |
| Rust | 447/447 | 12.57 | 12.53 - 13.17 | 2095.5 | 1.4x | 1 | 24.2 | 2.2 | 22.1 | 5 |
| C# | 447/447 | 18.96 | 18.76 - 19.93 | 3160.8 | 2.1x | 44 | 136.5 | 25.2 | 111.3 | 5 |
| JavaScript | 447/447 | 21.52 | 20.17 - 23.01 | 3586.0 | 2.4x | 50 | 196.7 | 59.5 | 137.2 | 5 |
| TypeScript | 447/447 | 22.32 | 20.07 - 23.21 | 3720.8 | 2.5x | 54 | 197.1 | 59.3 | 137.8 | 5 |
| Java | 447/447 | 29.40 | 26.12 - 30.92 | 4900.8 | 3.3x | 45 | 124.1 | 46.5 | 77.6 | 5 |
| Python3 | 447/447 | 158.92 | 157.88 - 160.78 | 26485.9 | 17.7x | 162 | 60.5 | 22.7 | 37.8 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
