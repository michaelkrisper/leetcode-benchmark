# 114. Flatten Binary Tree to Linked List

`flatten(mut root: TreeNode) -> void`

2026-12-26 11:10 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 400 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| Java | 212/212 | 6.60 | 16.5 | 1.0x | 46 | 81.4 | 46.5 | 35.0 | 5 |
| C++ | 212/212 | 6.63 | 16.6 | 1.0x | 2 | 4.9 | 4.2 | 0.7 | 5 |
| C | 212/212 | 6.75 | 16.9 | 1.0x | 1 | 2.5 | 2.2 | 0.3 | 5 |
| Go | 212/212 | 7.37 | 18.4 | 1.1x | 2 | 38.5 | 4.2 | 34.4 | 5 |
| C# | 212/212 | 8.25 | 20.6 | 1.2x | 44 | 40.5 | 25.2 | 15.3 | 5 |
| JavaScript | 212/212 | 11.67 | 29.2 | 1.8x | 52 | 118.3 | 59.4 | 58.9 | 5 |
| TypeScript | 212/212 | 11.69 | 29.2 | 1.8x | 57 | 118.4 | 58.5 | 59.9 | 5 |
| Rust | 212/212 | 12.60 | 31.5 | 1.9x | 1 | 2.5 | 2.0 | 0.5 | 5 |
| Python3 | 212/212 | 46.72 | 116.8 | 7.1x | 164 | 23.9 | 22.7 | 1.2 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
