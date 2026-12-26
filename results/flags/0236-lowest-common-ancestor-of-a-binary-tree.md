# 236. Lowest Common Ancestor of a Binary Tree

`lowestCommonAncestor(root: TreeNode, p: TreeRef, q: TreeRef) -> TreeVal`

2026-12-26 11:09 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 6 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 447/447 | 9.05 | 1507.6 | 1.0x | 2 | 53.0 | 4.0 | 48.9 | 5 |
| C | 447/447 | 9.15 | 1524.5 | 1.0x | 1 | 28.0 | 2.3 | 25.6 | 5 |
| Go | 447/447 | 11.17 | 1861.3 | 1.2x | 2 | 78.1 | 5.9 | 72.3 | 5 |
| Rust | 447/447 | 12.65 | 2108.1 | 1.4x | 1 | 22.6 | 2.1 | 20.6 | 5 |
| C# | 447/447 | 19.04 | 3173.9 | 2.1x | 44 | 136.8 | 25.2 | 111.5 | 5 |
| JavaScript | 447/447 | 21.72 | 3619.3 | 2.4x | 53 | 198.5 | 59.6 | 139.0 | 5 |
| TypeScript | 447/447 | 22.03 | 3671.5 | 2.4x | 60 | 196.8 | 59.9 | 136.9 | 5 |
| Java | 447/447 | 28.05 | 4675.2 | 3.1x | 46 | 124.1 | 46.6 | 77.5 | 5 |
| Python3 | 447/447 | 157.66 | 26277.2 | 17.4x | 161 | 60.5 | 22.7 | 37.7 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
