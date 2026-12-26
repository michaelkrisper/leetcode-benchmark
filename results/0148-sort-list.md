# 148. Sort List

`sortList(head: ListNode) -> ListNode`

2026-12-26 13:28 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 3 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Go | 230/230 | 16.30 | 16.28 - 16.31 | 5431.8 | 1.0x | 2 | 26.7 | 6.0 | 20.6 | 5 |
| C | 230/230 | 16.64 | 16.37 - 16.73 | 5546.3 | 1.0x | 1 | 8.5 | 2.3 | 6.2 | 5 |
| C++ | 230/230 | 16.76 | 16.62 - 16.87 | 5587.5 | 1.0x | 2 | 16.7 | 4.0 | 12.7 | 5 |
| Java | 230/230 | 23.64 | 21.41 - 27.07 | 7880.6 | 1.5x | 48 | 72.9 | 42.8 | 30.0 | 5 |
| Rust | 230/230 | 26.35 | 26.23 - 26.49 | 8783.6 | 1.6x | 1 | 8.0 | 2.2 | 5.8 | 5 |
| JavaScript | 230/230 | 34.40 | 33.77 - 34.82 | 11466.7 | 2.1x | 57 | 102.8 | 59.6 | 43.2 | 5 |
| TypeScript | 230/230 | 35.29 | 34.72 - 35.46 | 11764.5 | 2.2x | 55 | 102.8 | 59.1 | 43.6 | 5 |
| C# | 230/230 | 37.38 | 37.29 - 37.42 | 12459.0 | 2.3x | 38 | 49.3 | 24.1 | 25.2 | 5 |
| Python3 | 230/230 | 262.58 | 258.74 - 265.36 | 87526.2 | 16.1x | 162 | 38.4 | 22.6 | 15.8 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
