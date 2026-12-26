# 22. Generate Parentheses

`generateParenthesis(n: int) -> list<string>`

2026-12-26 14:23 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 100 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 8/8 | 0.28 | 0.28 - 0.29 | 2.8 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| Rust | 8/8 | 0.37 | 0.37 - 0.38 | 3.7 | 1.3x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| C++ | 8/8 | 0.62 | 0.60 - 0.63 | 6.2 | 2.2x | 2 | 4.3 | 4.2 | 0.1 | 5 |
| Go | 8/8 | 1.08 | 1.06 - 1.11 | 10.8 | 3.9x | 2 | 37.2 | 6.2 | 31.0 | 5 |
| C# | 8/8 | 1.41 | 1.40 - 1.50 | 14.1 | 5.0x | 44 | 39.7 | 25.3 | 14.4 | 5 |
| JavaScript | 8/8 | 2.52 | 2.48 - 2.55 | 25.2 | 9.0x | 55 | 83.0 | 59.6 | 23.4 | 5 |
| TypeScript | 8/8 | 2.55 | 2.47 - 2.68 | 25.5 | 9.1x | 53 | 83.0 | 59.7 | 23.2 | 5 |
| Java | 8/8 | 4.52 | 3.70 - 5.33 | 45.2 | 16.2x | 47 | 66.1 | 46.5 | 19.6 | 5 |
| Python3 | 8/8 | 19.68 | 19.60 - 19.81 | 196.8 | 70.4x | 163 | 23.6 | 22.7 | 0.9 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
