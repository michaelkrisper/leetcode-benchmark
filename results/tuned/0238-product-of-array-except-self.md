# 238. Product of Array Except Self

`productExceptSelf(nums: int[]) -> int[]`

2026-12-26 14:31 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 12 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 314/314 | 1.62 | 1.60 - 1.67 | 134.9 | 1.0x | 1 | 8.9 | 2.3 | 6.6 | 5 |
| C++ | 314/314 | 1.95 | 1.93 - 2.00 | 162.7 | 1.2x | 2 | 22.1 | 4.0 | 18.1 | 5 |
| Rust | 314/314 | 2.00 | 1.98 - 2.03 | 167.0 | 1.2x | 1 | 7.4 | 2.3 | 5.0 | 5 |
| Go | 314/314 | 2.17 | 2.15 - 2.32 | 181.0 | 1.3x | 2 | 39.3 | 4.2 | 35.1 | 5 |
| Java | 314/314 | 2.40 | 2.38 - 3.72 | 199.9 | 1.5x | 46 | 90.9 | 46.5 | 44.5 | 5 |
| C# | 314/314 | 3.26 | 3.11 - 3.35 | 271.5 | 2.0x | 44 | 57.1 | 25.3 | 31.9 | 5 |
| JavaScript | 314/314 | 5.36 | 5.34 - 5.65 | 446.6 | 3.3x | 53 | 134.5 | 58.9 | 75.6 | 5 |
| TypeScript | 314/314 | 5.39 | 5.32 - 6.83 | 448.8 | 3.3x | 54 | 117.6 | 59.3 | 58.3 | 5 |
| Python3 | 314/314 | 138.11 | 137.07 - 141.04 | 11508.9 | 85.3x | 162 | 28.7 | 22.7 | 5.9 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
