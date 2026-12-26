# 105. Construct Binary Tree from Preorder and Inorder Traversal

`buildTree(preorder: int[], inorder: int[]) -> TreeNode`

2026-12-26 15:55 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 250 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| JavaScript | 213/213 | 17.61 | 16.70 - 18.40 | 70.4 | 1.0x | 52 | 121.3 | 59.3 | 62.0 | 5 |
| TypeScript | 213/213 | 17.77 | 17.52 - 17.91 | 71.1 | 1.0x | 56 | 120.9 | 60.2 | 60.7 | 5 |
| C | 213/213 | 20.20 | 20.14 - 20.31 | 80.8 | 1.1x | 1 | 2.7 | 2.3 | 0.4 | 5 |
| Java | 213/213 | 21.41 | 19.35 - 22.57 | 85.6 | 1.2x | 46 | 77.1 | 46.5 | 30.6 | 5 |
| C++ | 213/213 | 23.26 | 23.25 - 23.37 | 93.0 | 1.3x | 2 | 4.9 | 4.1 | 0.8 | 5 |
| Rust | 213/213 | 25.06 | 25.00 - 25.27 | 100.2 | 1.4x | 1 | 2.5 | 2.1 | 0.4 | 5 |
| Go | 213/213 | 27.79 | 26.39 - 29.27 | 111.2 | 1.6x | 2 | 38.5 | 6.2 | 32.4 | 5 |
| C# | 213/213 | 28.08 | 28.01 - 29.04 | 112.3 | 1.6x | 44 | 39.9 | 25.2 | 14.7 | 5 |
| Python3 | 213/213 | 275.09 | 271.13 - 287.86 | 1100.4 | 15.6x | 162 | 23.9 | 22.7 | 1.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
