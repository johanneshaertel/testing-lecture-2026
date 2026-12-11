# Software Testing: an executable lecture

A lecture on software testing for second-year students: test design, coverage, differential testing,
fuzzing, and tests written by AI. The slides are built from this repository. Every code block and every
output on them comes from the code here, and each code block links back to its lines.

## The example: factorial

**Specification.** `fact(n)` returns n! = 1 · 2 · … · n for 0 ≤ n ≤ 20, with 0! = 1. For every other n
it throws an `IllegalArgumentException`.

| File | What it is |
|---|---|
| `src/main/java/factorial/Recursive.java` | the textbook recursion, in `int` |
| `src/main/java/factorial/Table.java` | the fast one, a table of precomputed values |
| `src/test/java/factorial/Reference.java` | the reference: slow and obvious, with `BigInteger` |
| `src/test/java/factorial/RecursiveTest.java`, `TableTest.java` | example tests, chosen by partitions and boundaries |
| `src/test/java/factorial/DifferentialTest.java` | each implementation against the reference, in a `for` loop |
| `src/test/java/factorial/Fuzzer.java` | a small fuzzer with a random and a mutation strategy |
| `src/test/java/factorial/RecordsTheBugTest.java` | a test that asserts what the code returns, and so locks a bug in |
| `src/test/java/factorial/Jam.java` | live coding: print `fact` for inputs typed into the code |
| `src/test/java/factorial/Answers.java` | print the answer of `fact` next to the reference for inputs given as arguments |

Both implementations have bugs, on purpose. Some tests fail, on purpose.

## Run it

You need Java 17 or newer. The Maven wrapper (`mvnw`) downloads Maven on its first run.

```
./mvnw test                                                    # all tests, and the coverage report
                                                               # in target/site/jacoco/index.html
java -cp target/classes:target/test-classes factorial.Answers 13 -1       # try inputs on Recursive
java -cp target/classes:target/test-classes factorial.Answers table 17    # try inputs on Table
java -cp target/classes:target/test-classes factorial.Fuzzer          # the fuzzer
```

On Windows, use `mvnw.cmd` and separate the class path with `;` instead of `:`.
In VS Code with the Extension Pack for Java, open the folder, then use *Run* above a `main` method
or the Testing view.

## The slides

`slides/slides.pdf` is the deck. `slides/slides.src.md` is its source, with macros that pull in code,
outputs, test results and coverage. `python3 slides/build.py` runs the tests and rebuilds the deck. It
needs [Marp CLI](https://github.com/marp-team/marp-cli) and a Chrome or Chromium.

## License

The code is under the MIT License (`LICENSE`). The slides (`slides/slides.src.md`, `slides/slides.pdf`)
are under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The calculator photo of the recap slides (`slides/calc_*.jpg`) keeps its
own license: "Casio COLLEGE FX-100 Pocket Calculator" by psd
([Flickr](https://www.flickr.com/photos/45581782@N00/40890499)),
[CC BY 2.0](https://creativecommons.org/licenses/by/2.0/), display edited.
