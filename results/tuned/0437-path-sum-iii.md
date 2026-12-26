# 437. Path Sum III

`pathSum(root: TreeNode, targetSum: int) -> int`

2026-12-26 14:27 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 200 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 316/316 | 2.21 | 2.18 - 2.21 | 11.0 | 1.0x | 1 | 2.4 | 2.3 | 0.1 | 5 |
| C++ | 316/316 | 2.27 | 2.26 - 2.28 | 11.3 | 1.0x | 2 | 4.4 | 4.2 | 0.2 | 5 |
| Rust | 316/316 | 2.35 | 2.35 - 2.37 | 11.8 | 1.1x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| Go | 316/316 | 3.52 | 3.51 - 3.64 | 17.6 | 1.6x | 2 | 37.5 | 6.2 | 31.4 | 5 |
| C# | 316/316 | 4.61 | 4.59 - 4.65 | 23.0 | 2.1x | 45 | 37.3 | 25.2 | 12.0 | 5 |
| Java | 316/316 | 5.20 | 4.83 - 9.25 | 26.0 | 2.4x | 46 | 80.1 | 46.5 | 33.6 | 5 |
| TypeScript | 316/316 | 7.15 | 7.11 - 7.26 | 35.8 | 3.2x | 52 | 78.7 | 59.3 | 19.4 | 5 |
| JavaScript | 316/316 | 7.18 | 7.11 - 7.34 | 35.9 | 3.3x | 57 | 78.4 | 59.0 | 19.4 | 5 |
| Python3 | 316/316 | 80.11 | 79.96 - 80.16 | 400.5 | 36.3x | 163 | 23.9 | 22.7 | 1.2 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
