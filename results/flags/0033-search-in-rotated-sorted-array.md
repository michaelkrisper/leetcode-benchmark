# 33. Search in Rotated Sorted Array

`search(nums: int[], target: int) -> int`

2026-12-26 16:08 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 1000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 563/563 | 0.05 | 0.05 - 0.06 | 0.1 | 1.0x | 1 | 2.5 | 2.3 | 0.2 | 5 |
| Rust | 563/563 | 0.09 | 0.08 - 0.09 | 0.1 | 1.7x | 1 | 2.4 | 2.1 | 0.3 | 5 |
| C++ | 563/563 | 0.09 | 0.08 - 0.09 | 0.1 | 1.7x | 2 | 5.2 | 4.2 | 1.0 | 5 |
| Go | 563/563 | 0.09 | 0.09 - 0.09 | 0.1 | 1.8x | 2 | 37.0 | 6.2 | 30.9 | 5 |
| C# | 563/563 | 0.10 | 0.09 - 0.10 | 0.1 | 1.9x | 44 | 37.6 | 25.2 | 12.3 | 5 |
| TypeScript | 563/563 | 0.16 | 0.16 - 0.17 | 0.2 | 3.2x | 53 | 75.5 | 59.6 | 15.9 | 5 |
| JavaScript | 563/563 | 0.17 | 0.15 - 0.18 | 0.2 | 3.3x | 52 | 75.4 | 60.1 | 15.3 | 5 |
| Java | 563/563 | 0.31 | 0.30 - 0.34 | 0.3 | 6.2x | 46 | 70.6 | 46.6 | 24.1 | 5 |
| Python3 | 563/563 | 2.73 | 2.68 - 2.79 | 2.7 | 54.0x | 162 | 23.9 | 22.8 | 1.2 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
