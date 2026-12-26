# 20. Valid Parentheses

`isValid(s: string) -> bool`

2026-12-26 15:33 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 300 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 332/332 | 16.25 | 16.20 - 16.41 | 54.2 | 1.0x | 1 | 2.1 | 2.1 | 0.0 | 5 |
| C++ | 332/332 | 16.84 | 16.67 - 17.50 | 56.1 | 1.0x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| Go | 332/332 | 17.54 | 17.43 - 17.59 | 58.5 | 1.1x | 2 | 28.6 | 4.1 | 24.4 | 5 |
| C# | 332/332 | 18.63 | 18.61 - 18.71 | 62.1 | 1.1x | 44 | 34.4 | 25.3 | 9.1 | 5 |
| C | 332/332 | 18.94 | 18.87 - 19.19 | 63.1 | 1.2x | 1 | 2.3 | 2.2 | 0.1 | 5 |
| Java | 332/332 | 30.77 | 30.11 - 32.12 | 102.6 | 1.9x | 46 | 64.3 | 46.5 | 17.8 | 5 |
| JavaScript | 332/332 | 47.34 | 45.59 - 49.99 | 157.8 | 2.9x | 54 | 68.4 | 59.9 | 8.5 | 5 |
| TypeScript | 332/332 | 48.96 | 45.73 - 50.09 | 163.2 | 3.0x | 51 | 68.0 | 59.3 | 8.7 | 5 |
| Python3 | 332/332 | 193.04 | 185.59 - 193.95 | 643.5 | 11.9x | 162 | 23.8 | 22.7 | 1.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
