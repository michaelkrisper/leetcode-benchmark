# 416. Partition Equal Subset Sum

`canPartition(nums: int[]) -> bool`

2026-12-26 15:32 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 4 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 316/316 | 2.43 | 2.41 - 2.50 | 606.6 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| C++ | 316/316 | 3.57 | 3.56 - 3.59 | 892.2 | 1.5x | 2 | 4.1 | 4.1 | 0.0 | 5 |
| Rust | 316/316 | 4.36 | 4.36 - 4.39 | 1090.3 | 1.8x | 1 | 2.1 | 2.1 | 0.0 | 5 |
| Go | 316/316 | 4.42 | 4.41 - 4.42 | 1103.9 | 1.8x | 2 | 6.2 | 6.2 | 0.0 | 5 |
| C# | 316/316 | 4.88 | 4.86 - 4.90 | 1220.1 | 2.0x | 44 | 31.1 | 25.2 | 5.8 | 5 |
| Java | 316/316 | 5.32 | 5.30 - 6.63 | 1330.5 | 2.2x | 45 | 48.7 | 46.4 | 2.3 | 5 |
| TypeScript | 316/316 | 9.92 | 9.88 - 9.95 | 2481.0 | 4.1x | 53 | 60.5 | 59.7 | 0.8 | 5 |
| JavaScript | 316/316 | 9.95 | 9.88 - 10.06 | 2488.0 | 4.1x | 59 | 59.7 | 59.4 | 0.4 | 5 |
| Python3 | 316/316 | 191.04 | 190.59 - 191.18 | 47759.7 | 78.7x | 164 | 23.6 | 22.7 | 0.9 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
