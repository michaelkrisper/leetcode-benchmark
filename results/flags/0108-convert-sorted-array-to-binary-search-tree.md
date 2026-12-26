# 108. Convert Sorted Array to Binary Search Tree

`sortedArrayToBST(nums: int[]) -> TreeNode`

2026-12-25 23:45 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 50 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| Java | 195/195 | 5.20 | 103.9 | 1.0x | 46 | 85.9 | 46.4 | 39.6 | 5 |
| C | 195/195 | 9.49 | 189.9 | 1.8x | 1 | 3.5 | 2.2 | 1.3 | 5 |
| Rust | 195/195 | 9.66 | 193.1 | 1.9x | 1 | 3.4 | 2.1 | 1.4 | 5 |
| C# | 195/195 | 9.92 | 198.3 | 1.9x | 44 | 44.1 | 25.2 | 18.9 | 5 |
| C++ | 195/195 | 11.87 | 237.4 | 2.3x | 2 | 6.7 | 4.0 | 2.7 | 5 |
| TypeScript | 195/195 | 12.62 | 252.5 | 2.4x | 54 | 109.4 | 59.2 | 50.1 | 5 |
| JavaScript | 195/195 | 14.64 | 292.9 | 2.8x | 50 | 109.3 | 59.0 | 50.3 | 5 |
| Go | 195/195 | 16.07 | 321.5 | 3.1x | 2 | 40.1 | 6.2 | 33.9 | 5 |
| Python3 | 195/195 | 226.37 | 4527.4 | 43.6x | 161 | 27.4 | 22.7 | 4.7 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
