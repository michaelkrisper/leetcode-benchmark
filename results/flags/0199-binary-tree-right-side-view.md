# 199. Binary Tree Right Side View

`rightSideView(root: TreeNode) -> list<int>`

2026-12-26 15:59 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 10000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 261/261 | 6.73 | 6.53 - 6.88 | 0.7 | 1.0x | 1 | 2.5 | 2.2 | 0.2 | 5 |
| C++ | 261/261 | 8.91 | 8.69 - 9.07 | 0.9 | 1.3x | 2 | 4.2 | 4.1 | 0.0 | 5 |
| TypeScript | 261/261 | 13.61 | 12.94 - 14.00 | 1.4 | 2.0x | 58 | 80.7 | 59.1 | 21.5 | 5 |
| JavaScript | 261/261 | 13.63 | 13.31 - 14.11 | 1.4 | 2.0x | 53 | 80.0 | 59.3 | 20.7 | 5 |
| Java | 261/261 | 18.42 | 17.62 - 20.32 | 1.8 | 2.7x | 47 | 83.9 | 46.6 | 37.3 | 5 |
| Rust | 261/261 | 21.35 | 21.02 - 22.75 | 2.1 | 3.2x | 1 | 2.3 | 2.1 | 0.1 | 5 |
| Go | 261/261 | 24.12 | 22.56 - 27.69 | 2.4 | 3.6x | 2 | 39.0 | 4.1 | 34.9 | 5 |
| C# | 261/261 | 40.82 | 39.87 - 40.94 | 4.1 | 6.1x | 44 | 34.0 | 25.3 | 8.7 | 5 |
| Python3 | 261/261 | 67.82 | 67.48 - 68.79 | 6.8 | 10.1x | 162 | 24.0 | 22.7 | 1.3 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
