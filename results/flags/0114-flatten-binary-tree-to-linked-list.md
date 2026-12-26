# 114. Flatten Binary Tree to Linked List

`flatten(mut root: TreeNode) -> void`

2026-12-26 15:53 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 400 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 212/212 | 6.61 | 6.58 - 6.64 | 16.5 | 1.0x | 2 | 4.9 | 4.2 | 0.8 | 5 |
| C | 212/212 | 6.75 | 6.70 - 6.78 | 16.9 | 1.0x | 1 | 2.6 | 2.2 | 0.3 | 5 |
| Java | 212/212 | 7.07 | 6.55 - 7.31 | 17.7 | 1.1x | 47 | 80.2 | 46.5 | 33.7 | 5 |
| Go | 212/212 | 7.83 | 7.18 - 8.11 | 19.6 | 1.2x | 2 | 38.4 | 6.2 | 32.1 | 5 |
| C# | 212/212 | 8.09 | 8.00 - 8.12 | 20.2 | 1.2x | 44 | 40.5 | 25.2 | 15.3 | 5 |
| TypeScript | 212/212 | 11.68 | 11.63 - 11.83 | 29.2 | 1.8x | 54 | 118.0 | 59.7 | 58.2 | 5 |
| JavaScript | 212/212 | 11.80 | 11.60 - 11.99 | 29.5 | 1.8x | 52 | 118.5 | 59.3 | 59.2 | 5 |
| Rust | 212/212 | 12.60 | 12.48 - 12.69 | 31.5 | 1.9x | 1 | 2.5 | 2.1 | 0.3 | 5 |
| Python3 | 212/212 | 46.99 | 46.68 - 47.23 | 117.5 | 7.1x | 162 | 23.9 | 22.7 | 1.2 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
