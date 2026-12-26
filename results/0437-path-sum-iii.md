# 437. Path Sum III

`pathSum(root: TreeNode, targetSum: int) -> int`

2026-12-26 13:25 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 200 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 316/316 | 3.87 | 3.82 - 3.90 | 19.4 | 1.0x | 1 | 2.4 | 2.3 | 0.1 | 5 |
| C++ | 316/316 | 11.92 | 11.85 - 11.95 | 59.6 | 3.1x | 2 | 4.5 | 4.1 | 0.5 | 5 |
| Go | 316/316 | 13.34 | 13.18 - 13.40 | 66.7 | 3.4x | 2 | 37.5 | 6.1 | 31.3 | 5 |
| Rust | 316/316 | 13.81 | 13.77 - 13.89 | 69.0 | 3.6x | 1 | 2.4 | 2.2 | 0.2 | 5 |
| Java | 316/316 | 27.01 | 25.86 - 27.39 | 135.1 | 7.0x | 47 | 75.8 | 43.0 | 32.7 | 5 |
| JavaScript | 316/316 | 28.29 | 26.84 - 28.46 | 141.4 | 7.3x | 57 | 76.8 | 59.9 | 16.9 | 5 |
| TypeScript | 316/316 | 28.97 | 27.84 - 29.89 | 144.9 | 7.5x | 51 | 78.1 | 60.0 | 18.1 | 5 |
| C# | 316/316 | 52.36 | 42.13 - 58.96 | 261.8 | 13.5x | 38 | 38.8 | 24.1 | 14.8 | 5 |
| Python3 | 316/316 | 104.53 | 103.74 - 107.57 | 522.7 | 27.0x | 163 | 22.7 | 22.6 | 0.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
