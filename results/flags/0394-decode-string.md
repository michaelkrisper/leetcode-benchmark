# 394. Decode String

`decodeString(s: string) -> string`

2026-12-26 15:31 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 300 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 315/315 | 0.55 | 0.55 - 0.56 | 1.8 | 1.0x | 1 | 2.4 | 2.3 | 0.1 | 5 |
| Rust | 315/315 | 1.01 | 1.00 - 1.04 | 3.4 | 1.8x | 1 | 2.3 | 2.1 | 0.1 | 5 |
| C++ | 315/315 | 1.47 | 1.45 - 1.48 | 4.9 | 2.7x | 2 | 4.5 | 4.0 | 0.5 | 5 |
| JavaScript | 315/315 | 1.66 | 1.63 - 1.88 | 5.5 | 3.0x | 53 | 120.6 | 59.6 | 61.0 | 5 |
| TypeScript | 315/315 | 1.69 | 1.53 - 1.85 | 5.6 | 3.1x | 52 | 120.0 | 59.2 | 60.8 | 5 |
| Python3 | 315/315 | 2.64 | 2.62 - 2.68 | 8.8 | 4.8x | 162 | 23.7 | 22.7 | 0.9 | 5 |
| Java | 315/315 | 5.90 | 5.82 - 6.00 | 19.7 | 10.7x | 45 | 85.2 | 46.4 | 38.7 | 5 |
| Go | 315/315 | 9.97 | 9.24 - 10.73 | 33.2 | 18.1x | 2 | 37.7 | 6.0 | 31.7 | 5 |
| C# | 315/315 | 12.52 | 12.17 - 12.73 | 41.7 | 22.7x | 44 | 46.6 | 25.2 | 21.4 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
