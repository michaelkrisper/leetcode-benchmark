# 199. Binary Tree Right Side View

`rightSideView(root: TreeNode) -> list<int>`

2026-12-26 13:50 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 10000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 261/261 | 6.69 | 6.63 - 6.80 | 0.7 | 1.0x | 1 | 2.5 | 2.2 | 0.3 | 5 |
| C++ | 261/261 | 8.13 | 7.60 - 9.50 | 0.8 | 1.2x | 2 | 4.1 | 4.1 | -0.0 | 5 |
| TypeScript | 261/261 | 13.32 | 12.80 - 14.14 | 1.3 | 2.0x | 53 | 79.8 | 59.4 | 20.4 | 5 |
| JavaScript | 261/261 | 13.69 | 13.02 - 14.14 | 1.4 | 2.0x | 52 | 80.4 | 59.8 | 20.6 | 5 |
| Java | 261/261 | 18.38 | 17.67 - 20.52 | 1.8 | 2.7x | 48 | 132.4 | 42.8 | 89.6 | 5 |
| Go | 261/261 | 22.95 | 21.44 - 23.59 | 2.3 | 3.4x | 2 | 39.0 | 4.1 | 34.9 | 5 |
| Rust | 261/261 | 24.98 | 24.92 - 25.21 | 2.5 | 3.7x | 1 | 2.4 | 2.2 | 0.1 | 5 |
| C# | 261/261 | 34.05 | 33.44 - 36.64 | 3.4 | 5.1x | 38 | 39.0 | 24.1 | 15.0 | 5 |
| Python3 | 261/261 | 96.41 | 95.80 - 97.02 | 9.6 | 14.4x | 162 | 22.6 | 22.6 | 0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
