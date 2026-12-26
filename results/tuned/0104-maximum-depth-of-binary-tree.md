# 104. Maximum Depth of Binary Tree

`maxDepth(root: TreeNode) -> int`

2026-12-26 14:49 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 100 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 213/213 | 1.54 | 1.53 - 1.58 | 15.4 | 1.0x | 2 | 8.6 | 4.2 | 4.5 | 5 |
| C | 213/213 | 1.59 | 1.58 - 1.64 | 15.9 | 1.0x | 1 | 4.3 | 2.3 | 2.0 | 5 |
| Rust | 213/213 | 1.87 | 1.87 - 1.88 | 18.7 | 1.2x | 1 | 4.0 | 2.3 | 1.7 | 5 |
| Go | 213/213 | 2.56 | 2.28 - 2.82 | 25.6 | 1.7x | 2 | 38.1 | 4.2 | 33.9 | 5 |
| TypeScript | 213/213 | 2.78 | 2.77 - 2.93 | 27.8 | 1.8x | 54 | 143.0 | 59.6 | 83.4 | 5 |
| JavaScript | 213/213 | 2.90 | 2.76 - 3.05 | 29.0 | 1.9x | 55 | 141.6 | 59.3 | 82.3 | 5 |
| Java | 213/213 | 3.01 | 2.79 - 3.24 | 30.1 | 2.0x | 46 | 108.3 | 46.5 | 61.8 | 5 |
| C# | 213/213 | 3.23 | 2.16 - 3.29 | 32.3 | 2.1x | 44 | 46.8 | 25.2 | 21.6 | 5 |
| Python3 | 213/213 | 66.50 | 65.57 - 68.51 | 665.0 | 43.1x | 162 | 24.4 | 22.7 | 1.7 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
