# 72. Edit Distance

`minDistance(word1: string, word2: string) -> int`

2026-12-26 15:31 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 6 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 216/216 | 2.21 | 2.19 - 2.23 | 367.8 | 1.0x | 1 | 2.2 | 2.3 | -0.0 | 5 |
| C++ | 216/216 | 2.36 | 2.35 - 2.40 | 393.6 | 1.1x | 2 | 4.1 | 4.2 | -0.0 | 5 |
| Rust | 216/216 | 2.66 | 2.66 - 2.68 | 443.7 | 1.2x | 1 | 2.2 | 2.1 | 0.1 | 5 |
| Go | 216/216 | 4.50 | 4.48 - 4.57 | 749.9 | 2.0x | 2 | 6.4 | 6.0 | 0.3 | 5 |
| C# | 216/216 | 5.35 | 5.31 - 5.41 | 891.4 | 2.4x | 44 | 31.0 | 25.2 | 5.8 | 5 |
| Java | 216/216 | 8.65 | 8.62 - 8.68 | 1441.1 | 3.9x | 46 | 48.5 | 46.5 | 2.1 | 5 |
| TypeScript | 216/216 | 8.84 | 8.48 - 8.97 | 1473.9 | 4.0x | 57 | 61.3 | 60.0 | 1.3 | 5 |
| JavaScript | 216/216 | 8.93 | 8.42 - 9.09 | 1488.0 | 4.0x | 54 | 60.6 | 59.6 | 1.0 | 5 |
| Python3 | 216/216 | 94.93 | 94.77 - 95.01 | 15822.1 | 43.0x | 162 | 23.8 | 22.7 | 1.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
