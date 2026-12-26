# 49. Group Anagrams

`groupAnagrams(strs: string[]) -> list<list<string>>`

2026-12-26 16:06 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 8 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 113/113 | 41.60 | 41.52 - 41.78 | 5199.6 | 1.0x | 1 | 7.8 | 2.1 | 5.7 | 5 |
| C++ | 113/113 | 85.10 | 85.06 - 85.34 | 10637.3 | 2.0x | 2 | 11.4 | 4.0 | 7.4 | 5 |
| Java | 113/113 | 96.74 | 95.43 - 100.57 | 12093.0 | 2.3x | 46 | 93.1 | 46.4 | 46.7 | 5 |
| Go | 113/113 | 103.39 | 101.30 - 104.40 | 12923.5 | 2.5x | 2 | 39.8 | 6.1 | 33.7 | 5 |
| C# | 113/113 | 111.05 | 110.24 - 111.50 | 13881.8 | 2.7x | 44 | 74.0 | 25.2 | 48.8 | 5 |
| C | 113/113 | 192.70 | 192.38 - 193.26 | 24087.2 | 4.6x | 1 | 7.2 | 2.2 | 4.9 | 5 |
| Python3 | 113/113 | 316.48 | 314.92 - 322.99 | 39560.5 | 7.6x | 163 | 27.8 | 22.8 | 5.1 | 5 |
| TypeScript | 113/113 | 495.57 | 493.65 - 497.77 | 61945.7 | 11.9x | 53 | 149.9 | 59.6 | 90.3 | 5 |
| JavaScript | 113/113 | 497.77 | 491.46 - 500.60 | 62220.8 | 12.0x | 51 | 149.5 | 59.8 | 89.7 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
