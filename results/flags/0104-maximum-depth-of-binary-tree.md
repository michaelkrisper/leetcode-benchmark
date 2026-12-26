# 104. Maximum Depth of Binary Tree

`maxDepth(root: TreeNode) -> int`

2026-12-26 16:10 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 100 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 213/213 | 8.25 | 8.17 - 8.55 | 82.5 | 1.0x | 1 | 4.2 | 2.3 | 1.9 | 5 |
| C++ | 213/213 | 8.62 | 8.53 - 8.71 | 86.2 | 1.0x | 2 | 8.8 | 4.2 | 4.6 | 5 |
| Rust | 213/213 | 14.48 | 14.46 - 14.53 | 144.8 | 1.8x | 1 | 4.2 | 2.1 | 2.1 | 5 |
| Go | 213/213 | 14.92 | 14.30 - 15.12 | 149.2 | 1.8x | 2 | 38.3 | 6.3 | 32.1 | 5 |
| TypeScript | 213/213 | 19.83 | 19.59 - 20.27 | 198.3 | 2.4x | 55 | 137.9 | 60.1 | 77.8 | 5 |
| JavaScript | 213/213 | 19.91 | 19.24 - 20.10 | 199.1 | 2.4x | 54 | 137.4 | 59.9 | 77.5 | 5 |
| Java | 213/213 | 20.76 | 19.49 - 21.06 | 207.6 | 2.5x | 45 | 87.0 | 46.4 | 40.6 | 5 |
| C# | 213/213 | 43.69 | 42.72 - 52.00 | 436.9 | 5.3x | 44 | 46.5 | 25.2 | 21.2 | 5 |
| Python3 | 213/213 | 62.73 | 60.86 - 63.60 | 627.3 | 7.6x | 165 | 25.5 | 22.7 | 2.7 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
