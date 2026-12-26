# 102. Binary Tree Level Order Traversal

`levelOrder(root: TreeNode) -> list<list<int>>`

2026-12-26 16:01 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 500 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 211/211 | 7.60 | 7.57 - 7.63 | 15.2 | 1.0x | 1 | 2.7 | 2.2 | 0.4 | 5 |
| C++ | 211/211 | 9.42 | 9.41 - 9.46 | 18.8 | 1.2x | 2 | 5.1 | 4.0 | 1.0 | 5 |
| Go | 211/211 | 14.42 | 13.45 - 15.31 | 28.8 | 1.9x | 2 | 39.6 | 4.2 | 35.4 | 5 |
| Rust | 211/211 | 16.63 | 16.56 - 16.65 | 33.3 | 2.2x | 1 | 2.4 | 2.0 | 0.4 | 5 |
| C# | 211/211 | 18.29 | 18.17 - 18.48 | 36.6 | 2.4x | 44 | 40.8 | 25.2 | 15.6 | 5 |
| TypeScript | 211/211 | 21.14 | 20.34 - 21.66 | 42.3 | 2.8x | 53 | 111.1 | 59.6 | 51.4 | 5 |
| JavaScript | 211/211 | 21.23 | 20.37 - 21.95 | 42.5 | 2.8x | 50 | 111.5 | 60.0 | 51.5 | 5 |
| Java | 211/211 | 22.33 | 20.26 - 23.49 | 44.7 | 2.9x | 45 | 86.9 | 46.4 | 40.5 | 5 |
| Python3 | 211/211 | 100.19 | 99.19 - 100.50 | 200.4 | 13.2x | 164 | 23.8 | 22.7 | 1.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
