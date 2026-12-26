# 543. Diameter of Binary Tree

`diameterOfBinaryTree(root: TreeNode) -> int`

2026-12-26 13:54 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 80 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 312/312 | 10.20 | 10.01 - 10.23 | 127.5 | 1.0x | 1 | 4.2 | 2.2 | 2.0 | 5 |
| C++ | 312/312 | 11.16 | 11.09 - 11.36 | 139.4 | 1.1x | 2 | 9.1 | 4.1 | 5.0 | 5 |
| Rust | 312/312 | 16.38 | 16.32 - 16.41 | 204.7 | 1.6x | 1 | 3.8 | 2.3 | 1.5 | 5 |
| C# | 312/312 | 23.56 | 22.55 - 25.24 | 294.5 | 2.3x | 38 | 49.0 | 24.1 | 24.9 | 5 |
| TypeScript | 312/312 | 25.27 | 25.12 - 26.30 | 315.9 | 2.5x | 52 | 133.1 | 59.9 | 73.2 | 5 |
| Go | 312/312 | 25.58 | 22.81 - 27.04 | 319.7 | 2.5x | 2 | 37.9 | 6.1 | 31.8 | 5 |
| JavaScript | 312/312 | 26.15 | 25.50 - 26.29 | 326.8 | 2.6x | 53 | 132.1 | 59.2 | 73.0 | 5 |
| Java | 312/312 | 28.81 | 26.39 - 29.14 | 360.1 | 2.8x | 47 | 168.9 | 42.9 | 126.0 | 5 |
| Python3 | 312/312 | 199.69 | 198.68 - 205.27 | 2496.1 | 19.6x | 161 | 24.2 | 22.6 | 1.6 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
