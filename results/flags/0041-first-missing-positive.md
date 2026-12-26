# 41. First Missing Positive

`firstMissingPositive(nums: int[]) -> int`

2026-12-25 23:45 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 10 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| Java | 318/318 | 12.63 | 1263.4 | 1.0x | 46 | 68.1 | 46.5 | 21.6 | 5 |
| C | 318/318 | 12.97 | 1296.7 | 1.0x | 1 | 9.5 | 2.2 | 7.2 | 5 |
| C# | 318/318 | 13.63 | 1363.3 | 1.1x | 43 | 50.4 | 25.3 | 25.2 | 5 |
| Go | 318/318 | 14.27 | 1426.5 | 1.1x | 2 | 36.7 | 6.2 | 30.5 | 5 |
| C++ | 318/318 | 14.39 | 1438.7 | 1.1x | 2 | 23.9 | 4.1 | 19.7 | 5 |
| Rust | 318/318 | 15.60 | 1559.9 | 1.2x | 1 | 7.5 | 2.1 | 5.4 | 5 |
| JavaScript | 318/318 | 17.46 | 1746.3 | 1.4x | 53 | 76.4 | 60.1 | 16.4 | 5 |
| TypeScript | 318/318 | 17.48 | 1748.0 | 1.4x | 50 | 75.6 | 59.7 | 15.9 | 5 |
| Python3 | 318/318 | 261.69 | 26169.3 | 20.7x | 161 | 31.1 | 22.7 | 8.3 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
