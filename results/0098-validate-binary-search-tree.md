# 98. Validate Binary Search Tree

`isValidBST(root: TreeNode) -> bool`

2026-12-26 13:50 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 80 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 318/318 | 7.51 | 7.49 - 7.59 | 93.8 | 1.0x | 1 | 4.4 | 2.3 | 2.1 | 5 |
| C++ | 318/318 | 8.32 | 8.25 - 8.40 | 104.0 | 1.1x | 2 | 9.0 | 4.2 | 4.9 | 5 |
| Go | 318/318 | 8.47 | 8.24 - 8.64 | 105.9 | 1.1x | 2 | 38.4 | 4.2 | 34.2 | 5 |
| Rust | 318/318 | 12.11 | 12.08 - 12.17 | 151.4 | 1.6x | 1 | 4.5 | 2.2 | 2.3 | 5 |
| C# | 318/318 | 12.15 | 11.84 - 13.55 | 151.9 | 1.6x | 38 | 50.7 | 24.1 | 26.6 | 5 |
| JavaScript | 318/318 | 13.57 | 13.54 - 13.74 | 169.6 | 1.8x | 52 | 114.2 | 59.5 | 54.7 | 5 |
| TypeScript | 318/318 | 14.04 | 13.92 - 14.23 | 175.5 | 1.9x | 55 | 113.1 | 59.1 | 54.0 | 5 |
| Java | 318/318 | 16.11 | 15.18 - 16.86 | 201.4 | 2.1x | 47 | 79.7 | 42.8 | 36.8 | 5 |
| Python3 | 318/318 | 145.52 | 142.41 - 151.49 | 1819.0 | 19.4x | 161 | 24.2 | 22.5 | 1.6 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
