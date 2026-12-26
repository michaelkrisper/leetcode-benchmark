# 101. Symmetric Tree

`isSymmetric(root: TreeNode) -> bool`

2026-12-26 13:58 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 1200 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C# | 315/315 | 5.65 | 5.37 - 6.14 | 4.7 | 1.0x | 38 | 41.5 | 24.1 | 17.4 | 5 |
| Java | 315/315 | 5.87 | 5.80 - 6.27 | 4.9 | 1.0x | 47 | 127.1 | 42.9 | 84.2 | 5 |
| Go | 315/315 | 6.08 | 5.91 - 6.26 | 5.1 | 1.1x | 2 | 38.7 | 4.1 | 34.6 | 5 |
| C++ | 315/315 | 6.17 | 6.16 - 6.52 | 5.1 | 1.1x | 2 | 4.5 | 4.2 | 0.4 | 5 |
| C | 315/315 | 7.08 | 6.99 - 7.18 | 5.9 | 1.3x | 1 | 2.4 | 2.3 | 0.1 | 5 |
| Rust | 315/315 | 8.02 | 7.98 - 8.08 | 6.7 | 1.4x | 1 | 2.4 | 2.2 | 0.2 | 5 |
| TypeScript | 315/315 | 17.02 | 16.77 - 18.42 | 14.2 | 3.0x | 51 | 76.9 | 59.2 | 17.7 | 5 |
| JavaScript | 315/315 | 19.00 | 18.80 - 19.35 | 15.8 | 3.4x | 52 | 76.2 | 59.6 | 16.6 | 5 |
| Python3 | 315/315 | 108.59 | 108.09 - 109.17 | 90.5 | 19.2x | 163 | 22.6 | 22.6 | 0.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
