# 189. Rotate Array

`rotate(mut nums: int[], k: int) -> void`

2026-12-26 11:11 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 35 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C# | 251/251 | 1.25 | 35.9 | 1.0x | 44 | 60.4 | 25.2 | 35.2 | 5 |
| Rust | 251/251 | 1.47 | 42.0 | 1.2x | 1 | 8.2 | 2.1 | 6.0 | 5 |
| C++ | 251/251 | 2.06 | 58.9 | 1.6x | 2 | 23.7 | 4.1 | 19.5 | 5 |
| C | 251/251 | 3.25 | 92.7 | 2.6x | 1 | 10.1 | 2.3 | 7.9 | 5 |
| Go | 251/251 | 3.55 | 101.3 | 2.8x | 2 | 43.9 | 6.2 | 37.8 | 5 |
| Java | 251/251 | 4.32 | 123.4 | 3.4x | 46 | 78.5 | 46.6 | 31.9 | 5 |
| TypeScript | 251/251 | 4.87 | 139.1 | 3.9x | 52 | 184.4 | 59.2 | 125.2 | 5 |
| JavaScript | 251/251 | 4.93 | 140.9 | 3.9x | 52 | 184.6 | 59.6 | 125.0 | 5 |
| Python3 | 251/251 | 86.00 | 2457.1 | 68.5x | 173 | 31.6 | 22.7 | 8.9 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
