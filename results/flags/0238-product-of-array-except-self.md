# 238. Product of Array Except Self

`productExceptSelf(nums: int[]) -> int[]`

2026-12-26 15:38 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 12 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 314/314 | 3.00 | 2.95 - 3.03 | 250.2 | 1.0x | 1 | 8.5 | 2.2 | 6.3 | 5 |
| Rust | 314/314 | 3.20 | 3.18 - 3.22 | 266.3 | 1.1x | 1 | 7.5 | 2.1 | 5.4 | 5 |
| C++ | 314/314 | 3.29 | 3.22 - 3.33 | 273.8 | 1.1x | 2 | 23.4 | 4.0 | 19.3 | 5 |
| Go | 314/314 | 3.53 | 3.46 - 3.63 | 293.9 | 1.2x | 2 | 49.4 | 6.2 | 43.2 | 5 |
| C# | 314/314 | 3.63 | 3.61 - 3.89 | 302.1 | 1.2x | 44 | 55.2 | 25.3 | 29.9 | 5 |
| Java | 314/314 | 4.13 | 3.55 - 4.37 | 343.8 | 1.4x | 45 | 74.9 | 46.5 | 28.4 | 5 |
| JavaScript | 314/314 | 8.25 | 8.18 - 9.46 | 687.1 | 2.7x | 56 | 111.7 | 59.9 | 51.8 | 5 |
| TypeScript | 314/314 | 8.32 | 8.21 - 8.52 | 693.5 | 2.8x | 52 | 110.3 | 59.8 | 50.5 | 5 |
| Python3 | 314/314 | 138.78 | 137.59 - 149.88 | 11564.6 | 46.2x | 164 | 28.7 | 22.7 | 6.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
