# 108. Convert Sorted Array to Binary Search Tree

`sortedArrayToBST(nums: int[]) -> TreeNode`

2026-12-26 13:28 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 50 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Java | 195/195 | 5.98 | 4.56 - 6.86 | 119.7 | 1.0x | 48 | 109.8 | 42.9 | 66.9 | 5 |
| C | 195/195 | 9.08 | 9.03 - 9.25 | 181.5 | 1.5x | 1 | 3.7 | 2.3 | 1.4 | 5 |
| Rust | 195/195 | 11.46 | 11.44 - 11.49 | 229.3 | 1.9x | 1 | 3.6 | 2.2 | 1.4 | 5 |
| C++ | 195/195 | 12.22 | 12.18 - 12.39 | 244.4 | 2.0x | 2 | 6.8 | 4.2 | 2.6 | 5 |
| TypeScript | 195/195 | 12.49 | 12.11 - 12.79 | 249.8 | 2.1x | 57 | 108.9 | 59.3 | 49.7 | 5 |
| JavaScript | 195/195 | 14.64 | 14.31 - 15.78 | 292.8 | 2.4x | 54 | 109.9 | 59.1 | 50.9 | 5 |
| Go | 195/195 | 17.87 | 14.81 - 18.19 | 357.4 | 3.0x | 2 | 38.1 | 4.1 | 34.0 | 5 |
| C# | 195/195 | 18.83 | 18.39 - 19.16 | 376.7 | 3.1x | 38 | 45.1 | 24.1 | 21.0 | 5 |
| Python3 | 195/195 | 209.40 | 207.23 - 213.10 | 4188.1 | 35.0x | 166 | 26.2 | 22.6 | 3.6 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
