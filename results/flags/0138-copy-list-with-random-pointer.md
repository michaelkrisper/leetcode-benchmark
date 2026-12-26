# 138. Copy List with Random Pointer

`copyRandomList(head: RandomList) -> RandomList`

2026-12-26 15:43 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 200 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Java | 211/211 | 3.70 | 3.63 - 3.84 | 18.5 | 1.0x | 45 | 82.1 | 46.4 | 35.7 | 5 |
| C# | 211/211 | 5.43 | 5.35 - 5.47 | 27.1 | 1.5x | 44 | 37.8 | 25.3 | 12.5 | 5 |
| TypeScript | 211/211 | 5.50 | 5.33 - 5.87 | 27.5 | 1.5x | 56 | 85.9 | 59.3 | 26.6 | 5 |
| C | 211/211 | 5.55 | 5.51 - 5.61 | 27.8 | 1.5x | 1 | 2.7 | 2.3 | 0.4 | 5 |
| JavaScript | 211/211 | 5.73 | 5.47 - 5.90 | 28.7 | 1.5x | 52 | 86.4 | 59.0 | 27.5 | 5 |
| C++ | 211/211 | 6.14 | 6.11 - 6.18 | 30.7 | 1.7x | 2 | 4.4 | 4.1 | 0.3 | 5 |
| Go | 211/211 | 6.57 | 6.41 - 7.51 | 32.8 | 1.8x | 2 | 37.7 | 3.9 | 33.8 | 5 |
| Rust | 211/211 | 7.47 | 7.35 - 7.57 | 37.3 | 2.0x | 1 | 2.5 | 2.1 | 0.3 | 5 |
| Python3 | 211/211 | 104.74 | 103.84 - 105.77 | 523.7 | 28.3x | 162 | 27.4 | 22.7 | 4.7 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
