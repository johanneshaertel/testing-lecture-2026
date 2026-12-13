#!/usr/bin/env python3
"""Draw the pictures of the slide "Ideas to pick inputs" as SVG: python3 slides/figures.py (writes next to itself).

  ideas_blind.svg       random inputs: points drawn uniformly over the input space
  ideas_restrict.svg    a grammar as a state machine (a vending machine): only its paths are valid inputs
  ideas_mutate.svg      crossover: two parent sequences fuse into a child with tokens of both
  ideas_gradient.svg    a property over the input space as a surface, and inputs that climb toward its peak

Plain SVG, no plotting library, so the pictures are ours and carry the deck's license.
"""
import math, random
from pathlib import Path

HERE = Path(__file__).resolve().parent
INK, GRID, BLUE, ORANGE, RED, BG = '#455a64', '#b0bec5', '#2b6cb0', '#b7471b', '#d84315', '#fff8e1'
FONT = 'font-family="Lato, Helvetica, Arial, sans-serif"'


def svg(w, h, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">\n{body}\n</svg>\n'


def text(x, y, s, size=26, color=INK, anchor='middle', extra=''):
    return f'<text x="{x:.1f}" y="{y:.1f}" {FONT} font-size="{size}" fill="{color}" text-anchor="{anchor}" {extra}>{s}</text>'


def blind():
    """Uniform random points over a square input space."""
    rng, x0, y0, s = random.Random(7), 70, 20, 400
    parts = [f'<rect x="{x0}" y="{y0}" width="{s}" height="{s}" fill="none" stroke="{INK}" stroke-width="3"/>']
    parts += [f'<circle cx="{x0 + rng.random() * s:.1f}" cy="{y0 + rng.random() * s:.1f}" r="6" fill="{BLUE}" '
              f'fill-opacity="0.75"/>' for _ in range(120)]
    parts += [text(x0 + s / 2, y0 + s + 40, 'input x'), text(30, y0 + s / 2, 'input y', extra=f'transform="rotate(-90 30 {y0 + s / 2})"')]
    return svg(500, 480, '\n'.join(parts))


def restrict():
    """A vending machine as a state machine: only the paths along its arrows are valid inputs."""
    states = {'ready': (100, 210), 'paid': (340, 85), 'chosen': (340, 335)}
    edges = [('coin', 'M 140,168 Q 190,80 282,82', (175, 100)),       # (label, path, label position)
             ('refund', 'M 290,118 Q 215,175 158,205', (262, 200)),
             ('choose', 'M 370,142 Q 420,210 370,278', (440, 215)),
             ('take drink', 'M 283,345 Q 170,350 125,265', (185, 375))]
    parts = [f'<defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" '
             f'orient="auto"><path d="M 0 0 L 10 5 L 0 10 z" fill="{BLUE}"/></marker></defs>']
    for name, (x, y) in states.items():  # the states first, so the arrow heads lie on top
        parts.append(f'<circle cx="{x}" cy="{y}" r="58" fill="{BG}" stroke="{INK}" stroke-width="3"/>')
        parts.append(text(x, y + 9, name, size=26))
    for label, path, (lx, ly) in edges:
        parts.append(f'<path d="{path}" fill="none" stroke="{BLUE}" stroke-width="3" marker-end="url(#a)"/>')
        parts.append(text(lx, ly, label, size=24, color=BLUE))
    return svg(500, 420, '\n'.join(parts))


def mutate():
    """Uniform crossover: each token of the child, in the middle, comes from one of the two parents."""
    rng, n, w, gap = random.Random(3), 8, 46, 8
    take = [rng.random() < 0.5 for _ in range(n)]
    rows = {'parent 1': 30, 'child': 170, 'parent 2': 310}
    parts = []
    for label, colors in [('parent 1', [BLUE] * n), ('child', [BLUE if t else ORANGE for t in take]),
                          ('parent 2', [ORANGE] * n)]:
        y = rows[label]
        parts.append(text(10, y + 32, label, size=24, anchor='start', color=RED if label == 'child' else INK))
        for i, c in enumerate(colors):
            parts.append(f'<rect x="{130 + i * (w + gap)}" y="{y}" width="{w}" height="{w}" rx="6" fill="{c}"/>')
    for i, t in enumerate(take):  # a line from the parent each token came from to the child
        x = 130 + i * (w + gap) + w / 2
        y1, y2 = (rows['parent 1'] + w, rows['child']) if t else (rows['parent 2'], rows['child'] + w)
        parts.append(f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2}" stroke="{BLUE if t else ORANGE}" '
                     f'stroke-width="2.5" stroke-opacity="0.6" stroke-dasharray="6 5"/>')
    return svg(130 + n * (w + gap), 380, '\n'.join(parts))


def gradient():
    """A property f(x, y) as a wireframe surface, and gradient ascent from a corner toward its peak."""
    f = lambda x, y: math.exp(-((x - 0.65) ** 2 + (y - 0.35) ** 2) / 0.06) + 0.35 * math.exp(-((x - 0.2) ** 2 + (y - 0.75) ** 2) / 0.04)
    def project(x, y, z):  # an oblique view: x to the right and down, y to the left and down, z up
        return 250 + (x - y) * 190, 150 + (x + y) * 105 - z * 150
    n, parts = 24, []
    for k in range(n + 1):  # wireframe lines along x and along y
        for line in ([(i / n, k / n) for i in range(n + 1)], [(k / n, i / n) for i in range(n + 1)]):
            pts = ' '.join(f'{px:.1f},{py:.1f}' for px, py in (project(x, y, f(x, y)) for x, y in line))
            parts.append(f'<polyline points="{pts}" fill="none" stroke="{GRID}" stroke-width="1.8"/>')
    x, y, step, path = 0.95, 0.9, 0.012, []
    for _ in range(14):  # gradient ascent with a numeric gradient
        path.append((x, y))
        h = 1e-4
        gx, gy = (f(x + h, y) - f(x - h, y)) / (2 * h), (f(x, y + h) - f(x, y - h)) / (2 * h)
        norm = math.hypot(gx, gy) or 1
        x, y = x + 0.06 * gx / norm, y + 0.06 * gy / norm
    pts = [project(px, py, f(px, py)) for px, py in path]
    parts.append(f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="none" stroke="{RED}" stroke-width="3"/>')
    parts += [f'<circle cx="{a:.1f}" cy="{b:.1f}" r="6" fill="{RED}"/>' for a, b in pts]
    parts += [text(400, 400, 'input x'), text(100, 400, 'input y'), text(250, 30, 'property', color=RED)]
    return svg(500, 420, '\n'.join(parts))


if __name__ == '__main__':
    files = {'ideas_blind.svg': blind(), 'ideas_restrict.svg': restrict(), 'ideas_mutate.svg': mutate(),
             'ideas_gradient.svg': gradient()}
    for name, content in files.items():
        (HERE / name).write_text(content)
    print('wrote', ', '.join(files))
