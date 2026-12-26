# 104. Maximum Depth of Binary Tree

`maxDepth(root: TreeNode) -> int`

2026-12-26 14:02 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 100 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 213/213 | 8.47 | 8.34 - 8.57 | 84.7 | 1.0x | 1 | 4.2 | 2.3 | 1.9 | 5 |
| C++ | 213/213 | 8.57 | 8.46 - 8.60 | 85.7 | 1.0x | 2 | 8.8 | 4.2 | 4.6 | 5 |
| Go | 213/213 | 14.52 | 13.77 - 15.37 | 145.2 | 1.7x | 2 | 38.3 | 6.1 | 32.2 | 5 |
| Rust | 213/213 | 15.82 | 15.80 - 15.86 | 158.2 | 1.9x | 1 | 4.3 | 2.2 | 2.1 | 5 |
| JavaScript | 213/213 | 19.17 | 19.11 - 20.10 | 191.7 | 2.3x | 55 | 137.5 | 59.3 | 78.2 | 5 |
| TypeScript | 213/213 | 19.44 | 18.73 - 20.40 | 194.4 | 2.3x | 57 | 137.6 | 59.5 | 78.1 | 5 |
| Java | 213/213 | 20.50 | 19.30 - 22.33 | 205.0 | 2.4x | 48 | 133.4 | 42.9 | 90.4 | 5 |
| C# | 213/213 | 47.14 | 43.96 - 63.68 | 471.4 | 5.6x | 38 | 49.7 | 24.1 | 25.6 | 5 |
| Python3 | 213/213 | 81.78 | 79.59 - 85.05 | 817.8 | 9.7x | 161 | 24.2 | 22.6 | 1.5 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
