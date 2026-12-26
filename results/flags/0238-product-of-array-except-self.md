# 238. Product of Array Except Self

`productExceptSelf(nums: int[]) -> int[]`

2026-12-25 23:46 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 12 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 314/314 | 2.97 | 247.7 | 1.0x | 1 | 8.6 | 2.3 | 6.3 | 5 |
| Rust | 314/314 | 3.19 | 266.2 | 1.1x | 1 | 7.5 | 2.1 | 5.4 | 5 |
| C++ | 314/314 | 3.25 | 270.8 | 1.1x | 2 | 23.0 | 4.0 | 19.0 | 5 |
| Java | 314/314 | 3.47 | 289.4 | 1.2x | 45 | 76.8 | 46.4 | 30.3 | 5 |
| Go | 314/314 | 3.56 | 296.3 | 1.2x | 2 | 43.5 | 6.2 | 37.3 | 5 |
| C# | 314/314 | 3.74 | 311.7 | 1.3x | 44 | 55.1 | 25.2 | 29.9 | 5 |
| TypeScript | 314/314 | 8.25 | 687.6 | 2.8x | 54 | 110.4 | 59.5 | 50.8 | 5 |
| JavaScript | 314/314 | 8.39 | 699.5 | 2.8x | 51 | 110.3 | 59.2 | 51.1 | 5 |
| Python3 | 314/314 | 138.24 | 11520.0 | 46.5x | 162 | 28.7 | 22.6 | 6.1 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
