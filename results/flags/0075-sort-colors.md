# 75. Sort Colors

`sortColors(mut nums: int[]) -> void`

2026-12-25 23:50 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 6000 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 471/471 | 2.85 | 0.5 | 1.0x | 1 | 2.1 | 2.1 | 0.0 | 5 |
| C | 471/471 | 3.20 | 0.5 | 1.1x | 1 | 2.5 | 2.2 | 0.3 | 5 |
| Go | 471/471 | 4.20 | 0.7 | 1.5x | 2 | 38.4 | 6.2 | 32.2 | 5 |
| C++ | 471/471 | 5.13 | 0.9 | 1.8x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| C# | 471/471 | 6.07 | 1.0 | 2.1x | 47 | 33.4 | 25.2 | 8.2 | 5 |
| TypeScript | 471/471 | 6.10 | 1.0 | 2.1x | 56 | 90.9 | 59.1 | 31.8 | 5 |
| JavaScript | 471/471 | 6.34 | 1.1 | 2.2x | 53 | 89.5 | 59.1 | 30.4 | 5 |
| Java | 471/471 | 6.72 | 1.1 | 2.4x | 45 | 66.4 | 46.4 | 20.0 | 5 |
| Python3 | 471/471 | 86.98 | 14.5 | 30.6x | 165 | 23.9 | 22.7 | 1.1 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
