# 152. Maximum Product Subarray

`maxProduct(nums: int[]) -> int`

2026-12-26 14:33 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 90 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 317/317 | 3.95 | 3.94 - 3.96 | 43.9 | 1.0x | 1 | 3.3 | 2.3 | 0.9 | 5 |
| Rust | 317/317 | 4.00 | 4.00 - 4.01 | 44.4 | 1.0x | 1 | 2.9 | 2.3 | 0.6 | 5 |
| C++ | 317/317 | 4.05 | 4.03 - 4.08 | 45.0 | 1.0x | 2 | 8.2 | 4.0 | 4.1 | 5 |
| Go | 317/317 | 5.09 | 4.83 - 5.18 | 56.6 | 1.3x | 2 | 36.9 | 6.2 | 30.7 | 5 |
| C# | 317/317 | 7.48 | 7.45 - 7.53 | 83.1 | 1.9x | 44 | 39.4 | 25.3 | 14.2 | 5 |
| Java | 317/317 | 9.27 | 8.89 - 9.66 | 103.0 | 2.3x | 46 | 72.8 | 46.4 | 26.3 | 5 |
| TypeScript | 317/317 | 9.43 | 9.39 - 10.26 | 104.8 | 2.4x | 54 | 66.0 | 59.8 | 6.2 | 5 |
| JavaScript | 317/317 | 9.75 | 9.39 - 9.78 | 108.3 | 2.5x | 51 | 66.0 | 60.0 | 6.1 | 5 |
| Python3 | 317/317 | 199.68 | 199.32 - 200.49 | 2218.6 | 50.6x | 164 | 23.7 | 22.7 | 0.9 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
