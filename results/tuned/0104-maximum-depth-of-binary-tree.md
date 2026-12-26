# 104. Maximum Depth of Binary Tree

`maxDepth(root: TreeNode) -> int`

2026-12-26 16:22 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 100 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 213/213 | 1.54 | 1.51 - 1.58 | 15.4 | 1.0x | 2 | 8.7 | 4.2 | 4.5 | 5 |
| C | 213/213 | 1.59 | 1.58 - 1.61 | 15.9 | 1.0x | 1 | 4.3 | 2.3 | 2.0 | 5 |
| Rust | 213/213 | 1.87 | 1.87 - 1.88 | 18.7 | 1.2x | 1 | 4.2 | 2.3 | 1.8 | 5 |
| Go | 213/213 | 2.55 | 2.38 - 3.13 | 25.5 | 1.7x | 2 | 38.0 | 4.2 | 33.9 | 5 |
| JavaScript | 213/213 | 2.81 | 2.76 - 2.91 | 28.1 | 1.8x | 54 | 142.5 | 59.3 | 83.2 | 5 |
| TypeScript | 213/213 | 2.87 | 2.81 - 2.95 | 28.7 | 1.9x | 53 | 143.8 | 59.2 | 84.6 | 5 |
| Java | 213/213 | 2.94 | 2.82 - 3.10 | 29.4 | 1.9x | 45 | 109.8 | 46.5 | 63.4 | 5 |
| C# | 213/213 | 3.32 | 2.15 - 11.63 | 33.2 | 2.2x | 44 | 46.7 | 25.2 | 21.4 | 5 |
| Python3 | 213/213 | 62.86 | 61.63 - 63.20 | 628.6 | 40.7x | 161 | 25.4 | 22.7 | 2.7 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
