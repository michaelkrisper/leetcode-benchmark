# 98. Validate Binary Search Tree

`isValidBST(root: TreeNode) -> bool`

2026-12-26 14:46 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 80 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 318/318 | 2.37 | 2.29 - 2.42 | 29.6 | 1.0x | 1 | 4.6 | 2.3 | 2.3 | 5 |
| Go | 318/318 | 3.18 | 3.13 - 3.33 | 39.8 | 1.3x | 2 | 38.3 | 6.2 | 32.2 | 5 |
| C++ | 318/318 | 3.39 | 3.34 - 3.40 | 42.4 | 1.4x | 2 | 8.8 | 4.2 | 4.6 | 5 |
| Rust | 318/318 | 3.70 | 3.65 - 3.71 | 46.3 | 1.6x | 1 | 4.3 | 2.3 | 2.0 | 5 |
| C# | 318/318 | 3.80 | 3.71 - 4.02 | 47.5 | 1.6x | 44 | 47.4 | 25.2 | 22.2 | 5 |
| Java | 318/318 | 3.87 | 3.44 - 4.14 | 48.4 | 1.6x | 46 | 105.8 | 46.5 | 59.3 | 5 |
| JavaScript | 318/318 | 4.90 | 4.80 - 5.03 | 61.2 | 2.1x | 55 | 147.1 | 59.3 | 87.8 | 5 |
| TypeScript | 318/318 | 4.92 | 4.81 - 5.06 | 61.5 | 2.1x | 56 | 147.5 | 60.0 | 87.5 | 5 |
| Python3 | 318/318 | 86.62 | 85.15 - 89.23 | 1082.8 | 36.6x | 161 | 25.5 | 22.7 | 2.7 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
