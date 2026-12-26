# 438. Find All Anagrams in a String

`findAnagrams(s: string, p: string) -> list<int>`

2026-12-26 15:34 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 30 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 315/315 | 2.45 | 2.44 - 2.46 | 81.5 | 1.0x | 1 | 2.4 | 2.3 | 0.1 | 5 |
| C++ | 315/315 | 2.47 | 2.46 - 2.48 | 82.4 | 1.0x | 2 | 4.3 | 4.0 | 0.2 | 5 |
| Rust | 315/315 | 2.58 | 2.56 - 2.58 | 85.9 | 1.1x | 1 | 2.2 | 2.1 | 0.1 | 5 |
| Go | 315/315 | 3.65 | 3.63 - 3.78 | 121.7 | 1.5x | 2 | 18.6 | 4.1 | 14.5 | 5 |
| C# | 315/315 | 10.53 | 10.48 - 10.55 | 350.9 | 4.3x | 44 | 37.7 | 25.2 | 12.4 | 5 |
| TypeScript | 315/315 | 15.58 | 15.53 - 15.61 | 519.4 | 6.4x | 51 | 64.5 | 59.3 | 5.2 | 5 |
| JavaScript | 315/315 | 15.62 | 15.56 - 15.77 | 520.6 | 6.4x | 53 | 64.5 | 59.6 | 4.8 | 5 |
| Java | 315/315 | 15.88 | 13.93 - 18.27 | 529.3 | 6.5x | 46 | 61.8 | 46.5 | 15.3 | 5 |
| Python3 | 315/315 | 490.21 | 486.13 - 502.79 | 16340.3 | 200.4x | 162 | 23.9 | 22.7 | 1.2 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
