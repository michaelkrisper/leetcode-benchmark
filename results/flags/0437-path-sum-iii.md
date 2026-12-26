# 437. Path Sum III

`pathSum(root: TreeNode, targetSum: int) -> int`

2026-12-25 23:44 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 200 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 316/316 | 3.99 | 19.9 | 1.0x | 1 | 2.4 | 2.3 | 0.1 | 5 |
| C++ | 316/316 | 12.05 | 60.3 | 3.0x | 2 | 4.5 | 4.0 | 0.5 | 5 |
| Go | 316/316 | 12.77 | 63.8 | 3.2x | 2 | 37.5 | 6.2 | 31.3 | 5 |
| Rust | 316/316 | 12.91 | 64.5 | 3.2x | 1 | 2.3 | 2.1 | 0.2 | 5 |
| C# | 316/316 | 15.99 | 79.9 | 4.0x | 43 | 36.6 | 25.3 | 11.4 | 5 |
| Java | 316/316 | 25.34 | 126.7 | 6.4x | 45 | 72.4 | 46.4 | 26.0 | 5 |
| TypeScript | 316/316 | 27.77 | 138.9 | 7.0x | 59 | 77.7 | 59.0 | 18.6 | 5 |
| JavaScript | 316/316 | 28.31 | 141.6 | 7.1x | 56 | 76.7 | 58.6 | 18.1 | 5 |
| Python3 | 316/316 | 104.28 | 521.4 | 26.1x | 161 | 23.7 | 22.7 | 0.9 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
