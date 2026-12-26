# 208. Implement Trie (Prefix Tree)

`class Trie() { insert(word: string) -> void; search(word: string) -> bool; startsWith(prefix: string) -> bool }`

2026-12-26 15:45 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 3 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 156/156 | 19.41 | 19.27 - 20.22 | 6470.3 | 1.0x | 1 | 25.0 | 2.3 | 22.7 | 5 |
| C++ | 156/156 | 20.23 | 19.94 - 21.44 | 6744.1 | 1.0x | 2 | 27.0 | 4.1 | 23.0 | 5 |
| Rust | 156/156 | 21.62 | 21.54 - 22.26 | 7208.1 | 1.1x | 1 | 24.4 | 2.1 | 22.3 | 5 |
| Java | 156/156 | 27.13 | 24.87 - 27.86 | 9041.8 | 1.4x | 46 | 137.9 | 46.6 | 91.3 | 5 |
| Go | 156/156 | 29.55 | 27.34 - 35.14 | 9850.6 | 1.5x | 2 | 121.8 | 4.1 | 117.6 | 5 |
| TypeScript | 156/156 | 96.35 | 95.28 - 98.55 | 32116.2 | 5.0x | 54 | 181.1 | 59.6 | 121.6 | 5 |
| JavaScript | 156/156 | 97.89 | 96.41 - 98.91 | 32628.7 | 5.0x | 51 | 181.0 | 59.4 | 121.6 | 5 |
| C# | 156/156 | 149.10 | 146.30 - 151.70 | 49701.6 | 7.7x | 44 | 96.2 | 25.3 | 70.9 | 5 |
| Python3 | 156/156 | 325.92 | 322.66 - 333.95 | 108638.6 | 16.8x | 162 | 59.4 | 22.7 | 36.6 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
