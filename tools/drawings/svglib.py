import math

INK = '#1d2b2a'
SUB = '#5e6e69'
LINE = '#5a6662'
FONT = "'Segoe UI', Arial, 'Noto Sans Hebrew', sans-serif"


def esc(s):
    return str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def pts(points):
    return ' '.join(f'{x:.1f},{y:.1f}' for x, y in points)


def arc_pts(cx, cy, r, a0, a1, n=60):
    """points on circle, angles in degrees, standard SVG frame (0=right, 90=down)."""
    out = []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        out.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return out


class Svg:
    def __init__(self, w, h, bg='#fffefa'):
        self.w, self.h = w, h
        self.el = []
        self.defs = []
        if bg:
            self.el.append(f'<rect width="{w}" height="{h}" fill="{bg}"/>')

    def add(self, s):
        self.el.append(s)
        return self

    def heb(self, x, y, t, anchor='r', size=19, fill=INK, weight=None, extra=''):
        a = {'r': 'start', 'l': 'end', 'm': 'middle'}[anchor]
        w = f' font-weight="{weight}"' if weight else ''
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" direction="rtl" text-anchor="{a}" font-size="{size}" fill="{fill}"{w}{extra}>{esc(t)}</text>')

    def en(self, x, y, t, anchor='r', size=14, fill=SUB, weight=None, extra=''):
        a = {'r': 'end', 'l': 'start', 'm': 'middle'}[anchor]
        w = f' font-weight="{weight}"' if weight else ''
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" direction="ltr" text-anchor="{a}" font-size="{size}" fill="{fill}"{w}{extra}>{esc(t)}</text>')

    def label(self, px, py, tx, ty, he, en=None, anchor='r', size=19, ensize=14, color=INK, dot=True, gap=6):
        """leader from point (px,py) to label text at (tx,ty)."""
        if anchor == 'r':
            ex, ey = tx + gap, ty - size * 0.35
        elif anchor == 'l':
            ex, ey = tx - gap, ty - size * 0.35
        else:
            ex, ey = tx, ((ty + (ensize + 6 if en else 0) + 6) if (py or 0) > ty else ty - size - 2)
        if px is not None:
            self.add(f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{LINE}" stroke-width="1.2"/>')
            if dot:
                self.add(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="2.8" fill="{LINE}"/>')
        self.heb(tx, ty, he, anchor, size, color, 600)
        if en:
            self.en(tx, ty + ensize + 4, en, anchor, ensize)

    def arrow_marker(self, mid, color, size=8):
        self.defs.append(f'<marker id="{mid}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="{size}" markerHeight="{size}" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{color}"/></marker>')

    def save(self, path, title):
        defs = ('<defs>' + ''.join(self.defs) + '</defs>') if self.defs else ''
        body = '\n'.join(self.el)
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" '
               f'font-family="{FONT}" role="img" aria-label="{esc(title)}">\n<title>{esc(title)}</title>\n{defs}\n{body}\n</svg>\n')
        with open(path, 'w', encoding='utf-8') as f:
            f.write(svg)
