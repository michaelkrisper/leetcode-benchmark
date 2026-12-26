# 22. Generate Parentheses

`generateParenthesis(n: int) -> list<string>`

2026-12-25 23:43 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 100 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 8/8 | 4.31 | 43.1 | 1.0x | 1 | 2.2 | 2.3 | -0.0 | 5 |
| C# | 8/8 | 5.78 | 57.8 | 1.3x | 44 | 39.4 | 25.2 | 14.2 | 5 |
| Rust | 8/8 | 6.36 | 63.6 | 1.5x | 1 | 2.3 | 2.1 | 0.2 | 5 |
| Go | 8/8 | 6.38 | 63.8 | 1.5x | 2 | 37.2 | 4.1 | 33.1 | 5 |
| Java | 8/8 | 7.05 | 70.5 | 1.6x | 45 | 68.2 | 46.5 | 21.6 | 5 |
| C++ | 8/8 | 8.19 | 81.9 | 1.9x | 2 | 4.3 | 4.2 | 0.1 | 5 |
| TypeScript | 8/8 | 17.06 | 170.6 | 4.0x | 56 | 84.2 | 59.9 | 24.3 | 5 |
| JavaScript | 8/8 | 17.91 | 179.1 | 4.2x | 52 | 85.7 | 59.9 | 25.8 | 5 |
| Python3 | 8/8 | 91.33 | 913.3 | 21.2x | 161 | 49.6 | 22.7 | 26.8 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
