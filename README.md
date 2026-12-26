# LeetCode in 9 languages

LeetCode's Top 100 Liked (plus #10) in C, C++, Rust, Go, C#, Java, JavaScript, TypeScript and Python: the same problems,
the same tests, time and memory compared. Three tracks: normal solutions, the same solutions with the best compiler
options, and hand-tuned solutions.

- **Dashboard:** https://michaelkrisper.github.io/leetcode-benchmark/
- **Learning module** (which small changes bring the most speed, and why): https://michaelkrisper.github.io/leetcode-benchmark/learn.html

## Results

Solve time as factor to the fastest normal solution of each problem, geometric mean over the 71 problems that have a
tuned version (Intel Core i5-4258U, one thread, 2026-12-26). Smaller is better, gain = normal divided by tuned. The
separate runs differ by 0.4 to 4 %.

| Language | Normal | Compiler options | Tuned | Gain |
| --- | ---: | ---: | ---: | ---: |
| C | 1.17 | 1.13 | 0.21 | 5.5x |
| C++ | 1.48 | 1.47 | 0.23 | 6.5x |
| Rust | 1.59 | 1.45 | 0.24 | 6.5x |
| Go | 1.86 | 1.85 | 0.34 | 5.5x |
| C# | 3.01 | 2.14 | 0.36 | 8.5x |
| Java | 2.47 | 2.36 | 0.67 | 3.7x |
| JavaScript | 3.39 | 3.38 | 0.82 | 4.1x |
| TypeScript | 3.36 | 3.36 | 0.83 | 4.1x |
| Python | 30.65 | 24.06 | 8.51 | 3.6x |

All 101 problems, normal solutions. Every dot in the violins is one problem:

![Normal solutions: ranking of the languages and distribution over the problems](docs/normal.png)

The 71 tuned problems:

![Tuned solutions: ranking of the languages and distribution over the problems](docs/tuned.png)

The learning module shows which changes are worth it, with animations and the code before and after:

![Learning module: effort and gain of every lever](docs/levers.png)

![Learning module: a lesson with animation](docs/lesson.png)

The other 30 problems have no tuned version: pure pointer walking (19, 21, 24, 25, 114, 138, 141, 142, 160, 206, 226,
236), already in the microseconds (4, 33, 34, 35, 70, 74, 153, 240) or hardly any potential (31, 45, 48, 55, 73, 84, 155,
198, 279, 283).

One case to read with care: in 394 (Decode String) the normal JavaScript and TypeScript solutions look faster than the
tuned ones, because V8 only links the pieces of the text and builds it after the measurement.

## Usage

```sh
./gen.py new 0020-valid-parentheses "isValid(s: string) -> bool" --title "20. Valid Parentheses" --difficulty Easy
# problems/0020-valid-parentheses/: fill in spec.py and the stubs with the LeetCode signatures
./run.py 0020 --no-bench        # build + test
./run.py 0020 --wait-idle       # + benchmark, writes results/0020-*.json/.md
./run.py --quick --wait-idle    # all problems, orientation run only
./run.py 0001 --track tuned     # tuned solutions (see Tracks), results in results/tuned/
./gen.py selftest               # generator: every type x every language (echo round trip, special cases: gen_selftest.py)
./dashboard.py --open           # rebuild dashboard/index.html and open it
learn/measure.py                # measure the small single changes of the learning module
learn/build.py                  # rebuild dashboard/learn.html
```

The dashboard (`dashboard/index.html`, one file, works offline) shows an overview, the benchmarks and the source code.
`run.py` rebuilds it after every benchmark.

## Layout

- `problems/<nr>-<slug>/spec.py`: `TITLE`, `SIGNATURE`, `tests(rng)`, `bench(rng)` and
  `check(args, got)` (several valid answers) or `reference(*args)` (exact comparison).
- `problems/<nr>-<slug>/solution.*`, `Solution.cs`, `Solution.java`: only the LeetCode code, ready to submit.
- `problems/<nr>-<slug>/tuned/`: the tuned solutions.
- `trees.py`: helpers for binary trees in `spec.py` (build, print, create at random).
- `gen.py`: creates the harness per language from `SIGNATURE` (in `build/`, not checked in).
- `lib/<language>/`: runtime of the harness (JSON, ListNode/TreeNode, timing); `lib/memtime.c` measures the peak RSS.
- `results/`: measurements, with every single run and repetition.
- `learn/`: the learning module. `variants/` has solutions with exactly one change, `lessons.js` the texts,
  `anim.js` the animations; `build.py` fills in code and numbers from the repository.
- `docs/`: the pictures in this file.
- `dashboard/`: the generated pages and their sources in `assets/`; GitHub Pages publishes the two HTML files.

## Signatures

`name(param: type, ...) -> type`. Types: `int long double bool string char ListNode TreeNode`,
`T[]`, `list<T>` (only different in C# and Java: `IList<T>`, `List<T>`), can be nested (C: depth 2 at most).
`mut x: T` = the output is `x` after the call (for `-> void`) or `[return value, x]`.

### Design problems

`class Name(param: type, ...) { method(param: type, ...) -> type; ... }`, only scalar types and `string`.
A case is `(ops, args)` as on LeetCode, the output is a list with `null` for the constructor and `void` methods;
`reference(ops, args)` or `check((ops, args), got)`. The constructor and the method calls including their dispatch are
timed; reading the calls and (C, C++, Rust) freeing the object are not. Names per language are as on LeetCode
(C: `lRUCacheCreate`, `lRUCacheGet`, ...).

### Problems with node identity

| Type | Input or output in JSON | Meaning |
| --- | --- | --- |
| `CycleList` | `[values, pos]` | list whose last node points to node `pos` (-1: no cycle) |
| `SharedList` | `[value, ...]` | normal list whose nodes may be referenced several times |
| `JoinList` | `[own values, k]` | after its own nodes it continues in node `k` of the first parameter (-1: never) |
| `RandomList` | `[[value, index or null], ...]` | list of `Node` (JS/TS `_Node`) with `random` |
| `TreeRef` | `value` | node with this value in the tree of the first parameter (values are unique) |
| `-> ListIndex` | `index` | node as index in the list of the first parameter (-1: null, -2: foreign node) |
| `-> TreeVal` | `value` | node of the first parameter as its value (foreign node: error text) |
| `-> RandomList` | like the input | also checked: no original nodes in the copy, original unchanged |

In Rust these lists are `Option<Rc<RefCell<Node>>>` (`Node` from `lib/rust/lc.rs`), because LeetCode does not offer the
list problems 138, 141, 142 and 160 there; the harness breaks up cycles after every case.
`lib/go/random.go.in` contains the Go part for `RandomList` and is only included when needed.

## Rules for solutions

- C/C++: allocate nodes with `malloc`/`new`, do not free input nodes (the harness cleans up).
  C: returned arrays/strings with `malloc` (LeetCode convention).
- Go: without a `package` line (it is added). Rust: without `struct Solution;`.
- Python: the LeetCode imports (`typing`, `collections`, `heapq`, ...) are there.

## Tracks

- `base`: the normal solutions with the usual compiler options. `flags`: the same files with `FLAGS` from `run.py`
  (the best compiler and runtime options measured per language). `tuned`: optimized solutions from
  `problems/<nr>-<slug>/tuned/` with `FLAGS`.
- Tuned solutions describe their algorithm in a comment line `@algo` (shown in the dashboard) and may use their own data
  types: `// @in nums []int32 = toInt32($)` and `// @out = toString($)`, `$` is the value. The conversion is not timed
  and must not do any work of the solution in advance. In C these are structs, see `gen_c`.
  `flat` in `lib/<language>/` gives a tree as an array with indices instead of pointers (parents before children,
  32-bit values, 16-bit indices, so at most 65535 nodes).
- More rules: standard library only, one thread, the complete result is in memory at the end and belongs to the caller,
  scratch memory may be kept between calls.

## Measurement

- Order: build and test everything (only what has changed), then one orientation run per language, then the remaining
  `--runs` runs, short problems first.
- Time: only the call of the solution, median over `--reps` repetitions per case, median over the process runs.
- Uncertainty: `samples` in the results contains every run and every repetition. Error bars and ranges go from the fastest
  to the slowest of the 5 runs; the true median lies in between with a probability of 94 % (1 - 2 * 0.5^5).
- Memory: peak RSS of the process (including the runtime); baseline = the same process without cases; delta = difference.
- Other processes: `run.py` measures how much CPU they use during every run and repeats it above 0.25 cores
  (with `--wait-idle` only once the machine is quiet). The value is part of the result.
- Pause: `touch build/pause`, continue with `rm build/pause` (takes effect before the next run).
- Rust solutions own their input according to the LeetCode signature, so freeing it is timed. The harness holds on to
  trees and shared lists, but that is impossible for `Vec` and `Box` lists. To keep the time for returning memory to the
  kernel out of it, glibc keeps freed memory (`MALLOC_*` in `run.py`, all languages).
- Go runs with `GOGC=800` (garbage collection from 32 instead of 4 MB on). Otherwise the GC keeps cleaning up test data
  while the solution is timed. This costs about 25 MB of peak RSS.
- C has no hash table in its standard library, so the C solutions bring their own, made to measure. The other
  languages use the built-in one; `std::unordered_map` in C++ is considerably slower.

## License

[MIT](LICENSE)
