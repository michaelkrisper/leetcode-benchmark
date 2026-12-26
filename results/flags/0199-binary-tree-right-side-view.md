# 199. Binary Tree Right Side View

`rightSideView(root: TreeNode) -> list<int>`

2026-12-26 11:03 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 10000 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 261/261 | 6.65 | 0.7 | 1.0x | 1 | 2.5 | 2.2 | 0.3 | 5 |
| C++ | 261/261 | 8.85 | 0.9 | 1.3x | 2 | 4.1 | 4.0 | 0.1 | 5 |
| JavaScript | 261/261 | 13.33 | 1.3 | 2.0x | 57 | 80.3 | 59.3 | 21.0 | 5 |
| TypeScript | 261/261 | 13.66 | 1.4 | 2.1x | 53 | 79.9 | 59.8 | 20.1 | 5 |
| Java | 261/261 | 19.12 | 1.9 | 2.9x | 47 | 86.8 | 46.5 | 40.3 | 5 |
| Rust | 261/261 | 21.43 | 2.1 | 3.2x | 1 | 2.2 | 2.0 | 0.2 | 5 |
| Go | 261/261 | 22.14 | 2.2 | 3.3x | 2 | 38.9 | 6.1 | 32.8 | 5 |
| C# | 261/261 | 40.56 | 4.1 | 6.1x | 44 | 34.0 | 25.2 | 8.8 | 5 |
| Python3 | 261/261 | 70.72 | 7.1 | 10.6x | 163 | 24.0 | 22.7 | 1.3 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
