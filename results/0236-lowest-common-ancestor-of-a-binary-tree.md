# 236. Lowest Common Ancestor of a Binary Tree

`lowestCommonAncestor(root: TreeNode, p: TreeRef, q: TreeRef) -> TreeVal`

2026-12-26 14:07 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 6 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 447/447 | 8.94 | 8.91 - 9.12 | 1489.7 | 1.0x | 1 | 27.9 | 2.2 | 25.6 | 5 |
| C++ | 447/447 | 9.08 | 9.04 - 9.18 | 1514.0 | 1.0x | 2 | 52.5 | 4.2 | 48.3 | 5 |
| Go | 447/447 | 11.35 | 11.15 - 11.49 | 1891.9 | 1.3x | 2 | 65.8 | 3.9 | 61.9 | 5 |
| Rust | 447/447 | 14.62 | 14.06 - 14.97 | 2436.2 | 1.6x | 1 | 22.8 | 2.3 | 20.6 | 5 |
| C# | 447/447 | 21.08 | 18.85 - 21.39 | 3514.1 | 2.4x | 38 | 146.3 | 24.1 | 122.2 | 5 |
| TypeScript | 447/447 | 22.49 | 20.74 - 23.28 | 3748.4 | 2.5x | 55 | 196.5 | 59.6 | 136.8 | 5 |
| JavaScript | 447/447 | 22.90 | 21.73 - 22.92 | 3816.8 | 2.6x | 54 | 196.6 | 59.4 | 137.2 | 5 |
| Java | 447/447 | 34.17 | 28.11 - 41.62 | 5694.8 | 3.8x | 48 | 143.6 | 42.9 | 100.6 | 5 |
| Python3 | 447/447 | 260.80 | 259.88 - 263.96 | 43466.6 | 29.2x | 163 | 59.2 | 22.6 | 36.6 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
