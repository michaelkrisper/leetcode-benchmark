# 230. Kth Smallest Element in a BST

`kthSmallest(root: TreeNode, k: int) -> int`

2026-12-26 13:59 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 100 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 210/210 | 8.83 | 8.80 - 8.88 | 88.3 | 1.0x | 1 | 4.2 | 2.3 | 1.9 | 5 |
| C++ | 210/210 | 9.03 | 8.88 - 9.19 | 90.3 | 1.0x | 2 | 8.8 | 4.0 | 4.7 | 5 |
| Go | 210/210 | 9.55 | 9.42 - 11.02 | 95.5 | 1.1x | 2 | 38.7 | 6.1 | 32.6 | 5 |
| Java | 210/210 | 14.55 | 14.23 - 14.77 | 145.5 | 1.6x | 48 | 86.9 | 42.9 | 44.1 | 5 |
| C# | 210/210 | 14.66 | 14.30 - 15.77 | 146.6 | 1.7x | 38 | 51.2 | 24.1 | 27.2 | 5 |
| Rust | 210/210 | 14.94 | 14.91 - 14.97 | 149.4 | 1.7x | 1 | 4.2 | 2.2 | 2.0 | 5 |
| JavaScript | 210/210 | 15.85 | 15.60 - 16.34 | 158.5 | 1.8x | 54 | 131.6 | 59.7 | 71.9 | 5 |
| TypeScript | 210/210 | 16.12 | 15.66 - 16.30 | 161.2 | 1.8x | 57 | 131.8 | 59.7 | 72.2 | 5 |
| Python3 | 210/210 | 138.84 | 137.24 - 148.85 | 1388.4 | 15.7x | 163 | 24.2 | 22.6 | 1.6 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
