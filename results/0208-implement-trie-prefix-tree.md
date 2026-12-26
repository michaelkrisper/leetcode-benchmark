# 208. Implement Trie (Prefix Tree)

`class Trie() { insert(word: string) -> void; search(word: string) -> bool; startsWith(prefix: string) -> bool }`

2026-12-26 13:36 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 3 cases, solve time = median of 5 reps (summed over all cases), median of 5 process runs (range = fastest and slowest run: the true median is in it with a probability of 94 % for 5 runs); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 156/156 | 19.14 | 18.61 - 19.55 | 6379.3 | 1.0x | 1 | 25.0 | 2.3 | 22.7 | 5 |
| C++ | 156/156 | 19.89 | 19.43 - 20.11 | 6629.8 | 1.0x | 2 | 26.9 | 4.2 | 22.8 | 5 |
| Rust | 156/156 | 22.05 | 21.47 - 23.07 | 7350.4 | 1.2x | 1 | 24.5 | 2.3 | 22.2 | 5 |
| Java | 156/156 | 27.23 | 25.64 - 33.81 | 9075.2 | 1.4x | 47 | 198.3 | 42.9 | 155.4 | 5 |
| Go | 156/156 | 30.32 | 26.57 - 31.63 | 10106.8 | 1.6x | 2 | 123.9 | 6.1 | 117.8 | 5 |
| JavaScript | 156/156 | 96.86 | 94.43 - 99.29 | 32286.2 | 5.1x | 52 | 181.3 | 59.0 | 122.3 | 5 |
| TypeScript | 156/156 | 97.49 | 94.53 - 98.44 | 32498.0 | 5.1x | 53 | 181.3 | 59.8 | 121.6 | 5 |
| C# | 156/156 | 143.71 | 131.71 - 157.50 | 47903.7 | 7.5x | 38 | 127.9 | 24.1 | 103.8 | 5 |
| Python3 | 156/156 | 342.91 | 339.43 - 346.65 | 114302.9 | 17.9x | 161 | 58.6 | 22.6 | 36.1 | 5 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: gcc (GCC) 16.2.1 20260810; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
