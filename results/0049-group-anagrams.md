# 49. Group Anagrams

`groupAnagrams(strs: string[]) -> list<list<string>>`

2026-12-26 14:00 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 8 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 113/113 | 43.69 | 43.56 - 43.97 | 5461.1 | 1.0x | 1 | 6.9 | 2.2 | 4.7 | 5 |
| C++ | 113/113 | 83.16 | 83.03 - 94.95 | 10394.9 | 1.9x | 2 | 11.4 | 4.0 | 7.4 | 5 |
| Java | 113/113 | 97.68 | 96.10 - 103.04 | 12209.7 | 2.2x | 47 | 127.5 | 42.9 | 84.6 | 5 |
| Go | 113/113 | 102.95 | 101.39 - 106.83 | 12869.1 | 2.4x | 2 | 37.9 | 6.1 | 31.8 | 5 |
| C# | 113/113 | 182.71 | 159.02 - 189.45 | 22838.7 | 4.2x | 38 | 76.3 | 24.1 | 52.3 | 5 |
| C | 113/113 | 195.04 | 193.82 - 196.30 | 24380.4 | 4.5x | 1 | 7.2 | 2.2 | 4.9 | 5 |
| Python3 | 113/113 | 316.59 | 313.85 - 318.14 | 39573.2 | 7.2x | 161 | 27.4 | 22.6 | 4.8 | 5 |
| TypeScript | 113/113 | 495.83 | 492.52 - 497.37 | 61979.3 | 11.3x | 54 | 148.6 | 59.3 | 89.3 | 5 |
| JavaScript | 113/113 | 496.46 | 493.49 - 503.93 | 62058.1 | 11.4x | 54 | 148.8 | 59.7 | 89.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
