# 20. Valid Parentheses

`isValid(s: string) -> bool`

2026-12-26 13:23 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 300 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 332/332 | 15.33 | 15.29 - 15.47 | 51.1 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| C++ | 332/332 | 16.28 | 16.20 - 16.39 | 54.3 | 1.1x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| Rust | 332/332 | 16.31 | 16.31 - 16.36 | 54.4 | 1.1x | 1 | 2.3 | 2.2 | 0.0 | 5 |
| Go | 332/332 | 17.47 | 17.44 - 17.70 | 58.2 | 1.1x | 2 | 28.6 | 4.1 | 24.5 | 5 |
| C# | 332/332 | 24.76 | 24.71 - 24.81 | 82.5 | 1.6x | 38 | 32.0 | 24.1 | 7.9 | 5 |
| Java | 332/332 | 32.54 | 31.63 - 35.03 | 108.5 | 2.1x | 47 | 71.3 | 42.9 | 28.4 | 5 |
| TypeScript | 332/332 | 46.58 | 45.85 - 49.62 | 155.3 | 3.0x | 57 | 67.7 | 59.9 | 7.8 | 5 |
| JavaScript | 332/332 | 49.58 | 46.73 - 51.47 | 165.3 | 3.2x | 53 | 68.2 | 59.9 | 8.3 | 5 |
| Python3 | 332/332 | 213.43 | 210.79 - 220.29 | 711.4 | 13.9x | 164 | 22.6 | 22.6 | -0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
