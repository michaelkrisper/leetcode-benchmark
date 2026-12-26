# 39. Combination Sum

`combinationSum(candidates: int[], target: int) -> list<list<int>>`

2026-12-26 13:22 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 500 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 211/211 | 4.31 | 4.28 - 4.40 | 8.6 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| C++ | 211/211 | 5.10 | 5.09 - 5.18 | 10.2 | 1.2x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| Rust | 211/211 | 5.74 | 5.71 - 6.39 | 11.5 | 1.3x | 1 | 2.2 | 2.3 | -0.0 | 5 |
| Go | 211/211 | 7.81 | 7.36 - 8.41 | 15.6 | 1.8x | 2 | 37.9 | 6.1 | 31.8 | 5 |
| Java | 211/211 | 10.97 | 10.69 - 13.43 | 21.9 | 2.5x | 48 | 71.7 | 42.8 | 28.9 | 5 |
| TypeScript | 211/211 | 11.08 | 10.46 - 11.71 | 22.2 | 2.6x | 55 | 67.6 | 59.0 | 8.6 | 5 |
| JavaScript | 211/211 | 11.92 | 11.57 - 12.19 | 23.8 | 2.8x | 54 | 68.6 | 59.3 | 9.3 | 5 |
| C# | 211/211 | 27.52 | 26.83 - 28.18 | 55.0 | 6.4x | 38 | 32.3 | 24.1 | 8.2 | 5 |
| Python3 | 211/211 | 154.53 | 154.25 - 155.73 | 309.1 | 35.9x | 162 | 22.6 | 22.6 | 0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
