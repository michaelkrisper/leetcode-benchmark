# 189. Rotate Array

`rotate(mut nums: int[], k: int) -> void`

2026-12-26 14:02 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.02 cores

Bench: 35 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 251/251 | 1.60 | 1.52 - 1.63 | 45.7 | 1.0x | 1 | 8.3 | 2.3 | 6.0 | 5 |
| C# | 251/251 | 1.81 | 1.71 - 1.84 | 51.6 | 1.1x | 38 | 62.5 | 24.1 | 38.3 | 5 |
| C++ | 251/251 | 2.12 | 2.09 - 2.32 | 60.5 | 1.3x | 2 | 23.9 | 4.1 | 19.8 | 5 |
| C | 251/251 | 3.32 | 3.29 - 3.39 | 94.9 | 2.1x | 1 | 10.4 | 2.2 | 8.1 | 5 |
| Go | 251/251 | 3.58 | 3.54 - 3.61 | 102.2 | 2.2x | 2 | 43.9 | 6.1 | 37.8 | 5 |
| Java | 251/251 | 4.38 | 4.31 - 4.52 | 125.2 | 2.7x | 47 | 85.5 | 42.8 | 42.7 | 5 |
| TypeScript | 251/251 | 4.92 | 4.83 - 5.05 | 140.6 | 3.1x | 51 | 184.8 | 59.8 | 124.9 | 5 |
| JavaScript | 251/251 | 4.95 | 4.86 - 5.17 | 141.5 | 3.1x | 55 | 184.2 | 59.3 | 124.9 | 5 |
| Python3 | 251/251 | 86.81 | 86.58 - 87.98 | 2480.2 | 54.3x | 161 | 31.0 | 22.6 | 8.4 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
