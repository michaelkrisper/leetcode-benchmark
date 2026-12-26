# 3. Longest Substring Without Repeating Characters

`lengthOfLongestSubstring(s: string) -> int`

2026-12-26 14:33 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 68 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Go | 234/234 | 3.37 | 3.30 - 4.06 | 49.6 | 1.0x | 2 | 36.8 | 6.1 | 30.8 | 5 |
| C# | 234/234 | 3.38 | 3.34 - 3.42 | 49.7 | 1.0x | 44 | 36.5 | 25.2 | 11.3 | 5 |
| Rust | 234/234 | 3.45 | 3.44 - 3.47 | 50.8 | 1.0x | 1 | 2.3 | 2.3 | 0.0 | 5 |
| C++ | 234/234 | 4.10 | 4.09 - 4.10 | 60.2 | 1.2x | 2 | 4.3 | 4.0 | 0.2 | 5 |
| C | 234/234 | 4.12 | 4.12 - 4.15 | 60.6 | 1.2x | 1 | 2.4 | 2.3 | 0.1 | 5 |
| Java | 234/234 | 5.57 | 5.36 - 6.28 | 81.9 | 1.7x | 46 | 78.6 | 46.5 | 32.0 | 5 |
| TypeScript | 234/234 | 5.93 | 5.88 - 5.98 | 87.2 | 1.8x | 53 | 175.2 | 59.7 | 115.5 | 5 |
| JavaScript | 234/234 | 5.97 | 5.94 - 6.04 | 87.8 | 1.8x | 50 | 175.3 | 59.3 | 116.0 | 5 |
| Python3 | 234/234 | 154.12 | 153.94 - 155.05 | 2266.4 | 45.7x | 162 | 23.8 | 22.7 | 1.0 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
