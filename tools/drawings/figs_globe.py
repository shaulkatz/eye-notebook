import math, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from svglib import *

OUT = sys.argv[1]

SCLERA = '#f3efe6'; SCLERA_S = '#8d8676'
CORNEA = '#cfe8f1'; CORNEA_S = '#4f8aa0'
AQUEOUS = '#e8f5fa'; VITREOUS = '#f7faf6'
IRIS = '#8b6a49'; CILIARY = '#b8705c'; LENS = '#e6edf8'; LENS_S = '#7586aa'
CHOROID = '#a54444'; RETINA = '#e7a64c'; NERVE = '#efdca6'; DURA = '#d8cdb5'
BLUE = '#2a78b5'


def circ_inter(c1, r1, c2, r2):
    (x1, y1), (x2, y2) = c1, c2
    d = math.hypot(x2 - x1, y2 - y1)
    a = (r1 * r1 - r2 * r2 + d * d) / (2 * d)
    h = math.sqrt(max(r1 * r1 - a * a, 0))
    xm, ym = x1 + a * (x2 - x1) / d, y1 + a * (y2 - y1) / d
    return [(xm + h * (y2 - y1) / d, ym - h * (x2 - x1) / d), (xm - h * (y2 - y1) / d, ym + h * (x2 - x1) / d)]


def ang(c, p):
    return math.degrees(math.atan2(p[1] - c[1], p[0] - c[0])) % 360


# ---------------------------------------------------------------- globe
def globe():
    s = Svg(640, 486)
    cx, cy, R = 320, 232, 125
    Ri = R - 7
    rc, rci = 100, 94
    L = (cx + R * math.cos(math.radians(220)), cy + R * math.sin(math.radians(220)))
    xc = L[0] + math.sqrt(rc * rc - (L[1] - cy) ** 2)
    Cc = (xc, cy)
    a_up = ang(Cc, L)  # ~240
    a_lo = 360 - a_up
    # inner cornea meets inner sclera
    ints = circ_inter(Cc, rci, (cx, cy), Ri)
    up = min(ints, key=lambda p: p[1])
    ai_up = ang(Cc, up); ai_lo = 360 - ai_up
    as_up = ang((cx, cy), up); as_lo = 360 - as_up
    outer = arc_pts(*Cc, rc, a_lo, a_up) + arc_pts(cx, cy, R, 220, 500, 120)
    inner = arc_pts(*Cc, rci, ai_lo, ai_up) + arc_pts(cx, cy, Ri, as_up, as_lo + 360, 120)
    band = arc_pts(*Cc, rc, a_lo, a_up) + arc_pts(*Cc, rci, ai_up, ai_lo)

    # optic nerve sheath (behind)
    rot = f'rotate(15 {cx} {cy})'
    s.add(f'<g transform="{rot}"><rect x="{cx+R-12}" y="{cy-20}" width="150" height="40" rx="6" fill="{DURA}" stroke="{SCLERA_S}" stroke-width="1.2"/></g>')
    s.add(f'<polygon points="{pts(outer)}" fill="{SCLERA}" stroke="{SCLERA_S}" stroke-width="1.5"/>')
    s.add(f'<polygon points="{pts(inner)}" fill="{VITREOUS}" stroke="none"/>')
    s.add(f'<polygon points="{pts(band)}" fill="{CORNEA}" stroke="{CORNEA_S}" stroke-width="1.3"/>')
    lens_cx = cx - 64
    s.defs.append(f'<clipPath id="inG"><polygon points="{pts(inner)}"/></clipPath>')
    s.add(f'<rect x="0" y="0" width="{lens_cx-16}" height="450" fill="{AQUEOUS}" clip-path="url(#inG)"/>')
    # choroid + retina
    for r, col in ((R - 9.5, CHOROID), (R - 14.5, RETINA)):
        p = arc_pts(cx, cy, r, 235, 485, 120)
        s.add(f'<polyline points="{pts(p)}" fill="none" stroke="{col}" stroke-width="5"/>')
    # fovea dip
    s.add(f'<circle cx="{cx+R-15.5}" cy="{cy}" r="4.2" fill="{VITREOUS}"/>')
    # ciliary body, iris
    for sg in (-1, 1):
        A = (cx - 92, cy + sg * 74); B = (cx - 66, cy + sg * 97); T = (cx - 73, cy + sg * 60); D = (cx - 84, cy + sg * 66)
        s.add(f'<polygon points="{pts([A,B,T,D])}" fill="{CILIARY}" stroke="#7e4536" stroke-width="1" stroke-linejoin="round"/>')
        for zx in (-69, -64, -59):
            s.add(f'<line x1="{T[0]:.1f}" y1="{T[1]:.1f}" x2="{cx+zx}" y2="{cy+sg*45}" stroke="#8a8f99" stroke-width="0.9"/>')
        y0, y1 = cy + sg * 79, cy + sg * 17
        s.add(f'<polygon points="{pts([(cx-88,y0),(cx-81,y0),(cx-82,y1),(cx-86,y1)])}" fill="{IRIS}" stroke="#5c4330" stroke-width="1"/>')
    s.add(f'<ellipse cx="{lens_cx}" cy="{cy}" rx="16" ry="45" fill="{LENS}" stroke="{LENS_S}" stroke-width="1.4"/>')
    # optic nerve head
    s.add(f'<g transform="{rot}"><rect x="{cx+R-17}" y="{cy-13}" width="145" height="26" fill="{NERVE}" stroke="#b49a58" stroke-width="1"/>'
          f'<circle cx="{cx+R-17}" cy="{cy}" r="6" fill="{VITREOUS}"/>'
          f'<line x1="{cx+R-11}" y1="{cy}" x2="{cx+R+128}" y2="{cy}" stroke="#c0392b" stroke-width="2.4"/>'
          f'<line x1="{cx+R-11}" y1="{cy+5}" x2="{cx+R+128}" y2="{cy+5}" stroke="#4a6fb5" stroke-width="2"/></g>')
    s.add(f'<polyline points="{pts(outer)}" fill="none" stroke="{SCLERA_S}" stroke-width="1.5"/>')

    # labels left
    def rp(d, extra=0):
        a = math.radians(15)
        return (cx + d * math.cos(a), cy + d * math.sin(a))
    s.label(cx - 78, cy - 80, 150, 62, 'גוף העטרה', 'Ciliary body')
    s.label(cx - 66, cy - 52, 150, 112, 'זונולות', 'Zonules')
    cp = (xc + 97 * math.cos(math.radians(212)), cy + 97 * math.sin(math.radians(212)))
    s.label(*cp, 150, 162, 'קרנית', 'Cornea')
    s.label(cx - 108, cy - 28, 150, 212, 'לשכה קדמית', 'Anterior chamber')
    s.label(cx - 82, cy + 5, 150, 262, 'אישון', 'Pupil')
    s.label(cx - 85, cy + 52, 150, 312, 'קשתית', 'Iris')
    s.label(lens_cx, cy + 25, 150, 362, 'עדשה', 'Lens')
    # right
    def gp(r, a):
        return (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
    s.label(*gp(R - 3, 300), 470, 66, 'סקלרה', 'Sclera', 'l')
    s.label(*gp(R - 9.5, 318), 470, 116, 'כורואיד', 'Choroid', 'l')
    s.label(*gp(R - 14.5, 336), 470, 166, 'רשתית', 'Retina', 'l')
    s.label(cx + R - 17, cy, 470, 214, 'מקולה ופוביאה', 'Macula · Fovea', 'l')
    s.label(*rp(R - 15), 392, 286, 'דיסקה', 'Optic disc', 'r')
    s.label(*rp(R + 80), 470, 352, 'עצב הראייה', 'Optic nerve', 'l')
    s.label(*rp(R + 45), 470, 406, 'עורק הרשתית המרכזי', 'Central retinal artery', 'l', size=17)
    vp = (cx + (R + 25) * math.cos(math.radians(15)) - 5 * math.sin(math.radians(15)), cy + (R + 25) * math.sin(math.radians(15)) + 5 * math.cos(math.radians(15)))
    s.label(*vp, 470, 452, 'וריד הרשתית המרכזי', 'Central retinal vein', 'l', size=17)
    s.heb(cx + 20, cy - 4, 'זגוגית', 'm', 19, SUB, 600)
    s.en(cx + 20, cy + 14, 'Vitreous', 'm', 14)
    s.heb(cx + 10, 96, 'צד רקתי', 'm', 14, SUB)
    s.heb(cx + 10, 378, 'צד אפי', 'm', 14, SUB)
    s.heb(150, 432, 'עין ימין, חתך אופקי', 'r', 14, SUB)
    s.heb(150, 448, 'במבט מלמעלה', 'r', 14, SUB)
    s.save(os.path.join(OUT, 'eye-cross-section.svg'), 'חתך של גלגל העין')


# ---------------------------------------------------------------- cornea
def cornea():
    s = Svg(640, 440)
    x0, x1 = 375, 625
    L = [  # name, fact, top, bottom, fill, label y
        ('שכבת הדמעות', 'מעל הקרנית, לא אחת משכבותיה', 24, 36, '#bfe3f2', 30),
        ('אפיתל', 'מתחדש תוך 24–48 שעות, בלי צלקת', 36, 104, '#f6dfd3', 86),
        ('באומן', 'א־תאית: פגיעה עד כאן ומעבר = צלקת', 104, 114, '#d9c7b6', 146),
        ('סטרומה', 'כ־90% מהעובי, סיבי קולגן מסודרים', 114, 300, '#f5efe4', 214),
        ('דסמה', 'הממברנה הבזאלית של האנדותל', 300, 310, '#c9b48f', 284),
        ('אנדותל', 'לא מתחלק; שואב מים החוצה', 310, 328, '#e5c9c0', 354),
    ]
    for name, fact, t, b, fill, ly in L:
        s.add(f'<rect x="{x0}" y="{t}" width="{x1-x0}" height="{b-t}" fill="{fill}"/>')
    s.add(f'<rect x="{x0}" y="328" width="{x1-x0}" height="84" fill="{AQUEOUS}"/>')
    # epithelium cells
    for i in range(9):
        s.add(f'<ellipse cx="{x0+14+i*28}" cy="42" rx="15" ry="3.6" fill="#f0c9b8" stroke="#b07c69" stroke-width="0.8"/>')
    for row, yy in enumerate((56, 70)):
        for i in range(10):
            xx = x0 + 12 + i * 25 + (12 if row else 0)
            if xx < x1 - 8:
                s.add(f'<ellipse cx="{xx}" cy="{yy}" rx="12" ry="6.3" fill="#f3d2c4" stroke="#b07c69" stroke-width="0.8"/><circle cx="{xx}" cy="{yy}" r="2" fill="#8a5a4a"/>')
    for i in range(16):
        xx = x0 + 3 + i * 15.4
        s.add(f'<rect x="{xx:.1f}" y="80" width="13" height="22" rx="4" fill="#f0c4b2" stroke="#b07c69" stroke-width="0.8"/><circle cx="{xx+6.5:.1f}" cy="89" r="2.3" fill="#8a5a4a"/>')
    # stroma lamellae
    y = 121; k = 0
    while y < 296:
        if k % 2 == 0:
            s.add(f'<line x1="{x0+4}" y1="{y}" x2="{x1-4}" y2="{y}" stroke="#d8c6a8" stroke-width="2.2"/>')
        else:
            dots = ''.join(f'<circle cx="{xx}" cy="{y}" r="1.1"/>' for xx in range(x0 + 6, x1 - 4, 6))
            s.add(f'<g fill="#cbb48f">{dots}</g>')
        if k % 5 == 2:
            for xx in (x0 + 50 + (k * 37) % 120, x0 + 170 + (k * 23) % 50):
                s.add(f'<ellipse cx="{xx}" cy="{y+4}" rx="15" ry="2.2" fill="#8c7a5c"/>')
        y += 7; k += 1
    # endothelium
    for i in range(8):
        xx = x0 + 2 + i * 31
        s.add(f'<rect x="{xx}" y="311" width="29" height="16" rx="3" fill="#e2b9ad" stroke="#9e6b5e" stroke-width="0.8"/><ellipse cx="{xx+14.5}" cy="319" rx="5" ry="3" fill="#8a5a4a"/>')
    # pump arrows
    s.arrow_marker('pump', BLUE)
    for xx in (420, 500, 580):
        s.add(f'<path d="M{xx},270 L{xx},372" stroke="{BLUE}" stroke-width="2.6" fill="none" marker-end="url(#pump)"/>')
    s.heb(500, 400, 'לשכה קדמית', 'm', 17, SUB, 600)
    s.add(f'<rect x="{x0}" y="24" width="{x1-x0}" height="388" fill="none" stroke="#9a9488" stroke-width="1.2"/>')
    for name, fact, t, b, fill, ly in L:
        my = (t + b) / 2
        s.add(f'<line x1="{x0}" y1="{my}" x2="{352}" y2="{ly-6}" stroke="{LINE}" stroke-width="1.2"/>')
        s.heb(345, ly, name, 'r', 19, INK, 600)
        s.heb(345, ly + 20, fact, 'r', 15, SUB)
    s.heb(345, 400, 'החצים: האנדותל מוציא מים', 'r', 15, BLUE)
    s.heb(345, 420, 'ושומר על הקרנית שקופה', 'r', 15, BLUE)
    s.heb(500, 16, 'חוץ (אוויר)', 'm', 13, SUB)
    s.save(os.path.join(OUT, 'cornea-layers.svg'), 'שכבות הקרנית')


# ---------------------------------------------------------------- angle and aqueous
def angle():
    s = Svg(730, 510)
    s.defs.append('<clipPath id="cut"><rect x="0" y="0" width="730" height="470"/></clipPath>')
    s.defs.append('<pattern id="tm" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="6" height="6" fill="#f2e4c4"/><line x1="0" y1="0" x2="0" y2="6" stroke="#b08d4e" stroke-width="2"/></pattern>')
    s.arrow_marker('flow', BLUE, 7)
    s.arrow_marker('flow2', '#4f9bd1', 7)
    g = []
    def A(x):
        g.append(x)
    # aqueous background inside shell
    A(f'<path d="M640,80 C475,72 285,112 172,242 L188,282 L182,480 L760,480 L760,80 Z" fill="{AQUEOUS}"/>')
    # vitreous behind lens / zonules
    A(f'<path d="M182,420 L330,420 C340,450 350,470 360,480 L182,480 Z" fill="{VITREOUS}"/>')
    # shell: sclera + cornea
    A(f'<path d="M760,58 C470,46 270,95 150,230 C110,275 88,340 84,480 L182,480 L186,300 L188,282 L172,242 C285,112 475,72 760,80 Z" fill="{SCLERA}" stroke="{SCLERA_S}" stroke-width="1.5"/>')
    A(f'<path d="M760,58 C470,46 270,95 150,230 L172,242 C285,112 475,72 760,80 Z" fill="{CORNEA}" stroke="{CORNEA_S}" stroke-width="1.3"/>')
    # schlemm + TM
    A('<ellipse cx="160" cy="268" rx="6" ry="11" fill="#d4ecf6" stroke="#4f8aa0" stroke-width="1.3"/>')
    A('<polygon points="171,244 190,262 192,286 183,286 176,262" fill="url(#tm)" stroke="#9c7b3e" stroke-width="1"/>')
    # lens
    A(f'<ellipse cx="560" cy="440" rx="200" ry="150" fill="{LENS}" stroke="{LENS_S}" stroke-width="1.5"/>')
    # ciliary body
    A(f'<path d="M186,298 L270,326 Q258,333 272,339 Q258,346 270,353 Q258,360 268,367 L184,425 Z" fill="{CILIARY}" stroke="#7e4536" stroke-width="1.2" stroke-linejoin="round"/>')
    A('<path d="M186,302 L214,316 L196,405 L184,420 Z" fill="#9b5747" opacity="0.65"/>')
    for (ax, ay, bx, by) in ((268, 344, 380, 375), (266, 352, 371, 392), (265, 362, 364, 408)):
        A(f'<line x1="{ax}" y1="{ay}" x2="{bx}" y2="{by}" stroke="#8a8f99" stroke-width="1.1"/>')
    # iris
    A(f'<path d="M190,292 C260,272 380,278 472,281 Q478,286 474,292 C380,297 270,306 196,314 Z" fill="{IRIS}" stroke="#5c4330" stroke-width="1.2"/>')
    A('<path d="M200,311 C270,303 380,295 472,291" stroke="#3b2a1e" stroke-width="3" fill="none"/>')
    # flow
    A(f'<path d="M276,334 C330,326 420,316 466,302 C500,290 512,252 482,222 C410,166 280,192 204,268" stroke="{BLUE}" stroke-width="3.2" fill="none" marker-end="url(#flow)"/>')
    A(f'<path d="M184,268 L172,268" stroke="{BLUE}" stroke-width="3" fill="none" marker-end="url(#flow)"/>')
    A('<path d="M206,304 C202,340 196,372 190,404" stroke="#4f9bd1" stroke-width="2.4" stroke-dasharray="6 4" fill="none" marker-end="url(#flow2)"/>')
    for n, (x, y) in enumerate(((300, 352), (522, 262), (226, 230)), 1):
        A(f'<circle cx="{x}" cy="{y}" r="12" fill="{BLUE}"/><text x="{x}" y="{y+5.5}" text-anchor="middle" font-size="15" font-weight="700" fill="#fff">{n}</text>')
    s.add('<g clip-path="url(#cut)"><g transform="translate(90,0)">' + '\n'.join(g) + '</g></g>')
    s.add('<line x1="0" y1="470" x2="730" y2="470" stroke="#d8d2c4" stroke-width="1"/>')
    X = 90
    s.label(None, None, X + 470, 30, 'קרנית', 'Cornea', 'm')
    s.add(f'<line x1="{X+470}" y1="36" x2="{X+470}" y2="60" stroke="{LINE}" stroke-width="1.2"/>')
    s.label(X + 183, 270, 165, 110, 'רשת טרבקולרית', 'Trabecular meshwork', size=18)
    s.label(X + 160, 268, 165, 180, 'תעלת שלם', "Schlemm's canal", size=18)
    s.label(X + 120, 360, 165, 300, 'גוף העטרה', 'Ciliary body', size=18)
    s.label(X + 120, 440, 165, 430, 'סקלרה', 'Sclera', size=18)
    s.label(X + 192, 289, X + 110, 496, 'הזווית', None, 'm', size=17)
    s.label(X + 380, 284, X + 380, 226, 'קשתית', 'Iris', 'm', size=18)
    s.heb(X + 470, 160, 'לשכה קדמית', 'm', 19, SUB, 600)
    s.en(X + 470, 178, 'Anterior chamber', 'm', 14)
    s.heb(X + 560, 420, 'עדשה', 'm', 19, SUB, 600)
    s.en(X + 560, 438, 'Lens', 'm', 14)
    s.label(X + 425, 310, X + 230, 496, 'לשכה אחורית', None, 'm', size=17)
    s.label(X + 330, 380, X + 360, 496, 'זונולות', None, 'm', size=17)
    s.save(os.path.join(OUT, 'aqueous-angle.svg'), 'זרימת נוזל הלשכה והזווית')


# ---------------------------------------------------------------- retina layers
def retina():
    s = Svg(700, 520)
    x0, x1 = 232, 500
    layers = [(50, 80, '#f4e7c4'), (80, 125, '#f3ece0'), (125, 150, '#efe6d6'), (150, 205, '#f3ece0'), (205, 225, '#efe6d6'),
              (225, 262, '#f3ece0'), (262, 350, '#eef0f5'), (350, 378, '#8f6247'), (378, 382, '#5e4030'), (382, 452, '#ecc0b2'), (452, 490, SCLERA)]
    for t, b, f in layers:
        s.add(f'<rect x="{x0}" y="{t}" width="{x1-x0}" height="{b-t}" fill="{f}"/>')
    s.add(f'<rect x="{x0}" y="20" width="{x1-x0}" height="30" fill="{VITREOUS}"/>')
    # choroid vessels
    for (vx, vy, vr, c) in ((262, 412, 13, '#c0392b'), (318, 428, 9, '#7d3c98'), (362, 405, 14, '#c0392b'), (418, 430, 10, '#7d3c98'), (462, 410, 12, '#c0392b'), (290, 440, 6, '#c0392b'), (440, 444, 6, '#c0392b')):
        s.add(f'<circle cx="{vx}" cy="{vy}" r="{vr}" fill="{c}" opacity="0.85"/>')
    # RPE cells + pigment
    for i in range(9):
        xx = x0 + 1 + i * 29.7
        s.add(f'<rect x="{xx:.1f}" y="352" width="28" height="24" rx="3" fill="#a06e4f" stroke="#5e4030" stroke-width="0.8"/><circle cx="{xx+14:.1f}" cy="368" r="3.2" fill="#3b2418"/>')
    # photoreceptors
    xs = [x0 + 12 + i * 17 for i in range(16)]
    for i, xx in enumerate(xs):
        s.add(f'<circle cx="{xx}" cy="243" r="5" fill="#7a6aa8"/>')
        if i % 4 == 1:
            s.add(f'<path d="M{xx-7},262 L{xx+7},262 L{xx+2.5},330 L{xx-2.5},330 Z" fill="#5f9ec4" stroke="#356f92" stroke-width="0.8"/><line x1="{xx}" y1="248" x2="{xx}" y2="262" stroke="#356f92" stroke-width="1.5"/>')
        else:
            s.add(f'<rect x="{xx-3.5}" y="262" width="7" height="86" rx="3" fill="#a597cf" stroke="#6c5d9c" stroke-width="0.8"/><line x1="{xx}" y1="248" x2="{xx}" y2="262" stroke="#6c5d9c" stroke-width="1.5"/>')
    # bipolar and ganglion
    bx = [x0 + 20 + i * 33 for i in range(8)]
    gx = [x0 + 30 + i * 52 for i in range(5)]
    for i, b in enumerate(bx):
        for p in xs:
            if abs(p - b) < 18:
                s.add(f'<line x1="{b}" y1="188" x2="{p}" y2="238" stroke="#9b8f7a" stroke-width="1.1"/>')
        g = min(gx, key=lambda q: abs(q - b))
        s.add(f'<line x1="{b}" y1="166" x2="{g}" y2="112" stroke="#9b8f7a" stroke-width="1.1"/>')
        s.add(f'<ellipse cx="{b}" cy="177" rx="7" ry="11" fill="#d9a867" stroke="#9a6d32" stroke-width="0.9"/>')
    for i, g in enumerate(gx):
        yy = 58 + i * 4.5
        s.add(f'<path d="M{g},94 L{g},{yy} L{x0},{yy}" fill="none" stroke="#c99a2e" stroke-width="2"/>')
        s.add(f'<circle cx="{g}" cy="103" r="9.5" fill="#e0b54c" stroke="#9a7a22" stroke-width="1"/>')
    s.add(f'<line x1="{x0}" y1="50" x2="{x1}" y2="50" stroke="#9a9488" stroke-width="1.4"/>')
    s.add(f'<rect x="{x0}" y="20" width="{x1-x0}" height="470" fill="none" stroke="#9a9488" stroke-width="1.2"/>')
    s.heb((x0 + x1) / 2, 41, 'זגוגית', 'm', 15, SUB)
    # light + signal arrows
    s.arrow_marker('lt', '#d4a017', 7)
    s.arrow_marker('sg', '#7b4fa8', 7)
    s.add(f'<path d="M214,40 L214,320" stroke="#e8b923" stroke-width="7" fill="none" marker-end="url(#lt)"/>')
    s.heb(214, 30, 'האור', 'm', 15, '#a07800', 700)
    sx = xs[13]
    s.add(f'<path d="M{sx+7},300 L{sx+7},256 M{bx[7]+9},196 L{bx[7]+9},150 M{gx[4]+12},120 L{gx[4]+12},62" stroke="#7b4fa8" stroke-width="2.6" fill="none" marker-end="url(#sg)"/>')
    s.heb(gx[4] + 12, 44, 'האות', 'm', 14, '#7b4fa8', 700)
    # supply brackets
    def bracket(t, b, l1, l2, col):
        s.add(f'<path d="M196,{t+2} L190,{t+2} L190,{b-2} L196,{b-2}" fill="none" stroke="{col}" stroke-width="2"/>')
        m = (t + b) / 2
        s.heb(182, m - 4, l1, 'r', 15, col, 600)
        s.heb(182, m + 15, l2, 'r', 15, col, 600)
    bracket(50, 225, 'שכבות פנימיות:', 'עורק הרשתית המרכזי', '#b03a2e')
    bracket(225, 378, 'שכבות חיצוניות:', 'מהכורואיד', '#7d3c98')
    s.add(f'<line x1="70" y1="350" x2="{x1+6}" y2="350" stroke="#d62828" stroke-width="2.2" stroke-dasharray="7 5"/>')
    s.heb(182, 408, 'היפרדות רשתית:', 'r', 15, '#d62828', 700)
    s.heb(182, 427, 'נוזל נאסף בין', 'r', 15, '#d62828')
    s.heb(182, 446, 'קולטני האור ל־RPE', 'r', 15, '#d62828')
    # layer labels
    R = [(65, 64, 'סיבי העצב (NFL)', 'הולכים לדיסקה'), (103, 118, 'תאי גנגליון', 'האקסונים = עצב הראייה'), (177, 186, 'תאים ביפולריים', None),
         (300, 270, 'קולטני אור', 'מקלות וקונוסים'), (364, 344, 'אפיתל פיגמנט (RPE)', None), (420, 410, 'כורואיד (Choroid)', 'כלי דם'), (471, 478, 'סקלרה', None)]
    for my, ly, he, fact in R:
        s.add(f'<line x1="{x1}" y1="{my}" x2="{x1+18}" y2="{ly-6}" stroke="{LINE}" stroke-width="1.2"/>')
        s.heb(x1 + 24, ly, he, 'l', 18, INK, 600)
        if fact:
            s.heb(x1 + 24, ly + 19, fact, 'l', 14, SUB)
    s.save(os.path.join(OUT, 'retina-layers.svg'), 'שכבות הרשתית')


if __name__ == '__main__':
    globe(); cornea(); angle(); retina()
