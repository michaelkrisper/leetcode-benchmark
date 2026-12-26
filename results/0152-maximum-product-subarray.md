# 152. Maximum Product Subarray

`maxProduct(nums: int[]) -> int`

2026-12-26 13:35 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 90 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 317/317 | 5.97 | 5.94 - 5.98 | 66.3 | 1.0x | 2 | 8.2 | 4.2 | 4.0 | 5 |
| C | 317/317 | 6.01 | 6.00 - 6.03 | 66.8 | 1.0x | 1 | 3.3 | 2.3 | 1.0 | 5 |
| Rust | 317/317 | 6.06 | 6.06 - 6.08 | 67.4 | 1.0x | 1 | 3.1 | 2.2 | 0.9 | 5 |
| Go | 317/317 | 6.07 | 5.95 - 6.15 | 67.5 | 1.0x | 2 | 36.8 | 6.1 | 30.7 | 5 |
| Java | 317/317 | 9.38 | 8.95 - 10.06 | 104.2 | 1.6x | 47 | 72.2 | 42.9 | 29.3 | 5 |
| C# | 317/317 | 13.00 | 12.97 - 13.96 | 144.5 | 2.2x | 38 | 41.3 | 24.1 | 17.2 | 5 |
| TypeScript | 317/317 | 21.94 | 21.77 - 22.11 | 243.8 | 3.7x | 54 | 67.7 | 59.3 | 8.4 | 5 |
| JavaScript | 317/317 | 22.25 | 22.17 - 22.45 | 247.2 | 3.7x | 55 | 67.7 | 59.1 | 8.6 | 5 |
| Python3 | 317/317 | 316.70 | 316.03 - 317.47 | 3518.9 | 53.1x | 162 | 22.6 | 22.6 | 0.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
