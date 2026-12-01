---
marp: true
paginate: true
theme: gaia
footer: 'Johannes Härtel · Software Testing'
---

<style>
section {
  justify-content: flex-start !important;
  padding-top: 62px !important;
  font-size: 24px;
}
section > h1:first-child,
section > h2:first-child {
  margin-top: 0 !important;
}
header { font-size: 16px; color: #888; top: 18px; }
.cols { display: grid; grid-template-columns: 1fr 1fr; gap: 30px; align-items: start; }
section pre, section pre code { font-size: 19px !important; line-height: 1.3; }
.src { font-size: 13px; margin-top: -14px; margin-bottom: 10px; text-align: right; }
.src a { color: #888; }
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

<!-- header: '1 · Break my factorial' -->

## Break my factorial

**Specification.** `fact(n)` returns $n! = 1 \cdot 2 \cdot \ldots \cdot n$ for $0 \le n \le 20$, with $0! = 1$.
For every other $n$ it throws an `IllegalArgumentException`.

I have an implementation. Its code stays hidden for now.

**Give me inputs that break it.**

<div class="todo">[JH: live in VS Code. Run Jam (src/test/java/factorial/Jam.java) and type each input the room calls out.]</div>

<!-- 0:00 to 4:00. The room calls out inputs, Jam prints the answer, the reference and ok or WRONG. -->

---

## What your inputs found

```text
{{java:Jam 0 5 12 13 20 21 -1}}
```

- **Overflow.** An `int` holds at most 2,147,483,647. $13! = 6{,}227{,}020{,}800$ does not fit. The result wraps around and can stay **positive and plausible**.
- **The stack.** Every call of `fact` waits for the next one on the call stack. For $n < 0$ the recursion never reaches 0, and the stack runs full.

<!-- Recap for those who missed the lecture on crashes. -->

---

## The code

{{code:src/main/java/factorial/Recursive.java#fact}}

- `int`: the return type cannot hold $13!$, so every answer from 13 on is wrong.
- `n == 0` is the only way out. A negative `n` never gets there.
- Nothing checks the range, so nothing throws the `IllegalArgumentException`.

---

<!-- header: '2 · Make it systematic' -->

## What we did by hand, we write down

{{code:src/test/java/factorial/RecursiveTest.java#five}}

{{code:src/test/java/factorial/RecursiveTest.java#minusOne}}

- A test is code: an input, a call, the expected result.
- It runs again after every change: `./mvnw test`, or the Testing view in VS Code.
- JUnit collects the tests and reports which pass and which fail.

---

## Which tests? Partitions and boundaries

<div class="cols">
<div>

| Partition | Expected |
|---|---|
| $n < 0$ | exception |
| $0 \le n \le 20$ | $n!$ |
| $n > 20$ | exception |

</div>
<div>

- One test per partition, from the middle: **5**.
- Bugs sit at the edges. Test both sides of every boundary: **−1, 0** and **20, 21**.
- The specification tells us where the boundaries are.

</div>
</div>

Five tests: −1, 0, 5, 20, 21. This is the test design of the course book (Sommerville, *Software Engineering*, 10th ed., Ch. 8).

---

## The catalog finds three bugs

```text
{{test:RecursiveTest}}
```

- Each failure is reproducible: the same input fails on every run, and on every machine.
- 13 is not in the catalog. The test for 20 found the overflow anyway.

<!-- Output: JUnit's report from ./mvnw test (target/surefire-reports). -->

---

## A second implementation: the fast one

{{code:src/main/java/factorial/Table.java#fact}}

Every answer comes from a table of 21 precomputed values. Same catalog:

```text
{{test:TableTest}}
```

All five pass. **Done?**

---

<!-- header: '3 · How much did we test?' -->

## Coverage: which lines did the tests run?

Run `Table.fact(5)` and mark every line that ran.

{{cover:src/main/java/factorial/Table.java#fact table 5}}

green: ran · yellow: ran, but not every branch · red: never ran

<!-- Coverage data: JaCoCo's agent on a run of Jam, rendered by slides/build.py. -->

---

## Coverage, second input

Run `Table.fact(5)`, then `Table.fact(-1)`.

{{cover:src/main/java/factorial/Table.java#fact table 5 -1}}

The condition `n < 0 || n >= FACTORIALS.length` has four branches: each half true and false.

---

## Coverage, third input

Run `Table.fact(5)`, `Table.fact(-1)`, then `Table.fact(21)`.

{{cover:src/main/java/factorial/Table.java#fact table 5 -1 21}}

Every line and every branch ran. **And the table still has a bug.**

---

## The real tool: JaCoCo

`./mvnw test` runs all tests and writes the report to `target/site/jacoco/index.html`.

{{shot:target/site/jacoco/factorial/index.html 1010x150 1150}}

- Both implementations: 100 % of lines and branches. Both have bugs.
- Coverage says which code **ran**. It does not say whether the result was **checked**.
- An empirical study says it in its title: "Coverage is not strongly correlated with test suite effectiveness" {{cite:conf/icse/InozemtsevaH14}}.

Use coverage to find **untested code**, not to prove that code is tested well.

---

<!-- header: '4 · Let the machine pick the inputs' -->

## A reference: slow and obvious

{{code:src/test/java/factorial/Reference.java#fact}}

- A `BigInteger` never overflows, so every value is exact.
- Slow does not matter for a test. Obvious does: we must trust it.

---

## Differential testing: a `for` loop

Compare with the reference on every input:

{{code:src/test/java/factorial/DifferentialTest.java#tableAgreesWithReference}}

```text
{{test:DifferentialTest}}
```

Differential testing {{cite:journals/dtj/McKeeman98}}: two programs for one specification, run on the same inputs. The hard part is **which inputs**. Here we knew: 0 to 20.

---

## Fuzzing: the machine picks the inputs

Two strategies: **random**, any `int` from `random.nextInt()`, and **mutation**:

{{code:src/test/java/factorial/Fuzzer.java#mutate}}

```text
{{java:Fuzzer}}
```

Random inputs crash `Recursive` every time, but never hit 17. Mutation finds the typo.

<div class="small">More strategies: <i>The Fuzzing Book</i> {{cite:fuzzingbook2024}}. An early study of random inputs: {{cite:journals/cacm/MillerFS90}}.</div>

<!-- The reference judges every answer: values and exceptions must be the same. -->

---

<!-- header: '5 · AI writes tests' -->

## AI can write three things

| AI writes | Then | Pitfall |
|---|---|---|
| **inputs** | the fuzzer's job | Someone still has to judge the answer |
| **a second implementation** | differential testing | It can make the same mistake, an `int` again |
| **test cases** with expected values | the catalog's job | It may copy the expected value from the code |

Before LLMs, search-based tools generated inputs and tests: EvoSuite for Java {{cite:conf/sigsoft/FraserA11}}, Pynguin for Python {{cite:conf/icse/LukasczykF22}}.

<div class="todo">[JH: a live run with a coding agent? Open.]</div>

---

## What the numbers say

- **TestPilot** generated unit tests for 25 npm packages with 1,684 API functions. Median statement coverage 70.2 % and branch coverage 52.8 %, against 51.3 % and 25.6 % for the earlier tool Nessie {{cite:journals/tse/SchaferNET24}}.
- **TestGen-LLM** at Meta (Instagram Reels and Stories): 75 % of its test cases built, 57 % passed reliably, 25 % increased coverage. Engineers accepted 73 % of its recommendations {{cite:conf/sigsoft/AlshahwanCFGHHM24}}.

TestGen-LLM keeps a test only if it builds, passes, and adds coverage.

---

## The trap: a test that records the bug

An AI that writes tests **from the code** asserts what the code returns:

{{code:src/test/java/factorial/RecordsTheBugTest.java#factorialOf13}}

```text
{{test:RecordsTheBugTest}}
```

- It builds, it passes, and it adds coverage.
- It **locks the bug in**: when someone fixes `Recursive`, this test fails.
- Inputs are cheap. Deciding the expected output is the hard part, the **oracle problem** {{cite:journals/tse/BarrHMSY15}}.

<!-- The test is written by hand for the lecture, in the style of a generator; it is not the output of a specific tool. -->

---

<!-- header: '6 · Open questions' -->

## Take-aways

1. A test is code: input, call, expected result. It runs again after every change.
2. Partitions and boundaries pick the tests, where the specification shows the boundaries.
3. Coverage shows which code ran, **not** whether the results were checked.
4. A reference and generated inputs test far more than a hand-written catalog.
5. AI makes inputs, tests and second implementations cheap. **Judging the expected output stays with you.**

---

## Open questions

- Can a test case be written in natural language? Is it then a requirement?
- What is the difference between a program and its test?
- Do we still need to read test cases?

More on this at 11:00, in the research talk.

---

<!-- header: '' -->

## References

<div class="refs">

{{refs}}

Course book: I. Sommerville, *Software Engineering*, 10th ed., Pearson 2015.

</div>
