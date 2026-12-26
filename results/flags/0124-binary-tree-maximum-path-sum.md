# 124. Binary Tree Maximum Path Sum

`maxPathSum(root: TreeNode) -> int`

2026-12-26 15:41 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 10 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 314/314 | 5.14 | 5.12 - 5.33 | 514.1 | 1.0x | 2 | 16.4 | 4.0 | 12.4 | 5 |
| Go | 314/314 | 5.45 | 5.38 - 5.63 | 545.3 | 1.1x | 2 | 37.7 | 6.2 | 31.4 | 5 |
| Rust | 314/314 | 6.87 | 6.73 - 6.90 | 686.8 | 1.3x | 1 | 7.5 | 2.1 | 5.4 | 5 |
| C | 314/314 | 7.57 | 7.52 - 7.65 | 757.2 | 1.5x | 1 | 7.7 | 2.2 | 5.5 | 5 |
| C# | 314/314 | 12.27 | 12.05 - 12.83 | 1227.3 | 2.4x | 44 | 60.3 | 25.2 | 35.1 | 5 |
| Java | 314/314 | 17.25 | 14.56 - 20.48 | 1724.6 | 3.4x | 45 | 90.9 | 46.4 | 44.5 | 5 |
| JavaScript | 314/314 | 33.17 | 30.64 - 36.45 | 3317.2 | 6.5x | 51 | 143.0 | 59.4 | 83.7 | 5 |
| TypeScript | 314/314 | 33.65 | 31.22 - 37.43 | 3365.0 | 6.5x | 52 | 141.4 | 59.4 | 82.0 | 5 |
| Python3 | 314/314 | 154.38 | 153.92 - 154.90 | 15438.0 | 30.0x | 163 | 29.4 | 22.7 | 6.7 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
