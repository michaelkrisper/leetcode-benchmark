# 72. Edit Distance

`minDistance(word1: string, word2: string) -> int`

2026-12-26 14:22 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 6 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 216/216 | 0.09 | 0.09 - 0.09 | 14.3 | 1.0x | 2 | 4.2 | 4.1 | 0.1 | 5 |
| C | 216/216 | 0.09 | 0.09 - 0.10 | 15.5 | 1.1x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| Rust | 216/216 | 0.10 | 0.10 - 0.10 | 16.4 | 1.1x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| C# | 216/216 | 0.11 | 0.11 - 0.11 | 18.6 | 1.3x | 44 | 31.1 | 25.2 | 5.8 | 5 |
| Go | 216/216 | 0.15 | 0.15 - 0.16 | 24.3 | 1.7x | 2 | 6.2 | 6.1 | 0.1 | 5 |
| Java | 216/216 | 0.68 | 0.62 - 1.10 | 112.6 | 7.8x | 46 | 47.7 | 46.5 | 1.2 | 5 |
| JavaScript | 216/216 | 0.78 | 0.75 - 1.17 | 130.0 | 9.1x | 53 | 60.1 | 59.8 | 0.3 | 5 |
| TypeScript | 216/216 | 1.02 | 0.79 - 1.27 | 169.6 | 11.8x | 50 | 60.5 | 59.5 | 1.0 | 5 |
| Python3 | 216/216 | 4.75 | 4.70 - 4.80 | 792.3 | 55.2x | 162 | 23.8 | 22.7 | 1.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
