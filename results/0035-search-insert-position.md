# 35. Search Insert Position

`searchInsert(nums: int[], target: int) -> int`

2026-12-26 13:52 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 500 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 264/264 | 0.03 | 0.03 - 0.04 | 0.1 | 1.0x | 1 | 2.9 | 2.3 | 0.6 | 5 |
| Go | 264/264 | 0.04 | 0.03 - 0.04 | 0.1 | 1.2x | 2 | 36.9 | 6.1 | 30.8 | 5 |
| Rust | 264/264 | 0.04 | 0.04 - 0.04 | 0.1 | 1.3x | 1 | 2.7 | 2.2 | 0.5 | 5 |
| C++ | 264/264 | 0.06 | 0.05 - 0.07 | 0.1 | 2.1x | 2 | 6.1 | 4.0 | 2.1 | 5 |
| C# | 264/264 | 0.12 | 0.11 - 0.12 | 0.2 | 4.0x | 38 | 41.0 | 24.1 | 16.9 | 5 |
| JavaScript | 264/264 | 0.12 | 0.12 - 0.15 | 0.2 | 4.2x | 51 | 75.6 | 59.3 | 16.3 | 5 |
| TypeScript | 264/264 | 0.13 | 0.12 - 0.14 | 0.3 | 4.3x | 55 | 75.5 | 59.6 | 15.9 | 5 |
| Java | 264/264 | 0.21 | 0.19 - 0.24 | 0.4 | 7.0x | 48 | 74.0 | 42.9 | 31.1 | 5 |
| Python3 | 264/264 | 1.21 | 1.19 - 1.27 | 2.4 | 41.1x | 161 | 22.6 | 22.6 | 0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
