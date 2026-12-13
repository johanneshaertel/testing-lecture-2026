#!/usr/bin/env python3
"""Build the deck from the code of this repository: python3 slides/build.py

Runs the tests (./mvnw test), resolves the macros in slides/slides.src.md, writes slides/slides.md and
renders slides/slides.pdf with Marp. Every macro must resolve, or the build stops. The macros:

  {{code:PATH#NAME}}          a method, field or class NAME of a Java file, with its comments and annotations,
                              as a code block that links to these lines on GitHub; PATH#FROM-TO spans
                              from member FROM to the end of member TO (also in cover)
  {{java:CLASS ARGS}}         the output of the main method of factorial.CLASS, run with ARGS, linked to the class
  {{answers:N = TEXT; ...}}   a table of inputs N for Recursive: its output and the reference's, from a run of
                              Answers, and the description TEXT of each input
  {{test:CLASS}}              the JUnit results of a test class, one line per test, in source order, with the
                              differing characters of expected and actual values marked
  {{file:PATH}}               a link to a file of this repository on GitHub
  {{catalog:CLASS; P | E | TEST | ROLE; ...}}  the tests of a test class as a table by partition: partition P
                              (empty to continue the one above), its expected result E, the test and its ROLE,
                              and the JUnit result, shortened
  {{cover:PATH#NAME ARGS}}    the member NAME, its lines colored by JaCoCo after running Answers with ARGS
  {{shot:PATH WxH SHOWN}}     a screenshot of a page of the JaCoCo report in a W x H window, SHOWN pixels wide
  {{img:FILE SIZE}}           a picture of slides/ (png or jpg), for example calc_1.jpg h:520, inlined like a screenshot
  {{cite:KEY}}, {{refs}}      a citation and the numbered list of all cited keys, from slides/references.bib
  {{sut:NAME}}                the name of an implementation under test (src/main/java/factorial/NAME.java), styled

The slides run only the Java classes of this repository, with plain words and numbers as arguments, and no shell.
"""
import base64, html, os, re, subprocess, sys, textwrap
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SLIDES = ROOT / 'slides'
BUILD = SLIDES / 'build'
CP = 'target/classes:target/test-classes'
JACOCO = re.search(r'<jacoco.version>(.+)</jacoco.version>', (ROOT / 'pom.xml').read_text()).group(1)
AGENT = f'target/jacoco/org.jacoco.agent-{JACOCO}-runtime.jar'
CLI = f'target/jacoco/org.jacoco.cli-{JACOCO}-nodeps.jar'
# Snap Chromium starts only inside a systemd user session, so Marp and the screenshots use a headless Chrome
# installed with: npx @puppeteer/browsers install chrome-headless-shell@stable --path ~/.cache/puppeteer
CHROMES = sorted(Path.home().glob('.cache/puppeteer/chrome-headless-shell/*/*/chrome-headless-shell'))
CHROME = os.environ.get('CHROME_PATH') or (str(CHROMES[-1]) if CHROMES else None)


def sh(*args):
    out = subprocess.run(args, cwd=ROOT, capture_output=True, text=True)
    if out.returncode:
        sys.exit(f'build: {" ".join(args)} failed\n{out.stdout}{out.stderr}')
    return out.stdout


def words(text):
    """Arguments for a Java main method: plain words and numbers only."""
    args = text.split()
    bad = [a for a in args if not re.fullmatch(r'-?\w+', a)]
    if bad:
        sys.exit(f'build: arguments {bad} are not plain words or numbers')
    return args


def java(arg):
    cls, *args = words(arg)
    path = next((p for p in (f'src/main/java/factorial/{cls}.java', f'src/test/java/factorial/{cls}.java')
                 if (ROOT / p).exists()), None)
    if path is None:
        sys.exit(f'build: no class factorial.{cls} in this repository')
    return output(html.escape(sh('java', '-cp', CP, f'factorial.{cls}', *args).rstrip('\n')), path)



def answers(arg):
    """Run Answers on the inputs and tabulate each line: input, output of Recursive, expected value, description."""
    rows = [[x.strip() for x in part.split('=', 1)] for part in arg.split(';')]
    lines = sh('java', '-cp', CP, 'factorial.Answers', *[n for n, _ in rows]).splitlines()
    if len(lines) != len(rows):
        sys.exit(f'build: Answers printed {len(lines)} lines for {len(rows)} inputs')
    out = ['| Input | Output | Expected<br>(see specification) | Description |', '|---|---|---|---|']
    for (n, text), line in zip(rows, lines):
        m = re.fullmatch(r'Recursive\.fact\((-?\d+)\) = (\S+)\s+reference: (\S+)\s+(ok|WRONG)', line.strip())
        if not m or m.group(1) != n:
            sys.exit(f'build: unexpected line from Answers: {line!r}')
        got = f'<code>{m.group(2)}</code>' if m.group(4) == 'ok' else f'<mark><code>{m.group(2)}</code></mark>'
        out.append(f'| {n} | {got} | <code>{m.group(3)}</code> | {text} |')
    return '\n'.join(out) + '\n\n' + caption('src/test/java/factorial/Answers.java')


def sut(name):
    """The name of an implementation under test, always in the same style."""
    if not (ROOT / f'src/main/java/factorial/{name}.java').exists():
        sys.exit(f'build: no implementation factorial.{name}')
    return f'<span class="sut {name.lower()}">{name}</span>'


def github():
    origin = sh('git', 'remote', 'get-url', 'origin').strip()
    m = re.fullmatch(r'(?:git@github\.com:|https://github\.com/)(.+?)(?:\.git)?', origin)
    if not m:
        sys.exit(f'build: origin {origin!r} is not on GitHub')
    return f'https://github.com/{m.group(1)}'


GITHUB = github()


def link(path, first=None, last=None):
    """A link to a file of this repository on GitHub, or to lines first..last (0-based) of it."""
    if not (ROOT / path).exists():
        sys.exit(f'build: no file {path}')
    where = path if first is None else f'{path}#L{first + 1}-L{last + 1}'
    return f'<a href="{GITHUB}/blob/main/{where}">{where}</a>'


def caption(*args):
    return f'<div class="src">{link(*args)}</div>'


def output(text_html, path):
    """Output of a program as a block, with a link to the class that wrote it."""
    return f'<pre class="out"><code>{text_html}</code></pre>\n{caption(path)}'


def member(lines, name):
    """First and last index of the declaration of NAME, with the comments and annotations right above it."""
    declaration = re.compile(rf'^\s*(?:[\w<>\[\],.]+\s+)+{re.escape(name)}\s*[({{=]')
    first = next((i for i, line in enumerate(lines) if declaration.match(line)), None)
    if first is None:
        sys.exit(f'build: no declaration of {name!r}')
    start = first
    while start > 0 and lines[start - 1].strip().startswith(('//', '/*', '*', '@')):
        start -= 1
    depth, opened = 0, False
    for end in range(first, len(lines)):
        depth += lines[end].count('{') - lines[end].count('}')
        opened = opened or '{' in lines[end]
        if (opened and depth == 0) or (not opened and ';' in lines[end]):
            return start, end
    sys.exit(f'build: no end of {name!r}')


def lines_of(target):
    """PATH#NAME is one member, PATH#FROM-TO the lines from member FROM to the end of member TO."""
    path, _, names = target.partition('#')
    lines = (ROOT / path).read_text().splitlines()
    start, _, end = names.partition('-')
    first, last = member(lines, start)[0], member(lines, end or start)[1]
    return path, first, last, textwrap.dedent('\n'.join(lines[first:last + 1])).splitlines()


def code(target):
    path, first, last, body = lines_of(target)
    return '```java\n' + '\n'.join(body) + '\n```\n' + caption(path, first, last)


def marked(a, b):
    """a, with the characters marked where it differs from b, when a and b differ in only a few places."""
    if len(a) != len(b) or sum(x != y for x, y in zip(a, b)) > len(a) // 4:
        return html.escape(a)
    return ''.join(html.escape(x) if x == y else f'<mark>{html.escape(x)}</mark>' for x, y in zip(a, b))


def failure(message):
    """A JUnit failure message, with the differing characters of expected and actual value marked."""
    m = re.search(r'expected: <(.*?)> but was: <(.*?)>', message)
    if not m:
        return html.escape(message)
    expected, actual = m.groups()
    return html.escape(message[:m.start()]) + f'expected: &lt;{marked(expected, actual)}&gt; but was: ' \
        f'&lt;{marked(actual, expected)}&gt;' + html.escape(message[m.end():])


def test(cls):
    path = f'src/test/java/factorial/{cls}.java'
    report = ET.parse(ROOT / f'target/surefire-reports/TEST-factorial.{cls}.xml')
    result = {}
    for case in report.iter('testcase'):
        name = case.get('name')
        problem = next((p for p in (case.find('failure'), case.find('error')) if p is not None), None)
        result[name] = f'PASS  {name}' if problem is None else \
            f'FAIL  {name}: ' + failure(problem.get('message', problem.get('type')).replace('java.lang.', ''))
    order = re.findall(r'void (\w+)\(', (ROOT / path).read_text())
    if sorted(order) != sorted(result):
        sys.exit(f'build: tests of {cls} in the source {order} differ from the report {sorted(result)}')
    return output('\n'.join(result[name] for name in order), path)



def brief(message):
    """A JUnit failure message in a few words, for a table cell."""
    for pattern, form in [(r'Unexpected exception type thrown, expected: <(.*?)> but was: <(.*?)>', '{1} instead of {0}'),
                          (r'expected: <(.*?)> but was: <(.*?)>', '{1} instead of {0}'),
                          (r'Expected (.*?) to be thrown, but nothing was thrown\.', 'nothing thrown')]:
        m = re.fullmatch(pattern, message)
        if m:
            return form.format(*[f'<code>{html.escape(g)}</code>' for g in m.groups()])
    sys.exit(f'build: no short form for the JUnit message {message!r}')


def catalog(arg):
    """The tests of a class by partition, with their JUnit results from the surefire report."""
    cls, *rows = [part.strip() for part in arg.split(';')]
    rows = [[x.strip() for x in row.split('|')] for row in rows]
    report = ET.parse(ROOT / f'target/surefire-reports/TEST-factorial.{cls}.xml')
    result = {}
    for case in report.iter('testcase'):
        problem = next((p for p in (case.find('failure'), case.find('error')) if p is not None), None)
        result[case.get('name')] = 'PASS' if problem is None else \
            '<mark>FAIL</mark> ' + brief(problem.get('message', problem.get('type')).replace('java.lang.', ''))
    if sorted(test for _, _, test, _ in rows) != sorted(result):
        sys.exit(f'build: the catalog of {cls} names other tests than the report {sorted(result)}')
    out = ['| Partition | Expected result | Test | Result |', '|---|---|---|---|']
    out += [f'| {p} | {e} | <code>{test}</code>, {role} | {result[test]} |' for p, e, test, role in rows]
    return '\n'.join(out) + '\n\n' + caption(f'src/test/java/factorial/{cls}.java')


def cover(arg):
    """Run Answers under the JaCoCo agent, then color each line of the member: fc covered, pc partly, nc not."""
    target, *inputs = arg.split()
    path, first, last, body = lines_of(target)
    exec_file, xml_file = BUILD / 'cover.exec', BUILD / 'cover.xml'
    exec_file.unlink(missing_ok=True)
    sh('java', f'-javaagent:{AGENT}=destfile={exec_file}', '-cp', CP, 'factorial.Answers', *words(' '.join(inputs)))
    sh('java', '-jar', CLI, 'report', str(exec_file), '--classfiles', 'target/classes', '--sourcefiles', 'src/main/java',
       '--xml', str(xml_file), '--quiet')
    data = {int(line.get('nr')): {k: int(line.get(k)) for k in ('mi', 'ci', 'mb', 'cb')}
            for source in ET.parse(xml_file).iter('sourcefile') if source.get('name') == Path(path).name
            for line in source.iter('line') if first + 1 <= int(line.get('nr')) <= last + 1}
    if not data:
        sys.exit(f'build: no coverage data for {target}')
    status = {nr: 'nc' if d['ci'] == 0 else 'pc' if d['mi'] or d['mb'] else 'fc' for nr, d in data.items()}
    rows = [f'<span class="{status.get(first + 1 + i, "")}">{html.escape(text) or " "}</span>' for i, text in enumerate(body)]
    lines_run = sum(d['ci'] > 0 for d in data.values())
    branches_run, branches = sum(d['cb'] for d in data.values()), sum(d['cb'] + d['mb'] for d in data.values())
    return '<pre class="cov">' + ''.join(rows) + '</pre>\n' + \
        f'<div class="covsum">JaCoCo: {lines_run} of {len(data)} lines and {branches_run} of {branches} branches ran</div>\n' + \
        caption(path, first, last)


def shot(arg):
    """The screenshot goes into the slide as a data URI, so Marp needs no access to local files."""
    path, size, shown = arg.split()  # the page, the browser window WIDTHxHEIGHT, the width on the slide
    if not path.startswith('target/site/jacoco/'):
        sys.exit(f'build: screenshots are only for the JaCoCo report, not {path}')
    width, height = size.split('x')
    out = BUILD / 'shot.png'
    sh(CHROME, '--headless', f'--screenshot={out}', f'--window-size={width},{height}', '--hide-scrollbars',
       '--force-device-scale-factor=2', (ROOT / path).as_uri())
    return f'![w:{shown}](data:image/png;base64,{base64.b64encode(out.read_bytes()).decode()})'



def img(arg):
    """A picture of slides/, inlined as a data URI like the screenshots."""
    name, size = arg.split()
    mime = {'.png': 'image/png', '.jpg': 'image/jpeg'}[Path(name).suffix]
    data = base64.b64encode((ROOT / 'slides' / name).read_bytes()).decode()
    return f'![{size}](data:{mime};base64,{data})'


# Citations: dblp-style bibtex, parsed flat.
VENUE = {'IEEE Trans. Software Eng.': 'TSE', 'Commun. ACM': 'CACM', 'Digit. Tech. J.': 'Digital Technical Journal',
         'ESEC/SIGSOFT FSE': 'ESEC/FSE', 'SIGSOFT FSE Companion': 'FSE Companion'}
TEX = {r'{\"o}': 'ö', r'{\"{o}}': 'ö', r'{\"a}': 'ä', r'{\"u}': 'ü', r"{\'e}": 'é', r'{\ss}': 'ß'}


def parse_bib(text):
    entries = {}
    for m in re.finditer(r'@\w+\{([^,]+),', text):
        i, depth = m.end(), 1
        while depth:
            depth += {'{': 1, '}': -1}.get(text[i], 0)
            i += 1
        body, fields = text[m.end():i - 1], {}
        for f in re.finditer(r'(\w+)\s*=\s*\{', body):
            j, d = f.end(), 1
            while d:
                d += {'{': 1, '}': -1}.get(body[j], 0)
                j += 1
            fields[f.group(1).lower()] = body[f.end():j - 1]
        entries[m.group(1).strip().removeprefix('DBLP:')] = fields
    return entries


BIB = parse_bib((SLIDES / 'references.bib').read_text())


def clean(s):
    for k, v in TEX.items():
        s = s.replace(k, v)
    return ' '.join(s.replace('{', '').replace('}', '').split())


def entry(key):
    if key not in BIB:
        sys.exit(f'build: {key!r} is not in slides/references.bib (add it with: lit bib {key} >> slides/references.bib)')
    return BIB[key]


def authors(e):
    return [clean(a) for a in re.split(r'\s+and\s+', e['author'])]


def venue(e):
    v = clean(e.get('booktitle') or e.get('journal') or '')
    return VENUE.get(v, v)


def short(e):
    last = [a.split()[-1] for a in authors(e)]
    who = last[0] if len(last) == 1 else f'{last[0]} and {last[1]}' if len(last) == 2 else f'{last[0]} et al.'
    return f'{who}, {venue(e)} {e["year"]}'.replace(',  ', ', ')


def full(e):
    a = authors(e)
    who = ', '.join(a[:-1]) + ' and ' + a[-1] if len(a) > 1 else a[0]
    title = clean(e['title']).rstrip('.')
    link = f'https://doi.org/{e["doi"]}' if 'doi' in e else e.get('url', '')
    where = venue(e) or clean(e.get('publisher', ''))
    return f"{who}. *{title}*{'' if title.endswith('?') else '.'} {where} {e['year']}. {link}".strip()


def build():
    BUILD.mkdir(exist_ok=True)
    sh('./mvnw', '-q', 'test')  # compiles, runs the tests, writes the JaCoCo report; failing tests do not stop it
    if not (ROOT / CLI).exists():
        for artifact in (f'org.jacoco.cli:{JACOCO}:jar:nodeps', f'org.jacoco.agent:{JACOCO}:jar:runtime'):
            sh('./mvnw', '-q', 'dependency:copy', f'-Dartifact=org.jacoco:{artifact}', '-DoutputDirectory=target/jacoco')
    src = (SLIDES / 'slides.src.md').read_text()
    order = []

    def cite(keys):
        keys = [k.strip() for k in keys.split(',')]
        order.extend(k for k in keys if k not in order)
        return '(' + '; '.join(short(entry(k)) for k in keys) + ')'

    macros = {'code': code, 'java': java, 'test': test, 'cover': cover, 'shot': shot, 'img': img, 'answers': answers, 'catalog': catalog, 'cite': cite,
              'sut': sut, 'file': link}

    def expand(m):
        if m.group(1) not in macros:
            sys.exit(f'build: unknown macro {m.group(0)!r}')
        return macros[m.group(1)](m.group(2).strip())

    out = re.sub(r'\{\{(\w+):([^}]+)\}\}', expand, src)
    out = out.replace('{{refs}}', '\n'.join(f'{i}. {full(entry(k))}' for i, k in enumerate(order, 1)))
    left = re.findall(r'\{\{[^}]*\}\}', out)
    if left:
        sys.exit(f'build: unresolved macros {left}')
    head, sep, rest = out.partition('\n---\n')  # the front matter stays first
    note = '<!-- Generated by slides/build.py from slides.src.md. Edit the source. -->\n'
    (SLIDES / 'slides.md').write_text(head + sep + note + rest)
    env = dict(os.environ, **({'CHROME_PATH': CHROME} if CHROME else {}))
    subprocess.run(['marp', '--no-stdin', '--html', 'slides.md', '--pdf', '-o', 'slides.pdf'],
                   cwd=SLIDES, check=True, env=env)
    print(f'built slides/slides.pdf with {len(order)} references')


if __name__ == '__main__':
    build()
