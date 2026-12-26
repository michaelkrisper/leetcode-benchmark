# 45. Jump Game II

`jump(nums: int[]) -> int`

2026-12-25 23:48 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 200 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 314/314 | 2.64 | 13.2 | 1.0x | 1 | 2.8 | 2.2 | 0.5 | 5 |
| C++ | 314/314 | 2.65 | 13.3 | 1.0x | 2 | 6.2 | 4.2 | 2.0 | 5 |
| Go | 314/314 | 3.04 | 15.2 | 1.2x | 2 | 36.8 | 4.2 | 32.6 | 5 |
| TypeScript | 314/314 | 4.41 | 22.1 | 1.7x | 52 | 65.8 | 59.4 | 6.3 | 5 |
| JavaScript | 314/314 | 4.54 | 22.7 | 1.7x | 52 | 66.1 | 59.5 | 6.6 | 5 |
| Rust | 314/314 | 4.69 | 23.4 | 1.8x | 1 | 2.6 | 2.1 | 0.4 | 5 |
| Java | 314/314 | 6.58 | 32.9 | 2.5x | 46 | 63.2 | 46.4 | 16.7 | 5 |
| C# | 314/314 | 7.34 | 36.7 | 2.8x | 44 | 37.9 | 25.2 | 12.7 | 5 |
| Python3 | 314/314 | 117.42 | 587.1 | 44.5x | 160 | 23.5 | 22.7 | 0.7 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
