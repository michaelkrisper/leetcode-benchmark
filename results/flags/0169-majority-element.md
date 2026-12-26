# 169. Majority Element

`majorityElement(nums: int[]) -> int`

2026-12-26 11:02 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 70 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| Java | 263/263 | 2.97 | 42.5 | 1.0x | 46 | 68.9 | 46.4 | 22.5 | 5 |
| Rust | 263/263 | 3.61 | 51.6 | 1.2x | 1 | 4.7 | 2.1 | 2.6 | 5 |
| C++ | 263/263 | 4.51 | 64.4 | 1.5x | 2 | 13.8 | 4.2 | 9.7 | 5 |
| Go | 263/263 | 8.21 | 117.3 | 2.8x | 2 | 37.0 | 4.2 | 32.8 | 5 |
| C | 263/263 | 8.38 | 119.8 | 2.8x | 1 | 5.4 | 2.3 | 3.1 | 5 |
| C# | 263/263 | 17.25 | 246.4 | 5.8x | 44 | 47.4 | 25.2 | 22.2 | 5 |
| TypeScript | 263/263 | 19.47 | 278.2 | 6.5x | 52 | 86.2 | 59.8 | 26.5 | 5 |
| JavaScript | 263/263 | 19.48 | 278.3 | 6.5x | 50 | 86.4 | 60.0 | 26.4 | 5 |
| Python3 | 263/263 | 106.21 | 1517.4 | 35.7x | 162 | 26.2 | 22.7 | 3.5 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
