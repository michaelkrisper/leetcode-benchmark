# 543. Diameter of Binary Tree

`diameterOfBinaryTree(root: TreeNode) -> int`

2026-12-26 14:44 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 80 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 312/312 | 1.63 | 1.62 - 1.66 | 20.4 | 1.0x | 1 | 4.2 | 2.3 | 1.8 | 5 |
| C++ | 312/312 | 1.66 | 1.63 - 1.67 | 20.8 | 1.0x | 2 | 8.7 | 4.2 | 4.5 | 5 |
| Rust | 312/312 | 2.10 | 2.10 - 2.11 | 26.3 | 1.3x | 1 | 4.1 | 2.3 | 1.7 | 5 |
| Go | 312/312 | 2.53 | 2.41 - 2.63 | 31.6 | 1.5x | 2 | 38.0 | 4.2 | 33.8 | 5 |
| Java | 312/312 | 3.83 | 3.41 - 3.96 | 47.8 | 2.3x | 46 | 102.8 | 46.5 | 56.2 | 5 |
| C# | 312/312 | 4.83 | 4.61 - 5.20 | 60.4 | 3.0x | 44 | 46.5 | 25.2 | 21.3 | 5 |
| TypeScript | 312/312 | 5.41 | 5.26 - 5.44 | 67.6 | 3.3x | 50 | 140.6 | 59.7 | 80.9 | 5 |
| JavaScript | 312/312 | 5.42 | 5.21 - 5.46 | 67.8 | 3.3x | 50 | 140.8 | 59.3 | 81.5 | 5 |
| Python3 | 312/312 | 67.82 | 67.60 - 68.13 | 847.7 | 41.5x | 164 | 24.4 | 22.8 | 1.7 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
