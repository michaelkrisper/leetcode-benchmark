# 76. Minimum Window Substring

`minWindow(s: string, t: string) -> string`

2026-12-26 14:23 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 10 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 318/318 | 2.13 | 2.12 - 2.14 | 212.8 | 1.0x | 1 | 2.4 | 2.3 | 0.1 | 5 |
| C++ | 318/318 | 2.33 | 2.32 - 2.34 | 232.8 | 1.1x | 2 | 4.5 | 4.0 | 0.5 | 5 |
| Go | 318/318 | 2.42 | 2.41 - 2.44 | 241.7 | 1.1x | 2 | 12.4 | 6.1 | 6.3 | 5 |
| C | 318/318 | 2.42 | 2.42 - 2.44 | 242.1 | 1.1x | 1 | 2.8 | 2.3 | 0.4 | 5 |
| C# | 318/318 | 3.11 | 3.08 - 3.15 | 310.7 | 1.5x | 44 | 39.3 | 25.3 | 14.0 | 5 |
| Java | 318/318 | 7.51 | 6.32 - 9.11 | 750.5 | 3.5x | 46 | 63.4 | 46.4 | 17.0 | 5 |
| JavaScript | 318/318 | 9.08 | 9.01 - 9.66 | 907.5 | 4.3x | 52 | 64.1 | 59.0 | 5.0 | 5 |
| TypeScript | 318/318 | 9.21 | 9.01 - 9.40 | 920.7 | 4.3x | 53 | 64.1 | 59.7 | 4.4 | 5 |
| Python3 | 318/318 | 119.65 | 119.22 - 119.85 | 11964.8 | 56.2x | 161 | 23.7 | 22.7 | 0.9 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
