# 20. Valid Parentheses

`isValid(s: string) -> bool`

2026-12-25 23:43 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 300 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 332/332 | 16.26 | 54.2 | 1.0x | 1 | 2.1 | 2.1 | -0.0 | 5 |
| C++ | 332/332 | 16.77 | 55.9 | 1.0x | 2 | 4.1 | 3.9 | 0.3 | 5 |
| Go | 332/332 | 17.54 | 58.5 | 1.1x | 2 | 26.6 | 6.0 | 20.6 | 5 |
| C# | 332/332 | 18.65 | 62.2 | 1.1x | 43 | 34.4 | 25.2 | 9.2 | 5 |
| C | 332/332 | 18.87 | 62.9 | 1.2x | 1 | 2.3 | 2.3 | -0.0 | 5 |
| Java | 332/332 | 31.44 | 104.8 | 1.9x | 46 | 65.3 | 46.5 | 18.8 | 5 |
| JavaScript | 332/332 | 48.32 | 161.1 | 3.0x | 52 | 67.9 | 59.9 | 8.0 | 5 |
| TypeScript | 332/332 | 48.93 | 163.1 | 3.0x | 57 | 68.4 | 59.7 | 8.8 | 5 |
| Python3 | 332/332 | 197.41 | 658.0 | 12.1x | 161 | 23.7 | 22.8 | 0.9 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
