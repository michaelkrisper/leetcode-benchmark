# 33. Search in Rotated Sorted Array

`search(nums: int[], target: int) -> int`

2026-12-26 11:07 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 1000 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 563/563 | 0.05 | 0.1 | 1.0x | 1 | 2.5 | 2.3 | 0.2 | 5 |
| Rust | 563/563 | 0.08 | 0.1 | 1.6x | 1 | 2.4 | 2.1 | 0.3 | 5 |
| C++ | 563/563 | 0.09 | 0.1 | 1.7x | 2 | 5.2 | 4.1 | 1.0 | 5 |
| Go | 563/563 | 0.09 | 0.1 | 1.8x | 2 | 37.0 | 6.2 | 30.8 | 5 |
| C# | 563/563 | 0.09 | 0.1 | 1.8x | 44 | 37.6 | 25.2 | 12.4 | 5 |
| JavaScript | 563/563 | 0.15 | 0.2 | 2.9x | 52 | 75.2 | 59.9 | 15.4 | 5 |
| TypeScript | 563/563 | 0.16 | 0.2 | 3.0x | 56 | 75.4 | 59.3 | 16.0 | 5 |
| Java | 563/563 | 0.30 | 0.3 | 5.7x | 45 | 70.1 | 46.6 | 23.5 | 5 |
| Python3 | 563/563 | 2.69 | 2.7 | 51.1x | 162 | 23.8 | 22.7 | 1.1 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
