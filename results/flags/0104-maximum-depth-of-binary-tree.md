# 104. Maximum Depth of Binary Tree

`maxDepth(root: TreeNode) -> int`

2026-12-26 11:13 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 100 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 213/213 | 8.21 | 82.1 | 1.0x | 1 | 4.2 | 2.2 | 1.9 | 5 |
| C++ | 213/213 | 8.56 | 85.6 | 1.0x | 2 | 9.0 | 4.2 | 4.9 | 5 |
| Rust | 213/213 | 14.47 | 144.7 | 1.8x | 1 | 4.2 | 2.1 | 2.1 | 5 |
| Go | 213/213 | 14.61 | 146.1 | 1.8x | 2 | 38.4 | 6.3 | 32.1 | 5 |
| JavaScript | 213/213 | 19.22 | 192.2 | 2.3x | 55 | 137.6 | 59.0 | 78.5 | 5 |
| TypeScript | 213/213 | 19.35 | 193.5 | 2.4x | 54 | 137.0 | 59.3 | 77.8 | 5 |
| Java | 213/213 | 21.85 | 218.5 | 2.7x | 45 | 86.6 | 46.4 | 40.2 | 5 |
| C# | 213/213 | 43.25 | 432.5 | 5.3x | 44 | 46.5 | 25.3 | 21.2 | 5 |
| Python3 | 213/213 | 61.56 | 615.6 | 7.5x | 163 | 25.4 | 22.7 | 2.7 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
