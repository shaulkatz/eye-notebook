import math, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from svglib import *

OUT = sys.argv[1]
SCLERA = '#f3efe6'; SCLERA_S = '#8d8676'; CORNEA = '#cfe8f1'; CORNEA_S = '#4f8aa0'
LENS = '#e6edf8'; LENS_S = '#7586aa'; BLUE = '#2a78b5'
CN3, CN4, CN6 = '#2f6fb0', '#2e8b57', '#d0731a'
FBLUE, FRED = '#2f7fd0', '#d2453a'


def save(s, name, title):
    s.save(os.path.join(OUT, name + '.svg'), title)


# ---------------------------------------------------------------- muscles (H test)
def muscles():
    s = Svg(640, 470)
    cx, cy = 320, 225
    s.add(f'<path d="M210,{cy} Q320,{cy-92} 430,{cy} Q320,{cy+92} 210,{cy} Z" fill="#fbfaf6" stroke="#6d6458" stroke-width="2"/>')
    s.add(f'<circle cx="{cx}" cy="{cy}" r="38" fill="#7f9fb6" stroke="#4d6b80" stroke-width="1.5"/><circle cx="{cx}" cy="{cy}" r="14" fill="#1d1d1d"/>')
    M = [  # angle, color, en, he, nerve, label pos, anchor
        (180, CN6, 'Lateral rectus', 'ישר לטרלי', 'עצב 6', (150, 222), 'r'),
        (0, CN3, 'Medial rectus', 'ישר מדיאלי', 'עצב 3', (490, 222), 'l'),
        (225, CN3, 'Superior rectus', 'ישר עליון', 'עצב 3', (190, 52), 'm'),
        (315, CN3, 'Inferior oblique', 'אלכסוני תחתון', 'עצב 3', (450, 52), 'm'),
        (135, CN3, 'Inferior rectus', 'ישר תחתון', 'עצב 3', (190, 386), 'm'),
        (45, CN4, 'Superior oblique', 'אלכסוני עליון', 'עצב 4', (450, 386), 'm'),
    ]
    for a, col, en, he, nv, (tx, ty), anc in M:
        mid = 'm' + col[1:]
        if mid not in ''.join(s.defs):
            s.arrow_marker(mid, col, 6)
        r0, r1 = 46, 150
        ra = math.radians(a)
        x0, y0 = cx + r0 * math.cos(ra), cy + r0 * math.sin(ra)
        x1, y1 = cx + r1 * math.cos(ra), cy + r1 * math.sin(ra)
        s.add(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{col}" stroke-width="5" marker-end="url(#{mid})"/>')
        s.en(tx, ty, en, anc, 17, col, 700)
        s.heb(tx, ty + 21, he + ' · ' + nv, {'r': 'r', 'l': 'l', 'm': 'm'}[anc], 16, INK)
    s.heb(60, 300, 'רקתי', 'm', 15, SUB, 600)
    s.en(60, 318, 'Temporal', 'm', 13)
    s.heb(580, 300, 'אפי', 'm', 15, SUB, 600)
    s.en(580, 318, 'Nasal', 'm', 13)
    # legend
    lx = 470
    for col, t in ((CN3, 'עצב 3'), (CN4, 'עצב 4'), (CN6, 'עצב 6')):
        s.add(f'<rect x="{lx}" y="447" width="16" height="10" rx="2" fill="{col}"/>')
        s.heb(lx - 6, 457, t, 'r', 15, INK)
        lx -= 110
    s.heb(320, 20, 'עין ימין, מבט מול המטופל', 'm', 14, SUB)
    save(s, 'eom-actions', 'השרירים החוץ־עיניים ובדיקת שמונת כיווני המבט')


# ---------------------------------------------------------------- visual pathway
def half(cx, cy, r, side):
    # side 'L' or 'R' half-disc path
    if side == 'L':
        return f'M{cx},{cy-r} A{r},{r} 0 0 0 {cx},{cy+r} Z'
    return f'M{cx},{cy-r} A{r},{r} 0 0 1 {cx},{cy+r} Z'


def quad_ul(cx, cy, r):
    return f'M{cx},{cy} L{cx},{cy-r} A{r},{r} 0 0 0 {cx-r},{cy} Z'


def pathway():
    s = Svg(720, 620)
    # small field circles above eyes
    for ex in (120, 260):
        s.add(f'<path d="{half(ex, 40, 20, "L")}" fill="{FBLUE}" opacity="0.8"/><path d="{half(ex, 40, 20, "R")}" fill="{FRED}" opacity="0.8"/><circle cx="{ex}" cy="40" r="20" fill="none" stroke="#555" stroke-width="1"/>')
    s.heb(190, 20, 'שדה הראייה', 'm', 13, SUB)
    # eyes
    for ex in (120, 260):
        s.add(f'<circle cx="{ex}" cy="110" r="32" fill="#fbfaf6" stroke="#6d6458" stroke-width="1.6"/>')
        s.add(f'<path d="M{ex-30},120 A32,32 0 0 0 {ex},142" fill="none" stroke="{FRED}" stroke-width="5"/>')
        s.add(f'<path d="M{ex},142 A32,32 0 0 0 {ex+30},120" fill="none" stroke="{FBLUE}" stroke-width="5"/>')
        s.add(f'<ellipse cx="{ex}" cy="80" rx="13" ry="5" fill="#7f9fb6"/>')
    s.heb(52, 115, 'עין שמאל', 'm', 13, SUB)
    s.heb(330, 115, 'עין ימין', 'm', 13, SUB)
    F = [  # color, path
        (FRED, 'M112,141 C112,190 176,212 183,240 C186,262 150,300 128,330'),
        (FBLUE, 'M128,141 C130,185 180,212 190,240 C200,262 236,300 252,330'),
        (FRED, 'M252,141 C250,185 200,212 190,240 C180,262 144,300 132,330'),
        (FBLUE, 'M268,141 C268,190 204,212 197,240 C194,262 230,300 248,330'),
        (FRED, 'M130,330 C126,400 116,470 112,545'),
        (FRED, 'M130,332 C66,352 62,440 104,545'),
        (FBLUE, 'M250,330 C254,400 264,470 268,545'),
        (FBLUE, 'M250,332 C314,352 318,440 276,545'),
    ]
    for i, (col, d) in enumerate(F):
        dash = ' stroke-dasharray="6 4"' if i in (5, 7) else ''
        s.add(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="3.4" stroke-linecap="round"{dash}/>')
    for x in (130, 250):
        s.add(f'<ellipse cx="{x}" cy="331" rx="12" ry="8" fill="#d9c8a5" stroke="#7a6a4a" stroke-width="1.2"/>')
    s.add('<path d="M70,548 Q110,600 180,590 L180,548 Z" fill="#e9dccf" stroke="#8d7f6c" stroke-width="1.2"/>')
    s.add('<path d="M310,548 Q270,600 200,590 L200,548 Z" fill="#e9dccf" stroke="#8d7f6c" stroke-width="1.2"/>')
    # structure labels
    sm = 14
    s.heb(100, 238, 'עצב הראייה', 'r', sm, INK, 600)
    s.heb(232, 245, 'כיאזמה', 'l', sm, INK, 600)
    s.heb(118, 290, 'טרקטוס', 'r', sm, INK, 600)
    s.heb(112, 334, 'LGN', 'r', sm, INK, 600)
    s.heb(52, 420, 'לולאת', 'r', sm, INK, 600)
    s.heb(52, 437, 'מאייר', 'r', sm, INK, 600)
    s.heb(170, 455, 'קרינה ראייתית', 'm', sm, INK, 600)
    s.heb(190, 612, 'קליפת הראייה העורפית', 'm', sm, INK, 600)
    # lesion markers
    L = [(1, 122, 190), (2, 190, 240), (3, 232, 292), (4, 314, 430), (5, 272, 568)]
    for n, x, y in L:
        s.add(f'<line x1="{x-16}" y1="{y-8}" x2="{x+16}" y2="{y+8}" stroke="#111" stroke-width="3"/>')
    for n, x, y in L:
        ox = 20 if n != 2 else 0
        oy = -20 if n == 2 else 0
        s.add(f'<circle cx="{x+ox}" cy="{y+oy}" r="11" fill="#111"/><text x="{x+ox}" y="{y+oy+5}" text-anchor="middle" font-size="14" font-weight="700" fill="#fff">{n}</text>')
    # field defect table
    s.heb(420, 40, 'שמאל', 'm', 13, SUB)
    s.heb(475, 40, 'ימין', 'm', 13, SUB)
    rows = [
        ('עצב הראייה השמאלי', 'עיוורון בעין שמאל', None),
        ('הכיאזמה', 'חסר בשני השדות הרקתיים', '(אדנומה של ההיפופיזה)'),
        ('הטרקטוס הימני', 'חסר הומונימי שמאלי', None),
        ('לולאת מאייר הימנית', 'רבע עליון שמאלי', '(אונה טמפורלית)'),
        ('קליפה עורפית ימנית', 'חסר הומונימי שמאלי', 'עם חיסכון במקולה'),
    ]
    for i, (t1, t2, t3) in enumerate(rows):
        y = 90 + i * 108
        n = i + 1
        for j, ex in enumerate((420, 475)):
            s.add(f'<circle cx="{ex}" cy="{y}" r="22" fill="#fff" stroke="#555" stroke-width="1.2"/>')
            black = '#2b2b2b'
            if n == 1 and j == 0:
                s.add(f'<circle cx="{ex}" cy="{y}" r="22" fill="{black}"/>')
            if n == 2:
                s.add(f'<path d="{half(ex, y, 22, "L" if j == 0 else "R")}" fill="{black}"/>')
            if n in (3, 5):
                s.add(f'<path d="{half(ex, y, 22, "L")}" fill="{black}"/>')
            if n == 5:
                s.add(f'<circle cx="{ex}" cy="{y}" r="7" fill="#fff"/>')
            if n == 4:
                s.add(f'<path d="{quad_ul(ex, y, 22)}" fill="{black}"/>')
            s.add(f'<line x1="{ex}" y1="{y-22}" x2="{ex}" y2="{y+22}" stroke="#999" stroke-width="0.8"/>')
        s.add(f'<circle cx="{700}" cy="{y-26}" r="10" fill="#111"/><text x="700" y="{y-21}" text-anchor="middle" font-size="13" font-weight="700" fill="#fff">{n}</text>')
        s.heb(684, y - 20, t1, 'r', 16, INK, 700)
        s.heb(700, y + 2, t2, 'r', 15, INK)
        if t3:
            s.heb(700, y + 22, t3, 'r', 14, SUB)
    s.add('<line x1="380" y1="20" x2="380" y2="600" stroke="#e2ddd2" stroke-width="1"/>')
    s.heb(190, 612, 'המוח במבט מלמעלה', 'm', 13, SUB)
    save(s, 'visual-pathway', 'מסלול הראייה והחסרים בשדה לפי מקום הנגע')


# ---------------------------------------------------------------- optic disc
def disc():
    s = Svg(640, 350)
    s.defs.append('<radialGradient id="fund" cx="50%" cy="50%" r="70%"><stop offset="0" stop-color="#d9764a"/><stop offset="1" stop-color="#a8452a"/></radialGradient>')
    s.arrow_marker('dm', '#1d2b2a', 6)
    for cx, crx, cry, title in ((170, 24, 27, 'תקין: C/D ≈ 0.3'), (470, 56, 72, 'גלאוקומה: C/D ≈ 0.8')):
        s.add(f'<rect x="{cx-140}" y="15" width="280" height="260" rx="16" fill="url(#fund)"/>')
        s.add(f'<ellipse cx="{cx}" cy="140" rx="80" ry="88" fill="#f1b48e" stroke="#e7a079" stroke-width="2"/>')
        s.add(f'<ellipse cx="{cx}" cy="140" rx="{crx}" ry="{cry}" fill="#fbe9c4"/>')
        vx = cx + crx * 0.55  # vessels leave on the nasal side of the cup
        for sg in (-1, 1):
            for dx, col, w in ((-5, '#b3261e', 3.2), (5, '#7b1f1f', 4)):
                x0 = vx + dx
                y1 = 140 + sg * cry * 0.85
                s.add(f'<path d="M{x0:.1f},{140+sg*3} L{x0:.1f},{y1:.1f} Q{x0+2:.1f},{140+sg*(cry+4):.1f} {x0+9:.1f},{140+sg*(cry+10):.1f} '
                      f'L{x0+12:.1f},{140+sg*84} Q{x0+16:.1f},{140+sg*104} {x0+30+dx:.1f},{140+sg*118}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')
        s.add(f'<line x1="{cx}" y1="{140-cry}" x2="{cx}" y2="{140+cry}" stroke="#1d2b2a" stroke-width="1.6" marker-start="url(#dm)" marker-end="url(#dm)"/>')
        s.en(cx - 8, 145, 'Cup', 'r', 14, '#1d2b2a', 700)
        s.add(f'<line x1="{cx-140+18}" y1="{140-88}" x2="{cx-140+18}" y2="{140+88}" stroke="#fff" stroke-width="2" marker-start="url(#dm)" marker-end="url(#dm)"/>')
        s.en(cx - 140 + 26, 268, 'Disc', 'l', 14, '#fff', 700)
        s.heb(cx - 128, 32, 'רקתי', 'm', 12, '#fff')
        s.heb(cx + 122, 32, 'אפי', 'm', 12, '#fff')
        s.heb(cx, 300, title, 'm', 19, INK, 700)
    s.heb(320, 330, 'בגלאוקומה השקע גדל בעיקר למעלה ולמטה, וכלי הדם נדחקים לצד האפי', 'm', 14, SUB)
    s.add('<line x1="120" y1="100" x2="112" y2="62" stroke="#fff" stroke-width="1.4"/>')
    s.heb(112, 56, 'טבעת הסיבים (Rim)', 'm', 13, '#fff', 700)
    save(s, 'optic-disc-cd', 'יחס Cup/Disc תקין ובגלאוקומה')


# ---------------------------------------------------------------- refraction
def eye_outline(s, xc, yc, rx, ry=50):
    s.add(f'<ellipse cx="{xc+rx}" cy="{yc}" rx="{rx}" ry="{ry}" fill="#fbfaf6" stroke="#6d6458" stroke-width="1.6"/>')
    s.add(f'<path d="M{xc+3},{yc-22} Q{xc-10},{yc} {xc+3},{yc+22}" fill="{CORNEA}" stroke="{CORNEA_S}" stroke-width="1.4"/>')
    # retina arc (back half)
    s.add(f'<path d="M{xc+rx},{yc-ry} A{rx},{ry} 0 0 1 {xc+rx},{yc+ry}" fill="none" stroke="#e7a64c" stroke-width="4"/>')


def rays(s, x0, xc, yc, fx, retx, mode, lens=None, k=1.0):
    col = '#d49a00'
    for o in (-22, 0, 22):
        if lens:
            lx = lens
            s.add(f'<line x1="{x0}" y1="{yc+o}" x2="{lx}" y2="{yc+o}" stroke="{col}" stroke-width="2"/>')
            s.add(f'<line x1="{lx}" y1="{yc+o}" x2="{xc}" y2="{yc+o*k}" stroke="{col}" stroke-width="2"/>')
            s.add(f'<line x1="{xc}" y1="{yc+o*k}" x2="{retx}" y2="{yc}" stroke="{col}" stroke-width="2"/>')
            continue
        s.add(f'<line x1="{x0}" y1="{yc+o}" x2="{xc}" y2="{yc+o}" stroke="{col}" stroke-width="2"/>')
        if mode == 'myo':
            ey = yc - o * (retx - fx) / (fx - xc)
            s.add(f'<polyline points="{xc},{yc+o} {fx},{yc} {retx},{ey:.1f}" fill="none" stroke="{col}" stroke-width="2"/>')
        elif mode == 'hyp':
            ey = yc + o * (fx - retx) / (fx - xc)
            s.add(f'<line x1="{xc}" y1="{yc+o}" x2="{retx}" y2="{ey:.1f}" stroke="{col}" stroke-width="2"/>')
            s.add(f'<line x1="{retx}" y1="{ey:.1f}" x2="{fx}" y2="{yc}" stroke="{col}" stroke-width="1.6" stroke-dasharray="4 4"/>')
        else:
            s.add(f'<line x1="{xc}" y1="{yc+o}" x2="{fx}" y2="{yc}" stroke="{col}" stroke-width="2"/>')
    s.add(f'<circle cx="{fx}" cy="{yc}" r="4.5" fill="#c0392b"/>')


def minus_lens(s, lx, yc):
    s.add(f'<path d="M{lx-10},{yc-42} L{lx+10},{yc-42} Q{lx+2},{yc} {lx+10},{yc+42} L{lx-10},{yc+42} Q{lx-2},{yc} {lx-10},{yc-42} Z" fill="#dbe9f7" stroke="#4a6fa5" stroke-width="1.4"/>')


def plus_lens(s, lx, yc):
    s.add(f'<ellipse cx="{lx}" cy="{yc}" rx="9" ry="42" fill="#dbe9f7" stroke="#4a6fa5" stroke-width="1.4"/>')


def refraction():
    s = Svg(660, 600)
    rows = [(105, 'אמטרופיה: ראייה תקינה'), (300, 'מיופיה: קוצר ראייה'), (495, 'היפרופיה: רוחק ראייה')]
    for yc, t in rows:
        s.heb(640, yc - 84, t, 'r', 19, INK, 700)
    s.add('<line x1="20" y1="190" x2="640" y2="190" stroke="#e2ddd2"/><line x1="20" y1="385" x2="640" y2="385" stroke="#e2ddd2"/>')
    # emmetropia
    x0 = 190; xc = x0 + 120; yc = 105
    eye_outline(s, xc, yc, 55)
    rays(s, x0, xc, yc, xc + 110, xc + 110, 'emm')
    s.heb(xc + 40, yc + 72, 'המוקד נופל בדיוק על הרשתית', 'm', 14, SUB)
    # myopia
    for corrected, x0 in ((False, 350), (True, 30)):
        yc = 300; xc = x0 + 120; rx = 68
        eye_outline(s, xc, yc, rx)
        if corrected:
            minus_lens(s, x0 + 55, yc)
            rays(s, x0, xc, yc, xc + 2 * rx, xc + 2 * rx, 'c', lens=x0 + 55, k=1.35)
            s.heb(xc + 40, yc + 72, 'עדשת מינוס מפזרת את האור', 'm', 14, SUB)
            s.heb(xc + 40, yc - 52 - 6, 'עם משקפיים', 'm', 14, BLUE, 700)
        else:
            rays(s, x0, xc, yc, xc + 96, xc + 2 * rx - 2, 'myo')
            s.heb(xc + 40, yc + 72, 'העין ארוכה: המוקד לפני הרשתית', 'm', 14, SUB)
            s.heb(xc + 40, yc - 58, 'בלי תיקון', 'm', 14, SUB, 700)
    for corrected, x0 in ((False, 350), (True, 30)):
        yc = 495; xc = x0 + 120; rx = 44
        eye_outline(s, xc, yc, rx, 46)
        if corrected:
            plus_lens(s, x0 + 55, yc)
            rays(s, x0, xc, yc, xc + 2 * rx, xc + 2 * rx, 'c', lens=x0 + 55, k=0.7)
            s.heb(xc + 50, yc + 70, 'עדשת פלוס מרכזת את האור', 'm', 14, SUB)
            s.heb(xc + 50, yc - 58, 'עם משקפיים', 'm', 14, BLUE, 700)
        else:
            rays(s, x0, xc, yc, xc + 128, xc + 2 * rx, 'hyp')
            s.heb(xc + 50, yc + 70, 'העין קצרה: המוקד מאחורי הרשתית', 'm', 14, SUB)
            s.heb(xc + 50, yc - 58, 'בלי תיקון', 'm', 14, SUB, 700)
    save(s, 'refraction', 'מיופיה והיפרופיה ותיקונן')


# ---------------------------------------------------------------- accommodation
def accommodation():
    s = Svg(640, 350)
    s.arrow_marker('acc', '#7e4536', 6)
    for cx, near in ((470, False), (160, True)):
        cy = 180
        d = 22 if near else 0
        rx, ry = (30, 56) if near else (17, 64)
        for sg in (-1, 1):
            by = cy + sg * (118 - d)
            s.add(f'<ellipse cx="{cx}" cy="{by}" rx="26" ry="15" fill="#b8705c" stroke="#7e4536" stroke-width="1.2"/>')
            for dx in (-9, 0, 9):
                ty = cy + sg * ry * math.sqrt(max(0, 1 - (dx / rx) ** 2))
                if near:
                    my = (by + ty) / 2
                    s.add(f'<path d="M{cx+dx/2},{by-sg*14} Q{cx+dx+8},{my} {cx+dx},{ty:.1f}" fill="none" stroke="#7c818c" stroke-width="1.4"/>')
                else:
                    s.add(f'<line x1="{cx+dx/2}" y1="{by-sg*14}" x2="{cx+dx}" y2="{ty:.1f}" stroke="#4d525c" stroke-width="1.6"/>')
            if near:
                s.add(f'<line x1="{cx}" y1="{cy+sg*(96+44)}" x2="{cx}" y2="{cy+sg*(96+20)}" stroke="#7e4536" stroke-width="2.4" marker-end="url(#acc)"/>')
        s.add(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{LENS}" stroke="{LENS_S}" stroke-width="1.6"/>')
    s.heb(470, 22, 'מבט לרחוק', 'm', 18, INK, 700)
    s.heb(160, 22, 'מבט לקרוב', 'm', 18, INK, 700)
    s.heb(615, 140, 'שריר רפוי', 'r', 15, INK)
    s.heb(615, 180, 'זונולות מתוחות', 'r', 15, INK)
    s.heb(615, 220, 'עדשה שטוחה', 'r', 15, INK)
    s.heb(305, 140, 'שריר מכווץ', 'r', 15, INK)
    s.heb(305, 180, 'זונולות רפויות', 'r', 15, INK)
    s.heb(305, 220, 'עדשה מתעגלת', 'r', 15, INK)
    s.heb(305, 240, 'ושוברת חזק יותר', 'r', 15, INK)
    s.add('<line x1="320" y1="40" x2="320" y2="320" stroke="#e2ddd2"/>')
    s.heb(615, 336, 'גוף העטרה (חום) · זונולות (קווים) · עדשה', 'r', 13, SUB)
    save(s, 'accommodation', 'מנגנון האקומודציה')


# ---------------------------------------------------------------- orbit walls
def orbit():
    s = Svg(720, 470)
    ax, ay = 378, 245
    corners = [(180, 60), (540, 60), (540, 420), (180, 420)]
    s.defs.append('<clipPath id="rim"><rect x="180" y="60" width="360" height="360" rx="80"/></clipPath>')
    s.defs.append(f'<radialGradient id="deep" cx="{(ax-180)/360:.3f}" cy="{(ay-60)/360:.3f}" r="0.62"><stop offset="0" stop-color="#3a3029" stop-opacity="0.55"/><stop offset="0.35" stop-color="#3a3029" stop-opacity="0.18"/><stop offset="1" stop-color="#3a3029" stop-opacity="0"/></radialGradient>')
    cols = ['#ead8ae', '#f1c2b8', '#cfe0c6', '#d5cfe8']
    g = []
    for i in range(4):
        a, b = corners[i], corners[(i + 1) % 4]
        g.append(f'<polygon points="{pts([a, b, (ax, ay)])}" fill="{cols[i]}" stroke="#fff" stroke-width="1.5"/>')
    g.append('<rect x="180" y="60" width="360" height="360" fill="url(#deep)"/>')
    s.add('<g clip-path="url(#rim)">' + ''.join(g) + '</g>')
    s.add('<rect x="180" y="60" width="360" height="360" rx="80" fill="none" stroke="#8d7f6c" stroke-width="5"/>')
    s.add(f'<path d="M352,226 C320,205 290,186 258,176" stroke="#2b2420" stroke-width="11" stroke-linecap="round" fill="none"/>')
    s.add(f'<path d="M352,266 C322,292 292,316 262,330" stroke="#2b2420" stroke-width="7" stroke-linecap="round" fill="none"/>')
    s.add(f'<circle cx="394" cy="222" r="13" fill="#2b2420"/>')
    # wall texts
    s.heb(360, 108, 'תקרה', 'm', 18, INK, 700)
    s.heb(360, 128, 'פרונטלית, כנף קטנה של ספנואיד', 'm', 13, SUB)
    s.heb(468, 236, 'קיר מדיאלי', 'm', 17, INK, 700)
    s.heb(468, 255, 'אתמואיד, דמע', 'm', 13, SUB)
    s.heb(468, 274, 'הדק ביותר', 'm', 14, '#c0392b', 700)
    s.heb(360, 372, 'רצפה', 'm', 18, INK, 700)
    s.heb(360, 391, 'מקסילה', 'm', 13, SUB)
    s.heb(360, 408, 'נשברת ב־Blowout', 'm', 14, '#c0392b', 700)
    s.heb(236, 238, 'קיר לטרלי', 'm', 16, INK, 700)
    s.heb(236, 256, 'זיגומטית', 'm', 13, SUB)
    s.heb(236, 274, 'החזק ביותר', 'm', 13, SUB)
    s.label(394, 222, 560, 150, 'תעלת הראייה', None, 'l', size=17)
    s.heb(560, 170, 'עצב 2 + העורק האופתלמי', 'l', 13, SUB)
    s.label(300, 195, 165, 150, 'הסדק העליון', None, 'r', size=17)
    s.heb(165, 170, 'עצבים 3, 4, 6 ו־V1', 'r', 13, SUB)
    s.label(300, 310, 165, 360, 'הסדק התחתון', None, 'r', size=17)
    s.heb(600, 330, 'צד אפי', 'm', 14, SUB)
    s.heb(110, 300, 'צד רקתי', 'm', 14, SUB)
    s.heb(360, 30, 'ארובה ימנית, מבט מלפנים', 'm', 14, SUB)
    save(s, 'orbit-walls', 'קירות הארובה והפתחים בקודקוד')


# ---------------------------------------------------------------- eyelid
def eyelid():
    s = Svg(760, 560)
    O = (620, 290); G = 190
    ox, oy = O
    def on(r, y, sgn=-1):
        return ox + sgn * math.sqrt(r * r - (y - oy) ** 2)
    def arc_y(r, y0, y1, n=40):
        return [(on(r, y0 + (y1 - y0) * i / n), y0 + (y1 - y0) * i / n) for i in range(n + 1)]
    dy = 30  # shift everything 30 down relative to the plan
    U = 235; Lm = 348  # lid margins
    # globe + cornea
    s.add(f'<circle cx="{ox}" cy="{oy}" r="{G}" fill="{SCLERA}" stroke="{SCLERA_S}" stroke-width="1.5"/>')
    ccx, cr = 525, 112
    s.add(f'<clipPath id="cc"><rect x="0" y="0" width="{ox-G+18}" height="560"/></clipPath>')
    s.add(f'<circle cx="{ccx}" cy="{oy}" r="{cr}" fill="{CORNEA}" stroke="{CORNEA_S}" stroke-width="1.4" clip-path="url(#cc)"/>')
    s.add(f'<path d="M{ox-G+12},{oy-60} Q{ox-G-4},{oy} {ox-G+12},{oy+60}" fill="none" stroke="#7f9fb6" stroke-width="7"/>')
    P = 202
    # bone: superior & inferior rim, roof
    s.add('<path d="M350,0 L760,0 L760,16 L460,22 L432,58 L396,72 L350,62 Z" fill="#e6dcc6" stroke="#9a8b6a" stroke-width="1.2"/>')
    s.add('<path d="M352,560 L352,520 L400,505 L440,520 L470,560 Z" fill="#e6dcc6" stroke="#9a8b6a" stroke-width="1.2"/>')
    # upper lid tissue
    upper_post = arc_y(P, 150, U)
    skinU = 'M380,%d C372,190 380,140 366,60' % U
    s.add(f'<path d="M380,{U} C372,190 380,140 366,60 L396,72 C420,96 434,118 440,140 L {upper_post[0][0]:.1f},150 ' + ' '.join(f'L{x:.1f},{y:.1f}' for x, y in upper_post) + ' Z" fill="#f6e2d4"/>')
    # fat
    s.add('<path d="M412,72 C455,62 505,62 522,72 C488,84 462,104 444,128 C434,104 424,88 412,72 Z" fill="#f3d97a" stroke="#c9a93a" stroke-width="1"/>')
    # levator
    s.add('<path d="M760,26 L760,56 C680,58 600,64 528,74 L522,64 C600,50 680,36 760,26 Z" fill="#c8625a" stroke="#8f3b35" stroke-width="1"/>')
    s.add('<path d="M526,68 C480,78 450,110 437,190" fill="none" stroke="#efe9dc" stroke-width="5"/><path d="M526,68 C480,78 450,110 437,190" fill="none" stroke="#a99d84" stroke-width="1" stroke-dasharray="3 3"/>')
    # muller
    s.add('<path d="M530,76 C500,92 478,122 468,152" fill="none" stroke="#e39b92" stroke-width="7" stroke-linecap="round"/>')
    # tarsus upper
    ta = arc_y(P + 1, 152, U - 1); tb = arc_y(P + 19, U - 1, 152)
    s.add(f'<polygon points="{pts(ta + tb)}" fill="#e9e0cc" stroke="#a99a78" stroke-width="1.2"/>')
    mg = arc_y(P + 10, 160, U - 2)
    s.add(f'<polyline points="{pts(mg)}" fill="none" stroke="#e8b93a" stroke-width="4.5"/>')
    for x, y in mg[4::7]:
        s.add(f'<circle cx="{x-3:.1f}" cy="{y:.1f}" r="3.2" fill="#f0cc5c"/>')
    # orbicularis upper
    s.add(f'<path d="M384,{U-4} C377,190 385,140 372,64 L384,68 C397,140 389,190 396,{U-4} Z" fill="#c8625a" opacity="0.85"/>')
    # septum
    s.add('<path d="M414,70 C428,92 436,112 440,134" fill="none" stroke="#5a6662" stroke-width="1.8" stroke-dasharray="5 3"/>')
    # skin
    s.add(f'<path d="{skinU}" fill="none" stroke="#b9876b" stroke-width="3"/>')
    # lashes
    for i, x in enumerate((382, 388, 394)):
        s.add(f'<path d="M{x},{U} q-16,{10+i*2} -30,{2+i*3}" fill="none" stroke="#3b2a1e" stroke-width="1.8"/>')
    # conjunctiva upper
    fy = 118
    pal = arc_y(P, U, fy); bul = arc_y(G + 1, fy, U - 15)
    s.add(f'<polyline points="{pts(pal + bul)}" fill="none" stroke="#e0607e" stroke-width="2.6"/>')
    # lower lid
    lower_post = arc_y(P, Lm, 440)
    s.add(f'<path d="M380,{Lm} C373,390 380,440 372,520 L400,505 L470,505 ' + ' '.join(f'L{x:.1f},{y:.1f}' for x, y in reversed(lower_post)) + ' Z" fill="#f6e2d4"/>')
    ta = arc_y(P + 1, Lm + 1, 392); tb = arc_y(P + 19, 392, Lm + 1)
    s.add(f'<polygon points="{pts(ta + tb)}" fill="#e9e0cc" stroke="#a99a78" stroke-width="1.2"/>')
    mg = arc_y(P + 10, Lm + 2, 386)
    s.add(f'<polyline points="{pts(mg)}" fill="none" stroke="#e8b93a" stroke-width="4"/>')
    s.add(f'<path d="M384,{Lm+4} C377,390 385,440 376,500 L388,498 C397,440 389,390 396,{Lm+4} Z" fill="#c8625a" opacity="0.85"/>')
    s.add(f'<path d="M380,{Lm} C373,390 380,440 372,520" fill="none" stroke="#b9876b" stroke-width="3"/>')
    for i, x in enumerate((382, 388, 394)):
        s.add(f'<path d="M{x},{Lm} q-16,{-8-i*2} -28,{-2-i*3}" fill="none" stroke="#3b2a1e" stroke-width="1.8"/>')
    fy2 = 450
    pal = arc_y(P, Lm, fy2); bul = arc_y(G + 1, fy2, Lm + 15)
    s.add(f'<polyline points="{pts(pal + bul)}" fill="none" stroke="#e0607e" stroke-width="2.6"/>')
    # labels left
    s.label(420, 84, 340, 40, 'מחיצה ארובתית', 'Orbital septum')
    s.label(388, 120, 340, 100, 'אורביקולריס', None)
    s.heb(340, 120, 'סוגר את העין · עצב 7', 'r', 14, SUB)
    s.label(376, 176, 340, 166, 'עור', None)
    s.label(426, 200, 340, 222, 'תרסוס', 'Tarsus')
    s.label(415, 226, 340, 282, 'בלוטות מייבומיאן', None)
    s.heb(340, 302, 'השכבה השומנית של הדמעות', 'r', 14, SUB)
    s.label(360, 244, 340, 346, 'ריסים', None)
    s.heb(340, 430, 'עפעף תחתון', 'r', 17, SUB, 700)
    # labels right
    s.label(700, 44, 596, 96, 'מרים העפעף', None, 'l', size=17)
    s.heb(596, 116, 'Levator · עצב 3', 'l', 14, SUB)
    s.label(500, 100, 596, 200, 'שריר מילר', None, 'l', size=17)
    s.heb(596, 220, 'Müller · סימפתטי', 'l', 14, SUB)
    s.label(on(P, 170), 170, 596, 262, 'לחמית', None, 'l', size=17)
    s.heb(596, 282, 'עוטפת עפעף וגלגל', 'l', 14, SUB)
    s.label(on(G + 1, fy + 2), fy + 2, 596, 156, 'פורניקס', None, 'l', size=17)
    s.label(418, 290, 470, 296, 'קרנית', None, 'l', size=17)
    s.heb(640, 420, 'גלגל העין', 'm', 16, SUB)
    save(s, 'eyelid-section', 'חתך אורכי של העפעפיים')


# ---------------------------------------------------------------- lacrimal
def lacrimal():
    s = Svg(660, 540)
    s.arrow_marker('tear', BLUE, 6)
    cy = 200
    s.add(f'<path d="M120,{cy} Q260,{cy-100} 400,{cy-4} Q260,{cy+92} 120,{cy} Z" fill="#fbfaf6" stroke="#6d6458" stroke-width="2"/>')
    s.add(f'<clipPath id="eyec"><path d="M120,{cy} Q260,{cy-100} 400,{cy-4} Q260,{cy+92} 120,{cy} Z"/></clipPath>')
    s.add(f'<g clip-path="url(#eyec)"><circle cx="262" cy="{cy}" r="52" fill="#7f9fb6" stroke="#4d6b80"/><circle cx="262" cy="{cy}" r="18" fill="#1d1d1d"/></g>')
    s.add(f'<path d="M140,{cy-40} Q260,{cy-125} 395,{cy-42}" fill="none" stroke="#c9b9a6" stroke-width="2"/>')
    s.add(f'<ellipse cx="394" cy="{cy-2}" rx="9" ry="7" fill="#e7a3a3"/>')
    # gland
    for (x, y, r) in ((168, 74, 22), (196, 64, 24), (224, 74, 20), (186, 92, 18), (214, 94, 17), (150, 92, 14)):
        s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f0c27a" stroke="#c4913b" stroke-width="1.2"/>')
    for x in (172, 192, 212):
        s.add(f'<line x1="{x}" y1="106" x2="{x+6}" y2="{cy-62}" stroke="#c4913b" stroke-width="1.5"/>')
    # sac + canaliculi + duct
    s.add('<path d="M452,245 C455,320 462,380 468,470 L494,470 C488,380 482,320 478,245 Z" fill="#cfe6f2" stroke="#4f8aa0" stroke-width="1.4"/>')
    s.add('<rect x="448" y="132" width="34" height="122" rx="15" fill="#cfe6f2" stroke="#4f8aa0" stroke-width="1.4"/>')
    s.add(f'<path d="M386,{cy-16} L386,{cy-28} L440,{cy-12} L452,{cy-10}" fill="none" stroke="#4f8aa0" stroke-width="4" stroke-linejoin="round"/>')
    s.add(f'<path d="M386,{cy+10} L386,{cy+22} L440,{cy-4} L452,{cy-8}" fill="none" stroke="#4f8aa0" stroke-width="4" stroke-linejoin="round"/>')
    for yy in (cy - 16, cy + 10):
        s.add(f'<circle cx="386" cy="{yy}" r="3.4" fill="#1d2b2a"/>')
    # nose: turbinate + floor
    s.add('<path d="M500,425 C540,402 610,406 650,420 C640,446 570,456 504,448 Z" fill="#f2c6b8" stroke="#b07a6a" stroke-width="1.2"/>')
    s.add('<line x1="430" y1="500" x2="660" y2="500" stroke="#9a8b6a" stroke-width="2"/>')
    s.add('<path d="M468,470 Q481,480 494,470" fill="none" stroke="#c0392b" stroke-width="3"/>')
    # tear flow arrows
    s.add(f'<path d="M210,{cy-58} C170,{cy-30} 160,{cy+10} 200,{cy+40} C270,{cy+70} 340,{cy+46} 378,{cy+14}" fill="none" stroke="{BLUE}" stroke-width="2.6" stroke-dasharray="7 4" marker-end="url(#tear)"/>')
    s.add(f'<path d="M465,268 L478,420" fill="none" stroke="{BLUE}" stroke-width="2.6" marker-end="url(#tear)"/>')
    s.heb(260, cy + 120, 'הדמעות זורמות אל הזווית הפנימית', 'm', 15, BLUE)
    s.heb(260, cy + 140, 'ונכנסות לפונקטום', 'm', 15, BLUE)
    # labels
    s.label(160, 62, 120, 40, 'בלוטת הדמע', None, 'r', size=17)
    s.heb(120, 60, 'עליון־חיצוני', 'r', 14, SUB)
    s.label(388, cy - 18, 515, 90, 'פונקטום', None, 'l', size=17)
    s.heb(515, 110, 'עליון ותחתון', 'l', 14, SUB)
    s.label(420, cy - 20, 515, 160, 'צינוריות', 'Canaliculi', 'l', size=17)
    s.label(482, 220, 515, 236, 'שק הדמעות', 'Lacrimal sac', 'l', size=17)
    s.label(484, 330, 515, 320, 'התעלה האף־דמעית', 'Nasolacrimal duct', 'l', size=16)
    s.label(590, 430, 590, 390, 'קונכייה תחתונה', None, 'm', size=15)
    s.label(481, 476, 440, 528, 'מסתם הסנר: חסימה מולדת בתינוקות', None, 'm', size=15)
    s.heb(20, 528, 'עין ימין, מבט מלפנים', 'l', 13, SUB)
    save(s, 'lacrimal-system', 'מערכת הדמע')


# ---------------------------------------------------------------- RAPD
def rapd():
    s = Svg(640, 450)
    def eye(cx, cy, pr):
        s.add(f'<path d="M{cx-52},{cy} Q{cx},{cy-40} {cx+52},{cy} Q{cx},{cy+40} {cx-52},{cy} Z" fill="#fbfaf6" stroke="#6d6458" stroke-width="1.6"/>')
        s.add(f'<circle cx="{cx}" cy="{cy}" r="20" fill="#7f9fb6" stroke="#4d6b80"/><circle cx="{cx}" cy="{cy}" r="{pr}" fill="#111"/>')
    def torch(cx, cy):
        s.add(f'<polygon points="{cx-8},{cy+68} {cx+8},{cy+68} {cx+26},{cy+16} {cx-26},{cy+16}" fill="#ffd54a" opacity="0.55"/>')
        s.add(f'<rect x="{cx-9}" y="{cy+66}" width="18" height="26" rx="3" fill="#555"/>')
    s.heb(100, 22, 'עין ימין', 'm', 15, INK, 700)
    s.heb(250, 22, 'עין שמאל (פגועה)', 'm', 15, '#c0392b', 700)
    rows = [(80, 6, 100, 'מאירים על העין הבריאה', 'שני האישונים מתכווצים'),
            (225, 11, 250, 'מעבירים מהר לעין הפגועה', 'שני האישונים מתרחבים: זה RAPD'),
            (370, 6, 100, 'חוזרים לעין הבריאה', 'שני האישונים שוב מתכווצים')]
    for i, (cy, pr, tx, t1, t2) in enumerate(rows):
        eye(100, cy, pr); eye(250, cy, pr)
        torch(tx, cy)
        s.heb(625, cy - 4, t1, 'r', 18, INK, 700)
        s.heb(625, cy + 20, t2, 'r', 16, '#c0392b' if i == 1 else INK)
        if i < 2:
            s.add(f'<line x1="20" y1="{cy+100}" x2="620" y2="{cy+100}" stroke="#e2ddd2"/>')
    s.heb(625, 274, 'האות מהעין הפגועה חלש, ולכן המוח "חושב"', 'r', 14, SUB)
    s.heb(625, 292, 'שהאור נחלש', 'r', 14, SUB)
    save(s, 'rapd-swinging', 'בדיקת הפנס המתנדנד ו-RAPD')


if __name__ == '__main__':
    for f in (muscles, pathway, disc, refraction, accommodation, orbit, eyelid, lacrimal, rapd):
        f()
