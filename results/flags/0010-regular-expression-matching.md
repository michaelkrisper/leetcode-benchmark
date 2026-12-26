# 10. Regular Expression Matching

`isMatch(s: string, p: string) -> bool`

2026-12-25 23:42 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 6000 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 282/282 | 3.90 | 0.7 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| Rust | 282/282 | 9.72 | 1.6 | 2.5x | 1 | 2.1 | 2.1 | -0.0 | 5 |
| C# | 282/282 | 11.31 | 1.9 | 2.9x | 44 | 32.6 | 25.2 | 7.4 | 5 |
| Go | 282/282 | 11.48 | 1.9 | 2.9x | 2 | 35.3 | 4.1 | 31.1 | 5 |
| C++ | 282/282 | 17.85 | 3.0 | 4.6x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| Java | 282/282 | 25.31 | 4.2 | 6.5x | 47 | 61.8 | 46.5 | 15.3 | 5 |
| JavaScript | 282/282 | 67.17 | 11.2 | 17.2x | 50 | 68.2 | 59.9 | 8.3 | 1 |
| TypeScript | 282/282 | 68.57 | 11.4 | 17.6x | 55 | 67.2 | 60.1 | 7.2 | 1 |
| Python3 | 282/282 | 360.64 | 60.1 | 92.4x | 162 | 24.0 | 22.8 | 1.2 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
