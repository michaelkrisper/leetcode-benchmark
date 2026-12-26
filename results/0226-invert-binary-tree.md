# 226. Invert Binary Tree

`invertTree(root: TreeNode) -> TreeNode`

2026-12-26 14:03 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 10000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 261/261 | 4.04 | 3.97 - 4.10 | 0.4 | 1.0x | 1 | 2.5 | 2.3 | 0.2 | 5 |
| Go | 261/261 | 5.79 | 5.58 - 6.10 | 0.6 | 1.4x | 2 | 38.5 | 6.1 | 32.5 | 5 |
| Java | 261/261 | 7.27 | 6.65 - 7.80 | 0.7 | 1.8x | 48 | 113.2 | 42.8 | 70.4 | 5 |
| C++ | 261/261 | 7.51 | 7.05 - 7.72 | 0.8 | 1.9x | 2 | 4.1 | 4.0 | 0.1 | 5 |
| C# | 261/261 | 9.78 | 9.44 - 9.97 | 1.0 | 2.4x | 38 | 39.3 | 24.1 | 15.2 | 5 |
| Rust | 261/261 | 9.91 | 9.90 - 10.18 | 1.0 | 2.4x | 1 | 2.4 | 2.3 | 0.1 | 5 |
| TypeScript | 261/261 | 15.07 | 14.65 - 16.80 | 1.5 | 3.7x | 54 | 125.5 | 59.7 | 65.8 | 5 |
| JavaScript | 261/261 | 15.62 | 15.57 - 17.00 | 1.6 | 3.9x | 52 | 126.2 | 59.3 | 66.9 | 5 |
| Python3 | 261/261 | 116.17 | 116.02 - 119.57 | 11.6 | 28.7x | 161 | 22.6 | 22.6 | 0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
