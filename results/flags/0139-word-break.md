# 139. Word Break

`wordBreak(s: string, wordDict: list<string>) -> bool`

2026-12-25 23:53 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 300 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 316/316 | 16.20 | 54.0 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| Go | 316/316 | 20.83 | 69.4 | 1.3x | 2 | 37.4 | 4.1 | 33.2 | 5 |
| Rust | 316/316 | 24.60 | 82.0 | 1.5x | 1 | 2.3 | 2.1 | 0.3 | 5 |
| C# | 316/316 | 37.97 | 126.6 | 2.3x | 44 | 39.3 | 25.3 | 14.0 | 5 |
| Java | 316/316 | 41.23 | 137.4 | 2.5x | 45 | 82.0 | 46.5 | 35.5 | 5 |
| C++ | 316/316 | 54.97 | 183.2 | 3.4x | 2 | 4.3 | 4.1 | 0.2 | 5 |
| Python3 | 316/316 | 95.39 | 318.0 | 5.9x | 162 | 23.7 | 22.7 | 1.0 | 5 |
| TypeScript | 316/316 | 101.36 | 337.9 | 6.3x | 52 | 83.0 | 59.7 | 23.4 | 5 |
| JavaScript | 316/316 | 102.08 | 340.3 | 6.3x | 53 | 82.3 | 60.0 | 22.2 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
