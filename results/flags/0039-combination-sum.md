# 39. Combination Sum

`combinationSum(candidates: int[], target: int) -> list<list<int>>`

2026-12-26 15:32 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 500 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 211/211 | 4.11 | 4.09 - 4.17 | 8.2 | 1.0x | 1 | 2.2 | 2.3 | -0.1 | 5 |
| Rust | 211/211 | 5.12 | 5.09 - 5.21 | 10.2 | 1.2x | 1 | 2.1 | 2.1 | 0.0 | 5 |
| C++ | 211/211 | 5.15 | 5.09 - 5.19 | 10.3 | 1.3x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| C# | 211/211 | 7.28 | 7.21 - 7.50 | 14.6 | 1.8x | 44 | 33.5 | 25.2 | 8.3 | 5 |
| Go | 211/211 | 7.77 | 7.61 - 8.04 | 15.5 | 1.9x | 2 | 37.9 | 6.2 | 31.7 | 5 |
| Java | 211/211 | 10.53 | 10.06 - 11.53 | 21.1 | 2.6x | 45 | 64.4 | 46.5 | 17.8 | 5 |
| TypeScript | 211/211 | 11.02 | 10.52 - 11.54 | 22.0 | 2.7x | 52 | 67.2 | 59.9 | 7.3 | 5 |
| JavaScript | 211/211 | 11.81 | 11.59 - 11.86 | 23.6 | 2.9x | 51 | 67.7 | 59.4 | 8.3 | 5 |
| Python3 | 211/211 | 137.80 | 136.14 - 138.00 | 275.6 | 33.5x | 162 | 23.9 | 22.7 | 1.2 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
