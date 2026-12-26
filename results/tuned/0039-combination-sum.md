# 39. Combination Sum

`combinationSum(candidates: int[], target: int) -> list<list<int>>`

2026-12-26 14:23 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 500 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 211/211 | 0.99 | 0.98 - 1.04 | 2.0 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| C++ | 211/211 | 1.16 | 1.16 - 1.19 | 2.3 | 1.2x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| C# | 211/211 | 1.39 | 1.39 - 1.40 | 2.8 | 1.4x | 44 | 34.2 | 25.3 | 8.9 | 5 |
| Go | 211/211 | 1.55 | 1.43 - 1.56 | 3.1 | 1.6x | 2 | 36.1 | 4.2 | 31.9 | 5 |
| Rust | 211/211 | 1.98 | 1.98 - 1.99 | 4.0 | 2.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| Java | 211/211 | 3.89 | 3.41 - 4.21 | 7.8 | 3.9x | 46 | 61.3 | 46.5 | 14.8 | 5 |
| TypeScript | 211/211 | 5.06 | 4.90 - 5.56 | 10.1 | 5.1x | 52 | 69.3 | 59.2 | 10.0 | 5 |
| JavaScript | 211/211 | 5.21 | 5.01 - 5.38 | 10.4 | 5.3x | 56 | 68.8 | 59.5 | 9.2 | 5 |
| Python3 | 211/211 | 36.16 | 34.95 - 36.58 | 72.3 | 36.5x | 164 | 23.9 | 22.8 | 1.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
