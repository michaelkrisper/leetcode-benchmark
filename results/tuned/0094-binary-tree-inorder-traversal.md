# 94. Binary Tree Inorder Traversal

`inorderTraversal(root: TreeNode) -> list<int>`

2026-12-26 14:42 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 10000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 211/211 | 3.84 | 3.75 - 3.98 | 0.4 | 1.0x | 1 | 2.5 | 2.3 | 0.2 | 5 |
| C++ | 211/211 | 3.93 | 3.87 - 4.42 | 0.4 | 1.0x | 2 | 4.2 | 4.1 | 0.0 | 5 |
| Rust | 211/211 | 4.85 | 4.78 - 4.91 | 0.5 | 1.3x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| Go | 211/211 | 6.06 | 5.92 - 6.73 | 0.6 | 1.6x | 2 | 38.8 | 6.2 | 32.6 | 5 |
| Java | 211/211 | 6.06 | 5.96 - 6.36 | 0.6 | 1.6x | 45 | 102.7 | 46.5 | 56.2 | 5 |
| C# | 211/211 | 6.15 | 5.69 - 6.52 | 0.6 | 1.6x | 44 | 34.3 | 25.2 | 9.1 | 5 |
| JavaScript | 211/211 | 8.58 | 8.48 - 9.27 | 0.9 | 2.2x | 54 | 114.3 | 59.7 | 54.6 | 5 |
| TypeScript | 211/211 | 9.14 | 9.06 - 9.62 | 0.9 | 2.4x | 54 | 115.6 | 59.6 | 56.0 | 5 |
| Python3 | 211/211 | 77.63 | 77.26 - 82.64 | 7.8 | 20.2x | 162 | 23.9 | 22.6 | 1.3 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
