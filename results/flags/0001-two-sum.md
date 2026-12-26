# 1. Two Sum

`twoSum(nums: int[], target: int) -> int[]`

2026-12-25 23:44 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 100 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 212/212 | 8.05 | 80.5 | 1.0x | 1 | 3.0 | 2.2 | 0.8 | 5 |
| Rust | 212/212 | 27.17 | 271.7 | 3.4x | 1 | 3.0 | 2.1 | 0.8 | 5 |
| C# | 212/212 | 36.84 | 368.4 | 4.6x | 43 | 38.0 | 25.2 | 12.8 | 5 |
| Go | 212/212 | 41.12 | 411.2 | 5.1x | 2 | 37.2 | 6.2 | 31.0 | 5 |
| Java | 212/212 | 43.91 | 439.1 | 5.5x | 45 | 105.1 | 46.5 | 58.6 | 5 |
| JavaScript | 212/212 | 91.72 | 917.2 | 11.4x | 55 | 101.5 | 59.5 | 42.1 | 1 |
| TypeScript | 212/212 | 92.70 | 927.0 | 11.5x | 54 | 101.6 | 58.5 | 43.2 | 1 |
| C++ | 212/212 | 114.05 | 1140.5 | 14.2x | 2 | 6.3 | 4.1 | 2.2 | 1 |
| Python3 | 212/212 | 143.60 | 1436.0 | 17.8x | 171 | 23.8 | 22.6 | 1.1 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
