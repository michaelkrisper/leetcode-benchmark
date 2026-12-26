# 49. Group Anagrams

`groupAnagrams(strs: string[]) -> list<list<string>>`

2026-12-25 23:56 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 8 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| Rust | 113/113 | 41.89 | 5236.8 | 1.0x | 1 | 7.7 | 2.1 | 5.6 | 5 |
| C++ | 113/113 | 86.08 | 10760.5 | 2.1x | 2 | 11.4 | 4.2 | 7.2 | 5 |
| Java | 113/113 | 97.85 | 12230.9 | 2.3x | 45 | 93.3 | 46.4 | 46.9 | 5 |
| Go | 113/113 | 102.57 | 12821.1 | 2.4x | 2 | 38.0 | 4.1 | 33.9 | 5 |
| C# | 113/113 | 111.27 | 13908.2 | 2.7x | 44 | 73.8 | 25.2 | 48.6 | 5 |
| C | 113/113 | 193.74 | 24216.9 | 4.6x | 1 | 7.2 | 2.2 | 4.9 | 5 |
| Python3 | 113/113 | 315.64 | 39454.7 | 7.5x | 163 | 27.6 | 22.7 | 4.8 | 5 |
| JavaScript | 113/113 | 489.67 | 61209.1 | 11.7x | 65 | 148.8 | 59.5 | 89.3 | 1 |
| TypeScript | 113/113 | 493.30 | 61662.8 | 11.8x | 61 | 146.8 | 59.7 | 87.1 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
