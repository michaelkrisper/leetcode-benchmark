# 62. Unique Paths

`uniquePaths(m: int, n: int) -> int`

2026-12-25 23:42 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 6000 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 1775/1775 | 0.94 | 0.2 | 1.0x | 1 | 2.3 | 2.2 | 0.0 | 5 |
| C++ | 1775/1775 | 1.00 | 0.2 | 1.1x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| Rust | 1775/1775 | 1.43 | 0.2 | 1.5x | 1 | 2.1 | 2.1 | -0.0 | 5 |
| C# | 1775/1775 | 2.99 | 0.5 | 3.2x | 44 | 32.7 | 25.2 | 7.5 | 5 |
| Go | 1775/1775 | 3.00 | 0.5 | 3.2x | 2 | 16.6 | 6.2 | 10.4 | 5 |
| Java | 1775/1775 | 4.73 | 0.8 | 5.0x | 45 | 54.9 | 46.5 | 8.4 | 5 |
| TypeScript | 1775/1775 | 6.40 | 1.1 | 6.8x | 52 | 63.1 | 59.2 | 3.9 | 5 |
| JavaScript | 1775/1775 | 6.48 | 1.1 | 6.9x | 58 | 63.0 | 59.1 | 3.9 | 5 |
| Python3 | 1775/1775 | 94.60 | 15.8 | 100.7x | 162 | 23.9 | 22.8 | 1.1 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
