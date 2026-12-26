# 39. Combination Sum

`combinationSum(candidates: int[], target: int) -> list<list<int>>`

2026-12-25 23:42 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 500 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 211/211 | 4.08 | 8.2 | 1.0x | 1 | 2.2 | 2.2 | -0.0 | 5 |
| C++ | 211/211 | 5.13 | 10.3 | 1.3x | 2 | 4.2 | 4.2 | 0.0 | 5 |
| Rust | 211/211 | 5.14 | 10.3 | 1.3x | 1 | 2.1 | 2.1 | 0.0 | 5 |
| C# | 211/211 | 7.22 | 14.4 | 1.8x | 43 | 33.4 | 25.2 | 8.2 | 5 |
| Go | 211/211 | 7.83 | 15.7 | 1.9x | 2 | 37.8 | 6.2 | 31.7 | 5 |
| Java | 211/211 | 10.54 | 21.1 | 2.6x | 45 | 62.5 | 46.5 | 16.0 | 5 |
| TypeScript | 211/211 | 10.80 | 21.6 | 2.6x | 51 | 67.0 | 59.2 | 7.8 | 5 |
| JavaScript | 211/211 | 11.93 | 23.9 | 2.9x | 55 | 67.1 | 59.2 | 7.9 | 5 |
| Python3 | 211/211 | 136.18 | 272.4 | 33.4x | 161 | 23.9 | 22.7 | 1.2 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
