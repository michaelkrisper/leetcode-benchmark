# 139. Word Break

`wordBreak(s: string, wordDict: list<string>) -> bool`

2026-12-26 14:25 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 300 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 316/316 | 2.55 | 2.55 - 2.56 | 8.5 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| C++ | 316/316 | 2.60 | 2.58 - 2.63 | 8.7 | 1.0x | 2 | 4.3 | 4.1 | 0.2 | 5 |
| C | 316/316 | 3.42 | 3.38 - 3.47 | 11.4 | 1.3x | 1 | 2.4 | 2.3 | 0.1 | 5 |
| Go | 316/316 | 3.72 | 3.68 - 3.97 | 12.4 | 1.5x | 2 | 37.1 | 6.1 | 31.0 | 5 |
| C# | 316/316 | 4.56 | 4.50 - 4.62 | 15.2 | 1.8x | 44 | 37.1 | 25.3 | 11.9 | 5 |
| Java | 316/316 | 7.49 | 6.87 - 7.97 | 25.0 | 2.9x | 46 | 86.7 | 46.3 | 40.4 | 5 |
| JavaScript | 316/316 | 13.09 | 12.89 - 13.62 | 43.6 | 5.1x | 53 | 72.5 | 59.3 | 13.1 | 5 |
| TypeScript | 316/316 | 13.17 | 12.91 - 14.09 | 43.9 | 5.2x | 52 | 72.8 | 59.2 | 13.5 | 5 |
| Python3 | 316/316 | 62.72 | 62.49 - 63.11 | 209.1 | 24.6x | 161 | 23.8 | 22.7 | 1.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
