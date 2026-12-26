# 105. Construct Binary Tree from Preorder and Inorder Traversal

`buildTree(preorder: int[], inorder: int[]) -> TreeNode`

2026-12-25 23:58 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 250 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| TypeScript | 213/213 | 17.43 | 69.7 | 1.0x | 53 | 121.2 | 59.7 | 61.6 | 5 |
| JavaScript | 213/213 | 18.01 | 72.0 | 1.0x | 54 | 119.8 | 59.2 | 60.6 | 5 |
| C | 213/213 | 20.21 | 80.8 | 1.2x | 1 | 2.7 | 2.3 | 0.4 | 5 |
| Java | 213/213 | 21.53 | 86.1 | 1.2x | 46 | 80.5 | 46.5 | 34.0 | 5 |
| C++ | 213/213 | 23.33 | 93.3 | 1.3x | 2 | 4.9 | 4.1 | 0.8 | 5 |
| Rust | 213/213 | 25.15 | 100.6 | 1.4x | 1 | 2.4 | 2.1 | 0.4 | 5 |
| Go | 213/213 | 27.56 | 110.2 | 1.6x | 2 | 38.4 | 6.2 | 32.2 | 5 |
| C# | 213/213 | 28.06 | 112.2 | 1.6x | 44 | 39.9 | 25.2 | 14.7 | 5 |
| Python3 | 213/213 | 273.55 | 1094.2 | 15.7x | 161 | 23.9 | 22.7 | 1.1 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
