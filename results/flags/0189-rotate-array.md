# 189. Rotate Array

`rotate(mut nums: int[], k: int) -> void`

2026-12-26 16:14 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 35 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C# | 251/251 | 1.26 | 1.26 - 1.32 | 36.1 | 1.0x | 44 | 60.3 | 25.2 | 35.1 | 5 |
| Rust | 251/251 | 1.50 | 1.41 - 1.52 | 42.7 | 1.2x | 1 | 7.0 | 2.1 | 5.0 | 5 |
| C++ | 251/251 | 2.09 | 2.06 - 2.10 | 59.7 | 1.7x | 2 | 23.4 | 4.2 | 19.2 | 5 |
| C | 251/251 | 3.18 | 3.17 - 3.31 | 90.8 | 2.5x | 1 | 9.6 | 2.3 | 7.3 | 5 |
| Go | 251/251 | 3.61 | 3.57 - 3.70 | 103.2 | 2.9x | 2 | 45.7 | 6.2 | 39.5 | 5 |
| Java | 251/251 | 4.35 | 4.30 - 4.49 | 124.3 | 3.4x | 46 | 74.6 | 46.5 | 28.1 | 5 |
| TypeScript | 251/251 | 4.91 | 4.73 - 5.07 | 140.2 | 3.9x | 51 | 182.0 | 59.6 | 122.4 | 5 |
| JavaScript | 251/251 | 4.98 | 4.80 - 5.26 | 142.2 | 3.9x | 53 | 185.1 | 59.5 | 125.6 | 5 |
| Python3 | 251/251 | 86.83 | 86.27 - 87.92 | 2480.9 | 68.8x | 161 | 31.2 | 22.7 | 8.5 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
