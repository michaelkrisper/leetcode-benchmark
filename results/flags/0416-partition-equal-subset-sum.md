# 416. Partition Equal Subset Sum

`canPartition(nums: int[]) -> bool`

2026-12-25 23:42 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 4 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 316/316 | 2.43 | 607.7 | 1.0x | 1 | 2.3 | 2.2 | 0.1 | 5 |
| C++ | 316/316 | 3.58 | 895.6 | 1.5x | 2 | 4.2 | 4.2 | 0.0 | 5 |
| Rust | 316/316 | 4.37 | 1093.3 | 1.8x | 1 | 2.2 | 2.1 | 0.1 | 5 |
| Go | 316/316 | 4.44 | 1109.5 | 1.8x | 2 | 6.2 | 6.2 | 0.0 | 5 |
| C# | 316/316 | 4.88 | 1219.5 | 2.0x | 44 | 31.1 | 25.2 | 5.9 | 5 |
| Java | 316/316 | 5.33 | 1333.2 | 2.2x | 46 | 48.6 | 46.6 | 2.0 | 5 |
| TypeScript | 316/316 | 9.89 | 2471.4 | 4.1x | 52 | 60.2 | 59.3 | 0.9 | 5 |
| JavaScript | 316/316 | 9.90 | 2475.6 | 4.1x | 50 | 60.3 | 59.1 | 1.2 | 5 |
| Python3 | 316/316 | 192.50 | 48125.1 | 79.2x | 162 | 23.3 | 22.7 | 0.6 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
