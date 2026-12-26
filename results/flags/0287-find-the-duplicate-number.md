# 287. Find the Duplicate Number

`findDuplicate(nums: int[]) -> int`

2026-12-25 23:47 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 12 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| Java | 315/315 | 13.86 | 1154.6 | 1.0x | 45 | 68.7 | 46.3 | 22.3 | 5 |
| C# | 315/315 | 16.56 | 1380.1 | 1.2x | 44 | 50.6 | 25.3 | 25.3 | 5 |
| Rust | 315/315 | 17.69 | 1474.1 | 1.3x | 1 | 8.7 | 2.1 | 6.5 | 5 |
| C | 315/315 | 19.22 | 1601.3 | 1.4x | 1 | 10.2 | 2.3 | 7.9 | 5 |
| Go | 315/315 | 19.83 | 1652.3 | 1.4x | 2 | 36.6 | 4.2 | 32.4 | 5 |
| C++ | 315/315 | 21.09 | 1757.1 | 1.5x | 2 | 23.9 | 4.0 | 19.8 | 5 |
| JavaScript | 315/315 | 23.52 | 1960.4 | 1.7x | 47 | 76.7 | 59.4 | 17.4 | 5 |
| TypeScript | 315/315 | 23.60 | 1966.7 | 1.7x | 51 | 76.1 | 59.7 | 16.4 | 5 |
| Python3 | 315/315 | 150.24 | 12519.7 | 10.8x | 162 | 31.1 | 22.7 | 8.3 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
