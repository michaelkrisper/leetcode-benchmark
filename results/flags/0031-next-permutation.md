# 31. Next Permutation

`nextPermutation(mut nums: int[]) -> void`

2026-12-26 15:49 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 20000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 270/270 | 2.07 | 1.98 - 2.13 | 0.1 | 1.0x | 1 | 2.3 | 2.1 | 0.1 | 5 |
| C | 270/270 | 2.10 | 2.08 - 2.16 | 0.1 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| C++ | 270/270 | 2.46 | 2.42 - 2.52 | 0.1 | 1.2x | 2 | 4.2 | 4.1 | 0.0 | 5 |
| C# | 270/270 | 2.54 | 2.50 - 2.58 | 0.1 | 1.2x | 44 | 33.2 | 25.2 | 8.1 | 5 |
| Go | 270/270 | 3.01 | 2.94 - 3.20 | 0.2 | 1.5x | 2 | 38.4 | 6.1 | 32.3 | 5 |
| Java | 270/270 | 3.30 | 3.03 - 4.93 | 0.2 | 1.6x | 45 | 74.7 | 46.4 | 28.3 | 5 |
| JavaScript | 270/270 | 3.64 | 3.62 - 3.74 | 0.2 | 1.8x | 52 | 100.3 | 59.6 | 40.7 | 5 |
| TypeScript | 270/270 | 3.68 | 3.64 - 3.87 | 0.2 | 1.8x | 56 | 99.7 | 59.7 | 40.1 | 5 |
| Python3 | 270/270 | 95.46 | 94.55 - 95.60 | 4.8 | 46.2x | 163 | 23.9 | 22.8 | 1.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
