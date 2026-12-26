# 102. Binary Tree Level Order Traversal

`levelOrder(root: TreeNode) -> list<list<int>>`

2026-12-26 13:56 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 500 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 211/211 | 7.56 | 7.53 - 7.57 | 15.1 | 1.0x | 1 | 2.7 | 2.3 | 0.4 | 5 |
| C++ | 211/211 | 9.30 | 9.28 - 9.39 | 18.6 | 1.2x | 2 | 5.0 | 4.2 | 0.9 | 5 |
| Go | 211/211 | 14.30 | 12.76 - 16.31 | 28.6 | 1.9x | 2 | 39.4 | 6.1 | 33.3 | 5 |
| Rust | 211/211 | 20.90 | 20.87 - 20.93 | 41.8 | 2.8x | 1 | 2.6 | 2.2 | 0.4 | 5 |
| JavaScript | 211/211 | 21.26 | 20.72 - 22.03 | 42.5 | 2.8x | 53 | 111.0 | 59.4 | 51.5 | 5 |
| TypeScript | 211/211 | 21.34 | 20.67 - 21.63 | 42.7 | 2.8x | 54 | 111.9 | 59.5 | 52.4 | 5 |
| C# | 211/211 | 22.47 | 22.02 - 22.92 | 44.9 | 3.0x | 38 | 42.9 | 24.1 | 18.7 | 5 |
| Java | 211/211 | 26.02 | 25.37 - 26.43 | 52.0 | 3.4x | 47 | 132.3 | 42.8 | 89.5 | 5 |
| Python3 | 211/211 | 140.05 | 139.00 - 142.99 | 280.1 | 18.5x | 161 | 22.6 | 22.6 | -0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
