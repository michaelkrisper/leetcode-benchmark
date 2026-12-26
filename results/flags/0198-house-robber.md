# 198. House Robber

`rob(nums: int[]) -> int`

2026-12-25 23:49 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 20000 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 312/312 | 1.95 | 0.1 | 1.0x | 1 | 2.4 | 2.3 | 0.1 | 5 |
| Rust | 312/312 | 2.09 | 0.1 | 1.1x | 1 | 2.2 | 2.1 | 0.1 | 5 |
| C++ | 312/312 | 2.26 | 0.1 | 1.2x | 2 | 4.2 | 4.1 | 0.1 | 5 |
| Go | 312/312 | 2.43 | 0.1 | 1.2x | 2 | 37.9 | 4.2 | 33.7 | 5 |
| TypeScript | 312/312 | 2.77 | 0.1 | 1.4x | 54 | 68.4 | 59.6 | 8.8 | 5 |
| JavaScript | 312/312 | 2.93 | 0.1 | 1.5x | 55 | 67.7 | 59.5 | 8.2 | 5 |
| C# | 312/312 | 3.20 | 0.2 | 1.6x | 44 | 33.1 | 25.2 | 7.9 | 5 |
| Java | 312/312 | 3.43 | 0.2 | 1.8x | 46 | 66.4 | 46.5 | 19.9 | 5 |
| Python3 | 312/312 | 133.51 | 6.7 | 68.5x | 166 | 24.0 | 22.7 | 1.2 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
