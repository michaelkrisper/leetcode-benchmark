# 94. Binary Tree Inorder Traversal

`inorderTraversal(root: TreeNode) -> list<int>`

2026-12-26 11:05 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 10000 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 211/211 | 7.44 | 0.7 | 1.0x | 1 | 2.5 | 2.4 | 0.1 | 5 |
| C++ | 211/211 | 10.09 | 1.0 | 1.4x | 2 | 4.2 | 4.2 | 0.0 | 5 |
| Go | 211/211 | 11.87 | 1.2 | 1.6x | 2 | 38.8 | 6.3 | 32.5 | 5 |
| Rust | 211/211 | 13.67 | 1.4 | 1.8x | 1 | 2.3 | 2.1 | 0.1 | 5 |
| JavaScript | 211/211 | 15.11 | 1.5 | 2.0x | 51 | 92.1 | 59.6 | 32.5 | 5 |
| TypeScript | 211/211 | 15.31 | 1.5 | 2.1x | 58 | 92.0 | 59.1 | 32.9 | 5 |
| Java | 211/211 | 16.61 | 1.7 | 2.2x | 45 | 79.4 | 46.5 | 32.9 | 5 |
| C# | 211/211 | 17.36 | 1.7 | 2.3x | 43 | 34.3 | 25.2 | 9.1 | 5 |
| Python3 | 211/211 | 77.57 | 7.8 | 10.4x | 165 | 24.0 | 22.9 | 1.2 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
