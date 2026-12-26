# 46. Permutations

`permute(nums: int[]) -> list<list<int>>`

2026-12-26 15:32 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 200 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 66/66 | 4.58 | 4.57 - 4.79 | 22.9 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| Rust | 66/66 | 4.86 | 4.73 - 5.29 | 24.3 | 1.1x | 1 | 2.1 | 2.1 | 0.0 | 5 |
| C++ | 66/66 | 5.97 | 5.86 - 6.26 | 29.8 | 1.3x | 2 | 4.2 | 4.1 | 0.0 | 5 |
| Java | 66/66 | 10.17 | 8.65 - 10.60 | 50.9 | 2.2x | 45 | 75.7 | 46.5 | 29.3 | 5 |
| Go | 66/66 | 10.33 | 9.83 - 11.06 | 51.6 | 2.3x | 2 | 38.2 | 4.2 | 34.1 | 5 |
| TypeScript | 66/66 | 11.51 | 11.34 - 11.63 | 57.5 | 2.5x | 55 | 76.9 | 59.2 | 17.7 | 5 |
| C# | 66/66 | 11.59 | 11.48 - 12.48 | 58.0 | 2.5x | 44 | 35.0 | 25.2 | 9.8 | 5 |
| JavaScript | 66/66 | 12.88 | 12.32 - 12.96 | 64.4 | 2.8x | 53 | 78.2 | 59.3 | 19.0 | 5 |
| Python3 | 66/66 | 128.28 | 127.78 - 128.52 | 641.4 | 28.0x | 162 | 23.9 | 22.9 | 1.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
