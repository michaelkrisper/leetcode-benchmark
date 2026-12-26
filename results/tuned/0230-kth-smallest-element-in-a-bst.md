# 230. Kth Smallest Element in a BST

`kthSmallest(root: TreeNode, k: int) -> int`

2026-12-26 14:48 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 100 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 210/210 | 1.22 | 1.21 - 1.22 | 12.2 | 1.0x | 1 | 4.3 | 2.3 | 2.0 | 5 |
| C++ | 210/210 | 1.25 | 1.23 - 1.26 | 12.5 | 1.0x | 2 | 8.7 | 4.2 | 4.5 | 5 |
| Rust | 210/210 | 1.77 | 1.77 - 1.82 | 17.7 | 1.5x | 1 | 4.1 | 2.3 | 1.7 | 5 |
| C# | 210/210 | 1.79 | 1.73 - 1.84 | 17.9 | 1.5x | 44 | 46.1 | 25.2 | 20.9 | 5 |
| Java | 210/210 | 2.06 | 1.97 - 2.16 | 20.6 | 1.7x | 46 | 104.5 | 46.5 | 58.1 | 5 |
| Go | 210/210 | 2.35 | 2.27 - 2.53 | 23.5 | 1.9x | 2 | 38.2 | 6.2 | 32.1 | 5 |
| TypeScript | 210/210 | 2.41 | 2.40 - 2.57 | 24.1 | 2.0x | 51 | 144.6 | 59.5 | 85.1 | 5 |
| JavaScript | 210/210 | 2.53 | 2.41 - 2.66 | 25.3 | 2.1x | 53 | 144.6 | 59.5 | 85.1 | 5 |
| Python3 | 210/210 | 67.90 | 67.36 - 67.98 | 679.0 | 55.6x | 164 | 25.3 | 22.7 | 2.6 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
