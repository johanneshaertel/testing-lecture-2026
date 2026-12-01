---
marp: true
paginate: true
theme: gaia
footer: 'Johannes Härtel · Software Testing'
---

<style>
section {
  justify-content: flex-start !important;
  padding-top: 40px !important;
  font-size: 24px;
}
section > h1:first-child,
section > h2:first-child {
  margin-top: 0 !important;
}
section.lead { justify-content: center !important; }
section.lead h2 { font-size: 48px; }
.cols { display: grid; grid-template-columns: 1fr 1fr; gap: 30px; align-items: start; }
section pre, section pre code { font-size: 19px !important; line-height: 1.3; }
.src { font-size: 13px; margin-top: -14px; margin-bottom: 10px; text-align: right; }
.src a { color: #888; }
.sut { font-family: monospace; font-weight: bold; color: #fff; padding: 0 7px; border-radius: 5px; }
.sut.recursive { background: #2b6cb0; }
.sut.table { background: #b7471b; }
pre.cov { background: #fff; padding: 10px; }
pre.cov span { display: block; color: #222; }
pre.cov .fc { background: #ccffcc; }
pre.cov .pc { background: #ffffcc; }
pre.cov .nc { background: #ffaaaa; }
.covsum { font-size: 18px; color: #555; margin-top: -8px; }
.refs { font-size: 15px; }
.refs ol { margin-top: 0; }
.small { font-size: 19px; }
.todo { color: #b00; font-size: 18px; }
</style>

<!-- _paginate: false -->
<!-- _footer: '' -->
<!-- _class: lead -->

## Software Testing
### Test design, coverage criteria and AI-supported test generation

**Johannes Härtel**

Code and slides: [github.com/johanneshaertel/testing-lecture-2026](https://github.com/johanneshaertel/testing-lecture-2026)

<!-- 0:00. Every code block and every output in this deck comes from the repository, built by slides/build.py. -->

---

<!-- _class: lead -->

## 1 · Break my factorial

Everybody knows factorial. Let us see whether you can break my implementation.

---

## Break my factorial: One specification, two implementations

**Specification.** `fact(n)` returns $n! = 1 \cdot 2 \cdot \ldots \cdot n$ for $0 \le n \le 20$, with $0! = 1$.
For every other $n$, it throws an `IllegalArgumentException`.

I wrote two implementations of this specification:

- {{sut:Recursive}} computes $n!$ with the textbook recursion.
- {{sut:Table}} looks $n!$ up in a table of precomputed values.

Their code stays hidden for now. **Give me inputs that break {{sut:Recursive}}.**

<div class="todo">[JH: live in VS Code. Run Jam (src/test/java/factorial/Jam.java) and type each input the room calls out.]</div>

<!-- 0:00 to 4:00. The room calls out inputs. Jam prints the answer, the reference and ok or WRONG. -->

---

## Break my factorial: What your inputs found

```text
{{java:Jam 0 5 12 13 20 21 -1}}
```

- **Overflow.** A Java `int` holds at most 2,147,483,647, but $13! = 6{,}227{,}020{,}800$ is larger. The result wraps around and can stay positive and plausible.
- **Stack overflow.** Each call of `fact` waits on the call stack until the next call returns. For $n < 0$, the recursion never reaches 0, so the stack runs full.

<!-- A recap for those who missed the lecture on crashes. -->

---

## Break my factorial: The code of {{sut:Recursive}}

{{code:src/main/java/factorial/Recursive.java#fact}}

- The return type `int` cannot hold $13!$, so every result from 13 on is wrong.
- The recursion stops only at `n == 0`, which a negative $n$ never reaches.
- The code never checks the range, so it never throws the `IllegalArgumentException`.

---

## Break my factorial: From manual tests to test artifacts

{{code:src/test/java/factorial/RecursiveTest.java#five}}

{{code:src/test/java/factorial/RecursiveTest.java#minusOne}}

- A test is code that calls a function on an input and checks the result against the expected result.
- The tests run again after every change, with `./mvnw test` or in the Testing view of VS Code.
- JUnit collects the tests and reports which pass and which fail.

---

<!-- _class: lead -->

## 2 · Systematic test design

We cannot test every input. Test design decides which inputs we test.

---

## Systematic test design: Partitions and boundaries

<div class="cols">
<div>

| Partition | Expected result |
|---|---|
| $n < 0$ | exception |
| $0 \le n \le 20$ | $n!$ |
| $n > 20$ | exception |

</div>
<div>

- The specification splits the inputs into three partitions. We test each partition with a value from its middle, for example 5.
- Bugs often sit at the edges. We therefore test both sides of each boundary: −1 and 0, and 20 and 21.

</div>
</div>

This gives five tests, for −1, 0, 5, 20 and 21. The technique is standard textbook material (Sommerville, *Software Engineering*, 10th ed., Ch. 8).

---

## Systematic test design: The catalog finds three bugs

We run the five tests on {{sut:Recursive}}:

```text
{{test:RecursiveTest}}
```

- Each failure is reproducible. The same input fails on every run and on every machine.
- The catalog does not contain 13. The test for 20 still found the overflow.

<!-- Output: the JUnit report of ./mvnw test (target/surefire-reports). -->

---

## Systematic test design: The same catalog for {{sut:Table}}

{{code:src/main/java/factorial/Table.java#fact}}

{{sut:Table}} looks up each result in a table of 21 precomputed values. We run the same five tests on it:

```text
{{test:TableTest}}
```

All five tests pass. **Is {{sut:Table}} correct?**

---

<!-- _class: lead -->

## 3 · How much did we test?

All five tests pass for {{sut:Table}}. Coverage measures how much of its code these tests ran.

---

## Coverage: The first input

We run `Table.fact(5)` and mark every line that ran.

{{cover:src/main/java/factorial/Table.java#fact table 5}}

Green lines ran completely. Yellow lines ran, but not all of their branches. Red lines never ran.

<!-- Coverage data: the JaCoCo agent on a run of Jam, rendered by slides/build.py. -->

---

## Coverage: The second input

We add `Table.fact(-1)`.

{{cover:src/main/java/factorial/Table.java#fact table 5 -1}}

The condition `n < 0 || n >= FACTORIALS.length` has four branches, because each of its two parts can be true or false.

---

## Coverage: The third input

We add `Table.fact(21)`.

{{cover:src/main/java/factorial/Table.java#fact table 5 -1 21}}

Now every line and every branch ran. **The table still contains a bug.**

---

## Coverage: The report of JaCoCo

`./mvnw test` runs all tests and writes a coverage report to `target/site/jacoco/index.html`.

{{shot:target/site/jacoco/factorial/index.html 1010x150 1150}}

- Our tests cover 100 % of the lines and branches of {{sut:Recursive}} and {{sut:Table}}. Both still have bugs.
- Coverage tells us which code ran. It does not tell us whether the tests checked the results.
- An empirical study states this in its title: "Coverage is not strongly correlated with test suite effectiveness" {{cite:conf/icse/InozemtsevaH14}}.

Coverage helps to find untested code. It cannot show that code is tested well.

---

<!-- _class: lead -->

## 4 · Let the machine pick the inputs

{{sut:Table}} passes all tests with full coverage and still has a bug. We need more inputs than we can write by hand.

---

## Generated inputs: A slow and obvious reference

{{code:src/test/java/factorial/Reference.java#fact}}

- A `BigInteger` never overflows, so the reference computes every value exactly.
- A reference may be slow. It must be obviously correct, because we trust its results.

---

## Generated inputs: Differential testing with a `for` loop

The loop compares {{sut:Table}} with the reference on every input from 0 to 20. A second loop does the same for {{sut:Recursive}}.

{{code:src/test/java/factorial/DifferentialTest.java#tableAgreesWithReference}}

```text
{{test:DifferentialTest}}
```

Differential testing runs two programs for the same specification on the same inputs and compares the results {{cite:journals/dtj/McKeeman98}}. The hard part is to choose the inputs. Here we knew the range from 0 to 20.

---

## Generated inputs: Fuzzing

Our fuzzer draws random numbers, or it changes an input from our tests a little:

{{code:src/test/java/factorial/Fuzzer.java#mutate}}

```text
{{java:Fuzzer}}
```

Random inputs crash {{sut:Recursive}}, but never hit 17. Mutation finds the bug in {{sut:Table}}.

<div class="small">More strategies are in <i>The Fuzzing Book</i> {{cite:fuzzingbook2024}}. An early study of random inputs: {{cite:journals/cacm/MillerFS90}}.</div>

---

<!-- _class: lead -->

## 5 · AI writes tests

A fuzzer generates inputs. AI can also write implementations and complete test cases.

---

## AI writes tests: Three things AI can write

| AI writes | Its role | The pitfall |
|---|---|---|
| **inputs** | the fuzzer | Someone still has to judge each result. |
| **a second implementation** | the reference | It can make the same mistake, for example use `int` again. |
| **test cases** with expected values | the test catalog | It may copy the expected value from the code. |

Before LLMs, search-based tools already generated inputs and tests, for example EvoSuite for Java {{cite:conf/sigsoft/FraserA11}} and Pynguin for Python {{cite:conf/icse/LukasczykF22}}.

<div class="todo">[JH: a live run with a coding agent? Open.]</div>

---

## AI writes tests: What the studies report

- **TestPilot** generated unit tests for 25 npm packages with 1,684 API functions. The median statement coverage was 70.2 % and the branch coverage 52.8 %, against 51.3 % and 25.6 % for the earlier tool Nessie {{cite:journals/tse/SchaferNET24}}.
- **TestGen-LLM** ran at Meta on Instagram Reels and Stories. 75 % of its test cases built, 57 % passed reliably, and 25 % increased coverage. Engineers accepted 73 % of its recommendations {{cite:conf/sigsoft/AlshahwanCFGHHM24}}.

TestGen-LLM keeps a test only if it builds, passes, and adds coverage.

---

## AI writes tests: A test that records the bug

An AI that writes tests from the code, and not from the specification, asserts whatever the code returns:

{{code:src/test/java/factorial/RecordsTheBugTest.java#factorialOf13}}

```text
{{test:RecordsTheBugTest}}
```

- The test compiles, passes and adds coverage.
- It locks the bug in. When someone fixes {{sut:Recursive}}, this test fails.
- Generating inputs is cheap. Deciding the expected output is hard, and the literature calls this the oracle problem {{cite:journals/tse/BarrHMSY15}}.

<!-- The test is written by hand for the lecture, in the style of a generator. It is not the output of a specific tool. -->

---

## Summary: Five take-aways

1. A test calls a function on an input and checks the result against the expected result. It runs again after every change.
2. Partitions and boundaries help us choose inputs when the specification shows the boundaries.
3. Coverage shows which code ran, but not whether the tests checked the results.
4. A reference and generated inputs test far more inputs than a hand-written catalog.
5. AI makes inputs, tests and second implementations cheap. Someone still has to judge the expected output.

---

## Open questions

- Can we write a test case in natural language? Would it then be a requirement?
- What is the difference between a program and its test?
- Do we still need to read test cases?

<!-- Bridge to the research talk at 11:00. -->

---

## References

<div class="refs">

{{refs}}

Course book: I. Sommerville, *Software Engineering*, 10th ed., Pearson 2015.

</div>
