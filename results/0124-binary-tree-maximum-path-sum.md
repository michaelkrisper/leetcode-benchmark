# 124. Binary Tree Maximum Path Sum

`maxPathSum(root: TreeNode) -> int`

2026-12-26 13:33 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 10 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 314/314 | 5.21 | 5.17 - 5.48 | 521.4 | 1.0x | 2 | 16.5 | 4.0 | 12.4 | 5 |
| Go | 314/314 | 5.55 | 5.49 - 5.72 | 555.0 | 1.1x | 2 | 37.5 | 6.1 | 31.4 | 5 |
| C | 314/314 | 5.57 | 5.55 - 5.61 | 556.5 | 1.1x | 1 | 9.1 | 2.3 | 6.8 | 5 |
| Rust | 314/314 | 7.54 | 7.48 - 7.58 | 753.7 | 1.4x | 1 | 7.7 | 2.3 | 5.5 | 5 |
| C# | 314/314 | 15.09 | 15.05 - 15.33 | 1509.2 | 2.9x | 38 | 93.9 | 24.1 | 69.8 | 5 |
| Java | 314/314 | 17.35 | 14.21 - 19.33 | 1734.8 | 3.3x | 47 | 133.2 | 42.9 | 90.2 | 5 |
| TypeScript | 314/314 | 32.92 | 30.64 - 34.08 | 3291.7 | 6.3x | 55 | 142.3 | 59.3 | 82.9 | 5 |
| JavaScript | 314/314 | 33.05 | 32.22 - 36.70 | 3305.2 | 6.3x | 58 | 140.5 | 59.6 | 80.9 | 5 |
| Python3 | 314/314 | 199.30 | 198.21 - 199.91 | 19929.9 | 38.2x | 164 | 28.2 | 22.6 | 5.7 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
