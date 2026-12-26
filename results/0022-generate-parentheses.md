# 22. Generate Parentheses

`generateParenthesis(n: int) -> list<string>`

2026-12-26 13:21 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 100 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 8/8 | 3.88 | 3.85 - 4.00 | 38.8 | 1.0x | 1 | 2.3 | 2.2 | 0.1 | 5 |
| Go | 8/8 | 6.48 | 6.32 - 6.60 | 64.8 | 1.7x | 2 | 37.2 | 4.1 | 33.1 | 5 |
| Java | 8/8 | 6.52 | 6.36 - 7.90 | 65.2 | 1.7x | 48 | 74.0 | 42.9 | 31.1 | 5 |
| Rust | 8/8 | 7.82 | 7.70 - 8.01 | 78.2 | 2.0x | 1 | 2.4 | 2.2 | 0.2 | 5 |
| C# | 8/8 | 8.02 | 7.99 - 8.79 | 80.2 | 2.1x | 38 | 39.4 | 24.1 | 15.3 | 5 |
| C++ | 8/8 | 8.40 | 8.24 - 8.44 | 84.0 | 2.2x | 2 | 4.3 | 4.2 | 0.1 | 5 |
| TypeScript | 8/8 | 17.08 | 16.97 - 17.60 | 170.8 | 4.4x | 55 | 85.6 | 59.5 | 26.1 | 5 |
| JavaScript | 8/8 | 18.26 | 18.12 - 18.39 | 182.6 | 4.7x | 50 | 84.9 | 59.7 | 25.2 | 5 |
| Python3 | 8/8 | 101.03 | 100.69 - 101.88 | 1010.3 | 26.1x | 162 | 48.5 | 22.6 | 25.8 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
