# 62. Unique Paths

`uniquePaths(m: int, n: int) -> int`

2026-12-26 15:31 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 6000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 1775/1775 | 0.93 | 0.90 - 0.99 | 0.2 | 1.0x | 1 | 2.3 | 2.3 | -0.0 | 5 |
| C++ | 1775/1775 | 0.99 | 0.95 - 1.03 | 0.2 | 1.1x | 2 | 4.2 | 4.1 | 0.1 | 5 |
| Rust | 1775/1775 | 1.31 | 1.30 - 1.33 | 0.2 | 1.4x | 1 | 2.1 | 2.1 | -0.0 | 5 |
| Go | 1775/1775 | 2.98 | 2.93 - 3.02 | 0.5 | 3.2x | 2 | 14.8 | 6.2 | 8.6 | 5 |
| C# | 1775/1775 | 2.99 | 2.98 - 3.08 | 0.5 | 3.2x | 44 | 32.7 | 25.2 | 7.5 | 5 |
| Java | 1775/1775 | 3.75 | 3.55 - 7.12 | 0.6 | 4.0x | 46 | 56.6 | 46.4 | 10.2 | 5 |
| JavaScript | 1775/1775 | 6.43 | 6.12 - 6.83 | 1.1 | 6.9x | 52 | 63.3 | 59.3 | 4.1 | 5 |
| TypeScript | 1775/1775 | 6.47 | 6.19 - 6.80 | 1.1 | 7.0x | 54 | 63.0 | 59.6 | 3.5 | 5 |
| Python3 | 1775/1775 | 94.97 | 94.58 - 95.56 | 15.8 | 102.2x | 163 | 23.9 | 22.7 | 1.2 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
