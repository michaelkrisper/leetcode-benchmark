# 72. Edit Distance

`minDistance(word1: string, word2: string) -> int`

2026-12-26 13:21 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 6 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 216/216 | 2.50 | 2.48 - 2.51 | 415.9 | 1.0x | 2 | 4.2 | 4.2 | 0.0 | 5 |
| Rust | 216/216 | 2.87 | 2.87 - 2.91 | 478.3 | 1.2x | 1 | 2.2 | 2.3 | -0.0 | 5 |
| Go | 216/216 | 4.53 | 4.46 - 4.54 | 755.5 | 1.8x | 2 | 6.4 | 6.1 | 0.3 | 5 |
| C# | 216/216 | 5.21 | 5.20 - 5.21 | 867.5 | 2.1x | 38 | 28.2 | 24.1 | 4.0 | 5 |
| C | 216/216 | 5.76 | 5.75 - 5.82 | 959.6 | 2.3x | 1 | 2.3 | 2.3 | -0.0 | 5 |
| Java | 216/216 | 8.65 | 8.65 - 8.72 | 1442.1 | 3.5x | 47 | 45.0 | 42.9 | 2.2 | 5 |
| TypeScript | 216/216 | 8.94 | 8.55 - 10.80 | 1489.3 | 3.6x | 55 | 61.2 | 59.7 | 1.5 | 5 |
| JavaScript | 216/216 | 9.00 | 8.23 - 9.09 | 1499.8 | 3.6x | 54 | 61.1 | 59.5 | 1.6 | 5 |
| Python3 | 216/216 | 159.59 | 159.42 - 159.89 | 26598.1 | 64.0x | 162 | 22.6 | 22.5 | 0.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
