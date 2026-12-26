# 169. Majority Element

`majorityElement(nums: int[]) -> int`

2026-12-26 15:56 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 70 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Java | 263/263 | 2.97 | 2.83 - 3.31 | 42.4 | 1.0x | 45 | 68.8 | 46.4 | 22.4 | 5 |
| Rust | 263/263 | 3.58 | 3.55 - 3.60 | 51.1 | 1.2x | 1 | 4.7 | 2.1 | 2.6 | 5 |
| C++ | 263/263 | 4.52 | 4.51 - 4.53 | 64.5 | 1.5x | 2 | 13.9 | 4.1 | 9.7 | 5 |
| Go | 263/263 | 8.17 | 8.09 - 8.21 | 116.7 | 2.8x | 2 | 37.1 | 6.2 | 30.9 | 5 |
| C | 263/263 | 8.41 | 8.39 - 8.43 | 120.1 | 2.8x | 1 | 5.4 | 2.2 | 3.2 | 5 |
| C# | 263/263 | 17.29 | 17.19 - 17.34 | 247.1 | 5.8x | 44 | 47.5 | 25.2 | 22.3 | 5 |
| TypeScript | 263/263 | 19.40 | 19.35 - 19.48 | 277.1 | 6.5x | 54 | 86.8 | 59.5 | 27.3 | 5 |
| JavaScript | 263/263 | 19.44 | 19.38 - 19.50 | 277.7 | 6.6x | 49 | 86.2 | 59.9 | 26.3 | 5 |
| Python3 | 263/263 | 105.83 | 105.29 - 106.39 | 1511.8 | 35.7x | 161 | 26.2 | 22.7 | 3.4 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
