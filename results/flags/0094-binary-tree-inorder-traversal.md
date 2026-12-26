# 94. Binary Tree Inorder Traversal

`inorderTraversal(root: TreeNode) -> list<int>`

2026-12-26 16:03 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 10000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 211/211 | 7.34 | 7.28 - 7.47 | 0.7 | 1.0x | 1 | 2.5 | 2.3 | 0.2 | 5 |
| C++ | 211/211 | 9.10 | 8.69 - 9.58 | 0.9 | 1.2x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| Go | 211/211 | 12.34 | 11.28 - 12.87 | 1.2 | 1.7x | 2 | 39.0 | 6.3 | 32.7 | 5 |
| Rust | 211/211 | 13.41 | 13.36 - 13.96 | 1.3 | 1.8x | 1 | 2.2 | 2.1 | 0.1 | 5 |
| JavaScript | 211/211 | 14.96 | 14.22 - 15.42 | 1.5 | 2.0x | 51 | 91.4 | 59.9 | 31.5 | 5 |
| TypeScript | 211/211 | 15.24 | 15.08 - 16.10 | 1.5 | 2.1x | 52 | 92.4 | 59.5 | 32.9 | 5 |
| Java | 211/211 | 17.29 | 15.16 - 18.22 | 1.7 | 2.4x | 45 | 79.0 | 46.4 | 32.6 | 5 |
| C# | 211/211 | 17.91 | 17.47 - 18.34 | 1.8 | 2.4x | 44 | 34.3 | 25.2 | 9.1 | 5 |
| Python3 | 211/211 | 77.20 | 76.24 - 83.03 | 7.7 | 10.5x | 163 | 23.9 | 22.6 | 1.3 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
