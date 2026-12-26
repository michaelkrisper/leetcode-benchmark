# 238. Product of Array Except Self

`productExceptSelf(nums: int[]) -> int[]`

2026-12-26 13:30 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 12 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 314/314 | 2.99 | 2.91 - 3.01 | 249.5 | 1.0x | 1 | 8.7 | 2.2 | 6.4 | 5 |
| Rust | 314/314 | 3.21 | 3.19 - 3.21 | 267.3 | 1.1x | 1 | 6.2 | 2.2 | 4.0 | 5 |
| C++ | 314/314 | 3.31 | 3.24 - 3.32 | 275.6 | 1.1x | 2 | 22.9 | 4.0 | 18.9 | 5 |
| Go | 314/314 | 3.60 | 3.40 - 3.75 | 300.3 | 1.2x | 2 | 49.4 | 6.1 | 43.3 | 5 |
| Java | 314/314 | 3.98 | 3.63 - 4.57 | 331.6 | 1.3x | 48 | 78.1 | 42.9 | 35.2 | 5 |
| C# | 314/314 | 4.18 | 4.12 - 4.27 | 348.2 | 1.4x | 38 | 75.6 | 24.1 | 51.5 | 5 |
| TypeScript | 314/314 | 8.35 | 8.01 - 8.39 | 696.2 | 2.8x | 52 | 110.0 | 59.8 | 50.2 | 5 |
| JavaScript | 314/314 | 8.45 | 8.41 - 9.51 | 703.8 | 2.8x | 54 | 111.2 | 59.4 | 51.8 | 5 |
| Python3 | 314/314 | 168.36 | 166.80 - 170.29 | 14030.0 | 56.2x | 162 | 27.7 | 22.6 | 5.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
