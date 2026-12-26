# 128. Longest Consecutive Sequence

`longestConsecutive(nums: int[]) -> int`

2026-12-25 23:54 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 5 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 265/265 | 15.82 | 3164.9 | 1.0x | 1 | 9.4 | 2.3 | 7.1 | 5 |
| Rust | 265/265 | 25.88 | 5176.3 | 1.6x | 1 | 8.7 | 2.1 | 6.6 | 5 |
| C# | 265/265 | 33.78 | 6756.8 | 2.1x | 44 | 58.3 | 25.2 | 33.1 | 5 |
| Go | 265/265 | 49.99 | 9998.9 | 3.2x | 2 | 38.9 | 4.2 | 34.7 | 5 |
| Java | 265/265 | 57.18 | 11435.3 | 3.6x | 45 | 114.2 | 46.5 | 67.8 | 5 |
| TypeScript | 265/265 | 86.10 | 17219.0 | 5.4x | 54 | 156.9 | 59.7 | 97.2 | 5 |
| JavaScript | 265/265 | 86.71 | 17341.3 | 5.5x | 52 | 157.2 | 59.1 | 98.1 | 5 |
| C++ | 265/265 | 117.77 | 23554.7 | 7.4x | 2 | 24.8 | 4.2 | 20.7 | 5 |
| Python3 | 265/265 | 122.21 | 24442.4 | 7.7x | 161 | 38.5 | 22.7 | 15.8 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
