# 394. Decode String

`decodeString(s: string) -> string`

2026-12-26 13:20 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 300 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 315/315 | 0.54 | 0.54 - 0.55 | 1.8 | 1.0x | 1 | 2.4 | 2.3 | 0.1 | 5 |
| Rust | 315/315 | 1.05 | 1.04 - 1.06 | 3.5 | 2.0x | 1 | 2.4 | 2.3 | 0.1 | 5 |
| C++ | 315/315 | 1.49 | 1.47 - 1.51 | 5.0 | 2.8x | 2 | 4.5 | 4.0 | 0.5 | 5 |
| JavaScript | 315/315 | 1.60 | 1.54 - 1.90 | 5.3 | 3.0x | 53 | 120.2 | 59.5 | 60.7 | 5 |
| TypeScript | 315/315 | 1.74 | 1.50 - 2.08 | 5.8 | 3.2x | 54 | 119.9 | 59.7 | 60.2 | 5 |
| Python3 | 315/315 | 2.52 | 2.51 - 2.54 | 8.4 | 4.7x | 162 | 22.6 | 22.6 | 0.0 | 5 |
| Java | 315/315 | 6.54 | 6.44 - 6.68 | 21.8 | 12.2x | 47 | 128.8 | 42.9 | 85.9 | 5 |
| Go | 315/315 | 10.04 | 9.32 - 11.22 | 33.5 | 18.7x | 2 | 37.6 | 6.1 | 31.5 | 5 |
| C# | 315/315 | 13.15 | 12.54 - 13.94 | 43.8 | 24.5x | 37 | 45.0 | 24.1 | 20.9 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
