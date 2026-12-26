# 98. Validate Binary Search Tree

`isValidBST(root: TreeNode) -> bool`

2026-12-26 11:26 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.08 cores

Bench: 80 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 318/318 | 7.68 | 96.0 | 1.0x | 1 | 4.4 | 2.2 | 2.2 | 5 |
| C++ | 318/318 | 8.32 | 104.0 | 1.1x | 2 | 8.9 | 4.0 | 4.9 | 5 |
| Go | 318/318 | 8.63 | 107.9 | 1.1x | 2 | 38.3 | 6.2 | 32.0 | 5 |
| Rust | 318/318 | 11.04 | 138.0 | 1.4x | 1 | 4.2 | 2.1 | 2.1 | 5 |
| C# | 318/318 | 13.54 | 169.3 | 1.8x | 44 | 46.9 | 25.3 | 21.7 | 5 |
| JavaScript | 318/318 | 14.31 | 178.8 | 1.9x | 52 | 118.6 | 58.4 | 60.2 | 5 |
| TypeScript | 318/318 | 14.51 | 181.4 | 1.9x | 55 | 118.2 | 59.6 | 58.6 | 5 |
| Java | 318/318 | 16.63 | 207.9 | 2.2x | 47 | 76.4 | 46.6 | 29.9 | 5 |
| Python3 | 318/318 | 103.55 | 1294.3 | 13.5x | 177 | 25.3 | 22.7 | 2.5 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
