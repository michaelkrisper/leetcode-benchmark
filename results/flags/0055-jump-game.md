# 55. Jump Game

`canJump(nums: int[]) -> bool`

2026-12-25 23:46 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 200 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| Go | 315/315 | 2.16 | 10.8 | 1.0x | 3 | 36.8 | 6.2 | 30.6 | 5 |
| C++ | 315/315 | 2.32 | 11.6 | 1.1x | 2 | 6.2 | 4.1 | 2.1 | 5 |
| C | 315/315 | 2.45 | 12.2 | 1.1x | 1 | 2.8 | 2.3 | 0.5 | 5 |
| TypeScript | 315/315 | 2.62 | 13.1 | 1.2x | 60 | 65.4 | 59.1 | 6.3 | 5 |
| Rust | 315/315 | 2.78 | 13.9 | 1.3x | 1 | 2.6 | 2.1 | 0.5 | 5 |
| JavaScript | 315/315 | 2.79 | 14.0 | 1.3x | 54 | 66.0 | 59.3 | 6.6 | 5 |
| Java | 315/315 | 6.23 | 31.1 | 2.9x | 45 | 65.1 | 46.5 | 18.6 | 5 |
| C# | 315/315 | 7.69 | 38.5 | 3.6x | 44 | 37.6 | 25.3 | 12.3 | 5 |
| Python3 | 315/315 | 118.94 | 594.7 | 55.0x | 161 | 23.7 | 22.6 | 1.1 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
