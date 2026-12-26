# 438. Find All Anagrams in a String

`findAnagrams(s: string, p: string) -> list<int>`

2026-12-25 23:42 | Intel(R) Core(TM) i5-4258U CPU @ 2.40GHz, 4 threads, Linux 7.3.7-arch1-1 | other processes: 0.01 cores

Bench: 30 cases, solve time = median of 5 reps (summed over all cases), median of up to 5 process runs (see Runs; languages more than 10x slower than the fastest get one); the clock's own overhead per call is subtracted.
Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; delta = peak - baseline.

| Language | Tests | Solve total (ms) | Per case (us) | vs best | Startup (ms) | Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C | 315/315 | 2.45 | 81.5 | 1.0x | 1 | 2.4 | 2.3 | 0.1 | 5 |
| C++ | 315/315 | 2.47 | 82.4 | 1.0x | 2 | 4.3 | 4.0 | 0.3 | 5 |
| Rust | 315/315 | 2.57 | 85.8 | 1.1x | 1 | 2.2 | 2.1 | 0.1 | 5 |
| Go | 315/315 | 3.64 | 121.2 | 1.5x | 2 | 20.4 | 6.1 | 14.4 | 5 |
| C# | 315/315 | 10.46 | 348.8 | 4.3x | 44 | 37.6 | 25.3 | 12.3 | 5 |
| Java | 315/315 | 14.62 | 487.5 | 6.0x | 46 | 60.5 | 46.5 | 14.0 | 5 |
| TypeScript | 315/315 | 15.65 | 521.7 | 6.4x | 53 | 64.5 | 59.7 | 4.8 | 5 |
| JavaScript | 315/315 | 15.69 | 522.9 | 6.4x | 51 | 64.2 | 59.0 | 5.2 | 5 |
| Python3 | 315/315 | 488.46 | 16281.9 | 199.7x | 163 | 23.9 | 22.7 | 1.2 | 1 |

Toolchains: Python3: Python 3.15.3; Rust: rustc 1.101.0 (4fe83d837 2026-12-22); C: clang version 23.1.7; C++: clang version 23.1.7; C#: 11.0.101; Java: openjdk 27.0.1.1 2026-11-17; Go: go version go1.27.5-X:nodwarf5 linux/amd64; JavaScript: v26.15.1; TypeScript: Version 6.0.3
