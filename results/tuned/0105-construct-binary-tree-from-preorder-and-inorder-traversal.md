# 105. Construct Binary Tree from Preorder and Inorder Traversal

`buildTree(preorder: int[], inorder: int[]) -> TreeNode`

2026-12-26 14:36 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 250 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 213/213 | 5.28 | 5.26 - 5.70 | 21.1 | 1.0x | 2 | 4.9 | 4.2 | 0.8 | 5 |
| C | 213/213 | 5.50 | 5.33 - 5.68 | 22.0 | 1.0x | 1 | 2.7 | 2.3 | 0.3 | 5 |
| Rust | 213/213 | 8.86 | 8.83 - 8.92 | 35.4 | 1.7x | 1 | 2.6 | 2.3 | 0.3 | 5 |
| Go | 213/213 | 9.90 | 9.33 - 10.50 | 39.6 | 1.9x | 2 | 37.8 | 6.2 | 31.6 | 5 |
| C# | 213/213 | 10.06 | 10.02 - 10.10 | 40.2 | 1.9x | 44 | 40.2 | 25.2 | 15.1 | 5 |
| Java | 213/213 | 12.74 | 12.41 - 14.30 | 51.0 | 2.4x | 45 | 74.9 | 46.4 | 28.5 | 5 |
| JavaScript | 213/213 | 15.37 | 15.32 - 15.90 | 61.5 | 2.9x | 51 | 126.2 | 59.6 | 66.6 | 5 |
| TypeScript | 213/213 | 15.41 | 15.17 - 15.44 | 61.6 | 2.9x | 56 | 125.6 | 59.9 | 65.7 | 5 |
| Python3 | 213/213 | 123.51 | 123.48 - 123.96 | 494.0 | 23.4x | 160 | 23.9 | 22.7 | 1.2 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
