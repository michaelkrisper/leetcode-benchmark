# 41. First Missing Positive

`firstMissingPositive(nums: int[]) -> int`

2026-12-26 14:28 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 10 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 318/318 | 1.18 | 1.18 - 1.25 | 118.1 | 1.0x | 1 | 9.4 | 2.3 | 7.1 | 5 |
| Rust | 318/318 | 1.29 | 1.25 - 1.36 | 129.0 | 1.1x | 1 | 7.2 | 2.3 | 4.8 | 5 |
| C++ | 318/318 | 1.40 | 1.37 - 1.46 | 140.4 | 1.2x | 2 | 23.9 | 4.2 | 19.8 | 5 |
| C# | 318/318 | 2.68 | 2.64 - 2.76 | 268.3 | 2.3x | 44 | 51.7 | 25.2 | 26.5 | 5 |
| Go | 318/318 | 2.84 | 2.73 - 2.90 | 284.4 | 2.4x | 2 | 37.0 | 6.2 | 30.8 | 5 |
| Java | 318/318 | 3.82 | 3.78 - 4.00 | 381.7 | 3.2x | 46 | 74.6 | 46.5 | 28.1 | 5 |
| JavaScript | 318/318 | 4.31 | 4.09 - 4.59 | 431.1 | 3.7x | 49 | 78.9 | 59.1 | 19.8 | 5 |
| TypeScript | 318/318 | 4.50 | 4.26 - 4.83 | 450.3 | 3.8x | 53 | 78.2 | 59.9 | 18.3 | 5 |
| Python3 | 318/318 | 45.15 | 45.01 - 45.79 | 4514.9 | 38.2x | 164 | 31.6 | 22.7 | 8.8 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
