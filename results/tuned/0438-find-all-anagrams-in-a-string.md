# 438. Find All Anagrams in a String

`findAnagrams(s: string, p: string) -> list<int>`

2026-12-26 14:24 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 30 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 315/315 | 2.33 | 2.32 - 2.34 | 77.6 | 1.0x | 1 | 2.4 | 2.3 | 0.1 | 5 |
| C++ | 315/315 | 2.46 | 2.45 - 2.47 | 82.0 | 1.1x | 2 | 4.3 | 4.0 | 0.3 | 5 |
| Rust | 315/315 | 2.55 | 2.54 - 2.56 | 85.1 | 1.1x | 1 | 2.4 | 2.3 | 0.1 | 5 |
| Go | 315/315 | 2.72 | 2.62 - 2.74 | 90.7 | 1.2x | 2 | 30.5 | 6.1 | 24.4 | 5 |
| C# | 315/315 | 4.13 | 4.12 - 4.17 | 137.6 | 1.8x | 44 | 35.7 | 25.2 | 10.5 | 5 |
| TypeScript | 315/315 | 8.09 | 7.99 - 8.49 | 269.6 | 3.5x | 55 | 67.3 | 59.3 | 8.0 | 5 |
| JavaScript | 315/315 | 8.41 | 8.37 - 8.96 | 280.2 | 3.6x | 54 | 67.6 | 59.6 | 8.0 | 5 |
| Java | 315/315 | 11.43 | 11.40 - 14.91 | 381.1 | 4.9x | 46 | 61.8 | 46.4 | 15.5 | 5 |
| Python3 | 315/315 | 184.18 | 183.21 - 184.85 | 6139.2 | 79.1x | 161 | 24.0 | 22.7 | 1.3 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
