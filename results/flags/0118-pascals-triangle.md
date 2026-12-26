# 118. Pascal's Triangle

`generate(numRows: int) -> list<list<int>>`

2026-12-25 23:42 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 5000 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 31/31 | 1.40 | 0.3 | 1.0x | 1 | 2.2 | 2.3 | -0.0 | 5 |
| C++ | 31/31 | 2.54 | 0.5 | 1.8x | 2 | 4.2 | 4.0 | 0.1 | 5 |
| Rust | 31/31 | 4.02 | 0.8 | 2.9x | 1 | 2.1 | 2.1 | 0.0 | 5 |
| Go | 31/31 | 9.35 | 1.9 | 6.7x | 2 | 39.1 | 6.2 | 32.9 | 5 |
| C# | 31/31 | 21.09 | 4.2 | 15.1x | 44 | 33.1 | 25.2 | 7.8 | 1 |
| Java | 31/31 | 33.43 | 6.7 | 23.9x | 53 | 84.4 | 46.5 | 37.9 | 1 |
| TypeScript | 31/31 | 33.52 | 6.7 | 24.0x | 51 | 133.4 | 59.2 | 74.2 | 1 |
| JavaScript | 31/31 | 35.07 | 7.0 | 25.1x | 54 | 134.1 | 60.4 | 73.7 | 1 |
| Python3 | 31/31 | 161.42 | 32.3 | 115.4x | 161 | 23.9 | 22.7 | 1.2 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
