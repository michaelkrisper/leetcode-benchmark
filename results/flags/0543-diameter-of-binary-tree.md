# 543. Diameter of Binary Tree

`diameterOfBinaryTree(root: TreeNode) -> int`

2026-12-26 16:00 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 80 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 312/312 | 9.88 | 9.79 - 10.14 | 123.5 | 1.0x | 1 | 4.4 | 2.3 | 2.2 | 5 |
| C++ | 312/312 | 11.16 | 11.08 - 11.34 | 139.5 | 1.1x | 2 | 8.8 | 4.2 | 4.6 | 5 |
| Rust | 312/312 | 15.26 | 15.23 - 15.29 | 190.7 | 1.5x | 1 | 3.7 | 2.1 | 1.6 | 5 |
| C# | 312/312 | 20.49 | 20.27 - 21.32 | 256.1 | 2.1x | 44 | 45.9 | 25.3 | 20.6 | 5 |
| TypeScript | 312/312 | 25.18 | 24.83 - 25.51 | 314.8 | 2.5x | 51 | 134.5 | 59.5 | 75.0 | 5 |
| JavaScript | 312/312 | 25.49 | 24.52 - 26.33 | 318.6 | 2.6x | 54 | 133.6 | 59.6 | 74.0 | 5 |
| Go | 312/312 | 25.51 | 23.62 - 27.74 | 318.8 | 2.6x | 2 | 37.8 | 4.2 | 33.6 | 5 |
| Java | 312/312 | 27.23 | 26.68 - 27.79 | 340.4 | 2.8x | 45 | 107.1 | 46.4 | 60.6 | 5 |
| Python3 | 312/312 | 147.62 | 147.06 - 148.52 | 1845.2 | 14.9x | 165 | 25.4 | 22.7 | 2.7 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
