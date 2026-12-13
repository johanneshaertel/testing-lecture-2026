---
marp: true
paginate: true
theme: gaia
footer: 'Johannes Härtel · Software Testing'
---

<style>
section {
  justify-content: flex-start !important;
  padding-top: 24px !important;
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
section pre { margin-bottom: 2px; }
section pre.out code { font-size: 16px !important; white-space: pre-wrap; }
.src { font-size: 14px; text-align: right; margin-bottom: 12px; }
.src a { color: #6a7f8c; }
.sut { font-family: monospace; font-weight: bold; color: #fff; padding: 0 7px; border-radius: 5px; }
.sut.recursive { background: #2b6cb0; }
.sut.table { background: #b7471b; }
mark { background: #ffd54f; color: #000; }
pre.cov { background: #fff; padding: 10px; }
section pre.cov, section pre.cov code { font-size: 17px !important; }
pre.cov span { display: block; color: #222; }
.fc { background: #ccffcc; }
.pc { background: #ffffcc; }
.nc { background: #ffaaaa; }
span.fc, span.pc, span.nc { padding: 0 5px; }
.covsum { font-size: 18px; color: #555; }
.refs { font-size: 15px; }
.refs ol { margin-top: 0; }
.small { font-size: 19px; }
.todo { color: #b00; font-size: 18px; }
.subtitle { color: #666; font-style: italic; font-size: 20px; margin-top: -6px; margin-bottom: 14px; }
.big { font-size: 34px; font-weight: bold; color: #d84315; margin-top: 24px; }
.part { color: #d84315; font-weight: bold; font-size: 18px; margin-bottom: -10px; }
section.divider h2 { color: #d84315; }
table code, table mark code { background: none !important; color: inherit !important; font-size: 1em !important; padding: 0 !important; }
table mark { color: #000; }
.pass { color: #2e7d32; font-weight: bold; }
.fail { color: #c62828; font-weight: bold; }
.credit { font-size: 12px; color: #6a7f8c; width: 0; min-width: 100%; }
.credit a { color: #6a7f8c; }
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

<!-- _class: lead divider -->

## 0 · Recap
### What is factorial?

<!-- Say: A short recap, so that everyone starts from the same place. -->

---
<style scoped>section p, section li { font-size: 30px; } section code { font-size: 1em; background: none; color: inherit; padding: 0; } .cols { grid-template-columns: 1fr auto; }</style>

<div class="part">0 · Recap</div>

## Factorial

<div class="cols">
<div>

`fact(n)` multiplies all whole numbers from 1 to n.

- `fact(1) = 1`

</div>
<div>

{{img:calc_1.jpg h:470}}

<div class="credit">Photo: "Casio COLLEGE FX-100 Pocket Calculator" by psd, <a href="https://www.flickr.com/photos/45581782@N00/40890499">Flickr</a>, <a href="https://creativecommons.org/licenses/by/2.0/">CC BY 2.0</a>; display edited.</div>

</div>
</div>

---
<style scoped>section p, section li { font-size: 30px; } section code { font-size: 1em; background: none; color: inherit; padding: 0; } .cols { grid-template-columns: 1fr auto; }</style>

<div class="part">0 · Recap</div>

## Factorial

<div class="cols">
<div>

`fact(n)` multiplies all whole numbers from 1 to n.

- `fact(1) = 1`
- `fact(2) = 1 × 2 = 2`

</div>
<div>

{{img:calc_2.jpg h:470}}

<div class="credit">Photo: "Casio COLLEGE FX-100 Pocket Calculator" by psd, <a href="https://www.flickr.com/photos/45581782@N00/40890499">Flickr</a>, <a href="https://creativecommons.org/licenses/by/2.0/">CC BY 2.0</a>; display edited.</div>

</div>
</div>

---
<style scoped>section p, section li { font-size: 30px; } section code { font-size: 1em; background: none; color: inherit; padding: 0; } .cols { grid-template-columns: 1fr auto; }</style>

<div class="part">0 · Recap</div>

## Factorial

<div class="cols">
<div>

`fact(n)` multiplies all whole numbers from 1 to n.

- `fact(1) = 1`
- `fact(2) = 1 × 2 = 2`
- `fact(3) = 1 × 2 × 3 = 6`

</div>
<div>

{{img:calc_3.jpg h:470}}

<div class="credit">Photo: "Casio COLLEGE FX-100 Pocket Calculator" by psd, <a href="https://www.flickr.com/photos/45581782@N00/40890499">Flickr</a>, <a href="https://creativecommons.org/licenses/by/2.0/">CC BY 2.0</a>; display edited.</div>

</div>
</div>

---
<style scoped>section p, section li { font-size: 30px; } section code { font-size: 1em; background: none; color: inherit; padding: 0; } .cols { grid-template-columns: 1fr auto; }</style>

<div class="part">0 · Recap</div>

## Factorial

<div class="cols">
<div>

`fact(n)` multiplies all whole numbers from 1 to n.

- `fact(1) = 1`
- `fact(2) = 1 × 2 = 2`
- `fact(3) = 1 × 2 × 3 = 6`
- `fact(4) = 1 × 2 × 3 × 4 = 24`

By definition, `fact(0) = 1`.

</div>
<div>

{{img:calc_4.jpg h:470}}

<div class="credit">Photo: "Casio COLLEGE FX-100 Pocket Calculator" by psd, <a href="https://www.flickr.com/photos/45581782@N00/40890499">Flickr</a>, <a href="https://creativecommons.org/licenses/by/2.0/">CC BY 2.0</a>; display edited.</div>

</div>
</div>

<!-- Recap for those who did not meet factorial in school (JH, 2026-12-11). Photo: "Casio COLLEGE FX-100 Pocket
     Calculator" by psd, https://www.flickr.com/photos/45581782@N00/40890499, CC BY 2.0, found via Openverse. JH removed
     the digits of the display; the products are OCR-A, drawn with ImageMagick (convert label: at 60 pt, right edge
     x=620, middle y=458 of the 774x1386 original), then scaled to 1040 pixels high as JPEG. -->

---

<!-- _class: lead divider -->

## 1 · Implement from a specification
### What should the code do?

<!-- Say: We start from a specification and two implementations of it. -->

---

<div class="part">1 · Implement from a specification</div>

## Two implementations

**Specification.** `fact(n)` returns $n! = 1 \cdot 2 \cdot \ldots \cdot n$ for $0 \le n \le 20$, with $0! = 1$.
For every other $n$, it throws an `IllegalArgumentException`.

I wrote two implementations of this specification:

- {{sut:Recursive}} computes $n!$ with the textbook recursion.
- {{sut:Table}} looks $n!$ up in a table of precomputed values.

Their code stays hidden for now.

---

<!-- _class: lead divider -->

## 2 · Break by hand
### Find inputs that break the code

<!-- Say: Everybody knows factorial. Let us see whether you can break my implementation. -->

---

<div class="part">2 · Break by hand</div>

## Give me inputs

**Give me inputs that break {{sut:Recursive}}.**

{{img:jam_vscode.png w:760}}

<!-- 0:00 to 4:00. The room calls out inputs, and JH types them into Jam (src/test/java/factorial/Jam.java) and runs it. -->

---

<div class="part">2 · Break by hand</div>

## The code of {{sut:Recursive}}

{{code:src/main/java/factorial/Recursive.java#fact}}

<!-- 2026-12-13 (JH): the code first, without bullets on its errors; the next slide adds the table below it, so each
     wrong result can be traced to a line. Dropped bullets: "The return type int cannot hold 13!, so every result from
     13 on is wrong." "The recursion stops only at n == 0, which a negative n never reaches." "The code never checks the
     range, so it never throws the IllegalArgumentException." Their content moved into the table's descriptions. -->

---
<style scoped>table { font-size: 18px; } table td, table th { padding: 3px 8px; }</style>

<div class="part">2 · Break by hand</div>

## What your inputs should have found

{{code:src/main/java/factorial/Recursive.java#fact}}

{{io:Recursive; ; 0 | 0! is 1 by definition; 5 | a value from the middle; 12 | the largest n! that fits into an int; 13 | int cannot hold 13!, the result wraps around; 20 | the upper boundary, wraps around to a negative number; 21 | above the range, the code never checks it; -1 | below the range, the recursion never reaches n == 0}}

---

<!-- _class: lead divider -->

## 3 · Automation of tests
### How do we rerun tests after every change?

<!-- Say: A test written as code runs again after every change. -->

---

<div class="part">3 · Automation of tests</div>

## A test runner by hand

{{code:src/test/java/factorial/ByHand.java#main}}

{{java:ByHand}}

- A test runner is a program. It runs the checks and reports whether they pass.
- Here each check is a boolean, and the program reports success only if all checks hold. Writing your own takes a few lines.

---

<style scoped>section pre code { font-size: 17px !important; }</style>

<div class="part">3 · Automation of tests</div>

## JUnit, a typical test framework

{{code:src/test/java/factorial/FirstTest.java#FirstTest}}

- `@Test` marks a method to be run as a test. JUnit, a popular framework for Java, finds and runs these methods.
- The asserts are a catalog of helpers. `assertTrue` checks a boolean, `assertEquals` also reports both values on a failure, and `assertThrows` checks that a call throws.

---

<div class="part">3 · Automation of tests</div>

## Test runners in the IDE

{{img:tests_vscode.png w:640}}

- Typical test runners such as JUnit are integrated into IDEs. VS Code marks each test as passed or failed, next to its code.
- The tests run again after every change, in the Testing view of VS Code or with `./mvnw test`.

<!-- 2026-12-13 (JH): the progression is a hand-made runner, a typical framework, and the IDE integration. Dropped:
     the slide "Asserts are helpers" with the code of minusOne and the lambda explanation of assertThrows. -->

---

<!-- _class: lead divider -->

## 4 · Systematic test design
### Which inputs should we test?

<!-- Say: We cannot test every input. Test design decides which inputs we test. -->

---

<div class="part">4 · Systematic test design</div>

## Partitions and boundaries

> **Specification.** `fact(n)` returns $n! = 1 \cdot 2 \cdot \ldots \cdot n$ for $0 \le n \le 20$, with $0! = 1$.
> For every other $n$, it throws an `IllegalArgumentException`.

<div class="cols">
<div>

| Partition | Expected result |
|---|---|
| $n < 0$ | exception |
| $0 \le n \le 20$ | $n!$ |
| $n > 20$ | exception |

</div>
<div>

- The specification splits the inputs into three **partitions**.
- We test each partition with a value from its **middle**, for example 5.
- Bugs often sit at the **edges**. We therefore test both sides of each boundary: −1 and 0, and 20 and 21.

</div>
</div>

These five tests form **our catalog**: −1, 0, 5, 20 and 21. The technique is standard textbook material (Sommerville, *Software Engineering*, 10th ed., Ch. 8).

---

<style scoped>table { font-size: 19px; } table td, table th { padding: 4px 10px; } table td:nth-child(3), table th { white-space: nowrap; }</style>

<div class="part">4 · Systematic test design</div>

## The catalog finds three bugs

We run the five tests on {{sut:Recursive}}:

{{io:Recursive junit=RecursiveTest; Our catalog | Partition; -1 | minusOne | $n < 0$, boundary; 0 | zero | $0 \le n \le 20$, boundary; 5 | five | $0 \le n \le 20$, middle; 20 | twenty | $0 \le n \le 20$, boundary; 21 | twentyOne | $n > 20$, boundary}}

- The catalog does not contain 13. The test for 20 still found the overflow.

---

<!-- _class: lead divider -->

## 5 · Coverage
### How much did we test?

<!-- Say: A second implementation, Table. Coverage measures how much of its code our tests ran. -->

---

<style scoped>section pre code { font-size: 17px !important; }</style>

<div class="part">5 · Coverage</div>

## A second implementation, {{sut:Table}}

{{code:src/main/java/factorial/Table.java#FACTORIALS-fact}}

- {{sut:Table}} looks up each result in a table of 21 precomputed values, one for each $n$ from 0 to 20.
- It checks the range first, and throws an `IllegalArgumentException` for every other $n$.

---

<style scoped>table { font-size: 17px; } table td, table th { padding: 2px 10px; } section pre code { font-size: 17px !important; }</style>

<div class="part">5 · Coverage</div>

## The same catalog for {{sut:Table}}

{{code:src/main/java/factorial/Table.java#fact}}

We run the same five tests on {{sut:Table}}:

{{io:Table junit=TableTest; Our catalog | Partition; -1 | minusOne | $n < 0$, boundary; 0 | zero | $0 \le n \le 20$, boundary; 5 | five | $0 \le n \le 20$, middle; 20 | twenty | $0 \le n \le 20$, boundary; 21 | twentyOne | $n > 20$, boundary}}

All five tests pass. **Is {{sut:Table}} correct?**

---

<div class="part">5 · Coverage</div>

## The first input

We run `Table.fact(5)` and mark every line that ran.

{{cover:src/main/java/factorial/Table.java#FACTORIALS-fact table 5}}

<span class="fc">Green lines</span> ran completely. <span class="pc">Yellow lines</span> ran, but not all of their branches. <span class="nc">Red lines</span> never ran.

<!-- Coverage data: the JaCoCo agent on a run of Answers, rendered by slides/build.py. -->

---

<div class="part">5 · Coverage</div>

## The second input

We add `Table.fact(-1)`.

{{cover:src/main/java/factorial/Table.java#FACTORIALS-fact table 5 -1}}

The yellow condition has four branches, since each of its two parts can be true or false.

<span class="fc">Green lines</span> ran completely. <span class="pc">Yellow lines</span> ran, but not all of their branches. <span class="nc">Red lines</span> never ran.

---

<div class="part">5 · Coverage</div>

## The third input

We add `Table.fact(21)`. Now every line and every branch ran.

{{cover:src/main/java/factorial/Table.java#FACTORIALS-fact table 5 -1 21}}

**Yet the table still contains a bug. Can you find it?**

<span class="fc">Green lines</span> ran completely. <span class="pc">Yellow lines</span> ran, but not all of their branches. <span class="nc">Red lines</span> never ran.

---

<div class="part">5 · Coverage</div>

## The report of JaCoCo

`./mvnw test` runs all tests and writes a coverage report to `target/site/jacoco/index.html`.

{{shot:target/site/jacoco/factorial/index.html 1010x150 1150}}

- Our tests cover 100 % of the lines and branches of {{sut:Recursive}} and {{sut:Table}}. Both still have bugs.
- Coverage tells us which code ran, so it helps us find untested code. It does not tell us whether the tests checked the results, so it does not prove that the tested code is correct.
- We expect tests with more coverage to find more bugs. This is a correlation and no guarantee, and researchers have examined it empirically {{cite:conf/icse/InozemtsevaH14}}.

<!-- The bars: their length shows the size of the class (Table has 104 instructions, most of them for its array; Recursive has 11), their color the share that ran. Both are fully green. -->



---

<!-- _class: lead divider -->

## 6 · Generated inputs
### Let the machine pick the inputs

<!-- Say: {{sut:Table}} passes all tests with full coverage and still has a bug. We need more inputs than we can write by hand. -->

---

<div class="part">6 · Generated inputs</div>

## A loop over all inputs

A loop can run {{sut:Table}} on every input from 0 to 20. But what is the expected result?

{{io:Table expected=unknown; ; 0; 1; 2; ...; 16; 17; 18; ...; 20}}

---

<div class="part">6 · Generated inputs</div>

## Our oracle

{{code:src/test/java/factorial/Reference.java#fact}}

- A `BigInteger` never overflows, so the reference computes every value exactly.
- A reference may be slow. It must be obviously correct, because we trust its results.

It is not always easy to find an oracle. Sometimes it is enough to check properties of the output, for example that no unexpected exception occurs.

---
<style scoped>table { font-size: 17px; } table td, table th { padding: 2px 8px; } section pre code { font-size: 17px !important; }</style>

<div class="part">6 · Generated inputs</div>

## Differential testing with a `for` loop

Differential testing runs two programs for the same specification on the same inputs and compares the results {{cite:journals/dtj/McKeeman98}}.

{{code:src/test/java/factorial/DifferentialTest.java#tableAgreesWithReference}}

{{io:Table expected=reference; ; 0; ...; 16; 17 | two digits are swapped in entry 17 of the table; 18; ...; 20}}

<!-- Dropped 2026-12-13: the JUnit output of DifferentialTest (both loops fail) and "A second loop does the same for
     Recursive." -->

---

<style scoped>table { font-size: 17px; } table td, table th { padding: 2px 8px; } section pre code { font-size: 17px !important; }</style>

<div class="part">6 · Generated inputs</div>

## Two implementations, no reference

We compare {{sut:Table}} with {{sut:Recursive}}. The comparison flags exactly the inputs where something is wrong, but it cannot tell which side is wrong.

{{code:src/test/java/factorial/DifferentialTest.java#tableAgreesWithRecursive}}

{{io:Table expected=Recursive; ; 12 | they agree from 0 up to here; 13 | <span class="sut recursive">Recursive</span> overflows from here on; ...; 17 | both are wrong, each in its own way; ...; 20}}

<!-- 2026-12-13 (JH's idea): Table against Recursive, without the reference. It supports the row "computes in another
     way" of the oracle table in section 8. -->

---

<!-- _class: lead divider -->

## 7 · Advanced inputs
### What if our inputs get more complicated?

---

<style scoped>table { font-size: 21px; }</style>

<div class="part">7 · Advanced inputs</div>

## How many inputs are there?

| Input | Inputs to try | A loop over all of them |
|---|---|---|
| one `int`, effectively 0 to 20 (factorial) | 21 | yes, our differential test |
| one `int`, full range | $2^{32}$, about 4.3 billion | possible, but slow |
| two `int`s | $2^{64}$, about $1.8 \cdot 10^{19}$ | no |
| $n$ `int`s: a sequence of actions or characters | unbounded | no, the general case |

A file, a request or a program is such a sequence.

---

<style scoped>.ideas { display: grid; grid-template-columns: 1fr 440px; gap: 26px; align-items: start; } .ideas table { font-size: 21px; } .ideas tr.later { visibility: hidden; } .ideas tr.now td { background: #ffe0b2; }</style>

<div class="part">7 · Advanced inputs</div>

## Ideas to pick inputs

<div class="subtitle">We assume that we have an oracle.</div>

<div class="ideas">
<div>

<table>
<tr><th>Kind</th><th>Strategies</th><th>What they use</th></tr>
<tr class="now"><td><b>blind</b></td><td>enumeration, random</td><td>nothing about the program</td></tr>
<tr class="later"><td><b>restricting</b></td><td>grammars {{cite:fuzzingbook2024}}, LLMs</td><td>a model of valid inputs: a grammar, or a prompt</td></tr>
<tr class="later"><td><b>optimizing</b></td><td>mutation with selection, search {{cite:conf/sigsoft/FraserA11}}, gradients</td><td>feedback from runs, such as coverage or the distance to a violated property</td></tr>
</table>

<div class="small"></div>

</div>
<div>

{{img:ideas_blind.svg w:440}}

</div>
</div>

---

<style scoped>.ideas { display: grid; grid-template-columns: 1fr 440px; gap: 26px; align-items: start; } .ideas table { font-size: 21px; } .ideas tr.later { visibility: hidden; } .ideas tr.now td { background: #ffe0b2; }</style>

<div class="part">7 · Advanced inputs</div>

## Ideas to pick inputs

<div class="subtitle">We assume that we have an oracle.</div>

<div class="ideas">
<div>

<table>
<tr><th>Kind</th><th>Strategies</th><th>What they use</th></tr>
<tr class=""><td><b>blind</b></td><td>enumeration, random</td><td>nothing about the program</td></tr>
<tr class="now"><td><b>restricting</b></td><td>grammars {{cite:fuzzingbook2024}}, LLMs</td><td>a model of valid inputs: a grammar, or a prompt</td></tr>
<tr class="later"><td><b>optimizing</b></td><td>mutation with selection, search {{cite:conf/sigsoft/FraserA11}}, gradients</td><td>feedback from runs, such as coverage or the distance to a violated property</td></tr>
</table>

<div class="small">An LLM is steered by its prompt. In an agent loop, it also runs the program and tries again, and then it optimizes too.</div>

</div>
<div>

{{img:ideas_restrict.svg w:440}}

</div>
</div>

---

<style scoped>.ideas { display: grid; grid-template-columns: 1fr 440px; gap: 26px; align-items: start; } .ideas table { font-size: 21px; } .ideas tr.later { visibility: hidden; } .ideas tr.now td { background: #ffe0b2; }</style>

<div class="part">7 · Advanced inputs</div>

## Ideas to pick inputs

<div class="subtitle">We assume that we have an oracle.</div>

<div class="ideas">
<div>

<table>
<tr><th>Kind</th><th>Strategies</th><th>What they use</th></tr>
<tr class=""><td><b>blind</b></td><td>enumeration, random</td><td>nothing about the program</td></tr>
<tr class=""><td><b>restricting</b></td><td>grammars {{cite:fuzzingbook2024}}, LLMs</td><td>a model of valid inputs: a grammar, or a prompt</td></tr>
<tr class="now"><td><b>optimizing</b></td><td>mutation with selection, search {{cite:conf/sigsoft/FraserA11}}, gradients</td><td>feedback from runs, such as coverage or the distance to a violated property</td></tr>
</table>

<div class="small">Mutation and crossover optimize only together with selection, for example by keeping the inputs that raise coverage.</div>

</div>
<div>

{{img:ideas_mutate.svg w:440}}

</div>
</div>

---

<style scoped>.ideas { display: grid; grid-template-columns: 1fr 440px; gap: 26px; align-items: start; } .ideas table { font-size: 21px; } .ideas tr.later { visibility: hidden; } .ideas tr.now td { background: #ffe0b2; }</style>

<div class="part">7 · Advanced inputs</div>

## Ideas to pick inputs

<div class="subtitle">We assume that we have an oracle.</div>

<div class="ideas">
<div>

<table>
<tr><th>Kind</th><th>Strategies</th><th>What they use</th></tr>
<tr class=""><td><b>blind</b></td><td>enumeration, random</td><td>nothing about the program</td></tr>
<tr class=""><td><b>restricting</b></td><td>grammars {{cite:fuzzingbook2024}}, LLMs</td><td>a model of valid inputs: a grammar, or a prompt</td></tr>
<tr class="now"><td><b>optimizing</b></td><td>mutation with selection, search {{cite:conf/sigsoft/FraserA11}}, gradients</td><td>feedback from runs, such as coverage or the distance to a violated property</td></tr>
</table>

<div class="small">Gradients need a smooth measure, as in neural networks.</div>

</div>
<div>

{{img:ideas_gradient.svg w:440}}

</div>
</div>

---

<!-- _class: lead divider -->

## 8 · AI as the oracle
### Who judges the results?

---

<style scoped>table { font-size: 21px; }</style>

<div class="part">8 · AI as the oracle</div>

## Why does an oracle or test work?

| The oracle or test | Example | Why it works |
|---|---|---|
| covers one input | `assertEquals(120, Recursive.fact(5))` | **easier**: a single case, no general rule |
| checks instead of computing | a division, checked by a multiplication | **easier**: multiplying is easier than dividing |
| checks one property | no `NullPointerException` | **easier**: it ignores the rest of the result |
| may be slow | our `BigInteger` reference | **easier**: it needs no optimization |
| computes in another way | a second implementation | **it breaks the mode**: two programs written independently are unlikely to agree on a wrong result |

**Which of these properties can an AI oracle have?**

<!-- Draft (2026-12-13), JH: "implementation and test/oracles often have an asymtery in complextity"; the division
     checked by a multiplication is his example from learning to divide by hand. -->

---

<style scoped>table { font-size: 20px; } table td, table th { padding: 4px 10px; } table td:nth-child(1), table td:nth-child(2) { white-space: nowrap; }</style>

<div class="part">8 · AI as the oracle</div>

## AI finds bugs in popular open-source software

| When | Who | What was found |
|---|---|---|
| Nov 2024 | Google, Big Sleep | an exploitable stack buffer underflow in SQLite {{cite:bigsleep2024}} |
| Nov 2024 | Google, OSS-Fuzz | 26 new vulnerabilities with AI-generated fuzz targets, one of them in OpenSSL, likely present for two decades {{cite:ossfuzzai2024}} |
| Jan 2026 | AISLE | all 12 security issues fixed in one OpenSSL release {{cite:aisle2026}} |
| Feb 2026 | Anthropic, Claude Opus 4.6 | more than 500 high-severity vulnerabilities in open-source software {{cite:anthropic0days2026}} |
| Oct 2026 | Anthropic | remotely triggerable code execution in the Linux kernel's networking stack, patched upstream {{cite:anthropicvulns2026}} |

Fuzzing in OSS-Fuzz needs no expected value. A crash, or a memory error found by a sanitizer, is the oracle.

<!-- Sources checked on 2026-12-13 against the primary pages (verbatim quotes): Project Zero 2024-11-01 ("the first
     real-world vulnerability discovered by the Big Sleep agent: an exploitable stack buffer underflow in SQLite");
     Google Security Blog 2024-11-20 ("26 new vulnerabilities", CVE-2024-9143, "likely been present for two decades");
     AISLE 2026-02-08 (OpenSSL release of 2026-01-27, CTO: "This release is fixing 12 security issues, all disclosed to
     us by AISLE."); Anthropic 2026-02-05 ("more than 500 high-severity vulnerabilities", Claude Opus 4.6); Anthropic
     Frontier Red Team 2026-10-27 ("remotely triggerable (zero-click) arbitrary code execution vulnerabilities in the
     Linux kernel's networking stack, which have since been patched upstream"). Replaces "What the studies report"
     (TestPilot, TestGen-LLM), JH: "all to fine grained". -->

---

<div class="part">8 · AI as the oracle</div>

## AI writes tests from the specification

{{img:ai_tests.png w:980}}

The expected values come from the AI's reading of the specification.

**A test is easier to write than the full solution. Why should an AI not benefit from that, as we do?**

<!-- 2026-12-13: JH's screenshot of Claude Code generating JUnit tests from the specification of section 1. -->

---

## Summary

1. **Tests by hand** are unreliable, since we cannot repeat them after every change.
2. **Repeatable tests** are artifacts. They are code, and a test runner runs them after every change.
3. **Systematic tests** take their inputs from the partitions of the specification and their boundaries.
4. **Coverage** shows which code ran. It does not show that the code is correct.
5. **Automatic inputs** come from a `for` loop over the input space, and an oracle judges each result.
6. **Advanced inputs** need strategies, such as random inputs, mutation, search, grammars, or AI.
7. **Oracles** work because they are easier than the code, or because they break the mode.
---

## References

<div class="refs">

{{refs}}

Course book: I. Sommerville, *Software Engineering*, 10th ed., Pearson 2015.

</div>

---

<!-- _class: lead divider -->
<!-- _paginate: false -->

## Material
### Random and mutated inputs on factorial

---

<div class="part">Material</div>

## Random inputs

Our fuzzer draws random numbers and lets the property and the reference judge each answer:

{{code:src/test/java/factorial/Fuzzer.java#random}}

{{java:Fuzzer random}}

- Almost every `int` lies outside 0 to 20, so random inputs crash {{sut:Recursive}} at once. The property alone finds this.
- A random `int` is 17 with a chance of 1 in 4,294,967,296. Random inputs practically never find the bug in {{sut:Table}}.

---

<div class="part">Material</div>

## Mutated inputs

A second strategy takes an input from our tests and changes it a little:

{{code:src/test/java/factorial/Fuzzer.java#mutate}}

{{java:Fuzzer mutation}}

Mutation stays close to the inputs of our tests. From 20 it reaches 17 and finds the bug in {{sut:Table}}.

---

<div class="part">Material</div>

## From hand-picked to generated inputs

| Strategy | It needs | It found |
|---|---|---|
| partitions and boundaries | the specification | three bugs in {{sut:Recursive}}, none in {{sut:Table}} |
| a `for` loop over 0 to 20 | a small, known range | 13 in {{sut:Recursive}}, 17 in {{sut:Table}} |
| random inputs | nothing | crashes of {{sut:Recursive}} |
| mutated inputs | inputs from our tests | crashes and wrong values of {{sut:Recursive}}, 17 in {{sut:Table}} |

Every strategy also needs an oracle that judges the results: an expected value, a property or a reference.

<div class="small">More strategies are in <i>The Fuzzing Book</i> {{cite:fuzzingbook2024}}. An early study of random inputs: {{cite:journals/cacm/MillerFS90}}.</div>
