# 22. Generate Parentheses

`generateParenthesis(n: int) -> list<string>`

2026-12-26 15:31 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 100 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 8/8 | 4.31 | 4.30 - 4.33 | 43.1 | 1.0x | 1 | 2.2 | 2.3 | -0.1 | 5 |
| C# | 8/8 | 5.86 | 5.69 - 6.05 | 58.6 | 1.4x | 44 | 39.4 | 25.2 | 14.1 | 5 |
| Rust | 8/8 | 6.40 | 6.37 - 6.45 | 64.0 | 1.5x | 1 | 2.3 | 2.1 | 0.2 | 5 |
| Go | 8/8 | 6.55 | 6.48 - 7.56 | 65.5 | 1.5x | 2 | 37.2 | 6.2 | 31.0 | 5 |
| Java | 8/8 | 7.32 | 7.02 - 8.62 | 73.2 | 1.7x | 45 | 68.8 | 46.5 | 22.4 | 5 |
| C++ | 8/8 | 8.31 | 8.15 - 8.68 | 83.1 | 1.9x | 2 | 4.3 | 4.1 | 0.1 | 5 |
| TypeScript | 8/8 | 17.09 | 16.98 - 17.30 | 170.9 | 4.0x | 58 | 85.6 | 59.3 | 26.4 | 5 |
| JavaScript | 8/8 | 17.91 | 17.77 - 18.52 | 179.1 | 4.2x | 51 | 85.3 | 59.5 | 25.9 | 5 |
| Python3 | 8/8 | 90.02 | 89.74 - 90.24 | 900.2 | 20.9x | 164 | 49.6 | 22.7 | 26.8 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
