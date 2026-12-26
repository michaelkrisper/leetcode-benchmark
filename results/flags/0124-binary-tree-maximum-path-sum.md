# 124. Binary Tree Maximum Path Sum

`maxPathSum(root: TreeNode) -> int`

2026-12-25 23:46 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 10 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 314/314 | 5.14 | 514.0 | 1.0x | 2 | 16.5 | 4.0 | 12.4 | 5 |
| Go | 314/314 | 5.56 | 556.1 | 1.1x | 2 | 37.5 | 6.2 | 31.4 | 5 |
| Rust | 314/314 | 6.82 | 682.2 | 1.3x | 1 | 7.5 | 2.1 | 5.3 | 5 |
| C | 314/314 | 7.62 | 762.2 | 1.5x | 1 | 7.8 | 2.3 | 5.4 | 5 |
| C# | 314/314 | 12.32 | 1231.6 | 2.4x | 44 | 61.0 | 25.2 | 35.7 | 5 |
| Java | 314/314 | 14.73 | 1473.1 | 2.9x | 46 | 84.7 | 46.4 | 38.3 | 5 |
| TypeScript | 314/314 | 32.83 | 3283.4 | 6.4x | 53 | 144.5 | 59.3 | 85.3 | 5 |
| JavaScript | 314/314 | 34.26 | 3425.8 | 6.7x | 51 | 143.7 | 60.0 | 83.7 | 5 |
| Python3 | 314/314 | 153.09 | 15309.0 | 29.8x | 161 | 29.4 | 22.7 | 6.7 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
