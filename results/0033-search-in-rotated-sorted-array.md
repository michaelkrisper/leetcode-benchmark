# 33. Search in Rotated Sorted Array

`search(nums: int[], target: int) -> int`

2026-12-26 13:53 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 1000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 563/563 | 0.05 | 0.05 - 0.06 | 0.1 | 1.0x | 1 | 2.5 | 2.3 | 0.3 | 5 |
| Rust | 563/563 | 0.08 | 0.08 - 0.09 | 0.1 | 1.5x | 1 | 2.5 | 2.2 | 0.3 | 5 |
| C++ | 563/563 | 0.09 | 0.08 - 0.09 | 0.1 | 1.7x | 2 | 5.2 | 4.0 | 1.1 | 5 |
| Go | 563/563 | 0.10 | 0.10 - 0.10 | 0.1 | 1.9x | 2 | 37.0 | 4.1 | 32.9 | 5 |
| JavaScript | 563/563 | 0.15 | 0.15 - 0.17 | 0.2 | 3.0x | 54 | 75.1 | 59.6 | 15.4 | 5 |
| TypeScript | 563/563 | 0.15 | 0.15 - 0.16 | 0.2 | 3.0x | 54 | 75.4 | 59.8 | 15.6 | 5 |
| C# | 563/563 | 0.23 | 0.21 - 0.24 | 0.2 | 4.4x | 38 | 39.3 | 24.1 | 15.2 | 5 |
| Java | 563/563 | 0.30 | 0.28 - 0.36 | 0.3 | 5.7x | 47 | 85.4 | 42.9 | 42.4 | 5 |
| Python3 | 563/563 | 2.80 | 2.74 - 2.84 | 2.8 | 53.9x | 163 | 22.6 | 22.5 | 0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
