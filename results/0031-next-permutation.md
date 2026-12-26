# 31. Next Permutation

`nextPermutation(mut nums: int[]) -> void`

2026-12-26 13:39 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 20000 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 270/270 | 1.94 | 1.89 - 2.00 | 0.1 | 1.0x | 1 | 2.3 | 2.3 | 0.1 | 5 |
| C | 270/270 | 2.28 | 2.24 - 2.33 | 0.1 | 1.2x | 1 | 2.3 | 2.2 | 0.1 | 5 |
| C++ | 270/270 | 2.59 | 2.47 - 2.69 | 0.1 | 1.3x | 2 | 4.2 | 4.1 | 0.0 | 5 |
| Go | 270/270 | 3.01 | 2.96 - 3.13 | 0.2 | 1.6x | 2 | 38.3 | 6.1 | 32.1 | 5 |
| JavaScript | 270/270 | 3.66 | 3.58 - 3.98 | 0.2 | 1.9x | 53 | 99.5 | 60.0 | 39.5 | 5 |
| TypeScript | 270/270 | 3.75 | 3.67 - 3.98 | 0.2 | 1.9x | 56 | 99.9 | 59.8 | 40.1 | 5 |
| Java | 270/270 | 4.12 | 3.75 - 4.51 | 0.2 | 2.1x | 47 | 80.0 | 42.9 | 37.1 | 5 |
| C# | 270/270 | 7.46 | 7.09 - 7.48 | 0.4 | 3.9x | 38 | 37.0 | 24.1 | 12.8 | 5 |
| Python3 | 270/270 | 149.95 | 149.43 - 151.09 | 7.5 | 77.5x | 164 | 22.6 | 22.6 | -0.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
