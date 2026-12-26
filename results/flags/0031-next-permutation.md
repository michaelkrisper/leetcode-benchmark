# 31. Next Permutation

`nextPermutation(mut nums: int[]) -> void`

2026-12-25 23:52 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 20000 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 270/270 | 2.08 | 0.1 | 1.0x | 1 | 2.2 | 2.1 | 0.1 | 5 |
| C | 270/270 | 2.12 | 0.1 | 1.0x | 1 | 2.2 | 2.2 | 0.0 | 5 |
| C++ | 270/270 | 2.51 | 0.1 | 1.2x | 2 | 4.2 | 4.2 | 0.0 | 5 |
| C# | 270/270 | 2.56 | 0.1 | 1.2x | 44 | 33.3 | 25.3 | 8.1 | 5 |
| Go | 270/270 | 3.08 | 0.2 | 1.5x | 2 | 38.4 | 4.2 | 34.1 | 5 |
| Java | 270/270 | 3.65 | 0.2 | 1.8x | 48 | 71.5 | 46.6 | 25.0 | 5 |
| TypeScript | 270/270 | 3.66 | 0.2 | 1.8x | 57 | 101.1 | 59.6 | 41.6 | 5 |
| JavaScript | 270/270 | 3.69 | 0.2 | 1.8x | 49 | 99.2 | 59.6 | 39.6 | 5 |
| Python3 | 270/270 | 95.61 | 4.8 | 45.9x | 164 | 23.8 | 22.7 | 1.1 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
