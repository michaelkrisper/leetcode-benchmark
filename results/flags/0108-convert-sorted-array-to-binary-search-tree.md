# 108. Convert Sorted Array to Binary Search Tree

`sortedArrayToBST(nums: int[]) -> TreeNode`

2026-12-26 15:37 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 50 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Java | 195/195 | 5.18 | 4.70 - 6.36 | 103.5 | 1.0x | 46 | 88.9 | 46.5 | 42.4 | 5 |
| C | 195/195 | 9.50 | 9.46 - 10.04 | 190.0 | 1.8x | 1 | 3.6 | 2.2 | 1.3 | 5 |
| Rust | 195/195 | 9.69 | 9.65 - 9.81 | 193.9 | 1.9x | 1 | 3.5 | 2.1 | 1.4 | 5 |
| C++ | 195/195 | 11.87 | 11.81 - 11.97 | 237.5 | 2.3x | 2 | 6.8 | 4.1 | 2.7 | 5 |
| TypeScript | 195/195 | 12.42 | 12.25 - 13.03 | 248.4 | 2.4x | 52 | 110.2 | 59.7 | 50.4 | 5 |
| C# | 195/195 | 12.82 | 9.66 - 13.04 | 256.3 | 2.5x | 44 | 44.4 | 25.2 | 19.2 | 5 |
| JavaScript | 195/195 | 14.73 | 14.47 - 14.92 | 294.6 | 2.8x | 52 | 109.9 | 59.5 | 50.5 | 5 |
| Go | 195/195 | 15.35 | 14.97 - 17.32 | 307.0 | 3.0x | 2 | 38.2 | 6.2 | 32.0 | 5 |
| Python3 | 195/195 | 204.85 | 203.24 - 207.61 | 4097.0 | 39.6x | 162 | 27.5 | 22.7 | 4.7 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
