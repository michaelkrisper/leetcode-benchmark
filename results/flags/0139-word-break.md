# 139. Word Break

`wordBreak(s: string, wordDict: list<string>) -> bool`

2026-12-26 15:38 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 300 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 316/316 | 16.21 | 16.16 - 16.23 | 54.0 | 1.0x | 1 | 2.4 | 2.3 | 0.1 | 5 |
| Go | 316/316 | 20.60 | 19.72 - 21.62 | 68.7 | 1.3x | 2 | 37.3 | 4.1 | 33.1 | 5 |
| Rust | 316/316 | 24.58 | 24.48 - 24.77 | 81.9 | 1.5x | 1 | 2.3 | 2.1 | 0.2 | 5 |
| C# | 316/316 | 37.90 | 37.16 - 38.36 | 126.3 | 2.3x | 44 | 39.3 | 25.2 | 14.1 | 5 |
| Java | 316/316 | 44.22 | 40.59 - 46.99 | 147.4 | 2.7x | 45 | 89.7 | 46.5 | 43.2 | 5 |
| C++ | 316/316 | 55.00 | 54.95 - 55.13 | 183.3 | 3.4x | 2 | 4.3 | 4.1 | 0.1 | 5 |
| Python3 | 316/316 | 95.24 | 94.72 - 96.34 | 317.5 | 5.9x | 161 | 23.6 | 22.7 | 0.9 | 5 |
| TypeScript | 316/316 | 102.00 | 101.35 - 103.63 | 340.0 | 6.3x | 56 | 82.3 | 59.3 | 23.1 | 5 |
| JavaScript | 316/316 | 102.77 | 101.15 - 104.57 | 342.6 | 6.3x | 56 | 82.5 | 59.9 | 22.6 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
