# 62. Unique Paths

`uniquePaths(m: int, n: int) -> int`

2026-12-26 14:22 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 6000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 1775/1775 | 0.22 | 0.21 - 0.24 | 0.0 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| Go | 1775/1775 | 0.26 | 0.26 - 0.27 | 0.0 | 1.2x | 2 | 6.4 | 6.2 | 0.3 | 5 |
| Rust | 1775/1775 | 0.27 | 0.26 - 0.30 | 0.0 | 1.2x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| C++ | 1775/1775 | 0.28 | 0.28 - 0.29 | 0.0 | 1.3x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| C# | 1775/1775 | 0.40 | 0.33 - 0.43 | 0.1 | 1.8x | 44 | 32.6 | 25.2 | 7.3 | 5 |
| TypeScript | 1775/1775 | 0.50 | 0.49 - 0.60 | 0.1 | 2.3x | 58 | 61.4 | 59.2 | 2.2 | 5 |
| JavaScript | 1775/1775 | 0.53 | 0.43 - 0.61 | 0.1 | 2.4x | 53 | 60.9 | 59.0 | 1.9 | 5 |
| Java | 1775/1775 | 0.95 | 0.68 - 1.01 | 0.2 | 4.4x | 46 | 54.5 | 46.3 | 8.1 | 5 |
| Python3 | 1775/1775 | 2.19 | 2.10 - 3.01 | 0.4 | 10.1x | 162 | 23.8 | 22.7 | 1.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
