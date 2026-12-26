# 139. Word Break

`wordBreak(s: string, wordDict: list<string>) -> bool`

2026-12-26 13:31 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 300 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 316/316 | 16.40 | 16.31 - 16.52 | 54.7 | 1.0x | 1 | 2.4 | 2.3 | 0.1 | 5 |
| Go | 316/316 | 20.28 | 19.67 - 22.51 | 67.6 | 1.2x | 2 | 37.4 | 4.1 | 33.3 | 5 |
| Rust | 316/316 | 25.65 | 25.55 - 25.79 | 85.5 | 1.6x | 1 | 2.5 | 2.3 | 0.2 | 5 |
| Java | 316/316 | 41.66 | 37.77 - 46.44 | 138.9 | 2.5x | 47 | 136.6 | 42.8 | 93.8 | 5 |
| C++ | 316/316 | 54.02 | 53.96 - 54.06 | 180.1 | 3.3x | 2 | 4.3 | 4.2 | 0.1 | 5 |
| C# | 316/316 | 68.75 | 59.95 - 72.31 | 229.2 | 4.2x | 38 | 40.3 | 24.1 | 16.2 | 5 |
| JavaScript | 316/316 | 103.04 | 101.54 - 103.60 | 343.5 | 6.3x | 56 | 82.2 | 59.7 | 22.5 | 5 |
| TypeScript | 316/316 | 104.35 | 103.29 - 107.28 | 347.8 | 6.4x | 53 | 82.4 | 59.8 | 22.6 | 5 |
| Python3 | 316/316 | 109.19 | 108.51 - 111.90 | 364.0 | 6.7x | 161 | 22.6 | 22.6 | 0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
