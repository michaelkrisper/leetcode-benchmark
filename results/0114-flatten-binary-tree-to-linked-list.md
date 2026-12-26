# 114. Flatten Binary Tree to Linked List

`flatten(mut root: TreeNode) -> void`

2026-12-26 13:48 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 400 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 212/212 | 6.58 | 6.52 - 6.65 | 16.5 | 1.0x | 2 | 4.9 | 4.0 | 0.9 | 5 |
| C | 212/212 | 6.82 | 6.80 - 7.03 | 17.0 | 1.0x | 1 | 2.6 | 2.3 | 0.3 | 5 |
| Go | 212/212 | 7.42 | 7.05 - 7.83 | 18.5 | 1.1x | 2 | 38.3 | 6.1 | 32.2 | 5 |
| Java | 212/212 | 8.18 | 8.06 - 8.81 | 20.4 | 1.2x | 48 | 78.7 | 42.9 | 35.8 | 5 |
| C# | 212/212 | 11.03 | 10.80 - 11.48 | 27.6 | 1.7x | 38 | 42.8 | 24.1 | 18.8 | 5 |
| JavaScript | 212/212 | 11.69 | 11.62 - 12.28 | 29.2 | 1.8x | 54 | 118.6 | 59.5 | 59.0 | 5 |
| TypeScript | 212/212 | 12.14 | 11.48 - 12.20 | 30.3 | 1.8x | 55 | 117.8 | 59.1 | 58.7 | 5 |
| Rust | 212/212 | 12.55 | 12.49 - 12.63 | 31.4 | 1.9x | 1 | 2.6 | 2.2 | 0.4 | 5 |
| Python3 | 212/212 | 74.13 | 73.87 - 74.69 | 185.3 | 11.3x | 161 | 22.7 | 22.6 | 0.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
