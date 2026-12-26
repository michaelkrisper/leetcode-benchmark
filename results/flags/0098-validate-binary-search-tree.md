# 98. Validate Binary Search Tree

`isValidBST(root: TreeNode) -> bool`

2026-12-26 15:57 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 80 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 318/318 | 7.54 | 7.52 - 7.57 | 94.2 | 1.0x | 1 | 4.4 | 2.3 | 2.1 | 5 |
| C++ | 318/318 | 7.89 | 7.83 - 8.02 | 98.6 | 1.0x | 2 | 9.0 | 4.2 | 4.9 | 5 |
| Go | 318/318 | 8.62 | 8.32 - 8.73 | 107.8 | 1.1x | 2 | 38.3 | 6.2 | 32.1 | 5 |
| Rust | 318/318 | 10.81 | 10.78 - 10.87 | 135.2 | 1.4x | 1 | 4.3 | 2.1 | 2.2 | 5 |
| C# | 318/318 | 13.08 | 13.04 - 13.19 | 163.6 | 1.7x | 44 | 47.0 | 25.3 | 21.7 | 5 |
| JavaScript | 318/318 | 13.61 | 13.44 - 13.73 | 170.1 | 1.8x | 53 | 113.9 | 59.1 | 54.8 | 5 |
| TypeScript | 318/318 | 14.07 | 13.88 - 14.20 | 175.9 | 1.9x | 57 | 114.2 | 59.8 | 54.4 | 5 |
| Java | 318/318 | 16.99 | 16.45 - 17.67 | 212.4 | 2.3x | 45 | 76.3 | 46.5 | 29.8 | 5 |
| Python3 | 318/318 | 93.59 | 91.04 - 97.23 | 1169.8 | 12.4x | 161 | 25.3 | 22.7 | 2.6 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
