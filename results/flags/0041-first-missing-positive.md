# 41. First Missing Positive

`firstMissingPositive(nums: int[]) -> int`

2026-12-26 15:42 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 10 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Java | 318/318 | 13.08 | 12.17 - 13.98 | 1307.7 | 1.0x | 45 | 68.2 | 46.5 | 21.7 | 5 |
| C | 318/318 | 13.56 | 12.74 - 13.76 | 1356.2 | 1.0x | 1 | 9.9 | 2.2 | 7.7 | 5 |
| C# | 318/318 | 13.73 | 13.37 - 14.35 | 1372.8 | 1.0x | 44 | 50.4 | 25.2 | 25.1 | 5 |
| C++ | 318/318 | 14.08 | 14.03 - 14.27 | 1407.5 | 1.1x | 2 | 23.6 | 4.1 | 19.5 | 5 |
| Go | 318/318 | 14.35 | 14.23 - 14.52 | 1434.8 | 1.1x | 2 | 36.7 | 6.2 | 30.5 | 5 |
| Rust | 318/318 | 15.66 | 15.08 - 16.44 | 1566.2 | 1.2x | 1 | 7.5 | 2.1 | 5.4 | 5 |
| JavaScript | 318/318 | 17.46 | 16.78 - 18.53 | 1746.3 | 1.3x | 51 | 75.6 | 59.1 | 16.6 | 5 |
| TypeScript | 318/318 | 17.78 | 17.53 - 18.82 | 1778.2 | 1.4x | 59 | 76.0 | 59.3 | 16.7 | 5 |
| Python3 | 318/318 | 263.66 | 258.25 - 274.36 | 26365.7 | 20.2x | 162 | 31.2 | 22.7 | 8.4 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
