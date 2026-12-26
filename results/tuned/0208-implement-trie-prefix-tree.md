# 208. Implement Trie (Prefix Tree)

`class Trie() { insert(word: string) -> void; search(word: string) -> bool; startsWith(prefix: string) -> bool }`

2026-12-26 14:26 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 3 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C++ | 156/156 | 12.11 | 11.63 - 13.42 | 4035.7 | 1.0x | 2 | 12.0 | 4.0 | 8.0 | 5 |
| C | 156/156 | 12.38 | 11.98 - 13.55 | 4126.9 | 1.0x | 1 | 18.8 | 2.3 | 16.5 | 5 |
| Go | 156/156 | 12.46 | 12.39 - 13.39 | 4152.4 | 1.0x | 2 | 39.0 | 4.1 | 34.9 | 5 |
| Rust | 156/156 | 14.75 | 13.42 - 16.52 | 4917.8 | 1.2x | 1 | 12.6 | 2.3 | 10.2 | 5 |
| C# | 156/156 | 17.23 | 17.15 - 17.47 | 5742.0 | 1.4x | 44 | 78.2 | 25.2 | 52.9 | 5 |
| Java | 156/156 | 18.22 | 17.76 - 18.49 | 6073.1 | 1.5x | 46 | 98.1 | 46.6 | 51.5 | 5 |
| TypeScript | 156/156 | 25.24 | 23.88 - 25.66 | 8412.1 | 2.1x | 53 | 134.5 | 59.5 | 75.0 | 5 |
| JavaScript | 156/156 | 25.48 | 24.78 - 29.22 | 8494.0 | 2.1x | 53 | 133.7 | 59.5 | 74.2 | 5 |
| Python3 | 156/156 | 64.55 | 64.43 - 65.29 | 21517.3 | 5.3x | 161 | 38.9 | 22.7 | 16.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
