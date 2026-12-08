import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'

def dot(s, x, y, c='#1a2b4a', r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def rect(s, x, y, w, h, fill='#ffffff', stroke='#1a2b4a', sw=2.5, rx=0, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def circ(s, x, y, r, fill='#ffffff', stroke='#1a2b4a', sw=2.5):
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def ground(s, x, y, c='#1a2b4a'):
    s.ln(x - 18, y, x + 18, y, c, 3); s.ln(x - 11, y + 8, x + 11, y + 8, c, 3); s.ln(x - 4, y + 16, x + 4, y + 16, c, 3)
def card(s, x, y, w, h, big, lines, c, fill='#ffffff', bsize=26):
    rect(s, x, y, w, h, fill, c, 2.5, 10)
    s.t(x + w / 2, y + 38, big, bsize, c, 'bold')
    for i, ln in enumerate(lines): s.t(x + w / 2, y + 68 + i * 23, ln, 17, '#1a2b4a')
def hvalve(s, x, y, c='#1a2b4a', fill='#ffffff'):
    s.raw(f'<polygon points="{x-11},{y-11} {x-11},{y+11} {x},{y}" fill="{fill}" stroke="{c}" stroke-width="2"/>')
    s.raw(f'<polygon points="{x+11},{y-11} {x+11},{y+11} {x},{y}" fill="{fill}" stroke="{c}" stroke-width="2"/>')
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
            s.t(x + w / 2, y + rh / 2 + 6, v, size, A2, 'bold' if j == 0 else 'normal'); x += w
    x = x0
    for w, _ in cols[:-1]:
        x += w; s.ln(x, y0, x, y0 + rh * (len(rows) + 1), A2, 1.5)
def zz_h(s, x1, x2, y, c, n=6, a=10):
    st = (x2 - x1) / n
    pts = [(x1, y)] + [(x1 + st * (i + 0.5), y + (a if i % 2 == 0 else -a)) for i in range(n)] + [(x2, y)]
    s.pl(pts, c, 2.5, False)
def zz_v(s, x, y1, y2, c, n=6, a=10):
    st = (y2 - y1) / n
    pts = [(x, y1)] + [(x + (a if i % 2 == 0 else -a), y1 + st * (i + 0.5)) for i in range(n)] + [(x, y2)]
    s.pl(pts, c, 2.5, False)

# ================= 1. 2 wire 3 wire 4 wire transmitters =================
slug = '2-wire-3-wire-4-wire-transmitters-in-industrial-automation'
A, A2, L = '#0e7490', '#164e63', '#ecfeff'

s = S(600, '2 wire, 3 wire and 4 wire transmitter wiring diagrams showing the power supply, transmitter terminals and PLC analog input')
s.head('2 Wire, 3 Wire and 4 Wire Transmitter Wiring to a PLC', A2)
def txbox(y0, h=115):
    rect(s, 30, y0, 210, h, L, A2, 2.5, 8); s.t(40, y0 + 64, 'Transmitter', 17, A2, 'bold', 'start')
def plcbox(y0, h=115):
    rect(s, 570, y0, 200, h, '#ffffff', A2, 2.5, 8); s.t(700, y0 + 64, 'PLC AI card', 17, A2, 'bold')
def term(x, y, lab, side):
    dot(s, x, y, A2, 5)
    if side == 'tx': s.t(x - 10, y + 6, lab, 17, A2, 'normal', 'end')
    else: s.t(x + 10, y + 6, lab, 17, A2, 'normal', 'start')
def wire(x1, y1, x2, y2, c=A): s.ln(x1, y1, x2, y2, c, 3)
# row 1: 2 wire
y0 = 95
s.t(30, y0 - 14, '2 wire: one pair carries 24 V DC power and the signal', 18, A2, 'bold', 'start')
txbox(y0); plcbox(y0)
rect(s, 320, y0, 160, 40, '#fff7ed', '#9a3412', 2.5, 6)
s.t(400, y0 + 26, '24 V DC', 17, '#9a3412', 'bold'); s.t(328, y0 + 26, '+', 17, '#9a3412', 'bold', 'start'); s.t(472, y0 + 26, '0V', 17, '#9a3412', 'bold', 'end')
wire(240, y0 + 20, 320, y0 + 20); wire(480, y0 + 20, 570, y0 + 20); wire(240, y0 + 95, 570, y0 + 95)
term(240, y0 + 20, '+', 'tx'); term(240, y0 + 95, '−', 'tx'); term(570, y0 + 20, 'AI −', 'plc'); term(570, y0 + 95, 'AI +', 'plc')
s.t(405, y0 + 84, '4 to 20 mA loop current', 17, A, 'bold')
# row 2: 3 wire
y0 = 275
s.t(30, y0 - 14, '3 wire: separate power and signal, shared common 0V', 18, A2, 'bold', 'start')
txbox(y0); plcbox(y0)
rect(s, 320, y0, 160, 40, '#fff7ed', '#9a3412', 2.5, 6)
s.t(400, y0 + 26, '24 V DC', 17, '#9a3412', 'bold'); s.t(328, y0 + 26, '+', 17, '#9a3412', 'bold', 'start'); s.t(472, y0 + 26, '0V', 17, '#9a3412', 'bold', 'end')
wire(240, y0 + 20, 320, y0 + 20); wire(240, y0 + 57, 570, y0 + 57); wire(455, y0 + 40, 455, y0 + 57); dot(s, 455, y0 + 57, A, 6)
wire(240, y0 + 95, 570, y0 + 95)
term(240, y0 + 20, '+V', 'tx'); term(240, y0 + 57, '0V', 'tx'); term(240, y0 + 95, 'Sig', 'tx')
term(570, y0 + 57, 'AI 0V', 'plc'); term(570, y0 + 95, 'AI +', 'plc')
s.t(405, y0 + 84, '4 to 20 mA signal', 17, A, 'bold')
# row 3: 4 wire
y0 = 455
s.t(30, y0 - 14, '4 wire: one pair for power, one isolated pair for the signal', 18, A2, 'bold', 'start')
txbox(y0, 120); plcbox(y0, 120)
rect(s, 320, y0, 180, 55, '#fff7ed', '#9a3412', 2.5, 6)
s.t(420, y0 + 24, 'AC or DC', 17, '#9a3412', 'bold'); s.t(420, y0 + 46, 'supply', 17, '#9a3412')
s.t(328, y0 + 22, 'L', 17, '#9a3412', 'bold', 'start'); s.t(328, y0 + 46, 'N', 17, '#9a3412', 'bold', 'start')
wire(240, y0 + 16, 320, y0 + 16, '#9a3412'); wire(240, y0 + 40, 320, y0 + 40, '#9a3412')
wire(240, y0 + 78, 570, y0 + 78); wire(240, y0 + 106, 570, y0 + 106)
term(240, y0 + 16, 'L or +', 'tx'); term(240, y0 + 40, 'N or 0V', 'tx'); term(240, y0 + 78, 'Out +', 'tx'); term(240, y0 + 106, 'Out −', 'tx')
term(570, y0 + 78, 'AI +', 'plc'); term(570, y0 + 106, 'AI −', 'plc')
s.t(405, y0 + 98, 'isolated 4 to 20 mA pair', 17, A, 'bold')
fig(slug, '2-wire-3-wire-4-wire-transmitters-wiring-diagram',
    '2-wire 3-wire 4-wire transmitters wiring diagram showing power supply, transmitter and PLC analog input',
    'Diagram by Instrumentation Blog of 2 wire, 3 wire and 4 wire transmitter wiring, showing how power and the 4 to 20 mA signal reach the PLC analog input card.',
    'What is a Transmitter?', s.svg())

s = S(490, '2 wire vs 3 wire vs 4 wire transmitter comparison chart with pros, cons and the 4 to 20 mA signal range')
s.head('2 Wire vs 3 Wire vs 4 Wire Transmitter Comparison', A2)
cols = [('2 wire', '#0e7490', ['2 wires at transmitter', 'Power and signal share', 'one pair, 24 V DC'], ['Simple, low cost', 'Saves wiring effort'], ['Less accurate']),
        ('3 wire', '#7c3aed', ['3 wires at transmitter', 'Separate power, signal', 'Common ground'], ['Only 3 wires', 'One shared supply'], ['No isolation', 'Interference risk']),
        ('4 wire', '#b45309', ['4 wires at transmitter', 'Power pair, signal pair', 'AC or DC powered'], ['Fully isolated signal', 'Stable, accurate'], ['Higher cost'])]
for i, (t, c, info, pro, con) in enumerate(cols):
    x = 25 + i * 255
    rect(s, x, 65, 240, 265, '#ffffff', c, 2.5, 10)
    rect(s, x, 65, 240, 46, c, c, 2.5, 10)
    s.t(x + 120, 96, t, 22, '#ffffff', 'bold')
    for k, ln in enumerate(info): s.t(x + 120, 140 + k * 24, ln, 17, '#1a2b4a')
    y = 225
    for ln in pro: s.t(x + 120, y, 'Pro: ' + ln, 17, GREEN, 'bold'); y += 26
    y += 6
    for ln in con: s.t(x + 120, y, 'Con: ' + ln, 17, RED, 'bold'); y += 26
s.t(400, 368, '4 to 20 mA standard signal for all three types', 18, A2, 'bold')
bx0, bx1 = 120, 680
rect(s, bx0, 386, bx1 - bx0, 26, L, A2, 2, 6)
for ma in (4, 8, 12, 16, 20):
    x = bx0 + (ma - 4) / 16 * (bx1 - bx0)
    s.ln(x, 386, x, 420, A2, 2); s.t(x, 442, f'{ma} mA', 17, A2, 'bold')
s.t(bx0, 470, '4 mA = minimum value', 17, A, 'bold', 'start')
s.t(bx1, 470, '20 mA = maximum value', 17, A, 'bold', 'end')
fig(slug, '2-wire-3-wire-4-wire-transmitters-comparison-infographic',
    '2 wire vs 3 wire vs 4 wire transmitter comparison chart with pros and cons',
    'Diagram by Instrumentation Blog comparing 2 wire, 3 wire and 4 wire transmitters by wiring, power, isolation, pros and cons, with the 4 to 20 mA signal range.',
    '3-Wire Transmitter', s.svg())

s = S(540, 'Flowchart for choosing 2 wire, 3 wire or 4 wire transmitter wiring by isolation need and cost')
s.head('How to Choose 2 Wire, 3 Wire or 4 Wire Transmitters', A2)
s.box(230, 60, 340, 56, ['Pick wiring for a 4 to 20 mA', 'transmitter to the PLC'], L, A2, size=17)
s.ar(400, 116, 400, 140, A2)
s.dia(400, 200, 320, 110, ['Full isolation and', 'stable signal needed?'], '#fff7e6', A2, 17)
s.ar(560, 200, 598, 200, A2); s.t(578, 190, 'Yes', 17, A2, 'bold')
s.box(600, 150, 180, 100, ['4 wire', 'AC or DC power', 'isolated signal'], '#fef3c7', '#b45309', size=17)
s.t(690, 280, 'Not ideal in', 17, RED, 'bold'); s.t(690, 302, 'hazardous areas', 17, RED, 'bold'); s.t(690, 324, 'if high voltage', 17, RED, 'bold')
s.ar(400, 255, 400, 290, A2); s.t(412, 280, 'No', 17, A2, 'bold', 'start')
s.dia(400, 350, 320, 110, ['Lowest cost and', 'least wiring?'], '#fff7e6', A2, 17)
s.ar(240, 350, 202, 350, A2); s.t(222, 340, 'Yes', 17, A2, 'bold')
s.box(20, 300, 180, 100, ['2 wire', 'loop powered', 'from 24 V DC'], L, A, size=17)
s.ar(400, 405, 400, 438, A2); s.t(412, 428, 'No', 17, A2, 'bold', 'start')
s.box(240, 440, 320, 80, ['3 wire', 'separate signal, common ground'], '#f5f3ff', '#7c3aed', size=17)
fig(slug, '2-wire-3-wire-4-wire-transmitters-selection-flowchart',
    'Flowchart to choose 2 wire, 3 wire or 4 wire transmitter wiring',
    'Diagram by Instrumentation Blog of a selection flowchart: choose 4 wire for isolation and stable signals, 2 wire for lowest cost and wiring, otherwise 3 wire.',
    '4-Wire Transmitter', s.svg())

# ================= 2. Rupture disc =================
slug = 'rupture-disc-explained'
A, A2, L = '#b91c1c', '#7f1d1d', '#fef2f2'

s = S(580, 'Forward acting and reverse buckling rupture disc cross sections showing which side the process pressure acts on')
s.head('Forward Acting vs Reverse Acting Rupture Disc', A2)
s.ln(400, 55, 400, 560, '#d1d5db', 2, '6 6')
for cx, title, fwd in ((200, 'Forward acting', True), (600, 'Reverse buckling', False)):
    s.t(cx, 78, title, 20, A2, 'bold')
    rect(s, cx - 70, 110, 140, 300, '#f8fafc', '#f8fafc', 0)
    s.ln(cx - 70, 110, cx - 70, 410, '#334155', 4); s.ln(cx + 70, 110, cx + 70, 410, '#334155', 4)
    rect(s, cx - 115, 250, 45, 20, '#94a3b8', '#334155', 2); rect(s, cx + 70, 250, 45, 20, '#94a3b8', '#334155', 2)
    s.t(cx - 120, 266, 'Holder', 17, GREY, 'normal', 'end') if cx == 200 else s.t(cx + 120, 266, 'Holder', 17, GREY, 'normal', 'start')
    q = 170 if fwd else 350
    s.raw(f'<path d="M{cx-70} 260 Q{cx} {q} {cx+70} 260" fill="none" stroke="{A}" stroke-width="5"/>')
    s.t(cx, 200 if fwd else 245, 'Disc', 17, A, 'bold')
    s.t(cx, 140, 'Outlet side', 17, GREY)
    for dx in (-35, 0, 35):
        s.ar(cx + dx, 400, cx + dx, 330 if fwd else 320, '#1d4ed8', 3)
    s.t(cx, 440, 'Process pressure', 17, '#1d4ed8', 'bold')
    lines = (['Pressure on concave side', 'Fails in tension', 'Operate up to about 70%', 'of marked burst pressure'] if fwd else
             ['Pressure on convex side', 'Fails in compression', 'Operate up to about 90%', 'Non fragmenting opening'])
    for i, ln in enumerate(lines): s.t(cx, 480 + i * 24, ln, 17, A2, 'bold' if i < 2 else 'normal')
fig(slug, 'rupture-disc-forward-vs-reverse-acting-diagram',
    'Forward acting vs reverse acting rupture disc cross section with pressure on concave and convex side',
    'Diagram by Instrumentation Blog of forward acting and reverse buckling rupture discs, showing the loaded side, tension or compression failure and the 70 and 90 percent operating limits.',
    'Rupture Disc Explained: Forward-Acting vs Reverse-Buckling', s.svg())

s = S(560, 'Rupture disc failure flowchart in five steps from normal operation to full bore relief and replacement')
s.head('How a Rupture Disc Fails: 5 Step Sequence', A2)
steps = [['Normal operation', 'Leak tight seal at up to 70 to 90% of burst pressure'],
         ['Pressure rise', 'Dome deforms under tension or compression'],
         ['Burst point reached', 'Tears at the centre or splits along score lines'],
         ['Full bore relief', 'Opens to full area in milliseconds, under 4 ms'],
         ['Replacement required', 'Never reseals: fit a new disc before restart']]
for i, ln in enumerate(steps):
    y = 60 + i * 98
    s.box(110, y, 620, 70, ln, L if i % 2 == 0 else '#ffffff', A if i in (2, 4) else A2, size=17)
    num(s, 72, y + 35, i + 1, A2 if i not in (2, 4) else A, 18)
    if i < 4: s.ar(420, y + 70, 420, y + 96, A2)
fig(slug, 'rupture-disc-failure-sequence-flowchart',
    'Rupture disc failure flowchart from normal operation to burst, full bore relief and replacement',
    'Diagram by Instrumentation Blog of the five steps of rupture disc failure: normal operation, pressure rise, burst point, full bore relief in under 4 ms, and replacement.',
    'How a Rupture Disc Fails: Step by Step', s.svg())

s = S(500, 'Rupture disc vs pressure relief valve comparison table covering reseal, response time, leakage, moving parts and cost')
s.head('Rupture Disc vs Pressure Relief Valve', A2)
table(s, 40, 62, [(220, 'Feature'), (250, 'Rupture disc'), (250, 'Relief valve')],
      [('Reseals after venting', 'No', 'Yes'), ('Response time', 'Under 4 ms', 'Slower, mechanical lift'),
       ('Leak tightness', '100%, zero leakage', 'Some seat leakage'), ('Moving parts', 'None', 'Spring, disc, seat'),
       ('After the event', 'Replace the disc', 'Recloses itself'), ('Relative cost', 'Lower', 'Higher, more upkeep')], A, A2, L, rh=48)
s.t(400, 430, 'Often used together: a disc upstream of the relief valve', 18, A2, 'bold')
s.t(400, 456, 'shields it from corrosion, fouling and constant process exposure', 17, A2)
fig(slug, 'rupture-disc-vs-pressure-relief-valve-infographic',
    'Rupture disc vs pressure relief valve comparison chart of response time, leakage and reseal',
    'Diagram by Instrumentation Blog comparing a rupture disc with a pressure relief valve on resealing, under 4 ms response, leak tightness, moving parts, post event action and cost.',
    'Rupture Disc vs Pressure Relief Valve', s.svg())

# ================= 3. Thermocouple polarity =================
slug = 'thermocouple-polarity-identification'
A, A2, L = '#a16207', '#713f12', '#fefce8'

s = S(530, 'Thermocouple polarity check: Type K hot junction at 80 C against a 25 C reference reads plus 2.255 mV on a DC millivoltmeter')
s.head('Thermocouple Polarity Check With a Heated Junction', A2)
rect(s, 40, 150, 190, 110, '#ffedd5', '#c2410c', 2.5, 10)
s.t(125, 185, 'Heat source', 17, '#c2410c', 'bold'); s.t(120, 215, 'Heated to 80°C', 17, '#1a2b4a'); s.t(120, 245, 'Hot junction', 17, '#1a2b4a')
s.pl([(215, 205), (260, 150), (560, 150)], '#eab308', 5, False)
s.pl([(215, 205), (260, 260), (560, 260)], RED, 5, False)
dot(s, 215, 205, A2, 7)
s.t(410, 136, 'Chromel, yellow, positive', 17, A2, 'bold')
s.t(410, 290, 'Alumel, red, negative', 17, RED, 'bold')
rect(s, 560, 110, 200, 180, '#f8fafc', A2, 2.5, 10)
s.t(660, 140, 'DC mV meter', 17, A2, 'bold')
rect(s, 590, 160, 140, 54, '#ecfccb', GREEN, 2, 6); s.t(660, 196, '+2.255 mV', 22, GREEN, 'bold')
dot(s, 560, 150, A2, 6); dot(s, 560, 260, A2, 6)
s.t(575, 156, '+', 18, A2, 'bold', 'start'); s.t(575, 272, 'COM', 17, A2, 'bold', 'start')
s.t(660, 318, 'Reference ends at 25°C', 17, GREY)
rect(s, 40, 345, 720, 160, L, A2, 2, 10)
s.t(400, 378, 'Type K, S ≈ 41 µV/°C, T hot = 80°C, T cold = 25°C', 17, A2)
s.t(400, 410, 'E = 41 × (80 minus 25) = 41 × 55 = 2255 µV = 2.255 mV', 18, A2, 'bold')
s.t(400, 446, 'Meter reads +2.255 mV: polarity is correct', 17, GREEN, 'bold')
s.t(400, 476, 'Meter reads minus 2.255 mV: leads reversed, swap them', 17, RED, 'bold')
fig(slug, 'thermocouple-polarity-heated-junction-check-diagram',
    'Thermocouple polarity check diagram with Type K junction at 80°C reading 2.255 mV on a millivoltmeter',
    'Diagram by Instrumentation Blog of the heated junction polarity check, where a Type K junction at 80°C against a 25°C reference should read plus 2.255 mV.',
    'Let Us Take an Example', s.svg())

s = S(530, 'Thermocouple wire color code chart comparing ANSI positive and negative leads with the IEC 60584 3 negative lead')
s.head('Thermocouple Wire Color Code: ANSI vs IEC', A2)
cols = [(110, 'Type'), (210, 'ANSI positive'), (210, 'ANSI negative'), (210, 'IEC negative')]
CC = {'Yellow': '#facc15', 'White': '#ffffff', 'Blue': '#2563eb', 'Purple': '#7e22ce', 'Orange': '#f97316', 'Black': '#111827', 'Red': '#dc2626'}
rows = [('K', 'Yellow'), ('J', 'White'), ('T', 'Blue'), ('E', 'Purple'), ('N', 'Orange'), ('R / S', 'Black')]
x0, y0, rh = 30, 62, 46
rect(s, x0, y0, 740, rh, A2, A2, 2)
x = x0
for w, h in cols: s.t(x + w / 2, y0 + 29, h, 18, '#ffffff', 'bold'); x += w
for i, (tp, pc) in enumerate(rows):
    y = y0 + rh * (i + 1)
    rect(s, x0, y, 740, rh, L if i % 2 == 0 else '#ffffff', A2, 1.5)
    s.t(x0 + 55, y + 29, tp, 18, A2, 'bold')
    for j, cname in enumerate((pc, 'Red', 'White')):
        cx = x0 + 110 + j * 210
        s.raw(f'<rect x="{cx + 40}" y="{y + 12}" width="34" height="22" rx="4" fill="{CC[cname]}" stroke="#1a2b4a" stroke-width="1.5"/>')
        s.t(cx + 88, y + 29, cname, 17, '#1a2b4a', 'normal', 'start')
x = x0
for w, _ in cols[:-1]:
    x += w; s.ln(x, y0, x, y0 + rh * 7, A2, 1.5)
s.t(400, 420, 'ANSI: the negative lead is always red', 18, RED, 'bold')
s.t(400, 450, 'IEC 60584 3: the negative lead is always white', 18, A2, 'bold')
s.t(400, 482, 'Confirm which standard the cable follows before trusting any color', 17, GREY)
fig(slug, 'thermocouple-polarity-ansi-iec-color-code-chart',
    'Thermocouple wire color code chart comparing ANSI and IEC positive and negative leads',
    'Diagram by Instrumentation Blog of thermocouple lead colors for types K, J, T, E, N and R or S, where ANSI negative is always red and IEC negative is always white.',
    'Color Code Comparison: ANSI vs IEC', s.svg())

s = S(580, 'Thermocouple polarity verification flowchart: identify type, check color code, magnet test, heated junction reading and swap if negative')
s.head('Thermocouple Polarity Verification Flowchart', A2)
steps = [['1. Identify the thermocouple type', 'Colors, magnet result and EMF depend on it'],
         ['2. Check the color code standard', 'ANSI: red is negative. IEC: white is negative'],
         ['3. Magnet test on base metal types', 'K: magnetic leg negative. J: magnetic leg positive'],
         ['4. Warm one junction, read DC mV', 'Presumed positive lead on meter positive']]
for i, ln in enumerate(steps):
    y = 60 + i * 80
    s.box(50, y, 500, 60, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    s.ar(300, y + 60, 300, y + 78, A2)
s.dia(300, 420, 260, 100, ['Reading', 'positive?'], '#fff7e6', A2, 18)
s.ar(300, 470, 300, 493, A2); s.t(312, 488, 'Yes', 17, GREEN, 'bold', 'start')
s.box(110, 495, 380, 60, ['Polarity correct', 'Recheck every termination, then label'], '#ecfccb', GREEN, size=17)
s.ar(430, 420, 578, 420, A2); s.t(500, 410, 'No', 17, RED, 'bold')
s.box(580, 390, 195, 60, ['Leads reversed', 'Swap and retest'], '#fee2e2', RED, size=17)
s.pl([(677, 390), (677, 330), (553, 330)], RED, 2.5, True)
fig(slug, 'thermocouple-polarity-verification-flowchart',
    'Flowchart to verify thermocouple leads with color code, magnet test and millivolt reading',
    'Diagram by Instrumentation Blog of a thermocouple polarity verification flowchart: identify type, check ANSI or IEC colors, magnet test, heated junction reading, then swap or label.',
    'A Step-by-Step Polarity Verification Approach', s.svg())

# ================= 4. Non inverting amplifier gain =================
slug = 'non-inverting-amplifier-gain'
A, A2, L = '#4338ca', '#312e81', '#eef2ff'

s = S(500, 'Non inverting amplifier circuit with Rf 47 kilohm and R1 4.7 kilohm giving a gain of 11, 0.5 V in and 5.5 V out')
s.head('Non Inverting Amplifier Circuit With a Gain of 11', A2)
s.raw(f'<polygon points="330,150 330,310 470,230" fill="{L}" stroke="{A2}" stroke-width="3"/>')
s.t(348, 197, '+', 22, A2, 'bold'); s.t(348, 277, '−', 22, A2, 'bold')
s.ln(130, 190, 330, 190, A2, 2.5); dot(s, 130, 190, A2, 6); s.t(130, 172, 'Vin = 0.5 V', 17, A, 'bold')
s.ln(470, 230, 640, 230, A2, 2.5); dot(s, 640, 230, A2, 6); s.t(640, 212, 'Vout = 5.5 V', 17, A, 'bold')
dot(s, 560, 230, A2, 5)
s.ln(250, 270, 330, 270, A2, 2.5); dot(s, 250, 270, A2, 5)
s.ln(250, 270, 250, 380, A2, 2.5); s.ln(250, 380, 360, 380, A2, 2.5); zz_h(s, 360, 460, 380, A2); s.ln(460, 380, 560, 380, A2, 2.5); s.ln(560, 380, 560, 230, A2, 2.5)
s.t(410, 418, 'Rf = 47 kΩ', 17, A2, 'bold')
s.ln(250, 270, 170, 270, A2, 2.5); s.ln(170, 270, 170, 300, A2, 2.5); zz_v(s, 170, 300, 370, A2); s.ln(170, 370, 170, 395, A2, 2.5); ground(s, 170, 395, A2)
s.t(150, 340, 'R1 = 4.7 kΩ', 17, A2, 'bold', 'end')
s.t(410, 345, 'Op amp, 1 MHz GBW', 17, GREY)
rect(s, 600, 268, 180, 205, '#ffffff', A, 2.5, 10)
for i, ln in enumerate(['Av = 1 + Rf/R1', '= 1 + 47/4.7', '= 11 (20.83 dB)', 'Vout = 11 × 0.5', '= 5.5 V', 'BW ≈ 90.91 kHz']):
    s.t(690, 298 + i * 30, ln, 17, A2 if i not in (2, 4) else A, 'bold' if i in (2, 4, 5) else 'normal')
fig(slug, 'non-inverting-amplifier-gain-circuit-diagram',
    'Non inverting amplifier gain circuit, Rf 47 kΩ and R1 4.7 kΩ give gain 11',
    'Diagram by Instrumentation Blog of a non inverting op amp stage with Rf 47 kΩ and R1 4.7 kΩ, giving a gain of 11, 5.5 V output and about 90.91 kHz bandwidth.',
    'What Is Non Inverting Amplifier Gain?', s.svg())

s = S(515, 'Inverting vs non inverting amplifier gain formula comparison of input pin, phase, lowest gain and input impedance')
s.head('Inverting vs Non Inverting Amplifier Gain Formula', A2)
rect(s, 40, 60, 345, 90, L, A, 2.5, 10); s.t(212, 92, 'Non inverting', 18, A, 'bold'); s.t(212, 128, 'Av = 1 + Rf/R1', 24, A2, 'bold')
rect(s, 415, 60, 345, 90, '#fff7ed', '#c2410c', 2.5, 10); s.t(587, 92, 'Inverting', 18, '#c2410c', 'bold'); s.t(587, 128, 'Av = minus Rf/R1', 24, '#7c2d12', 'bold')
table(s, 40, 175, [(220, 'Feature'), (250, 'Non inverting'), (250, 'Inverting')],
      [('Input pin', 'Plus (+)', 'Minus through R1'), ('Phase', 'In phase', '180° shift'), ('Lowest gain', '1', 'Any, even below 1'),
       ('Input impedance', 'Very high', 'Equal to R1'), ('Rf 47 kΩ, R1 4.7 kΩ', 'Gain 11', 'Gain minus 10')], A, A2, L, rh=48)
s.t(400, 495, 'Same two resistors: the input pin decides phase and gain', 17, GREY)
fig(slug, 'non-inverting-amplifier-gain-vs-inverting-formula-chart',
    'Inverting vs non inverting amplifier gain formula comparison of phase, input impedance and lowest gain',
    'Diagram by Instrumentation Blog comparing the non inverting gain 1 + Rf/R1 with the inverting gain minus Rf/R1, including phase, input impedance and lowest possible gain.',
    'Difference Between Inverting and Non Inverting Amplifier', s.svg())

s = S(540, 'Resistor selection flowchart for a non inverting amplifier with the gain of 10 example using R1 1.01 kilohm and Rf 9.09 kilohm')
s.head('Resistor Selection for a Non Inverting Amplifier', A2)
steps = [(['1. Set the gain', 'From input range and ADC range'], ['Example: Av = 10']),
         (['2. Pick R1', 'Often 1 kΩ to 10 kΩ'], ['R1 = 1.01 kΩ']),
         (['3. Find Rf = R1 × (Av minus 1)', 'Round to the nearest E96 value'], ['Rf = 1.01 × 9 = 9.09 kΩ']),
         (['4. Check bandwidth', 'GBW ÷ Av at least 5 × signal BW'], ['100 kHz signal:', 'pick a 5 MHz op amp']),
         (['5. Check output swing', 'Av × Vin max inside output range'], ['1 V in gives 10 V out', '±12 V or rail to rail']),
         (['6. Add a small capacitor', 'Across Rf for filtering, stability'], ['Small C across Rf'])]
for i, (st, ex) in enumerate(steps):
    y = 60 + i * 78
    s.box(40, y, 440, 60, st, L if i % 2 == 0 else '#ffffff', A2, size=17)
    s.box(530, y, 240, 60, ex, '#ffffff', A, tc=A, size=17, bold_first=False)
    s.ln(480, y + 30, 530, y + 30, A, 2, '5 4')
    if i < 5: s.ar(260, y + 60, 260, y + 76, A2)
fig(slug, 'non-inverting-amplifier-gain-resistor-selection-flowchart',
    'Resistor selection flowchart for a non inverting op amp with gain of 10 example',
    'Diagram by Instrumentation Blog of six steps for choosing non inverting amplifier resistors, worked for a gain of 10 with R1 1.01 kΩ and Rf 9.09 kΩ.',
    'Resistor Selection for a Non Inverting Amplifier', s.svg())

# ================= 5. Decoupling capacitors =================
slug = 'how-decoupling-capacitors-work'
A, A2, L = '#047857', '#064e3b', '#ecfdf5'

def capv(x, ytop, ybot, c, w=40):
    s.ln(x, ytop, x, 272, c, 2.5); s.ln(x - w / 2, 272, x + w / 2, 272, c, 4); s.ln(x - w / 2, 288, x + w / 2, 288, c, 4); s.ln(x, 288, x, ybot, c, 2.5)
    dot(s, x, ytop, c, 5); dot(s, x, ybot, c, 5)
s = S(500, 'Decoupling capacitors on a PCB: bulk capacitor near the voltage regulator and 100 nF and 10 nF ceramics at the IC power pin')
s.head('Decoupling Capacitors on a PCB: Bulk and Local', A2)
s.box(40, 130, 150, 90, ['Voltage', 'regulator'], L, A2, size=17)
s.box(560, 110, 200, 170, ['IC', 'current spike', 'on each', 'clock edge'], '#ffffff', A2, size=17)
s.ln(190, 160, 300, 160, A2, 3)
s.raw(f'<path d="M300 160 ' + ' '.join('a10 10 0 0 1 20 0' for _ in range(4)) + f'" fill="none" stroke="{RED}" stroke-width="3"/>')
s.ln(380, 160, 560, 160, A2, 3)
s.t(340, 140, 'Trace inductance slows supply', 17, RED, 'bold')
s.ln(115, 220, 115, 400, A2, 3); s.ln(115, 400, 660, 400, A2, 3); s.ln(660, 280, 660, 400, A2, 3)
s.t(395, 386, 'Ground', 17, GREY)
capv(240, 160, 400, '#9a3412')
capv(450, 160, 400, A); capv(515, 160, 400, A, 34)
s.t(240, 430, 'Bulk 10 to 100 µF', 17, '#9a3412', 'bold'); s.t(240, 454, 'near the regulator', 17, GREY)
s.t(450, 430, '100 nF', 17, A, 'bold'); s.t(518, 430, '10 nF', 17, A, 'bold')
s.t(484, 454, 'Local ceramic at the pin', 17, GREY)
s.t(400, 486, 'Smallest value closest to the power pin, larger values further out', 17, A2, 'bold')
fig(slug, 'decoupling-capacitors-pcb-placement-diagram',
    'Decoupling capacitors placement diagram with bulk capacitor near regulator and 100 nF at IC pin',
    'Diagram by Instrumentation Blog of local and bulk decoupling, with 100 nF and 10 nF ceramics at the IC pin and a 10 to 100 µF bulk capacitor near the regulator.',
    'Local vs Bulk Decoupling', s.svg())

s = S(550, 'Flowchart of how a decoupling capacitor answers a current spike so the IC supply voltage stays stable')
s.head('How a Decoupling Capacitor Handles a Current Spike', A2)
s.box(200, 60, 400, 56, ['Gate switches on a clock edge'], L, A2, size=17)
s.ar(400, 116, 400, 138, A2)
s.box(200, 140, 400, 56, ['Current demand jumps almost instantly'], L, A2, size=17)
s.ar(400, 196, 400, 208, A2)
s.dia(400, 265, 320, 110, ['Decoupling capacitor', 'at the power pin?'], '#fff7e6', A2, 17)
s.pl([(240, 265), (205, 265), (205, 348)], A2); s.t(222, 255, 'Yes', 17, GREEN, 'bold')
s.pl([(560, 265), (595, 265), (595, 348)], A2); s.t(578, 255, 'No', 17, RED, 'bold')
s.box(40, 350, 330, 70, ['Local cap releases charge', 'in a fraction of a nanosecond'], '#ecfccb', GREEN, size=17)
s.ar(205, 420, 205, 448, A2)
s.box(40, 450, 330, 70, ['Voltage stays stable', 'refills while the chip is idle'], '#ecfccb', GREEN, size=17)
s.box(430, 350, 330, 70, ['Current must come from supply', 'through trace inductance'], '#fee2e2', RED, size=17)
s.ar(595, 420, 595, 448, A2)
s.box(430, 450, 330, 70, ['Voltage dips and rings', 'logic level may flip'], '#fee2e2', RED, size=17)
fig(slug, 'decoupling-capacitors-current-spike-flowchart',
    'Flowchart of how a decoupling capacitor supplies a current spike and keeps voltage stable',
    'Diagram by Instrumentation Blog of a current spike on a clock edge, showing how a local decoupling capacitor holds the voltage while a distant supply lets it dip.',
    'How a Decoupling Capacitor Responds to a Current Spike', s.svg())

s = S(500, 'Self resonant frequency formula with 100 nF and 1 nH at 15.92 MHz and 10 nF and 0.5 nH at 71.18 MHz, plus decoupling value guide')
s.head('Decoupling Capacitor Self Resonant Frequency', A2)
s.t(400, 82, 'f = 1 ÷ (2π × √(ESL × C))', 24, A2, 'bold')
card(s, 80, 105, 290, 125, '15.92 MHz', ['Case 1: 100 nF ceramic', 'ESL 1 nH'], A, L)
card(s, 430, 105, 290, 125, '71.18 MHz', ['Case 2: 10 nF compact', 'ESL 0.5 nH'], '#0369a1', '#f0f9ff')
s.t(400, 285, 'Typical values, from the pin outward', 18, A2, 'bold')
vals = [['10 nF', 'Fastest', 'noise'], ['100 nF', 'Default at', 'each pin'], ['1 µF', 'Groups of', 'pins'], ['4.7 to 10 µF', 'Near chip', 'clusters'], ['47 µF and up', 'Near the', 'regulator']]
for i, v in enumerate(vals):
    s.box(18 + i * 154, 305, 146, 100, v, L if i < 2 else '#fff7ed', A if i < 2 else '#9a3412', size=17)
s.ar(60, 430, 740, 430, A2)
s.t(70, 455, 'Higher frequency', 17, A, 'bold', 'start'); s.t(730, 455, 'More stored charge', 17, '#9a3412', 'bold', 'end')
s.t(400, 485, 'Smaller C and lower ESL push the resonance higher', 17, GREY)
fig(slug, 'decoupling-capacitors-self-resonant-frequency-infographic',
    'Self resonant frequency of 100 nF and 10 nF capacitors with typical value guide',
    'Diagram by Instrumentation Blog of the self resonant frequency formula, with 100 nF at 1 nH resonating at 15.92 MHz and 10 nF at 0.5 nH at 71.18 MHz.',
    'Two Capacitor and Inductance Cases Compared', s.svg())

# ================= 6. Instrument loop checking =================
slug = 'instrument-loop-checking-procedure'
A, A2, L = '#1d4ed8', '#1e3a8a', '#eff6ff'

s = S(480, 'Instrument loop checking signal path from field transmitter through junction box, marshalling cabinet and I/O card to the DCS display')
s.head('Instrument Loop Checking: Signal Path, Field to DCS', A2)
s.t(400, 125, '4 to 20 mA signal path checked end to end', 17, A, 'bold')
chain = [['Field', 'transmitter'], ['Junction', 'box'], ['Marshalling', 'cabinet'], ['I/O card'], ['DCS or', 'SCADA']]
for i, c in enumerate(chain):
    x = 25 + i * 155
    s.box(x, 150, 130, 80, c, L if i not in (0, 4) else '#dbeafe', A2, size=17)
    if i < 4: s.ar(x + 130, 190, x + 153, 190, A2)
s.box(25, 300, 305, 110, ['Field technician', 'Loop calibrator', 'HART communicator'], '#fff7ed', '#c2410c', size=17)
s.box(470, 300, 305, 110, ['Console engineer', 'Reads the DCS value', 'Records the loop sheet'], '#fff7ed', '#c2410c', size=17)
s.ar(90, 298, 90, 233, '#c2410c'); s.ar(710, 233, 710, 298, '#c2410c')
s.ln(330, 355, 470, 355, '#c2410c', 2.5, '6 5'); s.t(400, 343, 'Radio', 17, '#c2410c', 'bold')
s.t(400, 452, 'Calibration comes first, the loop check follows', 18, A2, 'bold')
fig(slug, 'instrument-loop-checking-signal-path-diagram',
    'Instrument loop checking signal path from field transmitter through junction box to DCS display',
    'Diagram by Instrumentation Blog of a loop check signal path from field transmitter to DCS, with a field technician and console engineer linked by radio.',
    'What Is Instrument Loop Checking?', s.svg())

s = S(590, 'Hot loop checking flowchart for a 0 to 10 bar pressure transmitter with a five point mA test table and 1 percent tolerance')
s.head('Hot Loop Checking of a 0 to 10 bar Transmitter', A2)
steps = [['1. Power up at 24 V DC', 'HART: tag, LRV, URV, units'], ['2. Check I/O channel mapping', 'Right tag on the right card'],
         ['3. Inject 0, 25, 50, 75, 100%', 'Record expected and DCS value'], ['4. Test alarms and NE43 fault', 'Open wire reads below 3.6 mA'],
         ['5. Repeat 100% down to 0%', 'Check hysteresis']]
for i, ln in enumerate(steps):
    y = 60 + i * 80
    s.box(30, y, 400, 60, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 4: s.ar(230, y + 60, 230, y + 78, A2)
s.ar(230, 440, 230, 458, A2)
s.dia(230, 510, 260, 100, ['Within 1%', 'of span?'], '#fff7e6', A2, 18)
s.pl([(360, 510), (420, 510), (420, 473), (468, 473)], A2); s.t(444, 465, 'Yes', 17, GREEN, 'bold')
s.pl([(420, 510), (420, 553), (468, 553)], A2); s.t(444, 545, 'No', 17, RED, 'bold')
s.box(470, 445, 305, 56, ['Pass: both sign the sheet'], '#ecfccb', GREEN, size=17)
s.box(470, 525, 305, 56, ['Punch list, fix, retest'], '#fee2e2', RED, size=17)
table(s, 465, 62, [(90, 'Point'), (110, 'Inject'), (110, 'DCS')],
      [('0%', '4.000 mA', '0.0 bar'), ('25%', '8.000 mA', '2.5 bar'), ('50%', '12.000 mA', '5.0 bar'), ('75%', '16.000 mA', '7.5 bar'), ('100%', '20.000 mA', '10.0 bar')], A, A2, L, rh=44)
s.t(620, 360, '1% of span = 0.1 bar', 17, A2, 'bold')
s.t(620, 384, 'acceptance band', 17, GREY)
fig(slug, 'instrument-loop-checking-hot-loop-flowchart',
    'Hot loop checking flowchart for a pressure transmitter with 5 point mA test table',
    'Diagram by Instrumentation Blog of the hot loop check for a 0 to 10 bar pressure transmitter, injecting 4, 8, 12, 16 and 20 mA and accepting results within 1 percent of span.',
    'Hot Loop Check Procedure: Step by Step', s.svg())

s = S(510, 'Cold loop check vs hot loop check comparison table covering power, tools, what is verified, test points and order')
s.head('Cold Loop Check vs Hot Loop Check', A2)
table(s, 35, 62, [(170, 'Parameter'), (280, 'Cold loop check'), (280, 'Hot loop check')],
      [('Power', 'Unpowered', 'Instrument and DCS live'), ('Tools', 'Multimeter, megger', 'Loop calibrator, HART'),
       ('Verifies', 'Continuity, polarity, tags', 'mA values, units, alarms'), ('Test points', 'Continuity only', '0, 25, 50, 75, 100%'),
       ('Order', 'First', 'Second, after cold check'), ('Catches', 'Crossed wires, open circuits', 'Scaling, config errors')], A, A2, L, rh=50)
s.t(400, 448, 'Megger reading below 1 MΩ: damaged insulation or moisture', 17, RED, 'bold')
s.t(400, 478, 'Plan 20 to 25 loops per day for a two person team', 17, A2)
fig(slug, 'instrument-loop-checking-cold-vs-hot-infographic',
    'Cold loop checking vs hot loop checking in instrumentation comparison of tools and tests',
    'Diagram by Instrumentation Blog comparing cold and hot loop checks by power status, tools, checks, test points, order and the faults each one catches.',
    'Cold Loop Check vs Hot Loop Check: What Is the Difference?', s.svg())

# ================= 7. Gas pressure switch =================
slug = 'gas-pressure-switch-burner'
A, A2, L = '#c2410c', '#7c2d12', '#fff7ed'

s = S(540, 'Burner gas train with manual valve, filter and regulator, low gas switch, two safety shut off valves, high gas switch and air proving switch on the fan')
s.head('Gas Pressure Switch Locations on a Burner Gas Train', A2)
s.ln(30, 200, 640, 200, '#64748b', 6)
s.t(30, 176, 'Gas in', 17, GREY, 'bold', 'start')
hvalve(s, 95, 200, A2); s.t(95, 240, 'Manual', 17, A2); s.t(95, 260, 'valve', 17, A2)
s.box(140, 170, 110, 60, ['Filter and', 'regulator'], '#ffffff', A2, size=17)
s.ln(300, 200, 300, 145, A2, 3); s.box(250, 85, 100, 60, ['Low gas', 'switch'], L, A, size=17)
hvalve(s, 390, 200, A2); hvalve(s, 460, 200, A2)
s.t(390, 177, 'SSOV 1', 17, A2, 'bold'); s.t(460, 177, 'SSOV 2', 17, A2, 'bold')
s.t(425, 245, 'Two safety shut off valves', 17, A2)
s.ln(560, 200, 560, 145, A2, 3); s.box(510, 85, 100, 60, ['High gas', 'switch'], L, A, size=17)
s.box(640, 165, 130, 70, ['Burner'], '#fee2e2', RED, size=18)
circ(s, 520, 360, 32, '#ffffff', A2, 3); s.t(520, 366, 'Fan', 17, A2, 'bold')
s.ar(420, 360, 486, 360, A2); s.t(440, 386, 'Air in', 17, GREY)
s.pl([(552, 360), (705, 360), (705, 238)], A2, 3, True)
s.box(575, 265, 120, 60, ['Air proving', 'switch'], L, A, size=17)
s.ln(605, 325, 605, 360, A, 2.5, '5 4'); dot(s, 605, 360, A, 5)
s.pl([(575, 295), (470, 295), (470, 360)], A, 2.5, False, '5 4'); dot(s, 470, 360, A, 5)
s.t(520, 420, 'Combustion air fan', 17, A2)
s.t(400, 478, 'Low gas: after the regulator, before the SSOVs', 17, A2, 'bold')
s.t(400, 506, 'High gas: between the last valve and the burner', 17, A2, 'bold')
fig(slug, 'gas-pressure-switch-burner-gas-train-diagram',
    'Gas pressure switch positions in a burner gas train with air proving switch',
    'Diagram by Instrumentation Blog of a burner gas train with the low gas switch after the regulator, the high gas switch before the burner and an air proving switch across the fan.',
    'Where Each Switch Sits in the Gas Train', s.svg())

s = S(490, 'Gas pressure switch trip and reset points: normal 20 mbar, low trips 15 and resets 15.9, high trips 30 and resets 29.1 mbar')
s.head('Gas Pressure Switch Trip and Reset Points', A2)
s.t(400, 70, 'P normal 20 mbar, S low 15 mbar, S high 30 mbar, differential 0.9 mbar', 17, GREY)
rect(s, 40, 90, 350, 180, '#eff6ff', '#1d4ed8', 2.5, 10)
s.t(215, 122, 'Low gas switch', 20, '#1d4ed8', 'bold')
for i, ln in enumerate(['Trips at 15.0 mbar on falling', 'Resets at 15 + 0.9 = 15.9 mbar', 'Margin (20 minus 15) ÷ 20', '= 25.0% below normal']):
    s.t(215, 156 + i * 28, ln, 17, '#1a2b4a', 'bold' if i == 3 else 'normal')
rect(s, 410, 90, 350, 180, '#fef2f2', RED, 2.5, 10)
s.t(585, 122, 'High gas switch', 20, RED, 'bold')
for i, ln in enumerate(['Trips at 30.0 mbar on rising', 'Resets at 30 minus 0.9 = 29.1', 'Margin (30 minus 20) ÷ 20', '= 50.0% above normal']):
    s.t(585, 156 + i * 28, ln, 17, '#1a2b4a', 'bold' if i == 3 else 'normal')
def px(p): return 100 + (p - 10) * 24
s.ln(px(10), 380, px(35), 380, A2, 3)
for p in (10, 15, 20, 25, 30, 35):
    s.ln(px(p), 372, px(p), 388, A2, 2); s.t(px(p), 410, str(p), 17, A2)
s.t(px(35) + 10, 386, 'mbar', 17, GREY, 'normal', 'start')
rect(s, px(15), 366, px(15.9) - px(15), 28, '#93c5fd', '#1d4ed8', 1.5)
rect(s, px(29.1), 366, px(30) - px(29.1), 28, '#fca5a5', RED, 1.5)
dot(s, px(20), 380, GREEN, 8)
s.t(px(15), 350, 'Low trip', 17, '#1d4ed8', 'bold'); s.t(px(20), 330, 'Normal', 17, GREEN, 'bold'); s.t(px(30), 350, 'High trip', 17, RED, 'bold')
s.t(400, 455, 'Dial tolerance ±15%: a 15 mbar dial may trip from 12.75 to 17.25 mbar', 17, A2, 'bold')
fig(slug, 'gas-pressure-switch-trip-reset-setpoint-infographic',
    'Low and high gas switch trip and reset points with 0.9 mbar differential worked example',
    'Diagram by Instrumentation Blog of gas pressure switch trip and reset points for 20 mbar normal pressure, with low and high switches at 15 and 30 mbar and 0.9 mbar differential.',
    'Trip and Reset Point Formula', s.svg())

s = S(490, 'Pressure switch calibration flowchart in six steps for setting a burner gas pressure switch against a test gauge')
s.head('Setting a Gas Pressure Switch Step by Step', A2)
bx = [['1. Isolate', 'Power off,', 'cover removed'], ['2. Connect meters', 'Ohmmeter on contacts,', 'gauge on test point'], ['3. Set the dial', 'Turn hand wheel to', 'the target value'],
      ['4. Apply pressure', 'Ramp slowly, watch', 'both meters'], ['5. Fine tune', 'Adjust and repeat', 'until trip is on target'], ['6. Record and seal', 'Note trip and reset,', 'refit the cover']]
pos = [(25, 70), (285, 70), (545, 70), (545, 260), (285, 260), (25, 260)]
for i, (b, (x, y)) in enumerate(zip(bx, pos)):
    s.box(x, y, 230, 100, b, L if i % 2 == 0 else '#ffffff', A2 if i != 5 else GREEN, size=17)
s.ar(255, 120, 283, 120, A2); s.ar(515, 120, 543, 120, A2); s.ar(660, 170, 660, 258, A2)
s.ar(545, 310, 517, 310, A2); s.ar(285, 310, 257, 310, A2)
s.t(400, 415, 'Always set against a test gauge or calibrator:', 18, A2, 'bold')
s.t(400, 443, 'the dial alone can be off by ±15%', 17, A2)
s.t(400, 473, 'Mount the diaphragm vertical where possible', 17, GREY)
fig(slug, 'gas-pressure-switch-setting-calibration-flowchart',
    'Pressure switch calibration flowchart for setting a burner gas switch with test gauge',
    'Diagram by Instrumentation Blog of the six steps for setting a gas pressure switch: isolate, connect meters, set the dial, apply pressure, fine tune, record and seal.',
    'Setting a Gas Pressure Switch Step by Step', s.svg())

# ================= 8. Gas filled thermometer =================
slug = 'how-does-a-gas-filled-thermometer-work'
A, A2, L = '#7e22ce', '#581c87', '#faf5ff'

s = S(545, 'Gas filled thermometer construction with sensing bulb, capillary, Bourdon tube, bimetal compensator and pointer')
s.head('Gas Filled Thermometer Construction', A2)
rect(s, 60, 230, 50, 120, L, A2, 3, 20); s.t(85, 296, 'N2', 18, A2, 'bold')
s.ar(20, 290, 56, 290, '#c2410c'); s.t(85, 380, 'Process heat', 17, '#c2410c', 'bold')
circ(s, 520, 230, 120, '#ffffff', A2, 3)
s.ln(110, 320, 505, 320, A2, 3)
for k in range(9):
    ang = math.radians(210 - k * 30)
    s.ln(520 + 100 * math.cos(ang), 230 - 100 * math.sin(ang), 520 + 112 * math.cos(ang), 230 - 112 * math.sin(ang), GREY, 2)
rect(s, 505, 300, 30, 30, '#cbd5e1', A2, 2)
s.raw(f'<path d="M520 300 A70 70 0 1 1 590 230" fill="none" stroke="{A}" stroke-width="7"/>')
s.ln(590, 230, 590, 262, '#c2410c', 6)
s.ln(590, 262, 528, 236, GREY, 2.5)
s.ln(520, 230, 455, 165, '#dc2626', 4); dot(s, 520, 230, A2, 7)
num(s, 85, 205, 1, A2); num(s, 300, 300, 2, A2); num(s, 476, 230, 3, A2); num(s, 616, 268, 4, '#c2410c'); num(s, 440, 148, 5, '#dc2626')
leg = [(1, 'Sensing bulb, 20 to 30 times the system volume', A2), (2, 'Capillary tube, remote runs up to 60 to 100 m', A2), (3, 'Bourdon tube straightens as gas pressure rises', A2),
       (4, 'Bimetal strip cancels ambient error at the dial', '#c2410c'), (5, 'Linkage moves the pointer on a linear scale', '#dc2626')]
for i, (n, t, c) in enumerate(leg):
    y = 408 + i * 27
    num(s, 120, y, n, c, 12); s.t(142, y + 6, t, 17, '#1a2b4a', 'normal', 'start')
fig(slug, 'gas-filled-thermometer-construction-diagram',
    'Gas filled thermometer construction with sensing bulb, capillary, Bourdon tube and bimetal compensator',
    'Diagram by Instrumentation Blog of a gas filled thermometer, with a nitrogen bulb, capillary, Bourdon tube, bimetal ambient compensator and pointer linkage on a linear dial.',
    '6 Facts About Gas Filled Thermometers Every Engineer Should Know', s.svg())

s = S(530, 'Flowchart of how a gas filled thermometer turns bulb temperature into pointer movement with bimetal ambient compensation')
s.head('How a Gas Filled Thermometer Works, Step by Step', A2)
steps = [['1. Bulb heats in the process'], ['2. Sealed nitrogen cannot expand', 'volume stays fixed'], ['3. Gas pressure rises', 'P1 ÷ T1 = P2 ÷ T2 in kelvin'],
         ['4. Bourdon tube straightens slightly'], ['5. Linkage turns the pointer', 'across a linear scale']]
for i, ln in enumerate(steps):
    y = 60 + i * 85
    s.box(40, y, 420, 62, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 4: s.ar(250, y + 62, 250, y + 83, A2)
s.box(510, 145, 260, 70, ['Ambient change', 'at the dial housing'], '#fff7ed', '#c2410c', size=17)
s.ar(640, 215, 640, 268, '#c2410c')
s.box(510, 270, 260, 70, ['Bimetal strip bends', 'the opposite way'], '#fff7ed', '#c2410c', size=17)
s.pl([(640, 340), (640, 431), (462, 431)], '#c2410c', 2.5, True, '6 4')
s.t(640, 370, 'cancels the', 17, '#c2410c', 'bold'); s.t(640, 394, 'ambient error', 17, '#c2410c', 'bold')
s.t(250, 505, 'No battery, no wiring, no power supply needed', 18, A2, 'bold')
fig(slug, 'gas-filled-thermometer-working-flowchart',
    'Flowchart of how a nitrogen filled thermometer turns bulb heat into pointer movement',
    'Diagram by Instrumentation Blog of the gas filled thermometer working sequence, from bulb heating and constant volume pressure rise to Bourdon tube movement, with bimetal ambient compensation.',
    'How a Gas Filled Thermometer Actually Works', s.svg())

s = S(480, 'Pressure versus temperature chart for a constant volume gas filled thermometer, 2000 kPa at 20 C rising to 2682 kPa at 120 C')
s.head('Gas Filled Thermometer Pressure vs Temperature', A2)
def gx(T): return 100 + T / 150 * 370
def gy(P): return 400 - (P - 1800) / 1100 * 300
for P in (1900, 2200, 2500, 2800):
    s.ln(gx(0), gy(P), gx(150), gy(P), '#e5e7eb', 1.5); s.t(gx(0) - 8, gy(P) + 6, f'{P:,}', 17, GREY, 'normal', 'end')
for T in (0, 50, 100, 150): s.t(gx(T), 426, str(T), 17, GREY)
s.ln(gx(0), 400, gx(150), 400, A2, 2.5); s.ln(gx(0), 400, gx(0), 85, A2, 2.5)
s.t(gx(0), 75, 'Pressure, kPa', 17, A2, 'bold', 'start'); s.t(gx(75), 456, 'Bulb temperature, °C', 17, A2, 'bold')
s.pl([(gx(T), gy(2000 * (T + 273.15) / 293.15)) for T in (0, 150)], A, 3.5, False)
for T, P, lab in ((20, 2000, '2,000 kPa at 20°C'), (120, 2682, '2,682 kPa at 120°C')):
    dot(s, gx(T), gy(P), '#c2410c', 8)
    s.ln(gx(T), gy(P), gx(T), 400, '#c2410c', 1.5, '4 4')
s.t(gx(20) + 14, gy(2000) + 26, '2,000 kPa at 20°C', 17, '#c2410c', 'bold', 'start')
s.t(gx(120) - 14, gy(2682) - 14, '2,682 kPa at 120°C', 17, '#c2410c', 'bold', 'end')
rect(s, 510, 95, 270, 280, L, A, 2.5, 10)
for i, ln in enumerate(['Constant volume', 'P2 = P1 × T2 ÷ T1', 'T1 = 293.15 K', 'T2 = 393.15 K', '2,000 × 393.15 ÷ 293.15', '= 2,682 kPa', 'about 34% rise', 'for a 100°C step']):
    s.t(645, 128 + i * 32, ln, 17 if i not in (5,) else 22, A2 if i != 5 else '#c2410c', 'bold' if i in (0, 5) else 'normal')
fig(slug, 'gas-filled-thermometer-pressure-temperature-chart',
    'Pressure vs temperature chart for a constant volume thermometer bulb rising from 2000 to 2682 kPa',
    'Diagram by Instrumentation Blog of the worked gas law example, where a bulb charged to 2,000 kPa at 20°C reaches 2,682 kPa at 120°C along a straight line.',
    'A Worked Example: Seeing the Gas Law in Action', s.svg())

# ================= 9. Creepage and clearance =================
slug = 'pcb-creepage-and-clearance'
A, A2, L = '#0369a1', '#0c4a6e', '#f0f9ff'
CU, BD = '#b45309', '#bbf7d0'

s = S(480, 'Creepage and clearance PCB cross section: flat board where both are equal and a grooved board where creepage is longer')
s.head('Creepage and Clearance on a PCB, Cross Section', A2)
s.ln(400, 55, 400, 340, '#d1d5db', 2, '6 6')
s.t(200, 88, 'Flat board: creepage = clearance', 18, A2, 'bold')
rect(s, 40, 250, 320, 60, BD, GREEN, 2); rect(s, 70, 232, 70, 18, CU, CU, 1); rect(s, 260, 232, 70, 18, CU, CU, 1)
s.ln(140, 205, 140, 232, A, 1.5, '3 3'); s.ln(260, 205, 260, 232, A, 1.5, '3 3')
s.ar(200, 215, 142, 215, A); s.ar(200, 215, 258, 215, A); s.t(200, 196, 'Clearance (air)', 17, A, 'bold')
s.ln(140, 250, 260, 250, RED, 4, '8 5'); s.t(200, 338, 'Creepage (surface)', 17, RED, 'bold')
s.t(600, 88, 'Groove: longer creepage, same clearance', 18, A2, 'bold')
s.raw(f'<polygon points="440,250 570,250 570,290 630,290 630,250 760,250 760,310 440,310" fill="{BD}" stroke="{GREEN}" stroke-width="2"/>')
rect(s, 470, 232, 70, 18, CU, CU, 1); rect(s, 660, 232, 70, 18, CU, CU, 1)
s.ln(540, 205, 540, 232, A, 1.5, '3 3'); s.ln(660, 205, 660, 232, A, 1.5, '3 3')
s.ar(600, 215, 542, 215, A); s.ar(600, 215, 658, 215, A); s.t(600, 196, 'Clearance (air)', 17, A, 'bold')
s.pl([(540, 250), (570, 250), (570, 290), (630, 290), (630, 250), (660, 250)], RED, 4, False, '8 5')
s.t(600, 338, 'Groove at least 1 mm wide (PD2)', 17, RED, 'bold')
s.t(400, 395, 'Clearance: shortest path through air, sized for transients', 17, A2)
s.t(400, 423, 'Creepage: shortest path along the surface, sized for working voltage', 17, A2)
s.t(400, 455, 'Creepage can never be smaller than clearance', 18, RED, 'bold')
fig(slug, 'creepage-and-clearance-pcb-cross-section-diagram',
    'Creepage and clearance on a PCB cross section, air path vs surface path with groove',
    'Diagram by Instrumentation Blog of PCB creepage and clearance, comparing a flat board with a 1 mm groove that lengthens the surface path but leaves the air gap unchanged.',
    'What Is Creepage and Clearance on a PCB?', s.svg())

s = S(600, 'Flowchart of seven creepage and clearance layout rules ending with a clearance margin check')
s.head('7 Creepage and Clearance Layout Rules', A2)
rules = ['1. Classify circuits: primary, secondary, SELV', '2. Pick the end product standard with the lab', '3. Set pollution degree, CTI, OVC and altitude',
         '4. Draw isolation barriers as keepout zones', '5. Add net class spacing rules in CAD', '6. Mill slots where surface distance is short', '7. Verify with the CAD checker and calipers']
for i, r in enumerate(rules):
    y = 60 + i * 60
    s.box(140, y, 520, 46, [r], L if i % 2 == 0 else '#ffffff', A2, size=17, bold_first=False)
    if i < 6: s.ar(400, y + 46, 400, y + 58, A2)
s.ar(400, 466, 400, 488, A2)
s.dia(400, 530, 240, 80, ['Margin', 'positive?'], '#fff7e6', A2, 17)
s.ar(520, 530, 568, 530, A2); s.t(544, 520, 'Yes', 17, GREEN, 'bold')
s.box(570, 505, 200, 50, ['Pass, release layout'], '#ecfccb', GREEN, size=17)
s.ar(280, 530, 232, 530, A2); s.t(256, 520, 'No', 17, RED, 'bold')
s.box(20, 505, 210, 50, ['Widen gap or barrier'], '#fee2e2', RED, size=17)
fig(slug, 'creepage-and-clearance-layout-rules-flowchart',
    'PCB isolation layout flowchart from circuit classification to spacing verification and margin check',
    'Diagram by Instrumentation Blog of seven creepage and clearance layout rules, from classifying circuits and setting inputs to slots, CAD rules, verification and the margin check.',
    '7 Essential Creepage and Clearance Layout Rules', s.svg())

s = S(500, 'Creepage and clearance values for 230 V mains: basic 1.5 and 2.5 mm, reinforced 3.0 and 5.0 mm, with altitude correction at 3000 m')
s.head('Creepage and Clearance for 230 V Mains', A2)
s.t(400, 70, '230 V AC, OVC II, PD2, FR4 Group IIIa, below 2000 m', 17, GREY)
def bxm(mm): return 270 + mm * 80
for mm in range(0, 7):
    s.ln(bxm(mm), 95, bxm(mm), 310, '#e5e7eb', 1.5); s.t(bxm(mm), 332, str(mm), 17, GREY)
s.t(bxm(6), 356, 'mm', 17, GREY, 'normal', 'end')
bars = [('Basic clearance', 1.5, A, '2.5 kV impulse'), ('Basic creepage', 2.5, RED, '250 V rms'), ('Reinforced clearance', 3.0, A, '4 kV impulse'), ('Reinforced creepage', 5.0, RED, '2 × 2.5 mm')]
for i, (lab, v, c, note) in enumerate(bars):
    y = 105 + i * 50
    rect(s, bxm(0), y, v * 80, 34, c, c, 1, 4)
    s.t(260, y + 23, lab, 17, A2, 'bold', 'end')
    if v < 4: s.t(bxm(v) + 8, y + 23, f'{v:.1f} mm, {note}', 17, c, 'bold', 'start')
    else: s.t(bxm(v) - 10, y + 23, f'{v:.1f} mm, {note}', 17, '#ffffff', 'bold', 'end')
rect(s, 40, 375, 720, 110, L, A, 2.5, 10)
s.t(400, 406, 'Altitude: reinforced clearance at 3000 m', 18, A2, 'bold')
s.t(400, 436, '3.0 × 1.14 = 3.42 mm required, layout gives 4.0 mm', 17, A2)
s.t(400, 466, 'Margin (4.0 minus 3.42) ÷ 3.42 = 17.0 percent, PASS', 17, GREEN, 'bold')
fig(slug, 'creepage-and-clearance-230v-mains-values-chart',
    'PCB spacing chart for 230 V mains basic and reinforced insulation in mm',
    'Diagram by Instrumentation Blog of 230 V mains spacing: 1.5 and 2.5 mm for basic insulation, 3.0 and 5.0 mm for reinforced, plus a 3000 m altitude check.',
    'Worked Example: 230 V Mains Basic and Reinforced Isolation', s.svg())

# ================= 10. Wellhead control panel =================
slug = 'wellhead-control-panel-whcp'
A, A2, L = '#0f766e', '#134e4a', '#f0fdfa'

s = S(530, 'Wellhead control panel block diagram with reservoir, duty and standby pumps, nitrogen accumulators, three pressure headers, electrical panel and PLC')
s.head('Wellhead Control Panel Block Diagram', A2)
rect(s, 20, 58, 760, 420, '#ffffff', GREY, 2, 12, '8 6')
s.t(40, 84, 'WHCP cabinet, SS316, IP 65', 17, GREY, 'bold', 'start')
s.box(30, 200, 150, 80, ['Oil reservoir', 'flame arrester'], L, A2, size=17)
s.box(220, 140, 150, 60, ['Duty pump'], L, A2, size=17)
s.box(220, 240, 150, 60, ['Standby pump'], L, A2, size=17)
s.box(420, 190, 130, 80, ['Accumulators', 'N2 precharge'], '#ecfeff', '#0e7490', size=17)
s.box(600, 90, 170, 60, ['HP header', 'to SCSSV'], '#fee2e2', RED, size=17)
s.box(600, 200, 170, 60, ['MP header', 'to SSV'], '#fff7ed', '#c2410c', size=17)
s.box(600, 310, 170, 60, ['LP header', 'pilot signals'], '#ecfccb', GREEN, size=17)
s.ln(180, 240, 200, 240, A2, 2.5); s.ln(200, 170, 200, 270, A2, 2.5); s.ar(200, 170, 218, 170, A2); s.ar(200, 270, 218, 270, A2)
s.ln(370, 170, 390, 170, A2, 2.5); s.ln(370, 270, 390, 270, A2, 2.5); s.ln(390, 170, 390, 270, A2, 2.5); s.ar(390, 230, 418, 230, A2)
s.ln(550, 230, 575, 230, A2, 2.5); s.ln(575, 120, 575, 340, A2, 2.5)
s.ar(575, 120, 598, 120, A2); s.ar(575, 230, 598, 230, A2); s.ar(575, 340, 598, 340, A2)
s.t(485, 300, 'Sized for two full', 17, '#0e7490'); s.t(485, 322, 'valve cycles', 17, '#0e7490')
s.box(220, 380, 330, 70, ['Electrical panel', 'starters, relays, MCBs'], '#f8fafc', A2, size=17)
s.box(30, 380, 150, 70, ['Separate PLC', 'control logic'], '#f8fafc', A2, size=17)
s.ar(182, 402, 218, 402, A2); s.ar(218, 430, 182, 430, A2)
s.ar(295, 378, 295, 302, A2)
s.t(400, 505, 'Instruments: transmitters, gauges, level devices, solenoid valves', 17, A2)
fig(slug, 'wellhead-control-panel-hydraulic-block-diagram',
    'Wellhead control panel block diagram with reservoir, pumps, accumulators and pressure headers',
    'Diagram by Instrumentation Blog of a WHCP with reservoir, duty and standby pumps, nitrogen accumulators, high, medium and low pressure headers, electrical panel and separate PLC.',
    '6 Major Parts Inside a WHCP', s.svg())

s = S(480, 'WHCP fusible plug loop flowchart: fire melts the alloy core, the loop loses pressure and the well is shut in')
s.head('Fusible Plug Loop Shutdown in a WHCP', A2)
steps = [['Fusible plug loop holds hydraulic pressure'], ['Fire reaches the wellhead area'], ['Low melting alloy core melts'],
         ['Loop loses pressure instantly'], ['Pressure drop trips the well shut']]
for i, ln in enumerate(steps):
    y = 65 + i * 80
    c = RED if i in (1, 4) else A2
    s.box(60, y, 440, 56, ln, '#fee2e2' if i in (1, 4) else L, c, size=17)
    num(s, 35, y + 28, i + 1, c, 15)
    if i < 4: s.ar(280, y + 56, 280, y + 78, A2)
s.box(545, 165, 225, 150, ['Works without', 'electrical power,', 'PLC logic or', 'main pumps', 'only heat and pressure'], '#fff7ed', '#c2410c', size=17)
s.ln(500, 240, 545, 240, '#c2410c', 2, '5 4')
s.t(400, 465, 'A passive fire detection system built into the hydraulic supply', 17, GREY)
fig(slug, 'wellhead-control-panel-fusible-plug-shutdown-flowchart',
    'WHCP fusible plug loop flowchart showing how fire melts the plug and shuts the well',
    'Diagram by Instrumentation Blog of a WHCP fusible plug loop: fire melts the alloy core, the loop loses pressure and the pressure drop shuts the well in without power.',
    'How Fusible Plug Loops Trigger an Automatic Shutdown', s.svg())

s = S(520, 'WHCP high, medium and low pressure headers feeding the SCSSV, SSV and pilot signals, plus pump and accumulator sizing targets')
s.head('WHCP Hydraulic Pressure Headers: HP, MP, LP', A2)
hdr = [('High', RED, '#fee2e2', ['SCSSV, Surface Controlled', 'Subsurface Safety Valve', 'Holds the downhole valve open']),
       ('Medium', '#c2410c', '#fff7ed', ['SSV, Surface Safety Valve', 'on the Christmas tree', 'Operates the surface valve']),
       ('Low', GREEN, '#ecfccb', ['Instrument and pilot signals', 'Pilot valves and signal', 'circuits needing low force'])]
for i, (t, c, f, lines) in enumerate(hdr):
    y = 65 + i * 110
    s.box(30, y, 200, 90, [t, 'pressure'], f, c, tc=c, size=20)
    s.ar(232, y + 45, 286, y + 45, c, 3)
    s.box(290, y, 480, 90, lines, '#ffffff', c, size=17)
rect(s, 30, 405, 740, 95, L, A2, 2, 10)
s.t(400, 440, 'Pump: full pressure restored in about 15 minutes', 17, A2, 'bold')
s.t(400, 472, 'Accumulator: two full valve cycles without the pump', 17, A2, 'bold')
fig(slug, 'wellhead-control-panel-pressure-headers-infographic',
    'WHCP high, medium and low pressure headers feeding SCSSV, SSV and pilot signals',
    'Diagram by Instrumentation Blog of the three WHCP hydraulic headers, high pressure to the SCSSV, medium to the SSV and low to pilots, with pump and accumulator sizing targets.',
    'The Three Hydraulic Pressure Headers in a WHCP', s.svg())

main()
