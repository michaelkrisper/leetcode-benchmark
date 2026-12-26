# 76. Minimum Window Substring

`minWindow(s: string, t: string) -> string`

2026-12-26 15:35 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 10 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 318/318 | 2.66 | 2.65 - 2.67 | 265.8 | 1.0x | 2 | 4.7 | 4.2 | 0.5 | 5 |
| Rust | 318/318 | 2.69 | 2.69 - 2.70 | 268.9 | 1.0x | 1 | 2.5 | 2.1 | 0.4 | 5 |
| C | 318/318 | 2.81 | 2.81 - 2.83 | 281.5 | 1.1x | 1 | 2.8 | 2.3 | 0.5 | 5 |
| C# | 318/318 | 3.04 | 3.00 - 3.12 | 303.8 | 1.1x | 44 | 39.1 | 25.2 | 13.9 | 5 |
| Go | 318/318 | 4.16 | 4.16 - 4.18 | 416.2 | 1.6x | 2 | 12.4 | 6.1 | 6.3 | 5 |
| Java | 318/318 | 7.87 | 7.62 - 8.71 | 786.9 | 3.0x | 46 | 57.7 | 46.5 | 11.2 | 5 |
| TypeScript | 318/318 | 10.33 | 10.22 - 11.01 | 1033.0 | 3.9x | 53 | 63.5 | 59.9 | 3.6 | 5 |
| JavaScript | 318/318 | 10.33 | 9.94 - 12.14 | 1033.0 | 3.9x | 55 | 64.0 | 59.0 | 5.0 | 5 |
| Python3 | 318/318 | 518.64 | 467.98 - 539.78 | 51864.2 | 195.1x | 163 | 23.8 | 22.7 | 1.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
