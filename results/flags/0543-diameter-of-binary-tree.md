# 543. Diameter of Binary Tree

`diameterOfBinaryTree(root: TreeNode) -> int`

2026-12-26 11:00 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.09 cores

Bench: 80 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 312/312 | 10.01 | 125.2 | 1.0x | 1 | 4.2 | 2.3 | 1.9 | 5 |
| C++ | 312/312 | 11.16 | 139.5 | 1.1x | 2 | 8.8 | 4.1 | 4.7 | 5 |
| Rust | 312/312 | 15.29 | 191.2 | 1.5x | 1 | 3.7 | 2.1 | 1.6 | 5 |
| C# | 312/312 | 21.34 | 266.8 | 2.1x | 44 | 45.7 | 25.3 | 20.5 | 5 |
| Go | 312/312 | 24.50 | 306.2 | 2.4x | 2 | 37.8 | 4.2 | 33.6 | 5 |
| TypeScript | 312/312 | 24.93 | 311.6 | 2.5x | 52 | 133.8 | 59.8 | 74.0 | 5 |
| JavaScript | 312/312 | 25.40 | 317.5 | 2.5x | 52 | 132.7 | 59.9 | 72.8 | 5 |
| Java | 312/312 | 29.64 | 370.5 | 3.0x | 48 | 121.1 | 46.5 | 74.6 | 5 |
| Python3 | 312/312 | 154.17 | 1927.1 | 15.4x | 161 | 25.4 | 22.7 | 2.7 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
