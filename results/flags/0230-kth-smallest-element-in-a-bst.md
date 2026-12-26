# 230. Kth Smallest Element in a BST

`kthSmallest(root: TreeNode, k: int) -> int`

2026-12-26 11:02 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 100 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 210/210 | 8.93 | 89.3 | 1.0x | 2 | 8.7 | 4.2 | 4.5 | 5 |
| C | 210/210 | 9.02 | 90.2 | 1.0x | 1 | 4.3 | 2.3 | 2.0 | 5 |
| Go | 210/210 | 9.81 | 98.1 | 1.1x | 2 | 38.8 | 6.2 | 32.6 | 5 |
| Rust | 210/210 | 13.47 | 134.7 | 1.5x | 1 | 4.1 | 2.1 | 1.9 | 5 |
| Java | 210/210 | 14.27 | 142.7 | 1.6x | 46 | 83.2 | 46.4 | 36.8 | 5 |
| C# | 210/210 | 15.60 | 156.0 | 1.7x | 44 | 47.2 | 25.3 | 22.0 | 5 |
| JavaScript | 210/210 | 15.83 | 158.3 | 1.8x | 57 | 131.9 | 59.6 | 72.3 | 5 |
| TypeScript | 210/210 | 15.94 | 159.4 | 1.8x | 54 | 132.1 | 59.0 | 73.1 | 5 |
| Python3 | 210/210 | 93.65 | 936.5 | 10.5x | 161 | 25.6 | 22.8 | 2.8 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
