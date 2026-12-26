# 131. Palindrome Partitioning

`partition(s: string) -> list<list<string>>`

2026-12-25 23:47 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 51 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 213/213 | 13.92 | 272.9 | 1.0x | 2 | 17.0 | 4.0 | 13.0 | 5 |
| Go | 213/213 | 16.73 | 328.0 | 1.2x | 2 | 52.0 | 4.1 | 47.9 | 5 |
| TypeScript | 213/213 | 21.78 | 427.1 | 1.6x | 53 | 112.4 | 59.4 | 53.0 | 5 |
| JavaScript | 213/213 | 22.58 | 442.8 | 1.6x | 51 | 111.9 | 59.5 | 52.4 | 5 |
| C | 213/213 | 29.17 | 572.0 | 2.1x | 1 | 13.7 | 2.3 | 11.4 | 5 |
| Rust | 213/213 | 29.75 | 583.4 | 2.1x | 1 | 19.5 | 2.1 | 17.4 | 5 |
| C# | 213/213 | 39.36 | 771.7 | 2.8x | 44 | 61.6 | 25.2 | 36.3 | 5 |
| Java | 213/213 | 40.75 | 799.0 | 2.9x | 45 | 111.1 | 46.3 | 64.7 | 5 |
| Python3 | 213/213 | 116.88 | 2291.7 | 8.4x | 163 | 58.6 | 22.7 | 35.9 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
