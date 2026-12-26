# 94. Binary Tree Inorder Traversal

`inorderTraversal(root: TreeNode) -> list<int>`

2026-12-26 13:57 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 10000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 211/211 | 7.96 | 7.88 - 8.07 | 0.8 | 1.0x | 1 | 2.5 | 2.3 | 0.2 | 5 |
| C++ | 211/211 | 8.72 | 8.26 - 10.51 | 0.9 | 1.1x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| Go | 211/211 | 11.71 | 11.43 - 12.84 | 1.2 | 1.5x | 2 | 38.8 | 6.1 | 32.7 | 5 |
| JavaScript | 211/211 | 15.02 | 14.77 - 15.41 | 1.5 | 1.9x | 51 | 92.1 | 59.2 | 33.0 | 5 |
| Rust | 211/211 | 15.09 | 14.93 - 16.71 | 1.5 | 1.9x | 1 | 2.4 | 2.3 | 0.1 | 5 |
| TypeScript | 211/211 | 15.35 | 14.49 - 15.79 | 1.5 | 1.9x | 54 | 91.6 | 59.9 | 31.7 | 5 |
| Java | 211/211 | 19.78 | 18.11 - 22.54 | 2.0 | 2.5x | 47 | 131.3 | 42.9 | 88.4 | 5 |
| C# | 211/211 | 21.57 | 21.24 - 22.84 | 2.2 | 2.7x | 37 | 39.8 | 24.1 | 15.7 | 5 |
| Python3 | 211/211 | 148.53 | 146.17 - 151.82 | 14.9 | 18.7x | 162 | 22.6 | 22.6 | 0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
