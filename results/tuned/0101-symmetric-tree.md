# 101. Symmetric Tree

`isSymmetric(root: TreeNode) -> bool`

2026-12-26 14:43 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 1200 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 315/315 | 2.17 | 2.16 - 2.19 | 1.8 | 1.0x | 2 | 4.4 | 4.0 | 0.4 | 5 |
| C | 315/315 | 2.30 | 2.29 - 2.30 | 1.9 | 1.1x | 1 | 2.4 | 2.3 | 0.1 | 5 |
| Rust | 315/315 | 2.41 | 2.41 - 2.44 | 2.0 | 1.1x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| C# | 315/315 | 3.07 | 3.06 - 3.10 | 2.6 | 1.4x | 44 | 38.7 | 25.2 | 13.5 | 5 |
| Go | 315/315 | 3.15 | 2.90 - 3.51 | 2.6 | 1.4x | 3 | 38.3 | 4.2 | 34.1 | 5 |
| Java | 315/315 | 4.48 | 4.45 - 4.59 | 3.7 | 2.1x | 46 | 112.7 | 46.4 | 66.3 | 5 |
| TypeScript | 315/315 | 8.36 | 8.31 - 8.48 | 7.0 | 3.8x | 51 | 97.5 | 59.6 | 37.9 | 5 |
| JavaScript | 315/315 | 8.46 | 8.40 - 8.55 | 7.0 | 3.9x | 58 | 97.8 | 59.5 | 38.3 | 5 |
| Python3 | 315/315 | 81.10 | 80.84 - 82.11 | 67.6 | 37.3x | 164 | 24.0 | 22.7 | 1.3 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
