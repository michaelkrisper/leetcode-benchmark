# 438. Find All Anagrams in a String

`findAnagrams(s: string, p: string) -> list<int>`

2026-12-26 13:24 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 30 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 315/315 | 2.96 | 2.94 - 2.98 | 98.8 | 1.0x | 1 | 2.4 | 2.3 | 0.1 | 5 |
| C++ | 315/315 | 3.00 | 2.99 - 3.02 | 100.1 | 1.0x | 2 | 4.3 | 4.0 | 0.3 | 5 |
| Rust | 315/315 | 3.10 | 3.07 - 3.12 | 103.5 | 1.0x | 1 | 2.3 | 2.3 | 0.1 | 5 |
| Go | 315/315 | 3.63 | 3.63 - 3.70 | 120.9 | 1.2x | 2 | 20.5 | 6.1 | 14.4 | 5 |
| C# | 315/315 | 11.59 | 11.47 - 11.62 | 386.3 | 3.9x | 37 | 36.1 | 24.1 | 12.1 | 5 |
| Java | 315/315 | 15.40 | 15.02 - 17.10 | 513.3 | 5.2x | 48 | 60.7 | 42.8 | 17.9 | 5 |
| JavaScript | 315/315 | 15.61 | 15.16 - 15.75 | 520.2 | 5.3x | 49 | 64.5 | 59.7 | 4.8 | 5 |
| TypeScript | 315/315 | 15.65 | 15.58 - 15.71 | 521.6 | 5.3x | 56 | 64.6 | 59.4 | 5.2 | 5 |
| Python3 | 315/315 | 437.39 | 434.03 - 438.76 | 14579.8 | 147.5x | 165 | 22.6 | 22.6 | 0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
