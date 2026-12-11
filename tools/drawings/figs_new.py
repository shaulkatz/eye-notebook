import math, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from svglib import *

OUT = sys.argv[1]
CORNEA = '#cfe8f1'; CORNEA_S = '#4f8aa0'; AQUEOUS = '#e8f5fa'
IRIS = '#8b6a49'; CILIARY = '#b8705c'; LENS = '#e6edf8'; LENS_S = '#7586aa'
SCLERA = '#f3efe6'; SCLERA_S = '#8d8676'
BLUE = '#2a78b5'; RED = '#c0392b'; GREEN = '#2e8b57'; ORANGE = '#d0731a'; PURPLE = '#7b4fa0'


def save(s, name, title):
    s.save(os.path.join(OUT, name + '.svg'), title)


# ---------------------------------------------------------------- open / closed angle
def angle_types():
    s = Svg(840, 430)
    s.arrow_marker('fl', BLUE, 7)
    panels = [(570, 'זווית פתוחה', 'הנוזל עובר דרך האישון ומתנקז בזווית', 'open'),
              (290, 'בלוק אישוני וזווית סגורה', 'הנוזל נלכד מאחורי הקשתית ודוחף אותה קדימה', 'closed'),
              (10, 'אחרי אירידוטומיה בלייזר', 'הנוזל עוקף את האישון, והקשתית חוזרת לאחור', 'pi')]
    for ox, title, sub, mode in panels:
        c = (ox + 135, 250)
        # sclera + cornea dome
        s.add(f'<path d="M{ox+8},330 L{ox+8},236 Q{ox+12},226 {ox+22},222 Q{ox+135},40 {ox+248},222 Q{ox+258},226 {ox+262},236 L{ox+262},330" fill="none" stroke="{SCLERA_S}" stroke-width="9" stroke-linejoin="round"/>')
        s.add(f'<path d="M{ox+22},222 Q{ox+135},40 {ox+248},222" fill="none" stroke="{CORNEA}" stroke-width="8"/>')
        s.add(f'<path d="M{ox+22},222 Q{ox+135},40 {ox+248},222" fill="none" stroke="{CORNEA_S}" stroke-width="1.2"/>')
        # aqueous
        s.add(f'<path d="M{ox+26},228 Q{ox+135},50 {ox+244},228 Z" fill="{AQUEOUS}"/>')
        # lens
        s.add(f'<ellipse cx="{ox+135}" cy="292" rx="72" ry="36" fill="{LENS}" stroke="{LENS_S}" stroke-width="1.4"/>')
        # ciliary bodies
        for sg in (-1, 1):
            bx = ox + 135 + sg * 120
            s.add(f'<polygon points="{bx},{246} {bx-sg*30},{262} {bx-sg*4},{292}" fill="{CILIARY}" stroke="#7e4536" stroke-width="1"/>')
        # trabecular meshwork marks
        for tx in (ox + 18, ox + 252):
            s.add(f'<rect x="{tx-5}" y="226" width="10" height="13" fill="#d9c7b6" stroke="#8d7a62" stroke-width="0.8"/>')
            for k in range(3):
                s.add(f'<line x1="{tx-5}" y1="{229+k*4}" x2="{tx+5}" y2="{229+k*4}" stroke="#8d7a62" stroke-width="0.6"/>')
        # iris
        if mode == 'closed':
            for sg in (-1, 1):
                r0 = ox + 135 + sg * 117; p = ox + 135 + sg * 26
                s.add(f'<path d="M{r0},{236} Q{ox+135+sg*80},{170} {p},{256}" fill="none" stroke="{IRIS}" stroke-width="9" stroke-linecap="round"/>')
            # trapped fluid behind iris
            for sg in (-1, 1):
                s.add(f'<path d="M{ox+135+sg*104},242 Q{ox+135+sg*78},196 {ox+135+sg*36},252 Z" fill="#9fd0ea" opacity="0.7"/>')
                s.add(f'<path d="M{ox+135+sg*96},270 Q{ox+135+sg*80},236 {ox+135+sg*62},228" stroke="{BLUE}" stroke-width="2.4" fill="none" marker-end="url(#fl)"/>')
            s.add(f'<g stroke="{RED}" stroke-width="4" stroke-linecap="round"><line x1="{ox+124}" y1="236" x2="{ox+146}" y2="258"/><line x1="{ox+146}" y1="236" x2="{ox+124}" y2="258"/></g>')
            s.label(ox + 18, 232, ox + 60, 140, 'הזווית חסומה', None, 'l', 15, color=RED)
        else:
            for sg in (-1, 1):
                r0 = ox + 135 + sg * 116; p = ox + 135 + sg * 26
                if mode == 'pi' and sg == -1:
                    s.add(f'<line x1="{r0}" y1="242" x2="{ox+135-78}" y2="246" stroke="{IRIS}" stroke-width="9" stroke-linecap="round"/>')
                    s.add(f'<line x1="{ox+135-64}" y1="247" x2="{p}" y2="253" stroke="{IRIS}" stroke-width="9" stroke-linecap="round"/>')
                else:
                    s.add(f'<line x1="{r0}" y1="242" x2="{p}" y2="253" stroke="{IRIS}" stroke-width="9" stroke-linecap="round"/>')
            if mode == 'open':
                s.add(f'<path d="M{ox+40},270 Q{ox+110},276 {ox+128},250 Q{ox+130},180 {ox+40},226" stroke="{BLUE}" stroke-width="2.6" fill="none" marker-end="url(#fl)"/>')
                s.add(f'<path d="M{ox+230},270 Q{ox+160},276 {ox+142},250 Q{ox+140},180 {ox+230},226" stroke="{BLUE}" stroke-width="2.6" fill="none" marker-end="url(#fl)"/>')
            else:
                s.add(f'<path d="M{ox+44},272 Q{ox+66},262 {ox+64},236 Q{ox+56},212 {ox+28},226" stroke="{BLUE}" stroke-width="2.6" fill="none" marker-end="url(#fl)"/>')
                s.label(ox + 71, 247, ox + 92, 150, 'חור קטן בקשתית', None, 'l', 15, color=BLUE)
        if mode == 'open':
            s.label(ox + 135, 98, ox + 200, 70, 'קרנית', None, 'l', 15)
            s.label(ox + 80, 248, ox + 120, 160, 'קשתית', None, 'l', 15)
            s.label(ox + 135, 310, ox + 135, 360, 'עדשה', None, 'm', 15)
            s.label(ox + 252, 230, ox + 230, 140, 'רשת הניקוז', None, 'r', 15)
            s.label(ox + 245, 272, ox + 215, 352, 'גוף העטרה', None, 'm', 15)
        s.heb(ox + 135, 390, title, 'm', 18, INK, 700)
        s.heb(ox + 135, 412, sub, 'm', 13, SUB)
    s.add('<line x1="285" y1="20" x2="285" y2="420" stroke="#e2ddd2"/><line x1="565" y1="20" x2="565" y2="420" stroke="#e2ddd2"/>')
    save(s, 'angle-open-closed', 'זווית פתוחה, בלוק אישוני ואירידוטומיה')


# ---------------------------------------------------------------- Horner pathway
def horner():
    s = Svg(720, 470)
    s.arrow_marker('hn', INK, 6)
    # head and neck outline (profile facing right)
    s.add('<path d="M470,30 C390,30 360,90 362,150 C364,190 380,215 400,230 L405,300 L470,320 L560,300 L560,260 C600,255 640,230 650,200 C660,170 660,130 640,100 C620,60 560,30 470,30 Z" fill="#faf6ee" stroke="#cbbfa8" stroke-width="1.5"/>')
    # lung apex
    s.add('<path d="M430,470 C430,400 470,372 520,372 C570,372 600,400 600,470" fill="#f2e3e3" stroke="#d8b4b4" stroke-width="1.5"/>')
    s.heb(515, 440, 'קודקוד הריאה', 'm', 13, SUB)
    # eye
    s.add('<ellipse cx="610" cy="130" rx="22" ry="15" fill="#fff" stroke="#6d6458" stroke-width="1.5"/><circle cx="614" cy="130" r="6" fill="#111"/>')
    # neuron 1: hypothalamus -> spinal cord C8-T2
    s.add('<circle cx="480" cy="110" r="9" fill="' + RED + '"/>')
    s.add(f'<path d="M480,110 L470,200 L465,300 L462,350" stroke="{RED}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    s.add('<circle cx="462" cy="350" r="7" fill="' + ORANGE + '"/>')
    # neuron 2: T1 -> over lung apex -> superior cervical ganglion
    s.add(f'<path d="M462,350 C480,368 520,362 540,330 C552,305 548,270 545,250" stroke="{ORANGE}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    s.add('<circle cx="545" cy="250" r="8" fill="' + PURPLE + '"/>')
    # neuron 3: along internal carotid to eye
    s.add('<path d="M560,300 C556,260 552,220 560,190 C568,165 590,150 604,138" stroke="#c9a8a8" stroke-width="10" fill="none" stroke-linecap="round" opacity="0.6"/>')
    s.add(f'<path d="M545,250 C550,215 562,185 580,165 C590,154 598,146 604,138" stroke="{PURPLE}" stroke-width="5" fill="none" stroke-linecap="round" marker-end="url(#hn)"/>')
    s.en(570, 222, 'ICA', 'l', 12, '#9a7b7b')
    # numbers
    for n, x, y, col in ((1, 455, 210, RED), (2, 515, 384, ORANGE), (3, 585, 200, PURPLE)):
        s.add(f'<circle cx="{x}" cy="{y}" r="12" fill="{col}"/><text x="{x}" y="{y+5}" text-anchor="middle" font-size="14" font-weight="700" fill="#fff">{n}</text>')
    # text column
    rows = [(RED, '1. מההיפותלמוס לחוט השדרה (C8–T2)', 'שבץ בגזע המוח (וולנברג), טרשת נפוצה,', 'פגיעה בחוט השדרה'),
            (ORANGE, '2. מעל קודקוד הריאה לגנגליון בצוואר', 'גידול בקודקוד הריאה (Pancoast),', 'ניתוח או חבלה בחזה ובצוואר'),
            (PURPLE, '3. לאורך עורק התרדמה הפנימי לעין', 'דיסקציה של עורק התרדמה (חריף וכואב),', 'סינוס קברנוזי')]
    y = 46
    for col, t1, t2, t3 in rows:
        s.add(f'<rect x="336" y="{y-16}" width="6" height="62" fill="{col}"/>')
        s.heb(325, y, t1, 'r', 15, INK, 700)
        s.heb(325, y + 21, t2, 'r', 13, SUB)
        s.heb(325, y + 39, t3, 'r', 13, SUB)
        y += 80
    s.add('<rect x="20" y="290" width="320" height="120" rx="10" fill="#f4f1ea" stroke="#d8d1c2"/>')
    s.heb(325, 318, 'הסימנים בצד הפגוע', 'r', 15, INK, 700)
    s.heb(325, 344, 'אישון קטן (מיוזיס), בולט יותר בחושך', 'r', 14, INK)
    s.heb(325, 368, 'צניחה קלה של העפעף (שריר מילר)', 'r', 14, INK)
    s.heb(325, 392, 'ירידה בהזעה בפנים, בעיקר בנוירונים 1–2', 'r', 14, INK)
    save(s, 'horner-pathway', 'המסלול הסימפתטי לעין: שלושה נוירונים')


# ---------------------------------------------------------------- uveitis classification
def uveitis():
    s = Svg(700, 380)
    cx, cy, R = 200, 190, 130
    # posterior: choroid/retina band
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#f7faf6" stroke="#8d8676" stroke-width="7"/>')
    s.add(f'<path d="{"M"} {cx+R*math.cos(math.radians(235)):.1f},{cy+R*math.sin(math.radians(235)):.1f} A{R-9},{R-9} 0 1 1 {cx+R*math.cos(math.radians(125)):.1f},{cy+R*math.sin(math.radians(125)):.1f}" fill="none" stroke="{PURPLE}" stroke-width="12" opacity="0.75" transform="translate(4 0)"/>')
    # intermediate: vitreous base / pars plana and anterior vitreous
    s.add(f'<path d="M{cx-112},{cy-70} Q{cx-60},{cy} {cx-112},{cy+70} L{cx-70},{cy+100} Q{cx-10},{cy} {cx-70},{cy-100} Z" fill="{ORANGE}" opacity="0.35"/>')
    # anterior segment: cornea and anterior chamber
    s.add(f'<path d="M{cx-118},{cy-58} Q{cx-178},{cy} {cx-118},{cy+58} Z" fill="{RED}" opacity="0.3"/>')
    s.add(f'<path d="M{cx-118},{cy-58} Q{cx-178},{cy} {cx-118},{cy+58}" fill="none" stroke="#4f8aa0" stroke-width="5"/>')
    for sg in (-1, 1):
        s.add(f'<line x1="{cx-119}" y1="{cy+sg*58}" x2="{cx-117}" y2="{cy+sg*16}" stroke="{IRIS}" stroke-width="6" stroke-linecap="round"/>')
        s.add(f'<polygon points="{cx-108},{cy+sg*60} {cx-96},{cy+sg*82} {cx-92},{cy+sg*58}" fill="{CILIARY}" opacity="0.9"/>')
    s.add(f'<ellipse cx="{cx-98}" cy="{cy}" rx="14" ry="40" fill="{LENS}" stroke="{LENS_S}" stroke-width="1.2"/>')
    s.add(f'<rect x="{cx+R-4}" y="{cy-12}" width="60" height="24" fill="#efdca6" stroke="#b49a58" transform="rotate(12 {cx} {cy})"/>')
    rows = [(RED, 'קדמית', 'הלשכה הקדמית, הקשתית וגוף העטרה. השכיחה ביותר', 'כאב, אודם, רגישות לאור, אישון קטן. HLA-B27, JIA'),
            (ORANGE, 'אמצעית', 'הזגוגית וה־Pars plana', 'נקודות צפות, "כדורי שלג". טרשת נפוצה, סרקואידוזיס'),
            (PURPLE, 'אחורית', 'הרשתית והכורואיד', 'טשטוש ונקודות צפות. טוקסופלסמה, CMV'),
            ('#555', 'פאנאובאיטיס', 'כל חלקי העין', 'בכצ׳ט, סרקואידוזיס, VKH')]
    y = 50
    for col, t, where, ex in rows:
        s.add(f'<rect x="672" y="{y-15}" width="16" height="16" rx="3" fill="{col}" opacity="{0.8 if col != "#555" else 1}"/>')
        s.heb(660, y, t + ': ' + where, 'r', 15, INK, 700)
        s.heb(660, y + 22, ex, 'r', 13, SUB)
        y += 78
    s.heb(cx, 360, 'הסיווג לפי מקום הדלקת העיקרי (SUN)', 'm', 13, SUB)
    save(s, 'uveitis-classification', 'סיווג אנטומי של אובאיטיס')


# ---------------------------------------------------------------- glaucoma visual fields
def fields():
    s = Svg(720, 330)
    R = 88
    titles = [(600, 'תקין', 'רק הכתם העיוור'),
              (360, 'מוקדם', 'מדרגה אפית וכתם קשתי'),
              (120, 'מתקדם', 'נשאר אי מרכזי ושארית רקתית')]
    for cx, t, sub in titles:
        cy = 140
        s.defs.append(f'<clipPath id="vf{cx}"><circle cx="{cx}" cy="{cy}" r="{R}"/></clipPath>')
        s.add(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#f4f8fb" stroke="#555" stroke-width="1.4"/>')
        g = f'<g clip-path="url(#vf{cx})" fill="#2b2f33">'
        bs = f'<ellipse cx="{cx+R*0.42:.1f}" cy="{cy+3}" rx="8" ry="11"/>'
        if t == 'תקין':
            g += bs
        elif t == 'מוקדם':
            g += bs
            # nasal step: wedge above the horizontal meridian at the nasal edge (left = nasal for a right eye)
            g += f'<path d="M{cx-R},{cy} L{cx-R*0.62},{cy} L{cx-R*0.66},{cy-R*0.28} L{cx-R},{cy-R*0.34} Z"/>'
            # arcuate scotoma arching from the blind spot over fixation
            r1, r2 = R * 0.34, R * 0.5
            g += (f'<path d="M{cx+r2*0.86:.1f},{cy-r2*0.5:.1f} A{r2:.1f},{r2:.1f} 0 0 0 {cx-r2:.1f},{cy-1} L{cx-r1:.1f},{cy-1} '
                  f'A{r1:.1f},{r1:.1f} 0 0 1 {cx+r1*0.86:.1f},{cy-r1*0.5:.1f} Z" opacity="0.85"/>')
        else:
            g += f'<rect x="{cx-R}" y="{cy-R}" width="{2*R}" height="{2*R}"/>'
            g += f'<circle cx="{cx}" cy="{cy}" r="{R*0.17:.1f}" fill="#f4f8fb"/>'
            g += f'<path d="M{cx+R*0.75:.1f},{cy-R*0.55:.1f} A{R},{R} 0 0 1 {cx+R*0.75:.1f},{cy+R*0.55:.1f} Q{cx+R*0.62:.1f},{cy} {cx+R*0.75:.1f},{cy-R*0.55:.1f} Z" fill="#f4f8fb"/>'
        g += '</g>'
        s.add(g)
        s.add(f'<line x1="{cx-R}" y1="{cy}" x2="{cx+R}" y2="{cy}" stroke="#999" stroke-width="0.8"/><line x1="{cx}" y1="{cy-R}" x2="{cx}" y2="{cy+R}" stroke="#999" stroke-width="0.8"/>')
        s.add(f'<circle cx="{cx}" cy="{cy}" r="3" fill="{RED}"/>')
        s.heb(cx, cy + R + 32, t, 'm', 18, INK, 700)
        s.heb(cx, cy + R + 54, sub, 'm', 14, SUB)
        s.heb(cx - R + 2, cy - R + 8, 'אפי', 'm', 12, SUB)
        s.heb(cx + R - 2, cy - R + 8, 'רקתי', 'm', 12, SUB)
    s.heb(360, 318, 'שדה הראייה של עין ימין. הנזק מתחיל בהיקף ומכבד את הקו האופקי, ומרכז השדה נשמר עד שלב מאוחר', 'm', 13, SUB)
    save(s, 'glaucoma-fields', 'פגמי שדה ראייה בגלאוקומה')


# ---------------------------------------------------------------- retinoblastoma two hits
def twohit():
    s = Svg(720, 365)
    s.arrow_marker('th', INK, 7)
    def cell(x, y, a, b, tumor=False):
        s.add(f'<circle cx="{x}" cy="{y}" r="17" fill="{"#f6d4d0" if tumor else "#fbfaf6"}" stroke="{RED if tumor else "#8d8676"}" stroke-width="{2.4 if tumor else 1.2}"/>')
        for dx, ok in ((-5, a), (5, b)):
            s.add(f'<rect x="{x+dx-3}" y="{y-9}" width="6" height="18" rx="2" fill="{GREEN if ok else RED}"/>')
    rows = [(95, 'תורשתית', 'פגיעה אחת כבר בכל תאי הגוף מלידה',
             [[(0, 1)] * 4, [(0, 1), (0, 0), (0, 1), (0, 0)]], 'פגיעה שנייה במספר תאים: כמה גידולים, בשתי העיניים, בגיל צעיר. מורישים לצאצאים'),
            (245, 'לא תורשתית', 'שני עותקים תקינים בלידה',
             [[(1, 1)] * 4, [(1, 1), (0, 0), (1, 1), (1, 1)]], 'שתי פגיעות באותו תא: גידול אחד, בעין אחת, מאוחר יותר. לא מורישים')]
    for y, t, sub, stages, res in rows:
        s.heb(700, y - 34, t, 'r', 18, INK, 700)
        s.heb(700, y - 12, sub, 'r', 14, SUB)
        for si, st in enumerate(stages):
            bx = 600 - si * 300
            for i, (a, b) in enumerate(st):
                cell(bx - i * 42, y + 26, a, b, tumor=(a == 0 and b == 0))
            if si == 0:
                s.add(f'<line x1="{bx-150}" y1="{y+26}" x2="{bx-182}" y2="{y+26}" stroke="{INK}" stroke-width="2" marker-end="url(#th)"/>')
        s.heb(300, y + 70, res, 'm', 14, INK)
    s.add('<line x1="20" y1="180" x2="700" y2="180" stroke="#e2ddd2"/>')
    for x, ok, t in ((140, True, 'עותק תקין של RB1'), (330, False, 'עותק פגוע')):
        s.add(f'<rect x="{x}" y="343" width="8" height="14" rx="2" fill="{GREEN if ok else RED}"/>')
        s.heb(x - 6, 355, t, 'r', 13, SUB)
    s.add(f'<circle cx="490" cy="350" r="9" fill="#f6d4d0" stroke="{RED}" stroke-width="2"/>')
    s.heb(476, 355, 'תא שהפך לגידול', 'r', 13, SUB)
    save(s, 'rb-two-hit', 'השערת שתי הפגיעות ברטינובלסטומה')


# ---------------------------------------------------------------- tear film
def tearfilm():
    s = Svg(660, 330)
    x0, x1 = 300, 640
    layers = [(40, 58, '#f4d58d', 'שכבת שומן', 'מבלוטות מייבומיוס. מונעת התאדות', 'חסר: עין יבשה מהתאדות (בלפריטיס, MGD)'),
              (58, 196, '#cfe8f6', 'שכבה מימית', 'מבלוטות הדמע. מים, מלחים ונוגדנים', 'חסר: עין יבשה מחוסר ייצור (שיוגרן)'),
              (196, 222, '#d9cfe9', 'שכבת מוצין', 'מתאי הגביע בלחמית. מצמידה את המים לקרנית', 'חסר: צלקות בלחמית, חוסר ויטמין A')]
    s.heb((x0 + x1) / 2, 30, 'אוויר', 'm', 13, SUB)
    for t, b, col, name, src, lack in layers:
        s.add(f'<rect x="{x0}" y="{t}" width="{x1-x0}" height="{b-t}" fill="{col}"/>')
    # mucin strands
    for i in range(22):
        xx = x0 + 8 + i * 15
        s.add(f'<path d="M{xx},222 q4,-10 0,-20" stroke="#9b85c2" stroke-width="1.4" fill="none"/>')
    # epithelium
    for i in range(11):
        xx = x0 + i * 31
        s.add(f'<rect x="{xx+1}" y="222" width="29" height="34" rx="4" fill="#f3d2c4" stroke="#b07c69" stroke-width="0.8"/><circle cx="{xx+15}" cy="239" r="3" fill="#8a5a4a"/>')
    s.heb((x0 + x1) / 2, 278, 'אפיתל הקרנית', 'm', 14, SUB)
    s.add(f'<rect x="{x0}" y="40" width="{x1-x0}" height="216" fill="none" stroke="#9a9488"/>')
    ys = [52, 128, 214]
    for (t, b, col, name, src, lack), ly in zip(layers, ys):
        my = (t + b) / 2
        s.add(f'<line x1="{x0}" y1="{my}" x2="282" y2="{ly-5}" stroke="{LINE}" stroke-width="1.2"/>')
        s.heb(276, ly, name, 'r', 17, INK, 700)
        s.heb(276, ly + 19, src, 'r', 13, SUB)
        s.heb(276, ly + 37, lack, 'r', 13, RED)
    s.heb(470, 316, 'השכבות לא בקנה מידה: השכבה המימית היא רוב העובי', 'm', 13, SUB)
    save(s, 'tear-film', 'שלוש השכבות של שכבת הדמעות')


# ---------------------------------------------------------------- cataract types
def cataracts():
    s = Svg(720, 330)
    s.arrow_marker('ca', '#d4a017', 7)
    items = [(600, 'nuclear', 'גרעיני', 'הגרעין מצהיב ומתקשה', 'גיל. תזוזה למיופיה'),
             (360, 'cortical', 'קורטיקלי', 'חישורים מההיקף פנימה', 'סינוור. סכרת, גיל'),
             (120, 'psc', 'תת־קופסיתי אחורי', 'לוחית עכורה בקוטב האחורי', 'סטרואידים, סכרת. מפריע באור ובקריאה')]
    for cx, kind, t, d1, d2 in items:
        cy = 140
        s.add(f'<ellipse cx="{cx}" cy="{cy}" rx="50" ry="92" fill="{LENS}" stroke="{LENS_S}" stroke-width="1.6"/>')
        s.add(f'<ellipse cx="{cx}" cy="{cy}" rx="27" ry="52" fill="none" stroke="#b9c3d9" stroke-width="1" stroke-dasharray="4 3"/>')
        if kind == 'nuclear':
            s.add(f'<ellipse cx="{cx}" cy="{cy}" rx="26" ry="50" fill="#c9962f" opacity="0.75"/>')
        elif kind == 'cortical':
            for a in (-60, -25, 20, 55, 120, 160, 200, 240):
                ra = math.radians(a)
                ox, oy = cx + 48 * math.cos(ra), cy + 88 * math.sin(ra)
                ix, iy = cx + 30 * math.cos(ra), cy + 56 * math.sin(ra)
                px, py = -math.sin(ra) * 6, math.cos(ra) * 6
                s.add(f'<polygon points="{ox+px:.1f},{oy+py:.1f} {ox-px:.1f},{oy-py:.1f} {ix:.1f},{iy:.1f}" fill="#ffffff" stroke="#9aa6bd" stroke-width="0.8"/>')
        else:
            s.add(f'<path d="M{cx+30},{cy-30} Q{cx+52},{cy} {cx+30},{cy+30} Q{cx+40},{cy} {cx+30},{cy-30} Z" fill="#8f8a7f" opacity="0.85"/>')
        s.add(f'<line x1="{cx-110}" y1="{cy}" x2="{cx-58}" y2="{cy}" stroke="#d4a017" stroke-width="2.4" marker-end="url(#ca)"/>')
        s.heb(cx, cy + 128, t, 'm', 18, INK, 700)
        s.heb(cx, cy + 150, d1, 'm', 14, INK)
        s.heb(cx, cy + 170, d2, 'm', 13, SUB)
    s.heb(700, 26, 'העדשה במבט מהצד. האור נכנס משמאל, מקדמת העין', 'r', 13, SUB)
    save(s, 'cataract-types', 'שלושת הסוגים העיקריים של קטרקט')


# ---------------------------------------------------------------- Amsler grid
def amsler():
    s = Svg(640, 330)
    for cx, bad, t in ((470, False, 'תקין: כל הקווים ישרים'), (170, True, 'AMD רטוב: קווים עקומים וכתם במרכז')):
        x0, y0, n, step = cx - 120, 30, 12, 20
        s.add(f'<rect x="{x0}" y="{y0}" width="240" height="240" fill="#fff" stroke="#222" stroke-width="1.5"/>')
        def warp(x, y):
            if not bad:
                return x, y
            dx, dy = x - cx, y - (y0 + 120)
            r = math.hypot(dx, dy)
            k = 14 * math.exp(-(r / 55) ** 2)
            return x + k * dx / (r + 1e-6) * 0.0 + k * math.sin(dy / 18), y + k * math.cos(dx / 18) * 0.6
        for i in range(n + 1):
            for vertical in (True, False):
                ptsl = []
                for j in range(49):
                    a = j * 5
                    x, y = (x0 + i * step, y0 + a) if vertical else (x0 + a, y0 + i * step)
                    ptsl.append(warp(x, y))
                s.add(f'<polyline points="{pts(ptsl)}" fill="none" stroke="#333" stroke-width="1"/>')
        if bad:
            s.add(f'<ellipse cx="{cx+6}" cy="{y0+124}" rx="22" ry="18" fill="#555" opacity="0.65"/>')
        s.add(f'<circle cx="{cx}" cy="{y0+120}" r="4" fill="{RED}"/>')
        s.heb(cx, 300, t, 'm', 16, INK, 700)
    s.heb(320, 324, 'מסתכלים על הנקודה במרכז, בכל עין בנפרד, עם משקפי קריאה', 'm', 13, SUB)
    save(s, 'amsler-grid', 'לוח אמסלר: תקין ובמחלת מקולה')


if __name__ == '__main__':
    for f in (angle_types, horner, uveitis, fields, twohit, tearfilm, cataracts, amsler):
        f()
