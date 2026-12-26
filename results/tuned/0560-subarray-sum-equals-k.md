# 560. Subarray Sum Equals K

`subarraySum(nums: int[], k: int) -> int`

2026-12-26 14:30 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 60 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 316/316 | 3.33 | 3.33 - 3.36 | 55.6 | 1.0x | 1 | 4.0 | 2.3 | 1.7 | 5 |
| Rust | 316/316 | 3.55 | 3.54 - 3.56 | 59.2 | 1.1x | 1 | 3.2 | 2.3 | 0.9 | 5 |
| C++ | 316/316 | 3.62 | 3.61 - 4.10 | 60.3 | 1.1x | 2 | 8.8 | 4.1 | 4.8 | 5 |
| Go | 316/316 | 4.12 | 3.97 - 4.18 | 68.7 | 1.2x | 2 | 35.0 | 4.2 | 30.8 | 5 |
| C# | 316/316 | 5.16 | 5.15 - 5.23 | 85.9 | 1.5x | 44 | 40.8 | 25.2 | 15.5 | 5 |
| JavaScript | 316/316 | 7.14 | 7.04 - 7.53 | 119.0 | 2.1x | 50 | 68.2 | 59.2 | 9.0 | 5 |
| TypeScript | 316/316 | 7.16 | 7.01 - 7.25 | 119.4 | 2.1x | 54 | 68.3 | 59.3 | 9.0 | 5 |
| Java | 316/316 | 8.34 | 8.03 - 11.31 | 139.0 | 2.5x | 45 | 71.6 | 46.4 | 25.1 | 5 |
| Python3 | 316/316 | 155.79 | 154.02 - 160.04 | 2596.5 | 46.7x | 162 | 24.9 | 22.7 | 2.2 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
