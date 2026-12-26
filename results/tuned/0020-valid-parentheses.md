# 20. Valid Parentheses

`isValid(s: string) -> bool`

2026-12-26 14:24 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 300 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 332/332 | 5.75 | 5.74 - 5.76 | 19.2 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| C++ | 332/332 | 6.21 | 6.18 - 6.30 | 20.7 | 1.1x | 2 | 4.2 | 4.1 | 0.0 | 5 |
| Rust | 332/332 | 6.22 | 6.17 - 6.23 | 20.7 | 1.1x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| C# | 332/332 | 6.46 | 6.45 - 6.53 | 21.5 | 1.1x | 44 | 34.2 | 25.3 | 8.9 | 5 |
| Go | 332/332 | 6.82 | 6.80 - 6.88 | 22.7 | 1.2x | 2 | 22.4 | 6.1 | 16.4 | 5 |
| TypeScript | 332/332 | 12.19 | 12.05 - 12.65 | 40.6 | 2.1x | 51 | 62.1 | 59.4 | 2.7 | 5 |
| JavaScript | 332/332 | 12.23 | 12.17 - 12.41 | 40.8 | 2.1x | 53 | 62.5 | 59.3 | 3.2 | 5 |
| Java | 332/332 | 12.89 | 12.52 - 13.41 | 43.0 | 2.2x | 46 | 59.8 | 46.5 | 13.4 | 5 |
| Python3 | 332/332 | 192.08 | 186.69 - 210.51 | 640.3 | 33.4x | 163 | 23.6 | 22.7 | 0.8 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
