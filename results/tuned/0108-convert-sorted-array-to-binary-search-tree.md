# 108. Convert Sorted Array to Binary Search Tree

`sortedArrayToBST(nums: int[]) -> TreeNode`

2026-12-26 14:27 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 50 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 195/195 | 2.81 | 2.80 - 2.82 | 56.1 | 1.0x | 1 | 3.5 | 2.3 | 1.2 | 5 |
| C# | 195/195 | 2.85 | 2.83 - 2.91 | 57.1 | 1.0x | 44 | 44.7 | 25.2 | 19.6 | 5 |
| Go | 195/195 | 2.95 | 2.62 - 3.26 | 59.1 | 1.1x | 2 | 37.9 | 4.2 | 33.8 | 5 |
| C | 195/195 | 3.26 | 3.26 - 3.29 | 65.3 | 1.2x | 1 | 3.6 | 2.3 | 1.3 | 5 |
| C++ | 195/195 | 3.42 | 3.40 - 3.47 | 68.5 | 1.2x | 2 | 6.7 | 4.0 | 2.6 | 5 |
| Java | 195/195 | 4.34 | 3.26 - 4.40 | 86.9 | 1.5x | 47 | 82.2 | 46.6 | 35.6 | 5 |
| TypeScript | 195/195 | 4.49 | 4.45 - 4.74 | 89.9 | 1.6x | 55 | 108.0 | 59.2 | 48.8 | 5 |
| JavaScript | 195/195 | 4.60 | 4.56 - 4.77 | 91.9 | 1.6x | 57 | 107.7 | 59.7 | 48.0 | 5 |
| Python3 | 195/195 | 80.28 | 79.81 - 80.54 | 1605.7 | 28.6x | 161 | 24.2 | 22.8 | 1.4 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
