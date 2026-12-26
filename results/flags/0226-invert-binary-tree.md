# 226. Invert Binary Tree

`invertTree(root: TreeNode) -> TreeNode`

2026-12-26 11:09 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 10000 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| Go | 261/261 | 5.43 | 0.5 | 1.0x | 2 | 38.7 | 6.2 | 32.5 | 5 |
| Java | 261/261 | 5.76 | 0.6 | 1.1x | 46 | 79.2 | 46.5 | 32.7 | 5 |
| C | 261/261 | 6.31 | 0.6 | 1.2x | 1 | 2.5 | 2.3 | 0.2 | 5 |
| C++ | 261/261 | 7.60 | 0.8 | 1.4x | 2 | 4.2 | 4.2 | 0.0 | 5 |
| C# | 261/261 | 8.87 | 0.9 | 1.6x | 44 | 34.1 | 25.2 | 8.9 | 5 |
| Rust | 261/261 | 9.02 | 0.9 | 1.7x | 1 | 2.1 | 2.1 | 0.0 | 5 |
| TypeScript | 261/261 | 14.80 | 1.5 | 2.7x | 52 | 125.9 | 59.8 | 66.2 | 5 |
| JavaScript | 261/261 | 15.84 | 1.6 | 2.9x | 51 | 125.4 | 59.7 | 65.7 | 5 |
| Python3 | 261/261 | 112.85 | 11.3 | 20.8x | 162 | 24.0 | 22.8 | 1.2 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
