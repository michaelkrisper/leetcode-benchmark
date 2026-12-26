# 35. Search Insert Position

`searchInsert(nums: int[], target: int) -> int`

2026-12-26 16:07 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 500 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 264/264 | 0.03 | 0.02 - 0.03 | 0.1 | 1.0x | 1 | 2.9 | 2.3 | 0.6 | 5 |
| Rust | 264/264 | 0.04 | 0.03 - 0.04 | 0.1 | 1.3x | 1 | 2.6 | 2.1 | 0.5 | 5 |
| Go | 264/264 | 0.04 | 0.03 - 0.04 | 0.1 | 1.4x | 2 | 36.9 | 6.2 | 30.7 | 5 |
| C++ | 264/264 | 0.04 | 0.04 - 0.04 | 0.1 | 1.6x | 2 | 6.2 | 4.1 | 2.1 | 5 |
| C# | 264/264 | 0.05 | 0.05 - 0.07 | 0.1 | 2.0x | 44 | 38.8 | 25.3 | 13.5 | 5 |
| TypeScript | 264/264 | 0.13 | 0.12 - 0.14 | 0.3 | 4.7x | 59 | 75.7 | 60.1 | 15.6 | 5 |
| JavaScript | 264/264 | 0.13 | 0.12 - 0.14 | 0.3 | 4.7x | 52 | 74.7 | 59.4 | 15.4 | 5 |
| Java | 264/264 | 0.20 | 0.20 - 0.23 | 0.4 | 7.4x | 45 | 71.1 | 46.5 | 24.6 | 5 |
| Python3 | 264/264 | 1.27 | 1.25 - 1.30 | 2.5 | 47.0x | 163 | 23.5 | 22.7 | 0.7 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
