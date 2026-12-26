# 763. Partition Labels

`partitionLabels(s: string) -> list<int>`

2026-12-25 23:42 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 3000 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 214/214 | 2.55 | 0.8 | 1.0x | 1 | 2.4 | 2.2 | 0.2 | 5 |
| C++ | 214/214 | 2.71 | 0.9 | 1.1x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| Rust | 214/214 | 3.74 | 1.2 | 1.5x | 1 | 2.1 | 2.1 | -0.1 | 5 |
| Go | 214/214 | 3.97 | 1.3 | 1.6x | 2 | 18.7 | 4.1 | 14.6 | 5 |
| C# | 214/214 | 5.09 | 1.7 | 2.0x | 44 | 33.3 | 25.3 | 8.0 | 5 |
| Java | 214/214 | 9.26 | 3.1 | 3.6x | 46 | 58.3 | 46.6 | 11.7 | 5 |
| TypeScript | 214/214 | 11.36 | 3.8 | 4.5x | 52 | 64.4 | 59.4 | 5.0 | 5 |
| JavaScript | 214/214 | 11.55 | 3.9 | 4.5x | 50 | 64.6 | 60.0 | 4.6 | 5 |
| Python3 | 214/214 | 157.08 | 52.4 | 61.6x | 161 | 23.9 | 22.6 | 1.3 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
