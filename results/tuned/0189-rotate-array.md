# 189. Rotate Array

`rotate(mut nums: int[], k: int) -> void`

2026-12-26 14:45 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 35 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 251/251 | 1.18 | 1.08 - 1.21 | 33.7 | 1.0x | 1 | 8.1 | 2.3 | 5.8 | 5 |
| C# | 251/251 | 1.23 | 1.22 - 1.24 | 35.1 | 1.0x | 44 | 64.0 | 25.2 | 38.8 | 5 |
| C | 251/251 | 1.44 | 1.28 - 1.50 | 41.0 | 1.2x | 1 | 9.3 | 2.3 | 7.0 | 5 |
| C++ | 251/251 | 1.61 | 1.58 - 1.90 | 46.1 | 1.4x | 2 | 23.7 | 4.2 | 19.5 | 5 |
| Java | 251/251 | 1.64 | 1.62 - 1.66 | 46.7 | 1.4x | 46 | 82.8 | 46.6 | 36.2 | 5 |
| Go | 251/251 | 2.62 | 2.59 - 2.73 | 74.9 | 2.2x | 2 | 44.2 | 6.2 | 38.0 | 5 |
| JavaScript | 251/251 | 4.95 | 4.81 - 5.00 | 141.5 | 4.2x | 51 | 184.6 | 59.3 | 125.3 | 5 |
| TypeScript | 251/251 | 4.96 | 4.72 - 5.12 | 141.7 | 4.2x | 52 | 184.1 | 59.1 | 125.0 | 5 |
| Python3 | 251/251 | 89.36 | 88.68 - 89.79 | 2553.3 | 75.8x | 161 | 31.6 | 22.7 | 8.9 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
