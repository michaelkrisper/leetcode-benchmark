# 763. Partition Labels

`partitionLabels(s: string) -> list<int>`

2026-12-26 13:22 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 3000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 214/214 | 2.79 | 2.75 - 2.80 | 0.9 | 1.0x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| C | 214/214 | 2.81 | 2.80 - 2.82 | 0.9 | 1.0x | 1 | 2.4 | 2.2 | 0.2 | 5 |
| Rust | 214/214 | 3.75 | 3.75 - 3.79 | 1.3 | 1.3x | 1 | 2.2 | 2.2 | 0.1 | 5 |
| Go | 214/214 | 3.99 | 3.93 - 4.04 | 1.3 | 1.4x | 2 | 18.7 | 6.1 | 12.5 | 5 |
| Java | 214/214 | 8.61 | 8.52 - 9.65 | 2.9 | 3.1x | 47 | 59.5 | 43.0 | 16.6 | 5 |
| JavaScript | 214/214 | 11.18 | 10.71 - 11.45 | 3.7 | 4.0x | 54 | 65.1 | 59.1 | 6.1 | 5 |
| TypeScript | 214/214 | 11.84 | 10.70 - 12.06 | 3.9 | 4.2x | 53 | 64.2 | 59.8 | 4.4 | 5 |
| C# | 214/214 | 33.21 | 32.69 - 34.95 | 11.1 | 11.9x | 38 | 33.2 | 24.1 | 9.0 | 5 |
| Python3 | 214/214 | 168.73 | 164.75 - 170.25 | 56.2 | 60.4x | 161 | 22.5 | 22.6 | -0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
