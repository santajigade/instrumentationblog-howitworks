import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'
BLUE = '#2563eb'
INK = '#1a2b4a'

def dot(s, x, y, c=INK, r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def rect(s, x, y, w, h, fill='#ffffff', stroke=INK, sw=2.5, rx=0, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def circ(s, x, y, r, fill='#ffffff', stroke=INK, sw=2.5, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def poly(s, pts, fill, stroke, sw=2.5):
    s.raw(f'<polygon points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def path(s, d, fill='none', stroke=INK, sw=2.5, dash=None, extra=''):
    dd = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{dd}{extra}/>')
def table(s, x0, y0, cols, rows, A, A2, L, rh=48, size=17):
    x = x0
    tw = sum(w for w, _ in cols)
    rect(s, x0, y0, tw, rh, A2, A2, 2, 0)
    for w, h in cols:
        s.t(x + w / 2, y0 + rh / 2 + 6, h, 18, '#ffffff', 'bold'); x += w
    for i, r in enumerate(rows):
        y = y0 + rh * (i + 1)
        rect(s, x0, y, tw, rh, L if i % 2 == 0 else '#ffffff', A2, 1.5, 0)
        x = x0
        for j, ((w, _), v) in enumerate(zip(cols, r)):
            if len(v) * 0.55 * size > w - 8: WARN.append(f'cell overflow {v!r}')
            s.t(x + w / 2, y + rh / 2 + 6, v, size, A2, 'bold' if j == 0 else 'normal'); x += w
    x = x0
    for w, _ in cols[:-1]:
        x += w; s.ln(x, y0, x, y0 + rh * (len(rows) + 1), A2, 1.5)
def lab(s, x, y, t, c=INK, anchor='middle', size=17, w='normal'): s.t(x, y, t, size, c, w, anchor)
def card(s, x, y, w, lines, A2, L, size=18, lh=32, title=None):
    h = lh * len(lines) + (44 if title else 20)
    rect(s, x, y, w, h, L, A2, 2.5, 12)
    yy = y + 30
    if title:
        lab(s, x + w / 2, yy, title, A2, 'middle', 19, 'bold'); yy += 38
    for ln in lines:
        bold = ln.startswith('*'); ln = ln.lstrip('*')
        if len(ln) * 0.55 * size > w - 16: WARN.append(f'card overflow {ln!r}')
        lab(s, x + w / 2, yy, ln, A2 if bold else INK, 'middle', size, 'bold' if bold else 'normal'); yy += lh
    return y + h
def num(s, x, y, n, c, r=15):
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'); s.t(x, y + 6, str(n), 17, '#ffffff', 'bold')

# ================= 1. Pressure gauge selection =================
slug = 'pressure-gauge-selection-7-factors'
A, A2, L = '#0f766e', '#134e4a', '#f0fdfa'

s = S(620, 'Bourdon tube pressure gauge construction: C type tube, socket, link, sector gear, pinion, pointer and glycerine filled case')
s.head('Bourdon Tube Pressure Gauge Construction', A2)
cx, cy = 220, 300
circ(s, cx, cy, 170, '#fefce8', GREY, 4)
for k in range(28):
    a = math.radians(135 + k * 10)
    s.ln(cx + 146 * math.cos(a), cy + 146 * math.sin(a), cx + 160 * math.cos(a), cy + 160 * math.sin(a), GREY, 2)
circ(s, 150, 176, 9, '#ffffff', GREY, 1.5)
# bourdon tube from 100 deg clockwise to 20 deg
p0 = (cx + 110 * math.cos(math.radians(100)), cy + 110 * math.sin(math.radians(100)))
p1 = (cx + 110 * math.cos(math.radians(20)), cy + 110 * math.sin(math.radians(20)))
dpath = f'M {p0[0]:.1f} {p0[1]:.1f} A 110 110 0 1 1 {p1[0]:.1f} {p1[1]:.1f}'
path(s, dpath, 'none', A2, 16)
path(s, dpath, 'none', '#99f6e4', 7)
dot(s, p1[0], p1[1], A2, 10)
rect(s, 183, 398, 74, 72, '#d1d5db', GREY, 2.5, 4)
rect(s, 203, 470, 34, 54, '#d1d5db', GREY, 2.5, 0)
for yy in range(478, 522, 8): s.ln(203, yy, 237, yy + 4, GREY, 1.5)
# movement: link, sector, pinion
s.ln(p1[0], p1[1], 300, 384, INK, 3)
poly(s, [(272, 376), (232, 318), (250, 308), (300, 384)], '#cbd5e1', INK, 2)
dot(s, 272, 376, INK, 5)
circ(s, cx, cy, 9, '#ffffff', INK, 3)
pe = (cx + 135 * math.cos(math.radians(-58)), cy + 135 * math.sin(math.radians(-58)))
s.ln(cx, cy, pe[0], pe[1], RED, 4)
dot(s, cx, cy, RED, 5)
# leaders and labels
LX = 420
def leader(px, py, ly, lines):
    s.ln(px, py, LX - 6, ly - 6, GREY, 1.5); dot(s, px, py, GREY, 3)
    for i, t in enumerate(lines):
        lab(s, LX, ly + i * 22, t, A2 if i == 0 else INK, 'start', 17, 'bold' if i == 0 else 'normal')
tp = (cx + 110 * math.cos(math.radians(335)), cy + 110 * math.sin(math.radians(335)))
leader(pe[0], pe[1], 96, ['Pointer on the dial', 'reads 25 to 75 % of scale'])
leader(tp[0] + 8, tp[1] - 3, 186, ['Bourdon tube, C type', 'oval section, 316 SS wetted'])
leader(p1[0] + 10, p1[1], 276, ['Closed tip moves as', 'the tube straightens'])
leader(292, 374, 356, ['Link and sector gear', 'turn the pinion'])
leader(257, 440, 446, ['Socket and process', 'connection, NPT or BSP'])
s.box(20, 548, 370, 60, ['Case fill: glycerine, about 90 %', 'with a small air space at top'], L, A2, size=17)
s.box(410, 548, 370, 60, ['Dial: 63 mm to 1 m, 100 mm', 'to 3 m, 150 mm to 6 m away'], L, A2, size=17)
fig(slug, 'pressure-gauge-selection-bourdon-tube-construction-diagram',
    'Bourdon tube pressure gauge diagram with socket, link, sector gear, pointer and glycerine fill',
    'Diagram by Instrumentation Blog of a Bourdon tube pressure gauge: the C type tube straightens under pressure and drives the link, sector gear, pinion and pointer.',
    'Pressure Gauge Selection: Why All 7 Factors Must Match', s.svg())

s = S(600, 'Pressure gauge selection flowchart of 7 factors: range, accuracy grade, dial size, connection, element and material, fill fluid, environment')
s.head('Pressure Gauge Selection Flowchart: 7 Factors', A2)
steps = [('1. Pressure range', 'Normal 25 to 75 % of scale, 50 % if pulsating'),
         ('2. Accuracy grade', 'Grade 2A is ±1 % for process gauges'),
         ('3. Dial size', '100 mm for reading up to 3 m away'),
         ('4. Connection', 'Match NPT or BSP thread, never mix'),
         ('5. Element, material', 'Diaphragm below 6 bar, 316 SS wetted'),
         ('6. Fill fluid', 'Glycerine, never on oxygen service'),
         ('7. Environment', 'IP65 outdoors, solid front, ATEX zones')]
for i, (a, b) in enumerate(steps):
    y = 56 + i * 62
    s.box(40, y, 250, 46, [a], L, A2, size=17)
    s.ln(290, y + 23, 312, y + 23, GREY, 2, '4 4')
    lab(s, 318, y + 29, b, INK, 'start', 17)
    if i < 6: s.ar(165, y + 46, 165, y + 60)
s.ar(165, 474, 165, 488)
s.dia(165, 530, 270, 76, ['All 7 match', 'the process?'], '#fff7e6', A2, 17)
s.ar(300, 530, 418, 530); lab(s, 358, 520, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(420, 500, 360, 60, ['Write the datasheet', 'and order the gauge'], A, A2, '#ffffff', 17)
s.pl([(30, 530), (18, 530), (18, 79), (38, 79)], RED, 2.5)
lab(s, 26, 576, 'No: start again', RED, 'start', 17, 'bold')
s.ln(30, 530, 30, 530)
fig(slug, 'pressure-gauge-selection-7-factors-flowchart',
    'Pressure gauge selection flowchart: range, accuracy, dial, connection, material, fill fluid',
    'Diagram by Instrumentation Blog of the seven pressure gauge selection factors in order, each with its key rule, checked until all of them match the process.',
    '7 Factors for Pressure Gauge Selection', s.svg())

s = S(600, 'Pressure gauge range selection: 8 bar normal pressure on a 0 to 16 bar gauge is 50 percent of scale, on a 0 to 10 bar gauge it is 80 percent')
s.head('Pressure Gauge Range Selection: 25 to 75 % Rule', A2)
def rangebar(y, fs, verdict, ok):
    x0, W = 170, 560
    k = W / fs
    lab(s, 155, y + 27, f'0 to {fs} bar', A2, 'end', 18, 'bold')
    rect(s, x0, y, W, 40, '#f3f4f6', GREY, 2)
    rect(s, x0 + 0.25 * W, y, 0.5 * W, 40, '#ccfbf1', A, 2)
    lab(s, x0 + 0.5 * W, y + 27, '25 to 75 % band', A2, 'middle', 17, 'bold')
    for f in (0, 0.25, 0.5, 0.75, 1):
        s.ln(x0 + f * W, y + 40, x0 + f * W, y + 48, INK, 2)
        v = fs * f
        lab(s, x0 + f * W, y + 68, (f'{v:g}'), INK, 'middle', 17)
    xm = x0 + 8 * k
    c = A2 if ok else RED
    s.ln(xm, y - 22, xm, y + 40, c, 4)
    lab(s, xm - 6, y - 8, 'Normal 8 bar', c, 'end', 17, 'bold')
    xx = x0 + 10 * k
    s.ln(xx, y - 22, xx, y + 40, GREY, 3, '5 4')
    lab(s, min(xx + 6, 722), y - 8, 'Max 10 bar', GREY, 'start' if xx + 100 < 800 else 'end', 17, 'bold')
    lab(s, 400, y + 98, verdict, GREEN if ok else RED, 'middle', 18, 'bold')
rangebar(96, 16, 'Correct: 8 bar is 50 % of a 0 to 16 bar gauge', True)
rangebar(258, 10, 'Wrong: 0 to 10 bar runs at 80 %, fatigue and zero shift', False)
card(s, 20, 400, 370, ['1, 1.6, 2.5, 4, 6, 10, 16, 25,', '40, 60, 100, 160, 250 bar', 'Pick the first range that puts', 'normal pressure in the band'], A2, L, 17, 28, 'Standard IEC ranges')
card(s, 410, 400, 370, ['4A ±0.1 % full scale', '3A ±0.25 % full scale', '2A ±1 %, middle 80 % of scale', '1A ±2 %, middle 50 % of scale'], A2, L, 17, 28, 'ASME B40.100 grades')
fig(slug, 'pressure-gauge-selection-range-25-75-percent-infographic',
    'Pressure gauge range selection: 8 bar normal on 0 to 16 bar gauge is 50 percent',
    'Diagram by Instrumentation Blog of the range rule: 8 bar normal pressure sits at 50 percent of a 0 to 16 bar gauge but 80 percent of a 0 to 10 bar gauge.',
    'Pressure Gauge Range Selector', s.svg())

# ================= 2. DCS historian =================
slug = 'dcs-historian-explained-data-storage'
A, A2, L = '#4f46e5', '#312e81', '#eef2ff'

s = S(520, 'DCS historian data path from field instrument to DCS controller, historian node and trends, with timestamp, value and quality flag')
s.head('DCS Historian Data Path: Field to Stored Record', A2)
bx = [(20, 'Field instrument', ['Measures', 'pressure, flow']),
      (215, 'DCS controller', ['Reads value', 'every scan']),
      (410, 'Historian node', ['Compresses', 'and stores']),
      (605, 'Trends, reports', ['Engineers pull', 'data back out'])]
for i, (x, t, ls) in enumerate(bx):
    s.box(x, 70, 175, 110, [t] + ls, A if i == 2 else L, A2, '#ffffff' if i == 2 else A2, 17)
    if i < 3: s.ar(x + 175, 125, x + 193, 125, A2)
lab(s, 302, 206, 'Live value only, lost', GREY, 'middle', 17)
lab(s, 302, 228, 'after the next scan', GREY, 'middle', 17)
lab(s, 497, 206, 'Polls controllers and', A2, 'middle', 17)
lab(s, 497, 228, 'OPC UA servers', A2, 'middle', 17)
s.ar(497, 240, 497, 268, A2)
lab(s, 400, 292, 'One stored sample of a tag', A2, 'middle', 19, 'bold')
cols = [('Timestamp', 260), ('Value', 200), ('Quality flag', 260)]
x = 40
for (h, w) in cols:
    rect(s, x, 306, w, 44, A2, A2, 2); lab(s, x + w / 2, 334, h, '#ffffff', 'middle', 18, 'bold'); x += w
vals = [('Date and time', 'Tag value', 'Good, uncertain'), ('of the sample', 'in its unit', 'or bad')]
for r, row in enumerate(vals):
    x = 40
    for (h, w), v in zip(cols, row):
        if r == 0: rect(s, x, 350, w, 72, L, A2, 1.5)
        lab(s, x + w / 2, 380 + r * 26, v, INK, 'middle', 17); x += w
lab(s, 400, 462, 'Each measurement point is a tag: a few hundred in a small', GREY, 'middle', 17)
lab(s, 400, 486, 'plant, hundreds of thousands in a refinery or power station', GREY, 'middle', 17)
fig(slug, 'dcs-historian-data-path-field-to-storage-diagram',
    'DCS historian architecture diagram from field instrument and controller to historian node',
    'Diagram by Instrumentation Blog of the path a tag takes into a DCS historian and the timestamp, value and quality flag stored with every sample.',
    'The Path a Value Takes From Field to Historian', s.svg())

s = S(600, 'DCS historian planning flowchart for a new plant: tags, scan interval, deadband, storage estimate, backup, retrieval test')
s.head('Planning a DCS Historian for a New Plant', A2)
st = [('List the tags that need history', 'process, quality and safety first'),
      ('Set a scan interval per tag', '1 s for fast loops, slower for levels'),
      ('Choose sensible deadbands', 'too tight stores too much data'),
      ('Estimate storage before buying', 'sizing formula plus margin'),
      ('Plan backup and redundancy', 'no single point of failure'),
      ('Test data retrieval', 'confirm trends load fast')]
for i, (a, b) in enumerate(st):
    col, rowi = i // 3, i % 3
    x = 30 + col * 390; y = 76 + rowi * 144
    rect(s, x, y, 350, 100, L, A2, 2.5, 12)
    num(s, x + 30, y + 32, i + 1, A)
    lab(s, x + 54, y + 38, a, A2, 'start', 17, 'bold')
    lab(s, x + 54, y + 72, b, INK, 'start', 17)
    if rowi < 2: s.ar(x + 175, y + 100, x + 175, y + 142, A2)
s.pl([(205, 464), (205, 486), (400, 486), (400, 56), (595, 56), (595, 74)], A2, 2.5)
s.box(30, 510, 740, 56, ['Go live, then retune deadbands after the plant has run a while'], A, A2, '#ffffff', 18)
s.ar(595, 464, 595, 508, A2)
fig(slug, 'dcs-historian-planning-steps-flowchart',
    'DCS historian planning flowchart: tags, scan rate, deadband, storage sizing, backup, retrieval test',
    'Diagram by Instrumentation Blog of six steps to plan a DCS historian for a new plant, from choosing tags and deadbands to sizing storage and testing retrieval.',
    'A Simple Way to Plan a Historian for a New Plant', s.svg())

s = S(580, 'DCS historian storage sizing example 500 tags every 5 s, 12 bytes, 10 to 1 compression, 730 days gives 7.57 GB')
s.head('DCS Historian Storage Sizing Example: 7.57 GB', A2)
s.box(30, 58, 740, 52, ['Storage = (Tags × Samples per day × Bytes ÷ Compression) × Days'], L, A2, size=18)
steps = [('Samples per tag per day', '86400 ÷ 5', '17,280'),
         ('Raw bytes per day', '500 × 17,280 × 12', '103,680,000'),
         ('Compressed per day', '103,680,000 ÷ 10', '10,368,000'),
         ('Total for 730 days', '10,368,000 × 730', '7.57 GB')]
for i, (a, b, c) in enumerate(steps):
    y = 128 + i * 62
    num(s, 50, y + 24, i + 1, A)
    lab(s, 76, y + 30, a, A2, 'start', 17, 'bold')
    lab(s, 520, y + 30, b, INK, 'end', 17)
    rect(s, 540, y + 2, 230, 44, A if i == 3 else '#ffffff', A2, 2, 8)
    lab(s, 655, y + 30, c, '#ffffff' if i == 3 else A2, 'middle', 18, 'bold')
lab(s, 400, 396, 'Two years for 500 tags, with and without compression', A2, 'middle', 18, 'bold')
k = 560 / 75.7
rect(s, 190, 414, 75.7 * k, 42, '#c7d2fe', A2, 2)
rect(s, 190, 470, 7.57 * k, 42, A, A2, 2)
lab(s, 176, 441, 'No compression', INK, 'end', 17, 'bold'); lab(s, 176, 497, '10 to 1', INK, 'end', 17, 'bold')
lab(s, 190 + 75.7 * k - 12, 441, '75.7 GB', A2, 'end', 18, 'bold')
lab(s, 190 + 7.57 * k + 12, 497, '7.57 GB', A2, 'start', 18, 'bold')
lab(s, 400, 550, 'Inputs: 500 tags, 5 s scan, 12 bytes per sample, 10:1, 730 days', GREY, 'middle', 17)
fig(slug, 'dcs-historian-storage-sizing-example-infographic',
    'DCS historian storage sizing: 500 tags, 5 s scan, 10:1 compression, 7.57 GB',
    'Diagram by Instrumentation Blog of the worked sizing example: 500 tags every 5 s at 12 bytes and 10:1 compression need 7.57 GB for 730 days instead of 75.7 GB.',
    'Let Us Take an Example', s.svg())

# ================= 3. Globe vs ball vs butterfly =================
slug = 'globe-valve-vs-ball-valve-vs-butterfly-valve-selection'
A, A2, L = '#b45309', '#78350f', '#fffbeb'
FL = '#bfdbfe'

s = S(560, 'Globe valve, ball valve and butterfly valve cross sections: linear plug and seat, rotating ball with bore, rotating disc')
s.head('Globe Valve, Ball Valve and Butterfly Valve Inside', A2)
cyv = 270
# globe
ox = 15
rect(s, ox + 5, cyv - 25, 40, 50, FL, GREY, 2)
rect(s, ox + 205, cyv - 25, 40, 50, FL, GREY, 2)
rect(s, ox + 40, cyv - 85, 170, 170, FL, A2, 3, 40)
s.pl([(ox + 92, cyv - 85), (ox + 92, cyv + 12), (ox + 110, cyv + 12)], A2, 6, False)
s.pl([(ox + 140, cyv + 12), (ox + 158, cyv + 12), (ox + 158, cyv + 85)], A2, 6, False)
rect(s, ox + 105, 102, 40, 84, '#e5e7eb', A2, 2.5)
s.ln(ox + 125, 102, ox + 125, cyv - 12, INK, 5)
poly(s, [(ox + 110, cyv - 14), (ox + 140, cyv - 14), (ox + 133, cyv + 6), (ox + 117, cyv + 6)], A, A2, 2)
s.pl([(ox + 8, cyv + 5), (ox + 70, cyv + 5), (ox + 70, cyv + 50), (ox + 125, cyv + 50), (ox + 125, cyv + 22)], BLUE, 2.5)
s.pl([(ox + 125, cyv - 30), (ox + 182, cyv - 30), (ox + 182, cyv), (ox + 242, cyv)], BLUE, 2.5)
lab(s, ox + 125, 392, 'Globe valve', A2, 'middle', 19, 'bold')
lab(s, ox + 125, 418, 'Plug moves linearly', INK, 'middle', 17)
lab(s, ox + 125, 442, 'S path, high loss', INK, 'middle', 17)
# ball
ox = 280
rect(s, ox + 5, cyv - 25, 240, 50, FL, GREY, 2)
rect(s, ox + 45, cyv - 75, 160, 150, '#f3f4f6', A2, 3, 30)
circ(s, ox + 125, cyv, 62, '#d6d3d1', A2, 3)
rect(s, ox + 68, cyv - 25, 114, 50, FL, FL, 0)
s.ln(ox + 68, cyv - 25, ox + 182, cyv - 25, A2, 2); s.ln(ox + 68, cyv + 25, ox + 182, cyv + 25, A2, 2)
rect(s, ox + 115, 120, 20, 88, '#e5e7eb', A2, 2.5)
rect(s, ox + 85, 110, 80, 14, A, A2, 2)
s.ar(ox + 10, cyv, ox + 240, cyv, BLUE, 2.5)
lab(s, ox + 125, 392, 'Ball valve', A2, 'middle', 19, 'bold')
lab(s, ox + 125, 418, 'Ball turns 90°', INK, 'middle', 17)
lab(s, ox + 125, 442, 'Full bore, near zero loss', INK, 'middle', 17)
# butterfly
ox = 545
rect(s, ox + 5, cyv - 60, 240, 120, FL, GREY, 2)
rect(s, ox + 95, cyv - 75, 60, 150, 'none', A2, 3, 6)
s.raw(f'<ellipse cx="{ox + 125}" cy="{cyv}" rx="56" ry="9" fill="{A}" stroke="{A2}" stroke-width="2" transform="rotate(-40 {ox + 125} {cyv})"/>')
s.ln(ox + 125, 130, ox + 125, cyv, INK, 4)
dot(s, ox + 125, cyv, INK, 6)
rect(s, ox + 105, 120, 40, 14, A, A2, 2)
s.ar(ox + 10, cyv - 36, ox + 240, cyv - 36, BLUE, 2.5)
s.ar(ox + 10, cyv + 36, ox + 240, cyv + 36, BLUE, 2.5)
lab(s, ox + 125, 392, 'Butterfly valve', A2, 'middle', 19, 'bold')
lab(s, ox + 125, 418, 'Disc turns 90°', INK, 'middle', 17)
lab(s, ox + 125, 442, 'Disc stays in the flow', INK, 'middle', 17)
s.box(20, 474, 760, 66, ['Globe throttles best, ball seals tightest,', 'butterfly suits large, low pressure lines'], A, A2, '#ffffff', 18)
fig(slug, 'globe-valve-ball-valve-butterfly-valve-cross-section-diagram',
    'Globe valve vs ball valve vs butterfly valve cross section diagram showing plug, ball and disc',
    'Diagram by Instrumentation Blog of the three closure mechanisms: a globe plug moving linearly into its seat, a ball with a bore turning 90 degrees and a rotating disc.',
    'Globe Valve, Ball Valve and Butterfly Valve: Core Differences', s.svg())

s = S(600, 'Globe valve, ball valve or butterfly valve selection flowchart by duty, pipe size and throttling need')
s.head('Globe, Ball or Butterfly Valve Selection Flowchart', A2)
s.dia(400, 104, 300, 84, ['Main duty', 'of the valve?'], '#fff7e6', A2, 18)
s.pl([(250, 104), (135, 104), (135, 168)], A2, 2.5)
s.ar(400, 146, 400, 168, A2)
s.pl([(550, 104), (665, 104), (665, 168)], A2, 2.5)
lab(s, 192, 94, 'Modulating', A2, 'middle', 17, 'bold')
lab(s, 400, 196, 'Tight isolation', A2, 'middle', 17, 'bold')
lab(s, 610, 94, 'Large line', A2, 'middle', 17, 'bold')
s.dia(135, 262, 230, 84, ['Pipe above', 'DN300?'], '#fff7e6', A2, 17)
s.ar(135, 170, 135, 218, A2)
s.dia(400, 262, 230, 84, ['Must it', 'throttle?'], '#fff7e6', A2, 17)
s.ar(400, 200, 400, 218, A2)
s.box(560, 216, 225, 140, ['Butterfly valve', 'DN50 to DN1200,', 'light, low cost,', '20:1 rangeability'], L, A2, size=17)
s.ar(665, 170, 665, 214, A2)
s.ar(135, 304, 135, 360, A2); lab(s, 147, 338, 'No', A2, 'start', 17, 'bold')
s.box(20, 362, 230, 116, ['Globe valve', '50:1 rangeability,', 'DN15 to DN300'], A, A2, '#ffffff', 17)
s.pl([(20, 262), (8, 262), (8, 500), (20, 500)], A2, 2.5)
lab(s, 30, 252, 'Yes', A2, 'start', 17, 'bold')
s.box(22, 496, 300, 84, ['Triple offset butterfly', 'with positioner, 50:1'], L, A2, size=17)
s.ar(400, 304, 400, 360, A2); lab(s, 412, 338, 'No', A2, 'start', 17, 'bold')
s.box(285, 362, 230, 116, ['Full bore ball valve', 'Class VI soft seat,', 'near zero loss'], A, A2, '#ffffff', 17)
s.pl([(515, 262), (540, 262), (540, 520), (522, 520)], A2, 2.5)
lab(s, 524, 252, 'Yes', A2, 'start', 17, 'bold')
s.box(345, 496, 175, 84, ['V port ball', 'up to 300:1'], L, A2, size=17)
s.box(560, 400, 225, 120, ['Cryogenic:', 'ball valve with', 'extended bonnet'], '#ffffff', GREY, size=17)
fig(slug, 'globe-valve-ball-valve-butterfly-valve-selection-flowchart',
    'Valve selection flowchart: globe valve for control, ball valve for shutoff, butterfly for large lines',
    'Diagram by Instrumentation Blog of the valve selection logic: modulating duty leads to a globe valve, tight isolation to a ball valve and large lines to a butterfly valve.',
    'Globe vs Ball vs Butterfly: Valve Selection Tool', s.svg())

s = S(600, 'Globe valve vs ball valve vs butterfly valve comparison chart: rangeability, shutoff class, pressure loss, size range and Cv at DN100')
s.head('Globe vs Ball vs Butterfly Valve Comparison Chart', A2)
table(s, 15, 52, [(170, 'Parameter'), (200, 'Globe'), (200, 'Ball'), (200, 'Butterfly')],
      [('Motion', 'Linear stem', 'Quarter turn', 'Quarter turn'),
       ('Rangeability', '50:1', '10:1, V port 300:1', '20:1 to 50:1'),
       ('Shutoff class', 'IV to V, soft VI', 'VI soft seat', 'II to III, up to VI'),
       ('Loss when open', 'High, S path', 'Near zero', 'Low to moderate'),
       ('Size range', 'DN15 to DN300', 'DN15 to DN600', 'DN50 to DN1200'),
       ('Best for', 'Throttling control', 'Tight isolation', 'Large lines')], A, A2, L, 44, 17)
lab(s, 400, 384, 'Cv at full open, DN100 (4 inch) valve', A2, 'middle', 19, 'bold')
k = 560 / 1400
x0 = 200
rect(s, x0, 404, 220 * k, 40, '#fde68a', A2, 2)
rect(s, x0 + 160 * k, 404, 60 * k, 40, A, A2, 2)
rect(s, x0, 462, 1400 * k, 40, '#fde68a', A2, 2)
rect(s, x0 + 1100 * k, 462, 300 * k, 40, A, A2, 2)
lab(s, 186, 430, 'Globe', A2, 'end', 18, 'bold'); lab(s, 186, 488, 'Full bore ball', A2, 'end', 18, 'bold')
lab(s, x0 + 220 * k + 10, 430, 'Cv 160 to 220', INK, 'start', 17, 'bold')
lab(s, x0 + 1100 * k - 10, 488, 'Cv 1,100 to 1,400', INK, 'end', 17, 'bold')
lab(s, 400, 540, 'About six times more Cv: the globe valve keeps a high', A2, 'middle', 17)
lab(s, 400, 564, 'permanent pressure loss even when fully open', A2, 'middle', 17)
fig(slug, 'globe-valve-vs-ball-vs-butterfly-comparison-chart',
    'Globe valve vs ball valve vs butterfly valve comparison of rangeability, shutoff class and Cv',
    'Diagram by Instrumentation Blog comparing globe, ball and butterfly valves on rangeability, shutoff class, pressure loss and size range, with Cv at DN100 for globe and ball.',
    'Globe Valve vs Ball Valve vs Butterfly Valve: Side-by-Side', s.svg())


# ================= 4. AI and ML in instrumentation =================
slug = 'artificial-intelligence-machine-learning'
A, A2, L = '#c026d3', '#701a75', '#fdf4ff'

s = S(560, 'Artificial intelligence and machine learning in instrumentation: sensors, data, ML pattern learning, AI decision and action')
s.head('AI and Machine Learning in Instrumentation', A2)
pipe = [('Sensors', ['flow, P, T,', 'level']), ('Data', ['real time', 'and history']), ('ML', ['learns', 'patterns']),
        ('AI', ['makes the', 'decision']), ('Action', ['alarm, fix,', 'recalibrate'])]
for i, (h, ls) in enumerate(pipe):
    x = 10 + i * 158
    hi = h in ('ML', 'AI')
    s.box(x, 66, 140, 104, [h] + ls, A if hi else L, A2, '#ffffff' if hi else A2, 17)
    if i < 4: s.ar(x + 140, 118, x + 156, 118, A2)
s.pl([(715, 170), (715, 200), (80, 200), (80, 172)], GREY, 2, True, '6 5')
lab(s, 400, 224, 'New data keeps training the model', GREY, 'middle', 17)
circ(s, 200, 400, 150, L, A2, 3)
circ(s, 200, 452, 82, A, A2, 2.5)
lab(s, 200, 296, 'Artificial Intelligence', A2, 'middle', 18, 'bold')
lab(s, 200, 320, 'decision making', A2, 'middle', 17)
lab(s, 200, 430, 'Machine', '#ffffff', 'middle', 18, 'bold')
lab(s, 200, 454, 'Learning', '#ffffff', 'middle', 18, 'bold')
lab(s, 200, 478, 'learns from data', '#ffffff', 'middle', 17)
lab(s, 200, 352, 'ML is a subset of AI', A2, 'middle', 17)
card(s, 380, 262, 400, ['ML: a pump always fails after', 'a particular vibration signature', 'AI: decides when to recalibrate', 'a sensor without human input'], A2, L, 17, 30, 'In instrumentation')
s.box(380, 466, 400, 70, ['AI = intelligence, decisions', 'ML = learning from data'], A, A2, '#ffffff', 18)
fig(slug, 'artificial-intelligence-machine-learning-instrumentation-diagram',
    'Artificial intelligence and machine learning in instrumentation block diagram from sensors to action',
    'Diagram by Instrumentation Blog of how sensor data feeds machine learning, which learns patterns, and artificial intelligence, which makes the decision that drives an action.',
    'What Do We Mean by AI & ML in Instrumentation?', s.svg())

s = S(580, 'Self calibrating smart sensor flowchart: collect data, AI compares with reference model, drift detected, apply correction')
s.head('AI Self Calibrating Sensor Flowchart', A2)
s.box(230, 60, 340, 62, ['1. Sensor collects data', 'flow, pressure, temperature'], L, A2, size=17)
s.ar(400, 122, 400, 146, A2)
s.box(230, 148, 340, 62, ['2. AI compares the data', 'with reference models'], L, A2, size=17)
s.ar(400, 210, 400, 236, A2)
s.dia(400, 288, 300, 100, ['Drift', 'detected?'], '#fff7e6', A2, 18)
s.ar(400, 338, 400, 368, A2); lab(s, 412, 360, 'Yes', A2, 'start', 17, 'bold')
s.box(230, 370, 340, 62, ['3. Apply correction', 'without human input'], A, A2, '#ffffff', 17)
s.pl([(250, 288), (130, 288), (130, 91), (228, 91)], A2, 2.5)
lab(s, 190, 278, 'No', A2, 'middle', 17, 'bold')
s.pl([(570, 401), (670, 401), (670, 91), (572, 91)], A2, 2.5)
lab(s, 680, 250, 'Keep', A2, 'start', 17, 'bold'); lab(s, 680, 272, 'watching', A2, 'start', 17, 'bold')
s.box(20, 466, 370, 92, ['Predictive maintenance', 'ML predicts when a meter', 'goes out of tolerance'], L, A2, size=17)
s.box(410, 466, 370, 92, ['Where it helps most', 'remote or hazardous sites', 'such as offshore rigs'], L, A2, size=17)
fig(slug, 'artificial-intelligence-self-calibrating-sensor-flowchart',
    'Self calibrating smart sensor flowchart where AI detects drift and applies a correction',
    'Diagram by Instrumentation Blog of a self calibrating sensor: the sensor collects data, AI compares it with reference models and corrects drift without human input.',
    'Key Applications of AI & ML in Instrumentation', s.svg())

s = S(580, 'Rule based instrumentation limits versus AI and ML: too many alarms, unpredictable failures, 80 to 90 percent of data ignored')
s.head('Why Instrumentation Needs AI and Machine Learning', A2)
lab(s, 205, 84, 'Rule based today', GREY, 'middle', 20, 'bold')
lab(s, 595, 84, 'With AI and ML', A2, 'middle', 20, 'bold')
rule = ['Too many alarms, many false', 'Failures arrive without warning', 'Calibration on fixed schedules', 'If T above 90 °C, then alarm']
ai = ['Flags readings that break patterns', 'Predicts failures weeks ahead', 'Calibrate on real condition', 'Learns normal patterns']
for i, (a, b) in enumerate(zip(rule, ai)):
    y = 102 + i * 62
    s.box(20, y, 370, 50, [a], '#f3f4f6', GREY, INK, 17, False)
    s.box(410, y, 370, 50, [b], L, A2, A2, 17, False)
    s.ar(392, y + 25, 408, y + 25, A2)
rect(s, 20, 360, 370, 110, A, A2, 2.5, 12)
lab(s, 205, 412, '80 to 90 %', '#ffffff', 'middle', 34, 'bold')
lab(s, 205, 446, 'of sensor data is often ignored', '#ffffff', 'middle', 17)
stages = [('Reactive', '#e5e7eb', INK), ('Predictive', '#f0abfc', A2), ('Prescriptive', A, '#ffffff')]
for i, (n, f, c) in enumerate(stages):
    y = 360 + i * 38
    x = 420
    poly(s, [(x, y), (x + 320, y), (x + 350, y + 16), (x + 320, y + 32), (x, y + 32)], f, A2, 2)
    lab(s, x + 160, y + 23, n, c, 'middle', 17, 'bold')
s.box(20, 494, 760, 64, ['AI and ML move a plant from reactive to', 'predictive and prescriptive instrumentation'], L, A2, size=18)
fig(slug, 'artificial-intelligence-vs-rule-based-instrumentation-infographic',
    'Rule based instrumentation vs AI and ML: false alarms, failures, 80 to 90 percent data ignored',
    'Diagram by Instrumentation Blog comparing rule based instrumentation limits with AI and machine learning, which move the plant from reactive to predictive and prescriptive.',
    'Why Does Instrumentation Need AI/ML?', s.svg())

# ================= 5. PLC analog scaling =================
slug = 'plc-analog-scaling-raw-count'
A, A2, L = '#2563eb', '#1e3a8a', '#eff6ff'

s = S(580, 'PLC analog scaling signal chain: 0 to 10 bar transmitter, 12 mA, ADC raw count 13824, scaled to 5.000 bar on the HMI')
s.head('PLC Analog Scaling Signal Chain: mA to Raw Count', A2)
chain = [('Transmitter', ['0 to 10 bar', 'reads 5 bar']), ('Current loop', ['12.00 mA', '50 % of range']),
         ('AI module ADC', ['current to', 'integer']), ('Raw count', ['13824', 'S7 1500']), ('Scaling', ['EU = 5.000 bar', 'on the HMI'])]
for i, (h, ls) in enumerate(chain):
    x = 8 + i * 159
    hi = i == 3
    s.box(x, 64, 147, 104, [h] + ls, A if hi else L, A2, '#ffffff' if hi else A2, 17)
    if i < 4: s.ar(x + 147, 116, x + 157, 116, A2)
s.box(30, 186, 740, 70, ['EU = (Raw minus RawMin) ÷ (RawMax minus RawMin)', '× (EngMax minus EngMin) + EngMin'], L, A2, size=18)
gx, gy, gw, gh = 150, 290, 520, 200
s.ln(gx, gy + gh, gx + gw + 20, gy + gh, INK, 2.5); s.ln(gx, gy + gh, gx, gy - 14, INK, 2.5)
s.ln(gx, gy + gh, gx + gw, gy, A, 4)
px, py = gx + gw / 2, gy + gh / 2
s.ln(px, py, px, gy + gh, GREY, 2, '5 4'); s.ln(gx, py, px, py, GREY, 2, '5 4')
dot(s, px, py, RED, 7)
lab(s, px + 16, py + 28, '13824 counts = 5.000 bar', RED, 'start', 17, 'bold')
for f, r, e in [(0, '0', '0'), (0.5, '13824', '5'), (1, '27648', '10')]:
    lab(s, gx + f * gw, gy + gh + 24, r, INK, 'middle', 17)
    lab(s, gx - 10, gy + gh - f * gh + 6, e, INK, 'end', 17)
lab(s, gx + gw / 2, gy + gh + 50, 'Raw count, S7 1500 range 0 to 27648', A2, 'middle', 17, 'bold')
lab(s, 40, gy + gh / 2 - 20, 'Bar', A2, 'middle', 17, 'bold')
fig(slug, 'plc-analog-scaling-raw-count-signal-chain-diagram',
    'PLC analog scaling diagram: 12 mA becomes raw count 13824 and 5.000 bar on the HMI',
    'Diagram by Instrumentation Blog of the signal chain from a 0 to 10 bar transmitter through the ADC raw count 13824 to 5.000 bar after linear scaling.',
    'What Is a Raw Count and Why Does a PLC Use One?', s.svg())

s = S(600, 'PLC analog scaling check flowchart: confirm raw count range per module, range check before scaling, fault bit and last good value')
s.head('PLC Analog Scaling Check Before Every Block', A2)
s.box(170, 56, 460, 56, ['1. Read the raw count from the AI register'], L, A2, size=17)
s.ar(400, 112, 400, 132, A2)
s.box(150, 134, 500, 100, ['2. Confirm the module raw range', 'S7 1500: 0 to 27648', 'ControlLogix: 0 to 32767', 'Micro820: 0 to 4095'], L, A2, size=17)
s.ar(400, 234, 400, 256, A2)
s.dia(400, 312, 340, 108, ['Raw within RawMin', 'to RawMax?'], '#fff7e6', A2, 17)
s.ar(230, 312, 196, 312, A2); lab(s, 214, 302, 'No', RED, 'middle', 17, 'bold')
s.box(10, 262, 184, 100, ['Fault bit on', 'hold last good', 'or fail safe'], '#fff1f2', RED, size=17)
s.ar(400, 366, 400, 396, A2); lab(s, 412, 388, 'Yes', GREEN, 'start', 17, 'bold')
s.box(200, 398, 400, 56, ['3. Apply the scaling formula'], A, A2, '#ffffff', 17)
s.ar(400, 454, 400, 474, A2)
s.box(200, 476, 400, 56, ['4. EU to HMI and control logic'], L, A2, size=17)
s.box(612, 262, 178, 100, ['NAMUR fault', 'below 3.6 mA', 'or above 21 mA'], '#ffffff', GREY, size=17)
lab(s, 400, 572, 'Wrong raw range gives wrong readings even with correct wiring', A2, 'middle', 17, 'bold')
fig(slug, 'plc-analog-scaling-range-check-flowchart',
    'PLC analog scaling flowchart with raw count range check, fault bit and last good value',
    'Diagram by Instrumentation Blog of a safe scaling routine: confirm the module raw count range, check the raw value first, then scale or set a fault bit.',
    'Common Scaling Mistakes and How to Avoid Them', s.svg())

s = S(600, 'PLC analog scaling worked examples: 13824 counts to 5.000 bar, 8192 counts to 125.0 m3/h, 75 percent to 20736 counts')
s.head('PLC Analog Scaling Worked Examples', A2)
card(s, 10, 58, 252, ['S7 1500, 0 to 10 bar', 'Raw 13824 of 27648', '= 0.5000 × 10', '*5.000 bar', '12.00 mA'], A2, L, 17, 30, 'Pressure')
card(s, 274, 58, 252, ['ControlLogix, 0 to 500', 'Raw 8192 of 32767', '= 0.25001 × 500', '*125.0 m³/h', '8.00 mA'], A2, L, 17, 30, 'Flow')
card(s, 538, 58, 252, ['S7 1500 AO output', '75 % valve position', '= 0.75 × 27648', '*Raw 20736', '16.00 mA'], A2, L, 17, 30, 'Reverse, AO')
lab(s, 400, 318, 'Resolution = Span EU ÷ Span Raw, 0 to 10 bar', A2, 'middle', 19, 'bold')
rect(s, 30, 340, 740, 70, L, A2, 2, 10)
lab(s, 50, 368, 'S7 1500, 27648 counts', A2, 'start', 17, 'bold'); lab(s, 50, 394, '10 ÷ 27648', INK, 'start', 17)
lab(s, 750, 382, '0.362 mbar per count', A2, 'end', 20, 'bold')
rect(s, 30, 422, 740, 70, '#ffffff', A2, 2, 10)
lab(s, 50, 450, 'Micro820, 4095 counts', A2, 'start', 17, 'bold'); lab(s, 50, 476, '10 ÷ 4095', INK, 'start', 17)
lab(s, 750, 464, '2.44 mbar per count', A2, 'end', 20, 'bold')
s.box(30, 512, 740, 60, ['27648 ÷ 4095 = 6.75 times finer resolution'], A, A2, '#ffffff', 19)
fig(slug, 'plc-analog-scaling-worked-examples-infographic',
    'PLC analog scaling worked examples: 13824 counts is 5 bar, 8192 counts is 125 m3/h',
    'Diagram by Instrumentation Blog of three scaling examples, pressure and flow from raw counts and a reverse AO value of 20736, plus resolution per count.',
    'Worked Examples: Three Common Applications', s.svg())

# ================= 6. Control valve noise =================
slug = 'control-valve-noise-prediction-reduction'
A, A2, L = '#dc2626', '#7f1d1d', '#fef2f2'

s = S(580, 'Control valve noise sources: gas jet and shock cells at the vena contracta, sound radiating through the downstream pipe wall, measured 1 m downstream and 1 m from pipe')
s.head('Where Control Valve Noise Comes From', A2)
py0, py1 = 190, 250
rect(s, 10, py0, 150, 60, '#e0f2fe', GREY, 2)
rect(s, 300, py0 - 6, 490, 72, '#e0f2fe', GREY, 4)
rect(s, 150, 140, 160, 160, '#f3f4f6', A2, 3, 30)
s.ln(230, 140, 230, 80, INK, 5); rect(s, 190, 64, 80, 20, '#e5e7eb', A2, 2)
s.ln(150, 220, 175, 220, BLUE, 3)
s.raw(f'<path d="M 200 212 Q 260 214 300 205 L 300 235 Q 260 226 200 228 Z" fill="#fecaca" stroke="{A}" stroke-width="2"/>')
rect(s, 196, 196, 8, 48, A2, A2, 1, 0)
for k in range(5):
    x = 316 + k * 30
    poly(s, [(x, 220), (x + 12, 212), (x + 24, 220), (x + 12, 228)], 'none', A, 2)
for k in range(4):
    x = 480 + k * 70
    path(s, f'M {x} {py0 - 14} q 14 -14 28 0', 'none', A, 2.5)
    path(s, f'M {x} {py0 - 26} q 14 -18 28 0', 'none', A, 2)
    path(s, f'M {x} {py1 + 14} q 14 14 28 0', 'none', A, 2.5)
    path(s, f'M {x} {py1 + 26} q 14 18 28 0', 'none', A, 2)
lab(s, 80, 182, 'Inlet gas', GREY, 'middle', 17, 'bold')
lab(s, 410, 308, 'Shock cells in the jet', A2, 'middle', 17, 'bold')
s.ln(388, 290, 388, 232, GREY, 1.5)
lab(s, 600, 128, 'Sound leaves through the pipe wall', A2, 'middle', 17, 'bold')
mx, my = 530, 400
circ(s, mx, my, 12, '#ffffff', A2, 3)
s.ln(mx, my + 12, mx, my + 40, A2, 3)
lab(s, mx + 22, my + 4, 'Sound meter,', A2, 'start', 17, 'bold'); lab(s, mx + 22, my + 26, 'A weighting', A2, 'start', 17, 'bold')
s.ar(mx, 260, mx, my - 14, INK, 2); s.ar(mx, my - 14, mx, 260, INK, 2)
lab(s, mx + 12, 336, '1 m from pipe', INK, 'start', 17)
s.ln(310, 316, 310, 344, GREY, 2)
s.ar(312, 330, mx - 4, 330, INK, 2); s.ar(mx - 4, 330, 312, 330, INK, 2)
lab(s, 420, 354, '1 m downstream', INK, 'middle', 17)
s.box(10, 450, 252, 112, ['Mechanical', 'plug or stem rattles', 'in worn guides'], '#ffffff', A2, size=17)
s.box(274, 450, 252, 112, ['Aerodynamic', 'gas jet, shock cells,', 'most common'], A, A2, '#ffffff', 17)
s.box(538, 450, 252, 112, ['Hydrodynamic', 'liquid turbulence,', 'cavitation crackle'], '#ffffff', A2, size=17)
fig(slug, 'control-valve-noise-sources-measuring-point-diagram',
    'Control valve noise sources diagram with gas jet, shock cells and 1 m measuring point',
    'Diagram by Instrumentation Blog of where control valve noise is born in the jet and shock cells, how it leaves through the downstream pipe wall and where it is measured.',
    'Where Does the Sound Come From?', s.svg())

s = S(600, 'Noisy control valve troubleshooting flowchart: identify the sound, compare with sizing sheet, source or path treatment above 110 dBA')
s.head('Noisy Control Valve Troubleshooting Flowchart', A2)
s.dia(400, 104, 330, 90, ['What does the', 'valve sound like?'], '#fff7e6', A2, 17)
s.pl([(235, 104), (135, 104), (135, 158)], A2, 2.5)
s.ar(400, 149, 400, 158, A2)
s.pl([(565, 104), (665, 104), (665, 158)], A2, 2.5)
for x, a, b, c in [(10, 'Pure tone with travel', 'Mechanical', 'fix the guiding'), (275, 'Hiss or roar', 'Aerodynamic', 'check ratio, velocity'),
                   (540, 'Liquid crackling', 'Cavitation', 'IEC 60534 8 4 check')]:
    s.box(x, 160, 250, 110, [a, b, c], L, A2, size=17)
for x in (135, 400, 665): s.ln(x, 270, x, 290, A2, 2.5)
s.ln(135, 290, 665, 290, A2, 2.5); s.ar(400, 290, 400, 308, A2)
s.box(150, 310, 500, 60, ['Compare real pressures with the sizing', 'sheet, a higher drop means more noise'], L, A2, size=17)
s.ar(400, 370, 400, 390, A2)
s.dia(400, 436, 330, 90, ['Predicted level', 'above 110 dBA?'], '#fff7e6', A2, 17)
s.pl([(235, 436), (135, 436), (135, 488)], A2, 2.5); lab(s, 185, 426, 'Yes', A2, 'middle', 17, 'bold')
s.pl([(565, 436), (665, 436), (665, 488)], A2, 2.5); lab(s, 615, 426, 'No', A2, 'middle', 17, 'bold')
s.box(10, 490, 300, 92, ['Source treatment', 'low noise trim, diffuser,', '10 to 30 dBA or more'], A, A2, '#ffffff', 17)
s.box(490, 490, 300, 92, ['Path treatment', 'heavier pipe, lagging,', 'a few dBA, low cost'], L, A2, size=17)
fig(slug, 'control-valve-noise-troubleshooting-flowchart',
    'Control valve noise troubleshooting flowchart: mechanical, aerodynamic or cavitation, then source or path',
    'Diagram by Instrumentation Blog of the noisy valve routine: identify the sound type, compare with the sizing sheet, then choose source treatment above 110 dBA.',
    'Troubleshooting a Noisy Valve', s.svg())

s = S(580, 'Control valve noise example: 96 dBA at 1 m minus 6 trim minus 4 pipe and lagging minus 3.01 for 2 m equals 83.0 dBA, 2.0 dBA below 85')
s.head('Control Valve Noise Prediction Example: 83.0 dBA', A2)
x0, k, base = 150, 0, 60
def ybar(v): return 440 - (v - 60) * 9
bars = [('At 1 m', 96, 0, 96), ('Trim', 96, 90, 6), ('Pipe, lagging', 90, 86, 4), ('Distance 2 m', 86, 82.99, 3.01), ('At 2 m', 82.99, 0, 83.0)]
for i, (nm, top, bot, v) in enumerate(bars):
    x = 70 + i * 140
    if bot == 0:
        rect(s, x, ybar(top), 100, 440 - ybar(top), A if i == 4 else '#fca5a5', A2, 2)
        if i == 4: lab(s, x + 50, ybar(top) + 30, f'{v:.1f} dBA', '#ffffff', 'middle', 18, 'bold')
        else: lab(s, x + 50, ybar(top) - 10, '96 dBA', A2, 'middle', 18, 'bold')
    else:
        rect(s, x, ybar(top), 100, ybar(bot) - ybar(top), '#ffffff', A2, 2, 0, '5 4')
        lab(s, x + 50, ybar(top) - 10, f'minus {v:g}', A2, 'middle', 17, 'bold')
    lab(s, x + 50, 466, nm, INK, 'middle', 17, 'bold')
s.ln(50, 440, 760, 440, INK, 2.5)
y85 = ybar(85)
s.ln(50, y85, 760, y85, GREEN, 2.5, '8 5')
lab(s, 180, y85 - 8, '85 dBA limit', GREEN, 'start', 17, 'bold')
lab(s, 50, 72, 'Bars start at 60 dBA', GREY, 'start', 17)
s.box(20, 486, 370, 80, ['Level at 2 m', '96 minus 6 minus 4 minus 3.01', '= 83.0 dBA, 2.0 below limit'], L, A2, size=17)
s.box(410, 486, 370, 80, ['Two valves at 85 dBA', '10 × log10(2 × 10^8.5)', '= 88.0 dBA, not 170'], L, A2, size=17)
fig(slug, 'control-valve-noise-prediction-example-infographic',
    'Control valve noise prediction: 96 dBA at 1 m falls to 83.0 dBA at 2 m',
    'Diagram by Instrumentation Blog of the worked noise example: 96 dBA minus 6 for trim, 4 for pipe and lagging and 3.01 for 2 m gives 83.0 dBA.',
    'Predicting Control Valve Noise With IEC 60534', s.svg())


# ================= 7. Strain gauge =================
slug = 'strain-gauge-working-principle'
A, A2, L = '#16a34a', '#14532d', '#f0fdf4'

def resistor_h(s, x1, x2, y, c=INK, n=6):
    w = (x2 - x1) / (n * 2)
    pts = [(x1, y)] + [(x1 + w * (2 * i + 1), y + (-10 if i % 2 == 0 else 10)) for i in range(n)] + [(x2, y)]
    s.pl(pts, c, 2.5, False)

s = S(560, 'Bonded foil strain gauge diagram: constantan zigzag grid on a flexible backing with solder tabs, bonded on a beam in tension')
s.head('Bonded Foil Strain Gauge Construction', A2)
rect(s, 40, 80, 380, 220, '#fef9c3', '#a16207', 2.5, 8)
pts = []
for i in range(8):
    y = 120 + i * 20
    if i % 2 == 0: pts += [(110 if i else 90, y), (380, y)]
    else: pts += [(380, y), (110, y)]
pts.append((90, 260))
s.pl(pts, A2, 4, False)
rect(s, 52, 108, 40, 26, '#f59e0b', '#92400e', 2, 3)
rect(s, 52, 248, 40, 26, '#f59e0b', '#92400e', 2, 3)
s.ln(52, 121, 20, 121, INK, 3); s.ln(52, 261, 20, 261, INK, 3)
s.ar(120, 322, 372, 322, A, 3); s.ar(372, 322, 120, 322, A, 3)
lab(s, 246, 348, 'Gauge axis: strain sensed here', A2, 'middle', 17, 'bold')
lab(s, 40, 392, 'Constantan foil grid', A2, 'start', 17, 'bold')
lab(s, 40, 416, 'long zigzag along the axis', INK, 'start', 17)
lab(s, 40, 452, 'Flexible backing, solder tabs', A2, 'start', 17, 'bold')
lab(s, 40, 476, 'leads go to the bridge', INK, 'start', 17)
s.ln(470, 70, 470, 290, '#9ca3af', 1); rect(s, 478, 120, 22, 166, '#d1d5db', GREY, 2)
for yy in range(126, 280, 16): s.ln(478, yy + 12, 500, yy, GREY, 1.5)
rect(s, 500, 200, 270, 40, '#e5e7eb', INK, 2.5)
rect(s, 560, 191, 100, 9, A, A2, 2)
s.ar(752, 130, 752, 196, RED, 3)
lab(s, 762, 150, 'F', RED, 'start', 20, 'bold')
lab(s, 610, 178, 'Gauge on top', A2, 'middle', 17, 'bold')
lab(s, 635, 268, 'Top surface in tension', INK, 'middle', 17)
s.box(480, 300, 300, 120, ['Stretched foil', 'gets longer and', 'narrower, so R rises'], L, A2, size=17)
s.box(20, 500, 760, 48, ['Resistance change is tiny: 500 µε on 120 Ω is about 0.12 Ω'], A, A2, '#ffffff', 18)
fig(slug, 'strain-gauge-bonded-foil-construction-diagram',
    'Bonded strain gauge diagram with constantan foil grid, backing, solder tabs and beam in tension',
    'Diagram by Instrumentation Blog of a bonded foil strain gauge: a constantan zigzag grid on a flexible backing that stretches with the beam surface it is glued to.',
    'What is a Strain Gauge?', s.svg())

s = S(600, 'Strain gauge working principle flowchart: force, surface strain, foil resistance change, Wheatstone bridge, voltage output')
s.head('Strain Gauge Working Principle Flowchart', A2)
st = [('Force or pressure on the structure', 'beam, load cell or diaphragm'), ('Surface strain ε', 'the bonded foil stretches with it'),
      ('Foil longer and narrower', 'ΔR = R × GF × ε'), ('Wheatstone bridge', 'turns ΔR into a small voltage'),
      ('Amplifier and conditioning', 'reading of force, weight or pressure')]
for i, (a, b) in enumerate(st):
    y = 56 + i * 92
    s.box(40, y, 400, 70, [a, b], A if i == 3 else L, A2, '#ffffff' if i == 3 else A2, 17)
    if i < 4: s.ar(240, y + 70, 240, y + 90, A2)
s.ln(440, 367, 470, 367, A2, 2.5)
for i, (h, a, b) in enumerate([('Quarter bridge', '1 active gauge,', 'drifts with temperature'), ('Half bridge', '2 active gauges', ''),
                               ('Full bridge', '4 active gauges, best', 'output, cancels drift')]):
    y = 230 + i * 118
    lines = [h, a] + ([b] if b else [])
    s.box(500, y, 280, 100, lines, A if i == 2 else '#ffffff', A2, '#ffffff' if i == 2 else A2, 17)
s.pl([(470, 280), (470, 516)], A2, 2.5, False)
for i in range(3): s.ar(470, 280 + i * 118, 498, 280 + i * 118, A2)
lab(s, 640, 200, 'Bridge options', A2, 'middle', 19, 'bold')
fig(slug, 'strain-gauge-working-principle-flowchart',
    'Strain gauge working principle flowchart from force and strain to resistance change and bridge output',
    'Diagram by Instrumentation Blog of how a strain gauge works: strain changes foil resistance by R × GF × ε and a Wheatstone bridge turns it into a voltage.',
    'Strain Gauge Working Principle: Gauge Factor Formula and Applications', s.svg())

s = S(560, 'Strain gauge gauge factor example: 120 ohm, GF 2.1, 500 microstrain gives 0.126 ohm; foil GF 2.0 to 2.2 versus semiconductor 20 to 40')
s.head('Strain Gauge Factor Formula and Example', A2)
s.box(20, 56, 760, 56, ['GF = (ΔR ÷ R) ÷ ε,  so  ΔR = R × GF × ε'], L, A2, size=20)
card(s, 20, 128, 370, ['R = 120 Ω, GF = 2.1', 'ε = 500 µε = 0.0005', '120 × 2.1 × 0.0005', '*ΔR = 0.126 Ω'], A2, L, 18, 32, 'Worked example')
card(s, 410, 128, 370, ['0.126 ÷ 120 = 0.00105', '*0.105 % resistance change', 'too small for an ohmmeter,', 'so a bridge is used'], A2, L, 18, 32, 'How small is it?')
lab(s, 400, 340, 'Typical gauge factor', A2, 'middle', 19, 'bold')
x0, k = 220, 520 / 40
s.ln(x0, 450, x0 + 520, 450, INK, 2)
for v in range(0, 41, 10):
    s.ln(x0 + v * k, 450, x0 + v * k, 458, INK, 2); lab(s, x0 + v * k, 478, str(v), INK, 'middle', 17)
rect(s, x0, 360, 2.2 * k, 34, A, A2, 2)
rect(s, x0 + 20 * k, 404, 20 * k, 34, '#86efac', A2, 2)
lab(s, 206, 383, 'Metal foil', A2, 'end', 17, 'bold'); lab(s, 206, 427, 'Semiconductor', A2, 'end', 17, 'bold')
lab(s, x0 + 2.2 * k + 10, 383, '2.0 to 2.2, linear, robust', INK, 'start', 17)
lab(s, x0 + 20 * k - 10, 427, '20 to 40', INK, 'end', 17, 'bold')
lab(s, 400, 526, 'Semiconductor gauges are more sensitive but less linear and drift more', A2, 'middle', 17)
fig(slug, 'strain-gauge-factor-formula-example-infographic',
    'Strain gauge factor example: 120 ohm, GF 2.1 and 500 microstrain give 0.126 ohm',
    'Diagram by Instrumentation Blog of the gauge factor formula with the worked example of 0.126 ohm, and foil versus semiconductor gauge factors.',
    'Gauge Factor Formula', s.svg())

# ================= 8. Flow with level sensors =================
slug = 'measure-flow-rate-level-sensors'
A, A2, L = '#0891b2', '#164e63', '#ecfeff'
W_ = '#a5f3fc'

s = S(560, 'Level sensors measuring open channel flow over a weir: radar sensor upstream, head H above the crest, nappe and flow formula')
s.head('Level Sensors Measuring Flow Over a Weir', A2)
s.raw(f'<path d="M 20 250 L 400 250 Q 450 252 478 290 Q 510 330 528 420 L 790 420 L 790 450 L 20 450 Z" fill="{W_}" stroke="none"/>')
s.raw(f'<path d="M 20 250 L 400 250 Q 450 252 478 290" fill="none" stroke="{A}" stroke-width="2.5"/>')
s.raw(f'<path d="M 486 296 Q 512 330 528 420" fill="none" stroke="{A}" stroke-width="2.5"/>')
s.ln(10, 450, 790, 450, INK, 4)
rect(s, 470, 310, 14, 140, '#6b7280', INK, 2)
s.ln(150, 310, 470, 310, GREY, 2, '6 5')
s.ar(270, 300, 270, 256, A2, 2.5); s.ar(270, 260, 270, 306, A2, 2.5)
lab(s, 282, 290, 'Head H', A2, 'start', 18, 'bold')
rect(s, 150, 96, 90, 40, A, A2, 2, 6)
lab(s, 195, 122, 'Radar', '#ffffff', 'middle', 17, 'bold')
s.ln(120, 116, 150, 116, INK, 3); s.ln(120, 70, 120, 450, INK, 3)
poly(s, [(180, 136), (210, 136), (240, 246), (150, 246)], 'none', A, 1.5)
s.ln(195, 136, 195, 246, A, 2, '4 4')
lab(s, 255, 112, 'Times the echo from the surface', INK, 'start', 17)
lab(s, 462, 302, 'Crest', INK, 'end', 17, 'bold')
lab(s, 560, 370, 'Free falling nappe', A2, 'start', 17, 'bold')
lab(s, 500, 470, 'Weir plate', INK, 'middle', 17, 'bold')
lab(s, 80, 400, 'Flow', A2, 'middle', 18, 'bold'); s.ar(60, 420, 120, 420, A2, 3)
lab(s, 330, 386, 'Drawdown near', GREY, 'middle', 17); lab(s, 330, 408, 'the crest: avoid', GREY, 'middle', 17)
s.box(560, 60, 220, 96, ['Weir formula', 'Q = 3.33 × L × H^1.5', 'cfs, L and H in ft'], L, A2, size=17)
s.box(20, 490, 760, 56, ['Sensor sits upstream, several times the maximum head from the crest'], A, A2, '#ffffff', 18)
fig(slug, 'level-sensors-weir-flow-measurement-diagram',
    'Level sensors measuring flow over a weir: radar sensor, head H above crest and nappe',
    'Diagram by Instrumentation Blog of open channel flow measurement: a radar level sensor upstream measures the head above the weir crest and the formula gives flow.',
    'How Level Sensors Measure Flow', s.svg())

s = S(600, 'Weir or flume selection flowchart: solids and debris, low flow accuracy, free flow and level installation checks')
s.head('Weir or Flume Selection Flowchart', A2)
s.box(250, 54, 300, 52, ['Open channel to measure'], L, A2, size=18)
s.ar(400, 106, 400, 124, A2)
s.dia(400, 172, 330, 92, ['Solids, sediment', 'or debris?'], '#fff7e6', A2, 17)
s.pl([(565, 172), (665, 172), (665, 224)], A2, 2.5); lab(s, 610, 162, 'Yes', A2, 'middle', 17, 'bold')
s.box(540, 226, 250, 120, ['Flume', 'self cleaning, low', 'head loss, Parshall', 'is most common'], A, A2, '#ffffff', 17)
s.ar(400, 218, 400, 252, A2); lab(s, 412, 242, 'No', A2, 'start', 17, 'bold')
s.dia(400, 298, 300, 88, ['Low flows', 'matter most?'], '#fff7e6', A2, 17)
s.pl([(250, 298), (135, 298), (135, 352)], A2, 2.5); lab(s, 192, 288, 'Yes', A2, 'middle', 17, 'bold')
s.ar(400, 342, 400, 352, A2); lab(s, 418, 340, 'No', A2, 'start', 17, 'bold')
s.box(20, 354, 230, 86, ['V notch weir', 'best low flow', 'sensitivity'], L, A2, size=17)
s.box(285, 354, 230, 86, ['Rectangular or', 'Cipolletti weir', 'clean water'], L, A2, size=17)
s.box(540, 364, 250, 76, ['Level at 2/3 of the', 'converging section'], '#ffffff', A2, size=17)
s.ar(665, 346, 665, 362, A2)
for x in (135, 400, 665): s.ln(x, 440, x, 466, A2, 2.5)
s.ln(135, 466, 665, 466, A2, 2.5); s.ar(400, 466, 400, 486, A2)
s.box(60, 488, 680, 92, ['Check before trusting the reading', 'free flow, level crest or floor, calm approach,', 'no sediment, sensor at the right point'], L, A2, size=17)
fig(slug, 'level-sensors-weir-or-flume-selection-flowchart',
    'Weir or flume selection flowchart for open channel flow with level sensors',
    'Diagram by Instrumentation Blog of choosing a weir or flume: flumes for solids and debris, V notch weirs for low flows and rectangular or Cipolletti weirs for clean water.',
    'Weirs vs Flumes: When to Use Each', s.svg())

s = S(600, 'Weir flow formulas with example at H 0.5 ft and L 2 ft: rectangular 2.35 cfs, 90 degree V notch 0.446 cfs, Cipolletti 2.38 cfs, Parshall flume')
s.head('Weir and Flume Flow Formulas With Example', A2)
def panel(x, title, formula, ex, res, shape):
    rect(s, x, 56, 185, 380, L, A2, 2.5, 12)
    lab(s, x + 92, 86, title, A2, 'middle', 18, 'bold')
    shape(x + 92)
    lab(s, x + 92, 270, formula, INK, 'middle', 17, 'bold')
    for i, e in enumerate(ex): lab(s, x + 92, 316 + i * 26, e, INK, 'middle', 17)
    lab(s, x + 92, 412, res, A2, 'middle', 20, 'bold')
def sh_rect(c):
    rect(s, c - 70, 150, 140, 50, W_, A, 1.5)
    rect(s, c - 70, 200, 140, 36, '#9ca3af', INK, 2)
    s.ln(c - 70, 110, c - 70, 236, INK, 4); s.ln(c + 70, 110, c + 70, 236, INK, 4)
    lab(s, c, 136, 'suppressed', INK, 'middle', 17)
def sh_v(c):
    poly(s, [(c - 70, 110), (c - 50, 110), (c, 210), (c + 50, 110), (c + 70, 110), (c + 70, 236), (c - 70, 236)], '#9ca3af', INK, 2)
    poly(s, [(c - 30, 150), (c + 30, 150), (c, 210)], W_, A, 1.5)
    lab(s, c, 130, '90°', INK, 'middle', 17, 'bold')
def sh_cip(c):
    poly(s, [(c - 70, 110), (c - 52, 110), (c - 38, 200), (c + 38, 200), (c + 52, 110), (c + 70, 110), (c + 70, 236), (c - 70, 236)], '#9ca3af', INK, 2)
    poly(s, [(c - 44, 160), (c + 44, 160), (c + 38, 200), (c - 38, 200)], W_, A, 1.5)
    lab(s, c, 140, '1 : 4 sides', INK, 'middle', 17)
def sh_flume(c):
    poly(s, [(c - 75, 120), (c - 20, 150), (c - 20, 180), (c - 75, 210)], W_, A, 2)
    poly(s, [(c + 75, 120), (c + 20, 150), (c + 20, 180), (c + 75, 210)], W_, A, 2)
    rect(s, c - 20, 150, 40, 30, W_, A, 2)
    lab(s, c, 236, 'top view', GREY, 'middle', 17)
panel(10, 'Rectangular', 'Q = 3.33 L H^1.5', ['L = 2 ft', 'H = 0.5 ft'], '2.35 cfs', sh_rect)
panel(205, 'V notch 90°', 'Q = 2.49 H^2.48', ['no L term', 'H = 0.5 ft'], '0.446 cfs', sh_v)
panel(400, 'Cipolletti', 'Q = 3.367 L H^1.5', ['L = 2 ft', 'H = 0.5 ft'], '2.38 cfs', sh_cip)
panel(595, 'Parshall', 'Q = 4 W H^n', ['n = 1.522 W^0.026', 'W 1 to 8 ft'], 'Free flow', sh_flume)
s.box(10, 452, 780, 60, ['Q in cubic feet per second, L, H and W in feet, example head H = 0.5 ft'], L, A2, size=17)
s.box(10, 524, 780, 60, ['Field accuracy of weirs and flumes is about ±10 %'], A, A2, '#ffffff', 18)
fig(slug, 'level-sensors-weir-flume-flow-formulas-infographic',
    'Weir flow formulas: rectangular, 90 degree V notch, Cipolletti and Parshall flume with example',
    'Diagram by Instrumentation Blog of the weir and flume formulas, worked at a head of 0.5 ft and crest length of 2 ft, giving 2.35, 0.446 and 2.38 cfs.',
    'Weirs: Types and Formulas', s.svg())

# ================= 9. Electrical units =================
slug = 'electrical-units-of-measure-explained'
A, A2, L = '#ea580c', '#7c2d12', '#fff7ed'

s = S(560, 'Electrical units of measure on one circuit: 12 V source, 6 ohm resistor, 2 A current, 24 W power, 0.167 S conductance')
s.head('Electrical Units of Measure on One Circuit', A2)
rect(s, 60, 110, 300, 300, 'none', INK, 3)
rect(s, 40, 220, 40, 80, '#ffffff', '#ffffff', 0)
s.ln(40, 236, 80, 236, INK, 4); s.ln(50, 252, 70, 252, INK, 4); s.ln(40, 268, 80, 268, INK, 4); s.ln(50, 284, 70, 284, INK, 4)
lab(s, 96, 264, '12 V', A2, 'start', 20, 'bold')
rect(s, 330, 200, 60, 120, '#ffffff', '#ffffff', 0)
s.pl([(360, 200), (360, 210), (345, 220), (375, 236), (345, 252), (375, 268), (345, 284), (375, 300), (360, 310), (360, 320)], INK, 3, False)
lab(s, 290, 264, '6 Ω', A2, 'end', 20, 'bold')
circ(s, 210, 110, 24, L, A2, 3)
lab(s, 210, 117, 'A', A2, 'middle', 20, 'bold')
lab(s, 210, 72, '2 A', A2, 'middle', 20, 'bold')
s.ar(160, 430, 260, 430, A2, 2.5)
lab(s, 210, 458, 'Current flows', A2, 'middle', 17)
rows = [('Voltage', 'V = I × R', '2 × 6 = 12 V'), ('Current', 'I = V ÷ R', '12 ÷ 6 = 2 A'), ('Resistance', 'R = V ÷ I', '12 ÷ 2 = 6 Ω'),
        ('Power', 'P = V × I', '12 × 2 = 24 W'), ('Conductance', 'G = 1 ÷ R', '1 ÷ 6 = 0.167 S')]
for i, (q, f, e) in enumerate(rows):
    y = 70 + i * 76
    rect(s, 420, y, 360, 64, L if i % 2 == 0 else '#ffffff', A2, 2, 10)
    lab(s, 436, y + 26, q, A2, 'start', 18, 'bold'); lab(s, 764, y + 26, f, INK, 'end', 17, 'bold')
    lab(s, 764, y + 52, e, INK, 'end', 17)
s.box(20, 486, 760, 56, ['Most electrical formulas are Ohm law V = I × R rearranged'], A, A2, '#ffffff', 18)
fig(slug, 'electrical-units-of-measure-ohm-law-circuit-diagram',
    'Electrical units of measure on one circuit: volt, ampere, ohm, watt and siemens',
    'Diagram by Instrumentation Blog of one 12 V circuit with a 6 ohm resistor and 2 A current, showing voltage, current, resistance, power and conductance.',
    '10 Standard Electrical Unit Calculators', s.svg())

s = S(600, 'SI prefix conversion flowchart: find the power of ten of each prefix, subtract, shift the decimal point; 1 MHz equals 1000 kHz')
s.head('SI Prefix Conversion Flowchart', A2)
lad = [('T', '12'), ('G', '9'), ('M', '6'), ('k', '3'), ('none', '0'), ('c', 'minus 2'), ('m', 'minus 3'), ('µ', 'minus 6'), ('n', 'minus 9'), ('p', 'minus 12')]
lab(s, 120, 74, 'Prefix, power of 10', A2, 'middle', 17, 'bold')
for i, (pf, pw) in enumerate(lad):
    y = 88 + i * 46
    rect(s, 20, y, 70, 38, A if pf in ('M', 'k') else L, A2, 2, 6)
    lab(s, 55, y + 26, pf, '#ffffff' if pf in ('M', 'k') else A2, 'middle', 18, 'bold')
    lab(s, 102, y + 26, pw, INK, 'start', 17)
steps = [('1. Note the from prefix', 'and its power of ten'), ('2. Note the to prefix', 'and its power of ten'),
         ('3. Subtract: from minus to', 'gives the number of places'), ('4. Shift the decimal point', 'to the right if positive')]
for i, (a, b) in enumerate(steps):
    y = 66 + i * 90
    s.box(250, y, 300, 68, [a, b], L, A2, size=17)
    if i < 3: s.ar(400, y + 68, 400, y + 88, A2)
card(s, 570, 66, 215, ['M is 6, k is 3', '6 minus 3 = 3', 'shift 3 places', '*1 MHz = 1,000 kHz'], A2, L, 17, 30, '1 MHz to kHz')
card(s, 570, 254, 215, ['k is 3, none is 0', 'shift 3 places', '*47 kΩ = 47,000 Ω'], A2, L, 17, 30, '47 kΩ to Ω')
s.box(250, 436, 535, 76, ['1 kV = 1,000 V, 1 mA = 0.001 A,', '100 µF = 0.0001 F'], '#ffffff', A2, size=17)
s.box(250, 524, 535, 56, ['Each prefix step of 3 is a factor of 1,000'], A, A2, '#ffffff', 18)
fig(slug, 'electrical-units-of-measure-si-prefix-conversion-flowchart',
    'SI prefix conversion flowchart from tera to pico, 1 MHz to 1000 kHz example',
    'Diagram by Instrumentation Blog of converting electrical units between SI prefixes: find both powers of ten, subtract and shift the decimal point, so 1 MHz is 1,000 kHz.',
    'SI Prefixes: Multiples and Submultiples', s.svg())

s = S(560, 'The 10 standard electrical units of measure: volt, ampere, ohm, siemens, farad, coulomb, henry, watt, ohm for impedance, hertz with formulas')
s.head('The 10 Standard Electrical Units of Measure', A2)
table(s, 20, 50, [(200, 'Quantity'), (170, 'Unit'), (110, 'Symbol'), (280, 'Formula')],
      [('Voltage', 'Volt', 'V', 'V = I × R'), ('Current', 'Ampere', 'I', 'I = V ÷ R'), ('Resistance', 'Ohm', 'R, Ω', 'R = V ÷ I'),
       ('Conductance', 'Siemens', 'G', 'G = 1 ÷ R'), ('Capacitance', 'Farad', 'C', 'C = Q ÷ V'), ('Charge', 'Coulomb', 'Q', 'Q = C × V'),
       ('Inductance', 'Henry', 'L', 'VL = minus L × di/dt'), ('Power', 'Watt', 'W', 'P = V × I = I² × R'),
       ('Impedance', 'Ohm', 'Z', 'Z² = R² + X²'), ('Frequency', 'Hertz', 'Hz', 'f = 1 ÷ T')], A, A2, L, 44, 17)
fig(slug, 'electrical-units-of-measure-10-standard-units-infographic',
    'Electrical units of measure table: volt, ampere, ohm, siemens, farad, henry, watt, hertz',
    'Diagram by Instrumentation Blog of the 10 standard electrical units of measure with their symbols and formulas, from the volt and ampere to the henry and hertz.',
    'The 10 Standard Electrical Units of Measure', s.svg())

# ================= 10. Ceramic resonator =================
slug = 'ceramic-resonator-working-applications'
A, A2, L = '#e11d48', '#881337', '#fff1f2'

def coil(s, x1, y, n=4, r=12, c=INK):
    d = f'M {x1} {y} ' + ' '.join(f'a {r} {r} 0 0 1 {2 * r} 0' for _ in range(n))
    path(s, d, 'none', c, 3)
def cap_v(s, x, y, c=INK, h=44):
    s.ln(x - 6, y - h / 2, x - 6, y + h / 2, c, 4); s.ln(x + 6, y - h / 2, x + 6, y + h / 2, c, 4)

s = S(580, 'Ceramic resonator equivalent circuit: motional inductance L1, motional capacitance C1 and motional resistance R1 in series, shunt capacitance C0 in parallel')
s.head('Ceramic Resonator Equivalent Circuit Model', A2)
ty, by = 150, 290
dot(s, 90, 220, INK, 7); dot(s, 710, 220, INK, 7)
lab(s, 80, 200, 'Pin 1', A2, 'end', 17, 'bold'); lab(s, 720, 200, 'Pin 2', A2, 'start', 17, 'bold')
s.ln(90, 220, 170, 220, INK, 3); s.ln(630, 220, 710, 220, INK, 3)
s.ln(170, ty, 170, by, INK, 3); s.ln(630, ty, 630, by, INK, 3)
s.ln(170, ty, 230, ty, INK, 3); coil(s, 230, ty, 4, 12); s.ln(326, ty, 380, ty, INK, 3)
cap_v(s, 392, ty); s.ln(404, ty, 460, ty, INK, 3)
resistor_h(s, 460, 560, ty); s.ln(560, ty, 630, ty, INK, 3)
s.ln(170, by, 394, by, INK, 3); cap_v(s, 400, by); s.ln(406, by, 630, by, INK, 3)
lab(s, 278, ty - 26, 'L1', A2, 'middle', 19, 'bold'); lab(s, 398, ty - 32, 'C1', A2, 'middle', 19, 'bold'); lab(s, 510, ty - 26, 'R1', A2, 'middle', 19, 'bold')
lab(s, 400, by + 46, 'C0', A2, 'middle', 19, 'bold')
lab(s, 400, ty + 52, 'Motional branch', GREY, 'middle', 17)
for i, (k, a) in enumerate([('L1', 'mass of the vibrating ceramic'), ('C1', 'compliance, springiness'),
                            ('R1', 'mechanical losses, lower Q'), ('C0', 'electrode shunt capacitance')]):
    x = 20 + (i % 2) * 390; y = 368 + (i // 2) * 52
    rect(s, x, y, 370, 42, L, A2, 2, 8)
    lab(s, x + 14, y + 28, k, A2, 'start', 18, 'bold'); lab(s, x + 60, y + 28, a, INK, 'start', 17)
s.box(20, 486, 760, 76, ['Pulled frequency F = Fr × √(1 + C1 ÷ (C0 + CL))', 'adding load capacitance CL moves F above Fr'], A, A2, '#ffffff', 18)
fig(slug, 'ceramic-resonator-equivalent-circuit-diagram',
    'Ceramic resonator equivalent circuit diagram with L1, C1, R1 motional branch and shunt C0',
    'Diagram by Instrumentation Blog of the ceramic resonator equivalent circuit: L1, C1 and R1 in the motional branch with the shunt capacitance C0 across both pins.',
    'The 4 Elements of the Equivalent Circuit Model', s.svg())

s = S(600, 'Ceramic resonator or quartz crystal selection flowchart: USB, Bluetooth, CAN or RTC timing, tolerance, 2 pin or 3 pin package')
s.head('Ceramic Resonator or Quartz Crystal Flowchart', A2)
s.dia(270, 108, 360, 100, ['USB, Bluetooth, CAN', 'or real time clock?'], '#fff7e6', A2, 17)
s.ar(450, 108, 548, 108, A2); lab(s, 500, 98, 'Yes', A2, 'middle', 17, 'bold')
s.box(550, 70, 235, 76, ['Quartz crystal', '10 to 30 ppm'], '#ffffff', A2, size=17)
s.ar(270, 158, 270, 186, A2); lab(s, 282, 178, 'No', A2, 'start', 17, 'bold')
s.dia(270, 236, 360, 100, ['300 to 5,000 ppm', 'acceptable?'], '#fff7e6', A2, 17)
s.pl([(450, 236), (667, 236), (667, 148)], A2, 2.5); lab(s, 500, 226, 'No', A2, 'middle', 17, 'bold')
s.ar(270, 286, 270, 312, A2); lab(s, 282, 304, 'Yes', A2, 'start', 17, 'bold')
s.box(120, 314, 300, 60, ['Ceramic resonator', 'fast start, lower cost'], A, A2, '#ffffff', 17)
s.ar(270, 374, 270, 394, A2)
s.dia(270, 436, 300, 84, ['Fewer parts', 'wanted?'], '#fff7e6', A2, 17)
s.pl([(120, 436), (90, 436), (90, 500)], A2, 2.5); lab(s, 104, 426, 'No', A2, 'middle', 17, 'bold')
s.pl([(420, 436), (520, 436), (520, 500)], A2, 2.5); lab(s, 470, 426, 'Yes', A2, 'middle', 17, 'bold')
s.box(10, 502, 300, 84, ['2 pin resonator', 'two external caps', 'matched to CL'], L, A2, size=17)
s.box(370, 502, 300, 84, ['3 pin resonator', 'built in load caps,', 'check they match'], L, A2, size=17)
s.box(560, 300, 225, 120, ['Always check', 'temperature range', 'and aging drift'], '#ffffff', GREY, size=17)
fig(slug, 'ceramic-resonator-or-quartz-crystal-selection-flowchart',
    'Ceramic resonator or quartz crystal selection flowchart with 2 pin or 3 pin package choice',
    'Diagram by Instrumentation Blog of choosing between a ceramic resonator and a quartz crystal, then between a 2 pin part and a 3 pin part with built in load capacitors.',
    "Do's and Don'ts of Using a Ceramic Resonator", s.svg())

s = S(580, 'Ceramic resonator vs quartz crystal: tolerance 300 to 5000 ppm vs 10 to 30 ppm, startup 0.3 to 1 ms vs 1 to 10 ms, 30 to 60 percent cheaper')
s.head('Ceramic Resonator vs Quartz Crystal in Numbers', A2)
lab(s, 400, 82, 'Frequency tolerance, ppm (log scale)', A2, 'middle', 19, 'bold')
x0, W = 190, 560
def lx(v): return x0 + W * math.log10(v) / 4
s.ln(x0, 190, x0 + W, 190, INK, 2)
for v, tx in [(1, '1'), (10, '10'), (100, '100'), (1000, '1,000'), (10000, '10,000')]:
    s.ln(lx(v), 190, lx(v), 198, INK, 2); lab(s, lx(v), 218, tx, INK, 'middle', 17)
rect(s, lx(10), 100, lx(30) - lx(10), 34, '#fda4af', A2, 2)
rect(s, lx(300), 144, lx(5000) - lx(300), 34, A, A2, 2)
lab(s, 176, 123, 'Quartz', A2, 'end', 18, 'bold'); lab(s, 176, 167, 'Ceramic', A2, 'end', 18, 'bold')
lab(s, lx(30) + 10, 123, '10 to 30', INK, 'start', 17, 'bold')
lab(s, lx(300) - 10, 167, '300 to 5,000', INK, 'end', 17, 'bold')
lab(s, 400, 262, 'Startup time, ms', A2, 'middle', 19, 'bold')
k = 560 / 10
rect(s, x0 + 0.3 * k, 278, 0.7 * k, 34, A, A2, 2)
rect(s, x0 + 1 * k, 322, 9 * k, 34, '#fda4af', A2, 2)
lab(s, 176, 301, 'Ceramic', A2, 'end', 18, 'bold'); lab(s, 176, 345, 'Quartz', A2, 'end', 18, 'bold')
lab(s, x0 + 1 * k + 10, 301, '0.3 to 1 ms', INK, 'start', 17, 'bold')
lab(s, x0 + 10 * k - 10, 345, '1 to 10 ms', INK, 'end', 17, 'bold')
s.ln(x0, 366, x0 + W, 366, INK, 2)
for v in (0, 2, 4, 6, 8, 10):
    s.ln(x0 + v * k, 366, x0 + v * k, 374, INK, 2); lab(s, x0 + v * k, 394, str(v), INK, 'middle', 17)
for i, (h, a, b) in enumerate([('Cost', '30 to 60 %', 'cheaper'), ('Q factor', 'lower, broader', 'resonance peak'), ('Load caps', 'often built in', '(3 pin types)')]):
    x = 20 + i * 260
    s.box(x, 420, 240, 100, [h, a, b], L, A2, size=17)
s.box(20, 532, 760, 40, ['5,000 ppm = 0.5 %, fine for an LED blink or keypad scan'], A, A2, '#ffffff', 17)
fig(slug, 'ceramic-resonator-vs-quartz-crystal-comparison-infographic',
    'Ceramic resonator vs quartz crystal: 300 to 5000 ppm tolerance and faster startup',
    'Diagram by Instrumentation Blog comparing a ceramic resonator with a quartz crystal: tolerance of 300 to 5,000 ppm against 10 to 30 ppm, startup time, cost and Q factor.',
    'Ceramic Resonator vs Quartz Crystal: Real Numbers', s.svg())

main()
