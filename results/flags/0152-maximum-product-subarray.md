# 152. Maximum Product Subarray

`maxProduct(nums: int[]) -> int`

2026-12-26 15:47 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 90 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 317/317 | 5.95 | 5.94 - 5.97 | 66.2 | 1.0x | 2 | 8.2 | 4.0 | 4.2 | 5 |
| Rust | 317/317 | 6.00 | 5.99 - 6.02 | 66.7 | 1.0x | 1 | 3.0 | 2.1 | 0.9 | 5 |
| Go | 317/317 | 6.04 | 5.93 - 6.38 | 67.1 | 1.0x | 2 | 36.8 | 4.2 | 32.7 | 5 |
| C | 317/317 | 6.24 | 6.24 - 6.27 | 69.4 | 1.0x | 1 | 3.3 | 2.3 | 1.0 | 5 |
| Java | 317/317 | 9.22 | 8.49 - 11.65 | 102.5 | 1.5x | 45 | 65.5 | 46.5 | 19.0 | 5 |
| C# | 317/317 | 14.05 | 14.04 - 14.31 | 156.2 | 2.4x | 44 | 39.9 | 25.2 | 14.7 | 5 |
| TypeScript | 317/317 | 21.92 | 21.68 - 22.28 | 243.5 | 3.7x | 53 | 67.7 | 59.6 | 8.1 | 5 |
| JavaScript | 317/317 | 22.07 | 22.05 - 22.45 | 245.3 | 3.7x | 52 | 67.7 | 59.4 | 8.3 | 5 |
| Python3 | 317/317 | 297.20 | 296.82 - 298.72 | 3302.2 | 49.9x | 161 | 23.6 | 22.7 | 0.9 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
