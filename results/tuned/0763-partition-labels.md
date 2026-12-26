# 763. Partition Labels

`partitionLabels(s: string) -> list<int>`

2026-12-26 14:23 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 3000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 214/214 | 1.59 | 1.56 - 1.67 | 0.5 | 1.0x | 1 | 2.4 | 2.3 | 0.1 | 5 |
| C++ | 214/214 | 1.64 | 1.64 - 1.67 | 0.5 | 1.0x | 2 | 4.2 | 4.1 | 0.1 | 5 |
| Go | 214/214 | 2.00 | 1.95 - 2.02 | 0.7 | 1.3x | 2 | 18.7 | 6.1 | 12.5 | 5 |
| C# | 214/214 | 2.36 | 2.31 - 2.45 | 0.8 | 1.5x | 44 | 33.1 | 25.3 | 7.9 | 5 |
| Rust | 214/214 | 3.67 | 3.62 - 3.70 | 1.2 | 2.3x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| TypeScript | 214/214 | 9.13 | 8.55 - 9.99 | 3.0 | 5.7x | 54 | 64.5 | 59.5 | 5.0 | 5 |
| JavaScript | 214/214 | 9.68 | 9.01 - 10.16 | 3.2 | 6.1x | 50 | 64.1 | 59.1 | 4.9 | 5 |
| Java | 214/214 | 10.45 | 8.67 - 19.14 | 3.5 | 6.6x | 47 | 60.2 | 46.4 | 13.7 | 5 |
| Python3 | 214/214 | 38.46 | 37.19 - 40.26 | 12.8 | 24.2x | 162 | 23.8 | 22.6 | 1.2 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
