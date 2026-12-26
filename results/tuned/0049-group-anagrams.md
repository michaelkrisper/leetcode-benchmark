# 49. Group Anagrams

`groupAnagrams(strs: string[]) -> list<list<string>>`

2026-12-26 14:29 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 8 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 113/113 | 3.76 | 3.66 - 3.81 | 469.7 | 1.0x | 2 | 11.2 | 4.2 | 7.1 | 5 |
| Rust | 113/113 | 3.92 | 3.85 - 4.25 | 489.9 | 1.0x | 1 | 7.7 | 2.3 | 5.4 | 5 |
| C | 113/113 | 3.95 | 3.91 - 3.97 | 493.6 | 1.1x | 1 | 6.9 | 2.3 | 4.5 | 5 |
| C# | 113/113 | 4.77 | 4.74 - 4.79 | 596.0 | 1.3x | 44 | 62.3 | 25.3 | 37.1 | 5 |
| Go | 113/113 | 6.41 | 6.26 - 6.45 | 800.9 | 1.7x | 2 | 37.2 | 6.1 | 31.1 | 5 |
| Java | 113/113 | 7.38 | 6.51 - 8.48 | 922.0 | 2.0x | 46 | 427.7 | 46.4 | 381.3 | 5 |
| TypeScript | 113/113 | 12.61 | 12.07 - 13.34 | 1575.7 | 3.4x | 53 | 96.0 | 59.7 | 36.3 | 5 |
| JavaScript | 113/113 | 12.66 | 12.50 - 12.83 | 1582.9 | 3.4x | 54 | 95.8 | 59.2 | 36.6 | 5 |
| Python3 | 113/113 | 137.02 | 135.09 - 138.04 | 17127.2 | 36.5x | 164 | 28.0 | 22.7 | 5.2 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
