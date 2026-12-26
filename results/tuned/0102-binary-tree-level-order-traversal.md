# 102. Binary Tree Level Order Traversal

`levelOrder(root: TreeNode) -> list<list<int>>`

2026-12-26 14:47 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 500 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 211/211 | 4.11 | 4.10 - 4.25 | 8.2 | 1.0x | 1 | 2.7 | 2.3 | 0.3 | 5 |
| C++ | 211/211 | 4.17 | 4.13 - 4.19 | 8.3 | 1.0x | 2 | 4.9 | 4.1 | 0.8 | 5 |
| Rust | 211/211 | 5.08 | 5.04 - 5.11 | 10.2 | 1.2x | 1 | 2.5 | 2.3 | 0.2 | 5 |
| Go | 211/211 | 6.02 | 5.93 - 6.87 | 12.0 | 1.5x | 2 | 38.8 | 6.2 | 32.6 | 5 |
| C# | 211/211 | 6.16 | 6.06 - 6.43 | 12.3 | 1.5x | 44 | 40.5 | 25.3 | 15.2 | 5 |
| Java | 211/211 | 7.30 | 7.08 - 7.46 | 14.6 | 1.8x | 46 | 83.6 | 46.5 | 37.1 | 5 |
| JavaScript | 211/211 | 8.51 | 8.06 - 9.56 | 17.0 | 2.1x | 52 | 148.5 | 59.7 | 88.8 | 5 |
| TypeScript | 211/211 | 8.83 | 8.44 - 9.07 | 17.7 | 2.1x | 52 | 148.4 | 58.9 | 89.5 | 5 |
| Python3 | 211/211 | 90.02 | 89.14 - 90.29 | 180.0 | 21.9x | 164 | 23.8 | 22.7 | 1.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
