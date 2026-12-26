# 169. Majority Element

`majorityElement(nums: int[]) -> int`

2026-12-26 14:39 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 70 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 263/263 | 0.60 | 0.59 - 0.63 | 8.6 | 1.0x | 1 | 4.7 | 2.3 | 2.4 | 5 |
| C | 263/263 | 0.65 | 0.61 - 0.77 | 9.3 | 1.1x | 1 | 5.1 | 2.3 | 2.8 | 5 |
| C++ | 263/263 | 0.66 | 0.63 - 0.77 | 9.4 | 1.1x | 2 | 13.5 | 4.1 | 9.4 | 5 |
| Go | 263/263 | 1.13 | 1.04 - 1.18 | 16.2 | 1.9x | 2 | 37.0 | 6.3 | 30.7 | 5 |
| C# | 263/263 | 1.34 | 1.25 - 1.46 | 19.1 | 2.2x | 44 | 47.0 | 25.2 | 21.7 | 5 |
| Java | 263/263 | 2.29 | 2.19 - 2.41 | 32.6 | 3.8x | 46 | 77.0 | 46.5 | 30.5 | 5 |
| TypeScript | 263/263 | 10.56 | 9.94 - 10.84 | 150.9 | 17.5x | 53 | 79.8 | 59.6 | 20.2 | 5 |
| JavaScript | 263/263 | 10.63 | 10.20 - 11.61 | 151.8 | 17.6x | 53 | 79.8 | 59.6 | 20.2 | 5 |
| Python3 | 263/263 | 83.06 | 80.53 - 84.30 | 1186.6 | 137.5x | 168 | 25.6 | 22.9 | 2.7 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
