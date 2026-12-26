# 46. Permutations

`permute(nums: int[]) -> list<list<int>>`

2026-12-26 13:22 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 200 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 66/66 | 4.19 | 4.17 - 4.20 | 20.9 | 1.0x | 1 | 2.3 | 2.2 | 0.0 | 5 |
| Rust | 66/66 | 5.45 | 5.39 - 5.53 | 27.3 | 1.3x | 1 | 2.2 | 2.2 | -0.0 | 5 |
| C++ | 66/66 | 5.93 | 5.91 - 7.31 | 29.6 | 1.4x | 2 | 4.2 | 4.1 | 0.0 | 5 |
| Go | 66/66 | 10.16 | 9.49 - 11.26 | 50.8 | 2.4x | 2 | 38.1 | 6.1 | 32.0 | 5 |
| Java | 66/66 | 11.03 | 10.43 - 13.07 | 55.1 | 2.6x | 47 | 77.8 | 43.0 | 34.8 | 5 |
| TypeScript | 66/66 | 11.63 | 11.58 - 11.93 | 58.2 | 2.8x | 54 | 76.5 | 59.7 | 16.8 | 5 |
| JavaScript | 66/66 | 12.55 | 12.18 - 12.83 | 62.7 | 3.0x | 52 | 76.2 | 59.9 | 16.3 | 5 |
| C# | 66/66 | 28.91 | 24.97 - 31.66 | 144.6 | 6.9x | 38 | 35.6 | 24.1 | 11.5 | 5 |
| Python3 | 66/66 | 139.33 | 139.05 - 139.88 | 696.7 | 33.3x | 162 | 22.7 | 22.7 | 0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
