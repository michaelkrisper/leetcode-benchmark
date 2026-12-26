# 148. Sort List

`sortList(head: ListNode) -> ListNode`

2026-12-26 15:37 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 3 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 230/230 | 15.99 | 15.97 - 16.06 | 5329.6 | 1.0x | 2 | 17.0 | 4.1 | 12.8 | 5 |
| Go | 230/230 | 16.35 | 16.30 - 16.36 | 5450.8 | 1.0x | 2 | 28.7 | 6.2 | 22.6 | 5 |
| C | 230/230 | 16.79 | 16.63 - 16.91 | 5596.4 | 1.1x | 1 | 9.1 | 2.3 | 6.8 | 5 |
| Java | 230/230 | 18.97 | 18.94 - 19.54 | 6322.4 | 1.2x | 46 | 66.2 | 46.6 | 19.6 | 5 |
| C# | 230/230 | 23.17 | 23.16 - 24.17 | 7724.7 | 1.4x | 44 | 48.5 | 25.2 | 23.3 | 5 |
| Rust | 230/230 | 25.27 | 25.14 - 25.53 | 8423.5 | 1.6x | 1 | 7.0 | 2.1 | 5.0 | 5 |
| JavaScript | 230/230 | 34.00 | 32.83 - 46.80 | 11333.7 | 2.1x | 54 | 103.9 | 59.4 | 44.6 | 5 |
| TypeScript | 230/230 | 34.97 | 34.72 - 35.23 | 11656.3 | 2.2x | 58 | 102.4 | 59.4 | 42.9 | 5 |
| Python3 | 230/230 | 161.99 | 161.62 - 163.58 | 53995.5 | 10.1x | 163 | 39.7 | 22.7 | 16.9 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
