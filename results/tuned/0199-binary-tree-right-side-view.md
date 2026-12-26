# 199. Binary Tree Right Side View

`rightSideView(root: TreeNode) -> list<int>`

2026-12-26 14:40 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 10000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 261/261 | 2.60 | 2.56 - 2.61 | 0.3 | 1.0x | 1 | 2.5 | 2.3 | 0.2 | 5 |
| C++ | 261/261 | 2.77 | 2.73 - 2.78 | 0.3 | 1.1x | 2 | 4.1 | 4.1 | 0.0 | 5 |
| Rust | 261/261 | 3.24 | 3.17 - 3.29 | 0.3 | 1.2x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| C# | 261/261 | 3.80 | 3.63 - 3.99 | 0.4 | 1.5x | 44 | 34.1 | 25.2 | 8.9 | 5 |
| Java | 261/261 | 4.59 | 4.49 - 4.69 | 0.5 | 1.8x | 46 | 96.2 | 46.5 | 49.7 | 5 |
| Go | 261/261 | 4.85 | 4.66 - 5.26 | 0.5 | 1.9x | 2 | 38.8 | 4.2 | 34.7 | 5 |
| JavaScript | 261/261 | 6.55 | 6.30 - 7.02 | 0.7 | 2.5x | 53 | 101.2 | 59.2 | 41.9 | 5 |
| TypeScript | 261/261 | 7.85 | 7.71 - 8.09 | 0.8 | 3.0x | 53 | 102.5 | 59.2 | 43.3 | 5 |
| Python3 | 261/261 | 68.74 | 67.77 - 69.28 | 6.9 | 26.5x | 162 | 24.1 | 22.7 | 1.4 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
