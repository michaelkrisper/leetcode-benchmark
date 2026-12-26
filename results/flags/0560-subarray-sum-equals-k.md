# 560. Subarray Sum Equals K

`subarraySum(nums: int[], k: int) -> int`

2026-12-25 23:44 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 60 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 316/316 | 8.50 | 141.7 | 1.0x | 1 | 3.4 | 2.3 | 1.1 | 5 |
| Rust | 316/316 | 49.11 | 818.6 | 5.8x | 1 | 3.1 | 2.0 | 1.1 | 5 |
| C# | 316/316 | 57.30 | 954.9 | 6.7x | 44 | 40.9 | 25.3 | 15.6 | 5 |
| Java | 316/316 | 57.97 | 966.1 | 6.8x | 46 | 104.6 | 46.4 | 58.2 | 5 |
| Go | 316/316 | 85.81 | 1430.1 | 10.1x | 19 | 37.2 | 6.3 | 30.9 | 1 |
| C++ | 316/316 | 89.46 | 1491.1 | 10.5x | 2 | 8.9 | 4.2 | 4.7 | 1 |
| TypeScript | 316/316 | 92.21 | 1536.9 | 10.8x | 58 | 115.0 | 59.5 | 55.6 | 1 |
| JavaScript | 316/316 | 96.27 | 1604.6 | 11.3x | 55 | 115.1 | 60.0 | 55.1 | 1 |
| Python3 | 316/316 | 200.52 | 3342.0 | 23.6x | 163 | 23.7 | 22.7 | 1.0 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
