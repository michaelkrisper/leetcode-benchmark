# 208. Implement Trie (Prefix Tree)

`class Trie() { insert(word: string) -> void; search(word: string) -> bool; startsWith(prefix: string) -> bool }`

2026-12-25 23:50 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.00 cores

Bench: 3 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 156/156 | 19.17 | 6390.9 | 1.0x | 1 | 25.0 | 2.2 | 22.8 | 5 |
| C++ | 156/156 | 20.17 | 6725.0 | 1.1x | 2 | 27.0 | 4.0 | 23.0 | 5 |
| Rust | 156/156 | 21.92 | 7306.4 | 1.1x | 1 | 24.4 | 2.1 | 22.3 | 5 |
| Java | 156/156 | 30.74 | 10245.7 | 1.6x | 45 | 135.4 | 46.6 | 88.8 | 5 |
| Go | 156/156 | 32.23 | 10742.6 | 1.7x | 2 | 114.6 | 4.1 | 110.4 | 5 |
| JavaScript | 156/156 | 96.65 | 32218.3 | 5.0x | 54 | 181.1 | 59.4 | 121.7 | 5 |
| TypeScript | 156/156 | 97.46 | 32486.1 | 5.1x | 51 | 181.2 | 60.1 | 121.2 | 5 |
| C# | 156/156 | 154.89 | 51630.9 | 8.1x | 44 | 96.0 | 25.2 | 70.8 | 5 |
| Python3 | 156/156 | 321.98 | 107327.8 | 16.8x | 164 | 60.0 | 22.8 | 37.3 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
