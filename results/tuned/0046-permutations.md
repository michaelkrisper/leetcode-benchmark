# 46. Permutations

`permute(nums: int[]) -> list<list<int>>`

2026-12-26 14:24 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 200 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 66/66 | 0.07 | 0.06 - 0.07 | 0.3 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| C++ | 66/66 | 0.09 | 0.09 - 0.09 | 0.4 | 1.3x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| Rust | 66/66 | 0.12 | 0.12 - 0.13 | 0.6 | 1.9x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| Go | 66/66 | 0.39 | 0.36 - 0.52 | 2.0 | 6.0x | 2 | 38.1 | 4.2 | 33.9 | 5 |
| C# | 66/66 | 0.41 | 0.39 - 0.45 | 2.0 | 6.2x | 44 | 34.2 | 25.2 | 9.0 | 5 |
| TypeScript | 66/66 | 1.21 | 1.19 - 1.23 | 6.0 | 18.5x | 53 | 85.2 | 59.5 | 25.7 | 5 |
| JavaScript | 66/66 | 1.23 | 1.21 - 1.33 | 6.1 | 18.8x | 55 | 82.8 | 59.2 | 23.7 | 5 |
| Java | 66/66 | 3.19 | 1.42 - 3.56 | 15.9 | 48.8x | 47 | 70.2 | 46.5 | 23.7 | 5 |
| Python3 | 66/66 | 4.70 | 4.67 - 5.39 | 23.5 | 72.0x | 165 | 23.7 | 22.6 | 1.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
