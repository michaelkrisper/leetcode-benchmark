# 169. Majority Element

`majorityElement(nums: int[]) -> int`

2026-12-26 13:48 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 70 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Java | 263/263 | 3.07 | 2.77 - 3.24 | 43.8 | 1.0x | 48 | 80.0 | 42.9 | 37.1 | 5 |
| Rust | 263/263 | 3.41 | 3.41 - 3.45 | 48.7 | 1.1x | 1 | 4.8 | 2.2 | 2.6 | 5 |
| C | 263/263 | 3.58 | 3.57 - 3.60 | 51.1 | 1.2x | 1 | 5.4 | 2.2 | 3.2 | 5 |
| C++ | 263/263 | 4.51 | 4.49 - 4.54 | 64.4 | 1.5x | 2 | 13.3 | 4.1 | 9.2 | 5 |
| Go | 263/263 | 8.13 | 8.06 - 8.24 | 116.2 | 2.6x | 2 | 37.0 | 6.1 | 30.9 | 5 |
| C# | 263/263 | 16.78 | 16.74 - 17.11 | 239.7 | 5.5x | 38 | 45.0 | 24.1 | 20.9 | 5 |
| JavaScript | 263/263 | 19.47 | 19.41 - 19.57 | 278.1 | 6.3x | 53 | 86.3 | 59.7 | 26.6 | 5 |
| TypeScript | 263/263 | 19.51 | 19.42 - 19.59 | 278.8 | 6.4x | 52 | 86.4 | 59.3 | 27.0 | 5 |
| Python3 | 263/263 | 169.04 | 168.21 - 178.69 | 2414.9 | 55.1x | 161 | 25.2 | 22.6 | 2.6 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
