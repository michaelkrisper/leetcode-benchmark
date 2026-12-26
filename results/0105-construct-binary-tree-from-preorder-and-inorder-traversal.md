# 105. Construct Binary Tree from Preorder and Inorder Traversal

`buildTree(preorder: int[], inorder: int[]) -> TreeNode`

2026-12-26 13:46 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 250 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| JavaScript | 213/213 | 18.07 | 16.86 - 18.65 | 72.3 | 1.0x | 55 | 120.8 | 59.9 | 61.0 | 5 |
| TypeScript | 213/213 | 18.11 | 17.25 - 18.25 | 72.5 | 1.0x | 58 | 121.4 | 59.2 | 62.1 | 5 |
| C | 213/213 | 18.99 | 18.97 - 18.99 | 75.9 | 1.1x | 1 | 2.7 | 2.3 | 0.4 | 5 |
| C++ | 213/213 | 22.68 | 22.60 - 22.75 | 90.7 | 1.3x | 2 | 4.9 | 4.0 | 0.9 | 5 |
| Java | 213/213 | 24.05 | 21.05 - 28.35 | 96.2 | 1.3x | 48 | 79.3 | 42.9 | 36.4 | 5 |
| C# | 213/213 | 26.51 | 25.84 - 26.68 | 106.1 | 1.5x | 38 | 42.4 | 24.1 | 18.3 | 5 |
| Go | 213/213 | 28.67 | 27.07 - 29.62 | 114.7 | 1.6x | 2 | 38.4 | 6.1 | 32.3 | 5 |
| Rust | 213/213 | 29.33 | 29.32 - 29.43 | 117.3 | 1.6x | 1 | 2.6 | 2.3 | 0.3 | 5 |
| Python3 | 213/213 | 320.74 | 316.14 - 324.75 | 1283.0 | 17.8x | 161 | 22.6 | 22.6 | 0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
