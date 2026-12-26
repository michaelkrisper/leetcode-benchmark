# 76. Minimum Window Substring

`minWindow(s: string, t: string) -> string`

2026-12-25 23:42 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 10 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 318/318 | 2.66 | 265.9 | 1.0x | 2 | 4.6 | 4.0 | 0.7 | 5 |
| C | 318/318 | 2.82 | 281.7 | 1.1x | 1 | 2.8 | 2.3 | 0.5 | 5 |
| Rust | 318/318 | 2.88 | 287.7 | 1.1x | 1 | 2.4 | 2.0 | 0.4 | 5 |
| C# | 318/318 | 3.01 | 300.9 | 1.1x | 43 | 39.2 | 25.2 | 14.0 | 5 |
| Go | 318/318 | 4.16 | 415.6 | 1.6x | 2 | 14.2 | 4.1 | 10.2 | 5 |
| Java | 318/318 | 7.63 | 762.6 | 2.9x | 46 | 56.6 | 46.4 | 10.1 | 5 |
| JavaScript | 318/318 | 10.24 | 1024.4 | 3.9x | 52 | 63.7 | 60.1 | 3.5 | 5 |
| TypeScript | 318/318 | 10.31 | 1031.1 | 3.9x | 58 | 63.4 | 59.4 | 4.0 | 5 |
| Python3 | 318/318 | 531.88 | 53187.6 | 200.0x | 162 | 23.8 | 22.8 | 1.0 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
