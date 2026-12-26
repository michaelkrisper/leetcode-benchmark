# 124. Binary Tree Maximum Path Sum

`maxPathSum(root: TreeNode) -> int`

2026-12-26 14:33 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 10 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 314/314 | 0.80 | 0.80 - 0.82 | 79.7 | 1.0x | 2 | 15.4 | 4.2 | 11.2 | 5 |
| C | 314/314 | 0.85 | 0.83 - 0.86 | 85.2 | 1.1x | 1 | 8.1 | 2.3 | 5.7 | 5 |
| Rust | 314/314 | 0.99 | 0.98 - 0.99 | 99.3 | 1.2x | 1 | 7.7 | 2.3 | 5.4 | 5 |
| Go | 314/314 | 1.10 | 1.07 - 1.17 | 110.5 | 1.4x | 2 | 38.0 | 4.2 | 33.9 | 5 |
| TypeScript | 314/314 | 1.93 | 1.87 - 1.96 | 192.9 | 2.4x | 53 | 158.8 | 59.7 | 99.1 | 5 |
| JavaScript | 314/314 | 1.94 | 1.92 - 2.10 | 193.7 | 2.4x | 52 | 158.2 | 59.7 | 98.5 | 5 |
| Java | 314/314 | 2.42 | 2.37 - 2.82 | 241.7 | 3.0x | 45 | 96.4 | 46.4 | 49.9 | 5 |
| C# | 314/314 | 3.22 | 2.95 - 3.61 | 322.0 | 4.0x | 44 | 72.2 | 25.2 | 47.0 | 5 |
| Python3 | 314/314 | 44.80 | 44.14 - 45.54 | 4479.6 | 56.2x | 162 | 29.2 | 22.7 | 6.5 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
