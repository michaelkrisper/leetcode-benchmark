# 394. Decode String

`decodeString(s: string) -> string`

2026-12-26 14:23 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 300 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 315/315 | 0.45 | 0.45 - 0.45 | 1.5 | 1.0x | 1 | 2.4 | 2.3 | 0.0 | 5 |
| C++ | 315/315 | 0.46 | 0.46 - 0.46 | 1.5 | 1.0x | 2 | 4.4 | 4.0 | 0.4 | 5 |
| Rust | 315/315 | 0.47 | 0.46 - 0.48 | 1.6 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| C# | 315/315 | 1.70 | 1.60 - 1.79 | 5.7 | 3.8x | 44 | 42.2 | 25.2 | 17.0 | 5 |
| Go | 315/315 | 1.84 | 1.73 - 1.87 | 6.1 | 4.1x | 2 | 36.9 | 6.0 | 30.9 | 5 |
| Python3 | 315/315 | 2.19 | 2.19 - 2.25 | 7.3 | 4.9x | 161 | 23.7 | 22.7 | 1.0 | 5 |
| Java | 315/315 | 2.54 | 2.46 - 2.71 | 8.5 | 5.6x | 47 | 83.7 | 46.5 | 37.2 | 5 |
| JavaScript | 315/315 | 3.78 | 3.63 - 3.94 | 12.6 | 8.4x | 55 | 138.7 | 59.6 | 79.1 | 5 |
| TypeScript | 315/315 | 3.80 | 3.50 - 3.90 | 12.7 | 8.4x | 54 | 142.1 | 59.5 | 82.6 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
