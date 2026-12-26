# 230. Kth Smallest Element in a BST

`kthSmallest(root: TreeNode, k: int) -> int`

2026-12-26 16:07 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 100 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 210/210 | 8.98 | 8.84 - 9.08 | 89.8 | 1.0x | 2 | 8.8 | 4.1 | 4.7 | 5 |
| C | 210/210 | 9.04 | 8.98 - 9.05 | 90.4 | 1.0x | 1 | 4.3 | 2.3 | 2.0 | 5 |
| Go | 210/210 | 9.87 | 9.65 - 10.23 | 98.7 | 1.1x | 2 | 38.8 | 6.2 | 32.6 | 5 |
| Rust | 210/210 | 13.48 | 13.39 - 13.52 | 134.8 | 1.5x | 1 | 4.1 | 2.0 | 2.0 | 5 |
| Java | 210/210 | 14.07 | 13.76 - 14.19 | 140.7 | 1.6x | 45 | 80.4 | 46.5 | 34.0 | 5 |
| JavaScript | 210/210 | 15.68 | 15.61 - 15.84 | 156.8 | 1.7x | 55 | 132.0 | 59.5 | 72.4 | 5 |
| C# | 210/210 | 15.80 | 15.48 - 16.10 | 158.0 | 1.8x | 44 | 47.4 | 25.2 | 22.2 | 5 |
| TypeScript | 210/210 | 15.85 | 15.67 - 16.22 | 158.5 | 1.8x | 50 | 131.7 | 59.7 | 72.0 | 5 |
| Python3 | 210/210 | 94.41 | 92.46 - 96.01 | 944.1 | 10.5x | 161 | 25.5 | 22.8 | 2.7 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
