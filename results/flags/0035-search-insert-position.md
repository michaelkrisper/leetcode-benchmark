# 35. Search Insert Position

`searchInsert(nums: int[], target: int) -> int`

2026-12-26 11:08 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 500 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 264/264 | 0.03 | 0.1 | 1.0x | 1 | 2.9 | 2.3 | 0.6 | 5 |
| Rust | 264/264 | 0.04 | 0.1 | 1.4x | 1 | 2.6 | 2.1 | 0.5 | 5 |
| Go | 264/264 | 0.04 | 0.1 | 1.4x | 2 | 37.0 | 4.2 | 32.8 | 5 |
| C++ | 264/264 | 0.05 | 0.1 | 1.8x | 2 | 6.2 | 4.0 | 2.1 | 5 |
| C# | 264/264 | 0.05 | 0.1 | 2.0x | 43 | 38.9 | 25.3 | 13.6 | 5 |
| TypeScript | 264/264 | 0.12 | 0.2 | 4.7x | 60 | 75.6 | 59.5 | 16.1 | 5 |
| JavaScript | 264/264 | 0.12 | 0.2 | 4.7x | 55 | 75.3 | 59.8 | 15.5 | 5 |
| Java | 264/264 | 0.20 | 0.4 | 7.9x | 46 | 75.8 | 46.5 | 29.2 | 5 |
| Python3 | 264/264 | 1.29 | 2.6 | 49.6x | 161 | 23.6 | 22.9 | 0.7 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
