# 138. Copy List with Random Pointer

`copyRandomList(head: RandomList) -> RandomList`

2026-12-25 23:48 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 200 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| Java | 211/211 | 3.73 | 18.6 | 1.0x | 46 | 72.9 | 46.5 | 26.4 | 5 |
| C# | 211/211 | 5.47 | 27.3 | 1.5x | 43 | 37.7 | 25.2 | 12.5 | 5 |
| C | 211/211 | 5.55 | 27.8 | 1.5x | 1 | 2.7 | 2.3 | 0.4 | 5 |
| JavaScript | 211/211 | 5.57 | 27.9 | 1.5x | 49 | 86.3 | 59.0 | 27.3 | 5 |
| TypeScript | 211/211 | 5.68 | 28.4 | 1.5x | 54 | 86.9 | 59.8 | 27.1 | 5 |
| C++ | 211/211 | 6.13 | 30.7 | 1.6x | 2 | 4.4 | 4.2 | 0.2 | 5 |
| Go | 211/211 | 7.04 | 35.2 | 1.9x | 2 | 37.5 | 5.8 | 31.7 | 5 |
| Rust | 211/211 | 7.41 | 37.0 | 2.0x | 1 | 2.5 | 2.1 | 0.4 | 5 |
| Python3 | 211/211 | 105.15 | 525.7 | 28.2x | 164 | 27.3 | 22.7 | 4.6 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
