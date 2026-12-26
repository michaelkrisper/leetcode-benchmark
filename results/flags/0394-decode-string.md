# 394. Decode String

`decodeString(s: string) -> string`

2026-12-25 23:42 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 300 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 315/315 | 0.55 | 1.8 | 1.0x | 1 | 2.4 | 2.2 | 0.2 | 5 |
| Rust | 315/315 | 1.03 | 3.4 | 1.9x | 1 | 2.2 | 2.1 | 0.1 | 5 |
| C++ | 315/315 | 1.48 | 4.9 | 2.7x | 2 | 4.5 | 4.2 | 0.4 | 5 |
| TypeScript | 315/315 | 1.69 | 5.6 | 3.1x | 50 | 120.1 | 59.9 | 60.2 | 5 |
| JavaScript | 315/315 | 1.70 | 5.7 | 3.1x | 50 | 119.7 | 59.4 | 60.3 | 5 |
| Python3 | 315/315 | 2.60 | 8.7 | 4.8x | 161 | 23.8 | 22.7 | 1.1 | 5 |
| Java | 315/315 | 5.93 | 19.8 | 10.8x | 54 | 84.6 | 46.4 | 38.2 | 1 |
| Go | 315/315 | 10.12 | 33.7 | 18.5x | 19 | 39.5 | 4.1 | 35.4 | 1 |
| C# | 315/315 | 12.45 | 41.5 | 22.8x | 45 | 47.1 | 25.2 | 21.9 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
