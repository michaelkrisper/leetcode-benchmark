# 152. Maximum Product Subarray

`maxProduct(nums: int[]) -> int`

2026-12-25 23:49 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 90 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 317/317 | 5.96 | 66.2 | 1.0x | 2 | 8.2 | 4.1 | 4.0 | 5 |
| Rust | 317/317 | 6.01 | 66.7 | 1.0x | 1 | 3.0 | 2.1 | 0.9 | 5 |
| Go | 317/317 | 6.09 | 67.7 | 1.0x | 2 | 36.8 | 4.2 | 32.7 | 5 |
| C | 317/317 | 6.25 | 69.4 | 1.0x | 1 | 3.3 | 2.3 | 1.0 | 5 |
| Java | 317/317 | 9.59 | 106.6 | 1.6x | 46 | 63.1 | 46.4 | 16.7 | 5 |
| C# | 317/317 | 14.04 | 156.0 | 2.4x | 44 | 39.8 | 25.2 | 14.6 | 5 |
| TypeScript | 317/317 | 21.72 | 241.3 | 3.6x | 53 | 68.3 | 58.4 | 9.9 | 5 |
| JavaScript | 317/317 | 22.33 | 248.1 | 3.7x | 55 | 67.9 | 59.1 | 8.8 | 5 |
| Python3 | 317/317 | 298.14 | 3312.7 | 50.0x | 163 | 23.7 | 22.7 | 0.9 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
