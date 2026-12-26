# 226. Invert Binary Tree

`invertTree(root: TreeNode) -> TreeNode`

2026-12-26 16:11 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 10000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Go | 261/261 | 5.78 | 5.41 - 5.93 | 0.6 | 1.0x | 2 | 38.7 | 4.2 | 34.6 | 5 |
| Java | 261/261 | 5.95 | 5.64 - 6.86 | 0.6 | 1.0x | 46 | 76.1 | 46.4 | 29.7 | 5 |
| C | 261/261 | 6.38 | 6.32 - 6.40 | 0.6 | 1.1x | 1 | 2.5 | 2.3 | 0.2 | 5 |
| C++ | 261/261 | 7.19 | 7.06 - 7.89 | 0.7 | 1.2x | 2 | 4.2 | 4.1 | 0.0 | 5 |
| C# | 261/261 | 8.84 | 8.78 - 9.05 | 0.9 | 1.5x | 44 | 34.1 | 25.2 | 8.9 | 5 |
| Rust | 261/261 | 8.85 | 8.83 - 10.08 | 0.9 | 1.5x | 1 | 2.2 | 2.1 | 0.1 | 5 |
| TypeScript | 261/261 | 14.80 | 14.50 - 14.97 | 1.5 | 2.6x | 55 | 125.7 | 60.1 | 65.6 | 5 |
| JavaScript | 261/261 | 15.59 | 15.53 - 15.97 | 1.6 | 2.7x | 52 | 126.3 | 59.9 | 66.4 | 5 |
| Python3 | 261/261 | 110.44 | 110.19 - 114.36 | 11.0 | 19.1x | 162 | 24.0 | 22.7 | 1.3 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
