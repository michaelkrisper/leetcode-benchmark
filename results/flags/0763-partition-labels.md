# 763. Partition Labels

`partitionLabels(s: string) -> list<int>`

2026-12-26 15:32 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 3000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 214/214 | 2.57 | 2.53 - 2.77 | 0.9 | 1.0x | 1 | 2.4 | 2.2 | 0.1 | 5 |
| C++ | 214/214 | 2.72 | 2.70 - 2.76 | 0.9 | 1.1x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| Rust | 214/214 | 3.74 | 3.70 - 3.95 | 1.2 | 1.5x | 1 | 2.1 | 2.0 | 0.0 | 5 |
| Go | 214/214 | 3.98 | 3.97 - 4.04 | 1.3 | 1.6x | 2 | 16.7 | 4.1 | 12.6 | 5 |
| C# | 214/214 | 5.12 | 5.09 - 5.20 | 1.7 | 2.0x | 44 | 33.4 | 25.3 | 8.1 | 5 |
| Java | 214/214 | 9.52 | 8.86 - 11.35 | 3.2 | 3.7x | 46 | 59.8 | 46.6 | 13.2 | 5 |
| TypeScript | 214/214 | 10.52 | 10.47 - 11.90 | 3.5 | 4.1x | 58 | 64.2 | 59.2 | 4.9 | 5 |
| JavaScript | 214/214 | 11.39 | 10.72 - 12.03 | 3.8 | 4.4x | 52 | 64.3 | 59.2 | 5.1 | 5 |
| Python3 | 214/214 | 158.87 | 157.78 - 180.64 | 53.0 | 61.9x | 163 | 23.9 | 22.7 | 1.2 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
