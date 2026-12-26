# 72. Edit Distance

`minDistance(word1: string, word2: string) -> int`

2026-12-25 23:42 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 6 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 216/216 | 2.22 | 369.2 | 1.0x | 1 | 2.2 | 2.4 | -0.2 | 5 |
| C++ | 216/216 | 2.35 | 391.7 | 1.1x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| Rust | 216/216 | 2.67 | 444.2 | 1.2x | 1 | 2.1 | 2.1 | 0.0 | 5 |
| Go | 216/216 | 4.56 | 760.7 | 2.1x | 2 | 6.3 | 4.1 | 2.2 | 5 |
| C# | 216/216 | 5.36 | 893.7 | 2.4x | 44 | 31.0 | 25.2 | 5.8 | 5 |
| Java | 216/216 | 8.66 | 1443.1 | 3.9x | 47 | 48.7 | 46.5 | 2.2 | 5 |
| TypeScript | 216/216 | 8.76 | 1459.6 | 4.0x | 54 | 60.6 | 60.0 | 0.6 | 5 |
| JavaScript | 216/216 | 8.86 | 1477.3 | 4.0x | 53 | 60.4 | 59.6 | 0.8 | 5 |
| Python3 | 216/216 | 94.68 | 15779.2 | 42.7x | 164 | 23.7 | 22.8 | 0.9 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
