# 62. Unique Paths

`uniquePaths(m: int, n: int) -> int`

2026-12-26 13:21 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 6000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 1775/1775 | 1.01 | 1.00 - 1.05 | 0.2 | 1.0x | 2 | 4.2 | 4.1 | 0.1 | 5 |
| C | 1775/1775 | 1.27 | 1.23 - 1.27 | 0.2 | 1.3x | 1 | 2.3 | 2.2 | 0.1 | 5 |
| Rust | 1775/1775 | 2.62 | 2.61 - 2.64 | 0.4 | 2.6x | 1 | 2.2 | 2.3 | -0.0 | 5 |
| Go | 1775/1775 | 3.06 | 3.01 - 3.10 | 0.5 | 3.0x | 2 | 14.7 | 6.1 | 8.6 | 5 |
| Java | 1775/1775 | 4.67 | 3.99 - 8.68 | 0.8 | 4.6x | 48 | 51.3 | 42.9 | 8.4 | 5 |
| C# | 1775/1775 | 5.79 | 5.75 - 5.83 | 1.0 | 5.7x | 38 | 32.6 | 24.1 | 8.5 | 5 |
| JavaScript | 1775/1775 | 6.33 | 6.23 - 6.63 | 1.1 | 6.3x | 55 | 63.0 | 59.0 | 4.0 | 5 |
| TypeScript | 1775/1775 | 6.45 | 6.15 - 6.78 | 1.1 | 6.4x | 55 | 63.1 | 59.4 | 3.7 | 5 |
| Python3 | 1775/1775 | 123.60 | 123.09 - 124.02 | 20.6 | 122.2x | 164 | 22.6 | 22.6 | -0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
