# 101. Symmetric Tree

`isSymmetric(root: TreeNode) -> bool`

2026-12-26 11:06 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 1200 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C# | 315/315 | 4.13 | 3.4 | 1.0x | 44 | 38.7 | 25.2 | 13.5 | 5 |
| Go | 315/315 | 5.89 | 4.9 | 1.4x | 2 | 38.7 | 6.2 | 32.5 | 5 |
| Java | 315/315 | 6.03 | 5.0 | 1.5x | 45 | 76.0 | 46.4 | 29.6 | 5 |
| C++ | 315/315 | 6.14 | 5.1 | 1.5x | 2 | 4.5 | 4.0 | 0.6 | 5 |
| C | 315/315 | 6.45 | 5.4 | 1.6x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| Rust | 315/315 | 8.03 | 6.7 | 1.9x | 1 | 2.2 | 2.1 | 0.1 | 5 |
| TypeScript | 315/315 | 16.68 | 13.9 | 4.0x | 56 | 76.3 | 60.0 | 16.3 | 5 |
| JavaScript | 315/315 | 19.03 | 15.9 | 4.6x | 55 | 76.9 | 58.8 | 18.0 | 5 |
| Python3 | 315/315 | 80.56 | 67.1 | 19.5x | 167 | 24.0 | 22.7 | 1.2 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
