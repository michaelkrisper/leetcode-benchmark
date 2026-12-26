# 101. Symmetric Tree

`isSymmetric(root: TreeNode) -> bool`

2026-12-26 16:03 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 1200 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C# | 315/315 | 4.02 | 3.97 - 4.22 | 3.3 | 1.0x | 44 | 38.7 | 25.2 | 13.5 | 5 |
| Go | 315/315 | 5.76 | 5.58 - 6.08 | 4.8 | 1.4x | 2 | 38.8 | 6.2 | 32.6 | 5 |
| Java | 315/315 | 5.85 | 5.81 - 6.09 | 4.9 | 1.5x | 45 | 77.8 | 46.4 | 31.3 | 5 |
| C++ | 315/315 | 6.21 | 6.13 - 6.27 | 5.2 | 1.5x | 2 | 4.5 | 4.2 | 0.4 | 5 |
| C | 315/315 | 6.52 | 6.42 - 6.65 | 5.4 | 1.6x | 1 | 2.4 | 2.2 | 0.2 | 5 |
| Rust | 315/315 | 8.20 | 7.99 - 8.47 | 6.8 | 2.0x | 1 | 2.2 | 2.1 | 0.1 | 5 |
| TypeScript | 315/315 | 16.83 | 16.60 - 16.87 | 14.0 | 4.2x | 57 | 76.8 | 59.8 | 17.0 | 5 |
| JavaScript | 315/315 | 18.90 | 18.80 - 19.21 | 15.7 | 4.7x | 54 | 76.7 | 59.6 | 17.1 | 5 |
| Python3 | 315/315 | 80.70 | 79.88 - 81.21 | 67.3 | 20.1x | 162 | 23.9 | 22.7 | 1.2 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
