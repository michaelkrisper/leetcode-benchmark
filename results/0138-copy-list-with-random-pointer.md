# 138. Copy List with Random Pointer

`copyRandomList(head: RandomList) -> RandomList`

2026-12-26 13:38 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 200 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Java | 211/211 | 3.69 | 3.59 - 4.73 | 18.4 | 1.0x | 47 | 85.4 | 42.9 | 42.5 | 5 |
| C | 211/211 | 5.42 | 5.37 - 5.46 | 27.1 | 1.5x | 1 | 2.7 | 2.3 | 0.4 | 5 |
| JavaScript | 211/211 | 5.62 | 5.16 - 5.91 | 28.1 | 1.5x | 51 | 86.9 | 59.0 | 27.9 | 5 |
| TypeScript | 211/211 | 5.84 | 5.41 - 6.48 | 29.2 | 1.6x | 55 | 86.4 | 60.3 | 26.1 | 5 |
| C++ | 211/211 | 6.49 | 6.44 - 6.53 | 32.5 | 1.8x | 2 | 4.5 | 4.2 | 0.3 | 5 |
| Go | 211/211 | 6.84 | 6.40 - 7.56 | 34.2 | 1.9x | 2 | 37.7 | 5.9 | 31.8 | 5 |
| C# | 211/211 | 7.73 | 7.43 - 8.18 | 38.6 | 2.1x | 38 | 42.5 | 24.1 | 18.4 | 5 |
| Rust | 211/211 | 8.49 | 8.40 - 8.51 | 42.4 | 2.3x | 1 | 2.5 | 2.2 | 0.3 | 5 |
| Python3 | 211/211 | 126.03 | 123.42 - 128.42 | 630.1 | 34.2x | 163 | 26.2 | 22.5 | 3.7 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
