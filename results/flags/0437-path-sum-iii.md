# 437. Path Sum III

`pathSum(root: TreeNode, targetSum: int) -> int`

2026-12-26 15:35 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 200 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 316/316 | 4.03 | 3.99 - 4.08 | 20.1 | 1.0x | 1 | 2.4 | 2.2 | 0.2 | 5 |
| C++ | 316/316 | 12.01 | 11.96 - 12.14 | 60.0 | 3.0x | 2 | 4.5 | 4.2 | 0.4 | 5 |
| Go | 316/316 | 12.83 | 12.73 - 12.92 | 64.2 | 3.2x | 2 | 37.3 | 6.2 | 31.2 | 5 |
| Rust | 316/316 | 12.97 | 12.88 - 13.13 | 64.8 | 3.2x | 1 | 2.3 | 2.1 | 0.2 | 5 |
| C# | 316/316 | 15.97 | 15.94 - 16.13 | 79.8 | 4.0x | 44 | 36.6 | 25.2 | 11.4 | 5 |
| Java | 316/316 | 27.06 | 26.05 - 28.91 | 135.3 | 6.7x | 46 | 74.2 | 46.4 | 27.8 | 5 |
| JavaScript | 316/316 | 27.83 | 26.98 - 28.91 | 139.2 | 6.9x | 51 | 77.6 | 59.0 | 18.7 | 5 |
| TypeScript | 316/316 | 27.89 | 26.98 - 28.16 | 139.5 | 6.9x | 51 | 77.2 | 59.5 | 17.6 | 5 |
| Python3 | 316/316 | 102.60 | 102.31 - 103.15 | 513.0 | 25.5x | 163 | 23.8 | 22.8 | 1.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
