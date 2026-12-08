import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'
ORANGE = '#ea580c'

def dot(s, x, y, c='#1a2b4a', r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def rect(s, x, y, w, h, fill='#ffffff', stroke='#1a2b4a', sw=2.5, rx=0, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def circ(s, x, y, r, fill='#ffffff', stroke='#1a2b4a', sw=2.5):
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def poly(s, pts, fill, stroke, sw=2.5):
    s.raw(f'<polygon points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def ground(s, x, y, c='#1a2b4a'):
    s.ln(x - 18, y, x + 18, y, c, 3); s.ln(x - 11, y + 8, x + 11, y + 8, c, 3); s.ln(x - 4, y + 16, x + 4, y + 16, c, 3)
def card(s, x, y, w, h, big, lines, c, fill='#ffffff', bsize=26):
    rect(s, x, y, w, h, fill, c, 2.5, 10)
    s.t(x + w / 2, y + 38, big, bsize, c, 'bold')
    for i, ln in enumerate(lines): s.t(x + w / 2, y + 68 + i * 23, ln, 17, '#1a2b4a')
def zig(s, x0, x1, y, amp, n, c, w=2.5):
    pts = [(x0, y)]
    step = (x1 - x0) / (2 * n)
    for i in range(1, 2 * n):
        pts.append((x0 + i * step, y + (amp if i % 2 else -amp)))
    pts.append((x1, y))
    s.pl(pts, c, w, False)
def vzig(s, x, y0, y1, amp, n, c, w=2.5):
    pts = [(x, y0)]
    step = (y1 - y0) / (2 * n)
    for i in range(1, 2 * n):
        pts.append((x + (amp if i % 2 else -amp), y0 + i * step))
    pts.append((x, y1))
    s.pl(pts, c, w, False)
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

# ================= 1. ACB vs VCB vs SF6 =================
slug = 'acb-vs-vcb-vs-sf6-circuit-breaker'
A, A2, L = '#4f46e5', '#312e81', '#e0e7ff'

s = S(540, 'ACB vs VCB vs SF6 diagram: arc chute plates in air, contacts in a sealed vacuum bottle, contacts in pressurized SF6 gas')
s.head('ACB vs VCB vs SF6: Where the Arc Is Quenched', A2)
panels = [('ACB', 'Arc chute plates', 'Up to about 1000 V', 'Arc chutes need checks', 'LT switchboards, MCC'),
          ('VCB', 'Sealed vacuum bottle', '3.3 kV to 36 kV', 'Low maintenance', 'MV feeders, motors'),
          ('SF6', 'SF6 gas at pressure', '36 kV and above', 'Monitor gas pressure', 'EHV substations')]
for i, (nm, part, volt, mnt, use) in enumerate(panels):
    x0 = 25 + i * 255; cx = x0 + 120
    rect(s, x0, 60, 240, 420, '#ffffff', A2, 2, 12)
    s.t(cx, 94, nm, 24, A2, 'bold')
    if nm == 'ACB':
        for y in range(176, 280, 16):
            s.ln(cx - 75, y, cx - 30, y, GREY, 4); s.ln(cx + 30, y, cx + 75, y, GREY, 4)
        top, bot = 190, 262
    elif nm == 'VCB':
        rect(s, cx - 50, 150, 100, 160, L, A2, 2.5, 18)
        vzig(s, cx, 268, 300, 14, 4, A2, 2.5)
        top, bot = 200, 248
    else:
        rect(s, cx - 70, 135, 140, 190, '#dcfce7', GREEN, 2.5, 26)
        for (dx, dy) in [(-48, 160), (45, 165), (-50, 300), (48, 296), (-52, 230), (52, 235), (0, 312)]:
            dot(s, cx + dx, dy, GREEN, 4)
        s.ln(cx - 32, 200, cx - 22, 250, A2, 3); s.ln(cx + 32, 200, cx + 22, 250, A2, 3)
        top, bot = 196, 254
    s.ln(cx, 118, cx, top - 18, A2, 8)
    rect(s, cx - 15, top - 18, 30, 18, A2, A2, 1)
    rect(s, cx - 15, bot, 30, 18, A2, A2, 1)
    s.ln(cx, bot + 18, cx, 340, A2, 8)
    vzig(s, cx, top, bot, 7, 3, ORANGE, 3)
    s.t(cx, 370, part, 17, A, 'bold')
    s.t(cx, 402, volt, 18, A2, 'bold')
    s.t(cx, 430, mnt, 17, GREY)
    s.t(cx, 458, use, 17, GREY)
s.t(400, 515, 'Same sequence in all three: contacts part, an arc forms, the medium quenches it', 17, A2, 'bold')
fig(slug, 'acb-vs-vcb-vs-sf6-arc-quenching-diagram',
    'ACB vs VCB vs SF6 diagram of air arc chutes, vacuum bottle and SF6 gas chamber',
    'Diagram by Instrumentation Blog of how air circuit breakers, vacuum circuit breakers and SF6 breakers quench the arc, with the voltage range and maintenance need of each.',
    'The Three Breaker Types Compared', s.svg())

s = S(620, 'Circuit breaker selection flowchart: find breaking kA, then ACB up to 1000 V, VCB 3.3 to 36 kV, SF6 at 36 kV and above')
s.head('Choosing ACB, VCB or SF6 Circuit Breaker', A2)
s.box(100, 60, 320, 56, ['System voltage and fault MVA'], L, A2, size=18)
s.ar(260, 116, 260, 144, A2)
s.box(100, 146, 320, 70, ['Breaking kA =', 'MVA ÷ (1.732 × kV)'], '#ffffff', A2, size=18)
s.ar(260, 216, 260, 244, A2)
s.dia(260, 300, 260, 108, ['Up to', '1000 V?'], '#fff7e6', A2)
s.ar(390, 300, 478, 300, A2); s.t(434, 290, 'Yes', 17, A2, 'bold')
s.box(480, 262, 290, 76, ['ACB, air breaker', 'LT switchboards, MCC'], L, A, size=18)
s.ar(260, 354, 260, 392, A2); s.t(275, 380, 'No', 17, A2, 'bold', 'start')
s.dia(260, 448, 260, 108, ['Up to', '36 kV?'], '#fff7e6', A2)
s.ar(390, 448, 478, 448, A2); s.t(434, 438, 'Yes', 17, A2, 'bold')
s.box(480, 410, 290, 76, ['VCB, vacuum breaker', '3.3 kV to 36 kV feeders'], L, A, size=18)
s.ar(260, 502, 260, 530, A2); s.t(275, 522, 'No', 17, A2, 'bold', 'start')
s.box(100, 532, 320, 70, ['SF6 gas breaker', '36 kV and above, EHV'], L, A, size=18)
s.box(480, 532, 290, 70, ['Rated kA must cover', 'the fault, after derating'], '#ffffff', GREY, size=17)
fig(slug, 'acb-vs-vcb-vs-sf6-selection-flowchart',
    'Circuit breaker selection flowchart choosing ACB, VCB or SF6 by system voltage and breaking kA',
    'Diagram by Instrumentation Blog of a selection flow that sizes breaking current first, then picks an ACB up to 1000 V, a VCB from 3.3 to 36 kV or SF6 above.',
    'Where Each Type Is Typically Used', s.svg())

s = S(470, 'Breaking capacity example: 500 MVA fault at 11 kV gives 500 divided by 19.05 equals 26.2 kA')
s.head('Circuit Breaker Breaking Capacity Calculation', A2)
s.t(400, 92, 'Breaking current, kA = Fault MVA ÷ (1.732 × kV)', 20, A2, 'bold')
card(s, 40, 130, 220, 96, '500 MVA', ['Fault level'], A, L)
card(s, 290, 130, 220, 96, '11 kV', ['System voltage'], A, L)
card(s, 540, 130, 220, 96, '19.05', ['1.732 × 11'], A, L)
s.ar(400, 248, 400, 276, A2)
rect(s, 190, 280, 420, 110, '#ffffff', A2, 3, 12)
s.t(400, 330, '26.2 kA', 36, RED, 'bold')
s.t(400, 368, '500 ÷ 19.05 = 26.2 kA', 18, A2)
s.t(400, 428, 'Pick a breaker rated at or above 26.2 kA at 11 kV, a VCB voltage class', 17, A2, 'bold')
fig(slug, 'acb-vs-vcb-vs-sf6-breaking-capacity-infographic',
    'Breaking capacity formula card for a 500 MVA fault at 11 kV giving 26.2 kA',
    'Diagram by Instrumentation Blog of the breaking current formula, where a 500 MVA fault level on an 11 kV system needs a breaker rated for at least 26.2 kA.',
    'Estimating Required Breaking Capacity', s.svg())

# ================= 2. Differential pressure switch =================
slug = 'differential-pressure-switch-working'
A, A2, L = '#0891b2', '#164e63', '#cffafe'

s = S(500, 'Differential pressure switch diagram: high port P1 and low port P2 on either side of a diaphragm, range spring, rod and SPDT microswitch')
s.head('Differential Pressure Switch Internal Diagram', A2)
rect(s, 100, 140, 460, 200, '#ffffff', A2, 3, 10)
rect(s, 103, 143, 224, 194, '#fee2e2', '#fee2e2', 0, 8)
rect(s, 333, 143, 224, 194, L, L, 0, 8)
s.t(215, 178, 'High side P1', 18, RED, 'bold')
s.t(445, 178, 'Low side P2', 18, A2, 'bold')
rect(s, 322, 143, 16, 194, A2, A2, 1)
s.t(330, 128, 'Diaphragm', 17, A2, 'bold')
s.ar(240, 250, 312, 250, RED, 3); s.t(232, 232, 'ΔP force', 17, RED, 'bold', 'start')
zig(s, 345, 540, 250, 20, 6, '#6b7280', 3)
s.t(445, 300, 'Range spring', 17, A2, 'bold')
s.ln(338, 250, 600, 250, A2, 4)
rect(s, 540, 232, 20, 36, '#9ca3af', A2, 2)
rect(s, 600, 205, 170, 90, L, A2, 2.5, 8)
s.t(685, 240, 'Microswitch', 18, A2, 'bold'); s.t(685, 266, 'SPDT', 17, A2)
for x, lb in ((630, 'C'), (685, 'NO'), (740, 'NC')):
    s.ln(x, 295, x, 322, A2, 3); dot(s, x, 324, A2, 5); s.t(x, 348, lb, 17, A2, 'bold')
s.t(685, 378, '15 A, 120 to 480 VAC', 17, GREY)
s.t(550, 326, 'Set screw', 17, GREY, 'normal', 'end')
for x, lb, c in ((215, 'High port P1, upstream', RED), (445, 'Low port P2, downstream', A2)):
    s.ln(x - 10, 340, x - 10, 400, c, 3); s.ln(x + 10, 340, x + 10, 400, c, 3)
    s.ar(x, 404, x, 352, c, 2.5)
    s.t(x, 428, lb, 17, c, 'bold')
s.t(400, 474, 'Equal pressures cancel: only ΔP × area pushes against the spring', 17, A2, 'bold')
fig(slug, 'differential-pressure-switch-diagram',
    'Differential pressure switch diagram with high and low ports, diaphragm, range spring and SPDT microswitch',
    'Diagram by Instrumentation Blog of a two port differential pressure switch, where the pressure difference across the diaphragm overcomes the range spring and operates an SPDT contact.',
    'How the Two Port Mechanism Works', s.svg())

s = S(640, 'Flowchart for installing and setting a differential pressure switch: range, ratings, piping, manifold, set point, reset test')
s.head('How to Install and Set a Differential Pressure Switch', A2)
steps = ['Pick range: normal operating ΔP near mid range',
         'Check ratings: static pressure, temperature, contact load',
         'Pipe it: high port upstream, low port downstream',
         'Fit a 3 valve manifold to isolate, equalise and vent',
         'Apply test pressure, turn screw clockwise to raise set point']
for i, t in enumerate(steps):
    y = 60 + i * 74
    num(s, 72, y + 27, i + 1, A)
    s.box(105, y, 600, 54, [t], L if i % 2 == 0 else '#ffffff', A2, size=17, bold_first=False)
    s.ar(405, y + 54, 405, y + 72, A2)
s.dia(405, 476, 360, 100, ['Trips at set point', 'on rising test?'], '#fff7e6', A2, 17)
s.pl([(585, 476), (760, 476), (760, 383), (707, 383)], A2, 2.5)
s.t(605, 466, 'No', 17, A2, 'bold', 'start')
s.ar(405, 526, 405, 560, A2); s.t(420, 550, 'Yes', 17, A2, 'bold', 'start')
num(s, 72, 589, 6, A)
s.box(105, 562, 600, 54, ['Falling test: confirm reset point and deadband'], L, A2, size=17, bold_first=False)
fig(slug, 'differential-pressure-switch-setting-flowchart',
    'Flowchart of differential pressure switch installation and set point adjustment with rising and falling tests',
    'Diagram by Instrumentation Blog of the six steps to install and set a differential pressure switch, looping on the set screw until it trips at the set point.',
    'Installing and Setting a Differential Pressure Switch', s.svg())

s = S(540, 'Differential pressure switch set point 250 Pa at 44.4 percent of a 50 to 500 Pa range, resets at 230 Pa with 20 Pa deadband')
s.head('DP Switch Set Point and Deadband Example', A2)
def px(p): return 80 + (p - 50) / 450 * 640
rect(s, px(50), 120, 640, 36, '#f3f4f6', A2, 2)
rect(s, px(162.5), 120, px(387.5) - px(162.5), 36, '#bbf7d0', GREEN, 2)
s.ln(px(250), 108, px(250), 168, RED, 4)
s.t(px(250), 98, 'Set point 250 Pa = 44.4 %', 18, RED, 'bold')
for p, lb in ((50, '50 Pa'), (162.5, '162.5'), (387.5, '387.5'), (500, '500 Pa')):
    s.t(px(p), 182, lb, 17, GREY)
s.t(400, 208, 'Best zone: 25 to 75 % of the adjustable range', 17, GREEN, 'bold')
s.t(400, 236, '(250 minus 50) ÷ 450 × 100 = 44.4 %', 18, A2, 'bold')
def hx(p): return 120 + (p - 200) * 5.5
yon, yoff = 330, 450
s.ln(120, 470, 560, 470, A2, 2.5); s.ln(120, 470, 120, 280, A2, 2.5)
s.ln(120, yoff, hx(250), yoff, A, 4); s.ln(hx(230), yon, 560, yon, A, 4)
s.ar(hx(250), yoff, hx(250), yon + 4, RED, 3); s.ar(hx(230), yon, hx(230), yoff - 4, GREEN, 3)
s.t(110, yon + 6, 'ON', 17, A2, 'bold', 'end'); s.t(110, yoff + 6, 'OFF', 17, A2, 'bold', 'end')
s.ln(hx(230), 306, hx(250), 306, A2, 2); s.ln(hx(230), 298, hx(230), 314, A2, 2); s.ln(hx(250), 298, hx(250), 314, A2, 2)
s.t(340, 292, 'Deadband 20 Pa', 17, A2, 'bold')
s.t(hx(230), 494, '230', 17, GREEN, 'bold'); s.t(hx(250), 494, '250', 17, RED, 'bold')
s.t(520, 494, 'ΔP, Pa', 17, A2, 'bold')
s.t(200, 412, 'rising', 17, RED, 'normal'); s.t(480, 360, 'falling', 17, GREEN, 'normal')
rect(s, 590, 300, 190, 170, L, A2, 2.5, 10)
s.t(685, 332, 'Reset point', 18, A2, 'bold')
s.t(685, 364, '250 minus 20', 17, A2)
s.t(685, 402, '230 Pa', 28, GREEN, 'bold')
s.t(685, 436, 'on falling ΔP', 17, A2)
fig(slug, 'differential-pressure-switch-set-point-deadband-infographic',
    'DP switch set point and deadband chart, 250 Pa trip and 230 Pa reset',
    'Diagram by Instrumentation Blog of the worked example: a 250 Pa set point sits at 44.4 percent of a 50 to 500 Pa range and resets at 230 Pa.',
    'Checking Set Point Against Range', s.svg())

# ================= 3. Orifice plate thickness =================
slug = 'orifice-plate-thickness-performance'
A, A2, L = '#b45309', '#78350f', '#fef3c7'

s = S(540, 'Orifice plate thickness cross section: bore edge thickness e, plate thickness E, 45 degree downstream bevel, bore d and pipe D')
s.head('Standard Orifice Plate Dimensions: e, E and Bevel', A2)
rect(s, 60, 110, 680, 300, '#eff6ff', '#eff6ff', 0)
s.ln(60, 110, 740, 110, A2, 6); s.ln(60, 410, 740, 410, A2, 6)
poly(s, [(370, 110), (400, 110), (400, 195), (380, 215), (370, 215)], '#9ca3af', A2, 2.5)
poly(s, [(370, 410), (400, 410), (400, 325), (380, 305), (370, 305)], '#9ca3af', A2, 2.5)
s.ar(90, 260, 300, 260, '#2563eb', 3); s.t(150, 248, 'Flow', 18, '#2563eb', 'bold')
s.ln(370, 90, 400, 90, A2, 2); s.ln(370, 82, 370, 108, A2, 1.5); s.ln(400, 82, 400, 108, A2, 1.5)
s.t(385, 74, 'E, plate thickness', 17, A2, 'bold')
s.ln(275, 186, 372, 212, RED, 2); s.t(270, 180, 'e, bore edge', 17, RED, 'bold', 'end')
s.ln(436, 158, 393, 203, A, 2); s.t(440, 152, '45° downstream bevel', 17, A, 'bold', 'start')
s.ln(250, 352, 368, 308, A2, 2); s.t(245, 362, 'Sharp upstream edge', 17, A2, 'bold', 'end')
s.ln(470, 217, 470, 303, '#374151', 2); s.ln(462, 215, 478, 215, '#374151', 2); s.ln(462, 305, 478, 305, '#374151', 2)
s.t(484, 266, 'd, bore', 17, '#374151', 'bold', 'start')
s.ln(660, 114, 660, 406, '#374151', 2); s.ln(652, 118, 668, 118, '#374151', 2); s.ln(652, 402, 668, 402, '#374151', 2)
s.t(670, 266, 'D, pipe ID', 17, '#374151', 'bold', 'start')
for i, tx in enumerate(['0.005D ≤ e ≤ 0.02D', 'e ≤ E ≤ 0.05D', 'Bevel 45° ± 15°']):
    s.box(30 + i * 252, 440, 236, 56, [tx], L, A2, size=18)
s.t(400, 524, 'Example D = 100 mm: e from 0.5 mm to 2 mm', 17, A2, 'bold')
fig(slug, 'orifice-plate-thickness-dimensions-diagram',
    'Orifice plate thickness cross section showing bore edge e, plate thickness E and 45 degree bevel',
    'Diagram by Instrumentation Blog of standard orifice plate dimensions to ISO 5167, with bore edge e from 0.005D to 0.02D and a downstream relief bevel.',
    'ISO 5167 Orifice Plate Thickness Limits Formula', s.svg())

s = S(600, 'Orifice plate thickness check flowchart: below 0.005D too thin, up to 0.02D valid without bevel, up to 0.05D needs bevel')
s.head('Orifice Plate Thickness Check to ISO 5167', A2)
s.box(80, 58, 300, 70, ['Measure pipe ID D', 'and plate thickness E'], L, A2, size=17)
s.ar(230, 128, 230, 150, A2)
s.dia(230, 205, 280, 104, ['E below', '0.005D?'], '#fff7e6', A2)
s.ar(370, 205, 438, 205, A2); s.t(404, 195, 'Yes', 17, A2, 'bold')
s.box(440, 172, 330, 66, ['Too thin', 'may buckle under high DP'], '#fee2e2', RED, size=17)
s.ar(230, 257, 230, 288, A2); s.t(245, 278, 'No', 17, A2, 'bold', 'start')
s.dia(230, 340, 280, 104, ['E up to', '0.02D?'], '#fff7e6', A2)
s.ar(370, 340, 438, 340, A2); s.t(404, 330, 'Yes', 17, A2, 'bold')
s.box(440, 307, 330, 66, ['Valid to ISO 5167', 'no relief bevel needed'], '#dcfce7', GREEN, size=17)
s.ar(230, 392, 230, 423, A2); s.t(245, 413, 'No', 17, A2, 'bold', 'start')
s.dia(230, 475, 280, 104, ['E up to', '0.05D?'], '#fff7e6', A2)
s.ar(370, 475, 438, 475, A2); s.t(404, 465, 'Yes', 17, A2, 'bold')
s.box(440, 442, 330, 66, ['Add 45° relief bevel', 'keep e at 0.005D to 0.02D'], L, A, size=17)
s.ar(230, 527, 230, 540, A2)
s.box(80, 542, 300, 50, ['Over the ISO 5167 E limit'], '#fee2e2', RED, size=17, bold_first=False)
s.t(605, 560, 'D = 100 mm: 0.5, 2 and 5 mm', 17, GREY, 'bold')
fig(slug, 'orifice-plate-thickness-check-flowchart',
    'Flowchart checking orifice plate thickness against 0.005D, 0.02D and 0.05D limits with bevel decision',
    'Diagram by Instrumentation Blog of an ISO 5167 thickness check: plates under 0.005D risk buckling, up to 0.02D need no bevel, and thicker plates need a relief bevel.',
    'Orifice Plate Thickness Calculator (ISO 5167 Limits)', s.svg())

s = S(540, 'Orifice plate sizes chart: minimum and maximum thickness without bevel for DN50, DN100, DN200, DN300 and DN500 pipes')
s.head('Orifice Plate Sizes: Thickness Range by Pipe Size', A2)
def tx(mm): return 200 + mm * 52
for mm in (0, 2, 4, 6, 8, 10):
    s.ln(tx(mm), 80, tx(mm), 420, '#e5e7eb', 1.5); s.t(tx(mm), 444, f'{mm}', 17, GREY)
s.t(tx(5), 470, 'Thickness, mm', 17, A2, 'bold')
s.ln(200, 420, tx(10), 420, A2, 2.5)
rows = [('DN50', 0.25, 1.0), ('DN100', 0.5, 2.0), ('DN200', 1.0, 4.0), ('DN300', 1.5, 6.0), ('DN500', 2.5, 10.0)]
for i, (dn, mn, mx) in enumerate(rows):
    y = 110 + i * 64
    s.t(180, y + 22, dn, 18, A2, 'bold', 'end')
    rect(s, tx(mn), y + 4, tx(mx) - tx(mn), 26, A, A2, 1.5, 4)
    s.t(tx(mn), y - 6, f'{mn} to {mx} mm', 17, A2, 'normal', 'start')
s.t(400, 500, 'Minimum 0.005D, maximum without a relief bevel 0.02D', 17, A2, 'bold')
s.t(400, 526, 'Typical 3 to 6 mm plates on DN100 need a relief bevel', 17, GREY)
fig(slug, 'orifice-plate-thickness-by-pipe-size-chart',
    'Orifice plate sizes chart of minimum and maximum thickness from DN50 to DN500 pipes',
    'Diagram by Instrumentation Blog of orifice plate thickness limits by pipe size, from 0.25 to 1.0 mm on DN50 up to 2.5 to 10 mm on DN500.',
    'Orifice Plate Thickness Selection by Pipe Size and Pressure Class', s.svg())

# ================= 4. Automatic tank gauging =================
slug = 'automatic-tank-gauging-explained'
A, A2, L = '#0f766e', '#134e4a', '#ccfbf1'

s = S(560, 'Automatic tank gauging diagram: servo gauge displacer on wire, radar antenna beam, multi spot temperature element and three pressure sensors')
s.head('Automatic Tank Gauging: Servo, Radar and Hybrid', A2)
rect(s, 200, 260, 400, 220, '#dbeafe', '#dbeafe', 0)
s.ln(200, 260, 600, 260, '#2563eb', 3)
rect(s, 200, 120, 400, 360, 'none', A2, 3)
s.box(210, 64, 100, 48, ['Servo'], L, A2, size=18)
s.ln(260, 112, 260, 250, A2, 2, '6 4')
rect(s, 248, 248, 24, 18, ORANGE, A2, 2)
s.t(190, 262, 'Displacer', 17, ORANGE, 'bold', 'end'); s.ln(195, 257, 246, 257, ORANGE, 1.5)
s.box(460, 64, 100, 48, ['Radar'], L, A2, size=18)
poly(s, [(492, 112), (528, 112), (538, 136), (482, 136)], '#9ca3af', A2, 2)
s.ar(500, 140, 500, 254, RED, 2.5); s.ar(520, 254, 520, 140, '#2563eb', 2.5)
s.t(488, 200, 'Microwave', 17, RED, 'bold', 'end')
s.ln(340, 120, 340, 470, A2, 3)
for y in (180, 260, 330, 400, 460): dot(s, 340, y, RED, 6)
s.t(190, 392, 'Temperature', 17, RED, 'bold', 'end'); s.t(190, 414, 'element', 17, RED, 'bold', 'end')
s.ln(195, 400, 332, 400, RED, 1.5, '4 4')
for y, lb in ((170, 'P3 vapour'), (380, 'P2 middle'), (455, 'P1 bottom')):
    s.ln(600, y, 618, y, A2, 3); circ(s, 630, y, 12, L, A2, 2.5); s.t(650, y + 6, lb, 17, A2, 'bold', 'start')
s.t(400, 512, 'Servo ±0.4 to 0.7 mm, radar ±0.4 mm or better', 17, A2, 'bold')
s.t(400, 540, 'Hybrid adds temperature and pressure for mass and density', 17, GREY)
fig(slug, 'automatic-tank-gauging-servo-radar-hybrid-diagram',
    'Automatic tank gauging diagram with servo displacer, radar antenna, temperature element and pressure sensors',
    'Diagram by Instrumentation Blog of a storage tank fitted with a servo gauge, a radar gauge, a multi spot temperature element and three pressure sensors for hybrid gauging.',
    'ATG Technology Types', s.svg())

s = S(600, 'Radar tank gauge time of flight flowchart: FMCW echo, transit time, velocity C over root K, distance, blocking distance check, level')
s.head('Radar Tank Gauge Time of Flight Steps', A2)
steps = ['FMCW signal sent to the liquid, echo returns', 'Measure round trip transit time t',
         'V = C ÷ √K, with C = 300,000 km/s', 'Distance to surface = V × t ÷ 2']
for i, t in enumerate(steps):
    y = 58 + i * 66
    s.box(60, y, 440, 48, [t], L if i % 2 == 0 else '#ffffff', A2, size=17, bold_first=False)
    s.ar(280, y + 48, 280, y + 64, A2)
s.dia(280, 372, 340, 96, ['Surface inside', 'blocking distance?'], '#fff7e6', A2, 17)
s.ar(450, 372, 548, 372, A2); s.t(500, 362, 'Yes', 17, A2, 'bold')
s.box(550, 336, 230, 72, ['Not reliable', 'keep fill below it'], '#fee2e2', RED, size=17)
s.ar(280, 420, 280, 448, A2); s.t(295, 440, 'No', 17, A2, 'bold', 'start')
s.box(60, 450, 440, 48, ['Level = reference height minus distance'], L, A2, size=17, bold_first=False)
s.ar(280, 498, 280, 522, A2)
s.box(60, 524, 440, 54, ['Level to inventory and custody transfer'], '#ffffff', A2, size=17, bold_first=False)
fig(slug, 'automatic-tank-gauging-radar-time-of-flight-flowchart',
    'Radar tank gauge flowchart from FMCW echo and transit time to distance and level',
    'Diagram by Instrumentation Blog of how a radar tank gauge turns the round trip time of an FMCW signal into distance and then level, after a blocking distance check.',
    'Radar Time-of-Flight Principle', s.svg())

s = S(530, 'Servo gauge vs radar gauge comparison table with accuracy, maintenance, density and stilling well, plus hybrid tank gauging')
s.head('Servo vs Radar Tank Gauge Comparison', A2)
table(s, 20, 62, [(220, 'Factor'), (270, 'Servo gauge'), (270, 'Radar gauge')],
      [('Moving parts', 'Displacer, wire drum', 'None'),
       ('Accuracy', '±0.4 to 0.7 mm', '±0.4 mm or better'),
       ('Maintenance', 'Cleaning, wear parts', 'Minimal'),
       ('Density', 'Possible, no standard', 'Needs pressure sensor'),
       ('Stilling well', 'Works with reducers', 'Reducer removed')], A, A2, L, rh=48)
s.box(20, 370, 760, 72, ['Hybrid tank gauging', 'Level gauge + temperature + pressure = volume, mass and density'], L, A, size=17)
s.t(400, 482, 'API MPMS Ch 3.1B and 7, ISO 4266 and ISO 11223, API 2350 overfill', 17, A2, 'bold')
fig(slug, 'automatic-tank-gauging-servo-vs-radar-infographic',
    'Servo vs radar tank gauge comparison of accuracy, moving parts, maintenance and density',
    'Diagram by Instrumentation Blog comparing servo and radar automatic tank gauges on accuracy, maintenance, density and stilling wells, with the hybrid option and governing standards.',
    'Comparison Table', s.svg())

# ================= 5. Ferrite bead vs common mode choke =================
slug = 'ferrite-bead-vs-common-mode-choke-when-to-use-which'
A, A2, L = '#be185d', '#831843', '#fce7f3'

s = S(520, 'Ferrite bead on one wire versus common mode choke with two opposite windings where differential flux cancels and common mode flux adds')
s.head('Ferrite Bead vs Common Mode Choke: How They Work', A2)
rect(s, 15, 58, 375, 410, '#ffffff', A2, 2, 12); rect(s, 410, 58, 375, 410, '#ffffff', A2, 2, 12)
s.t(202, 88, 'Ferrite bead', 20, A2, 'bold'); s.t(597, 88, 'Common mode choke', 20, A2, 'bold')
s.ln(40, 190, 365, 190, '#1f2937', 3)
zig(s, 50, 140, 190, 10, 5, RED, 2.5)
rect(s, 150, 152, 100, 76, '#4b5563', '#1f2937', 2, 14)
s.t(95, 240, 'Noise in', 17, RED, 'bold'); s.t(310, 240, 'Cleaner out', 17, GREEN, 'bold')
for i, ln in enumerate(['One wire through the core', 'Lossy at tens to hundreds MHz', 'Noise dissipated as heat', 'In band signal also loses']):
    s.t(202, 300 + i * 34, ln, 17, A2)
rect(s, 530, 112, 140, 150, '#e5e7eb', '#4b5563', 2.5, 12)
for y, sw in ((150, 1), (222, 0)):
    s.ln(430, y, 545, y, '#1f2937', 3); s.ln(655, y, 765, y, '#1f2937', 3)
    d = f'M545 {y} ' + ' '.join(f'a10 10 0 0 {sw} 22 0' for _ in range(5))
    s.raw(f'<path d="{d}" fill="none" stroke="{A}" stroke-width="3"/>')
s.t(440, 138, 'Line A', 17, A2, 'bold', 'start'); s.t(440, 252, 'Line B', 17, A2, 'bold', 'start')
s.ar(430, 322, 500, 322, GREEN, 3); s.ar(500, 346, 430, 346, GREEN, 3)
s.t(515, 330, 'Differential', 17, GREEN, 'bold', 'start'); s.t(515, 352, 'flux cancels, passes', 17, A2, 'normal', 'start')
s.ar(430, 402, 500, 402, RED, 3); s.ar(430, 426, 500, 426, RED, 3)
s.t(515, 410, 'Common mode', 17, RED, 'bold', 'start'); s.t(515, 432, 'flux adds, blocked', 17, A2, 'normal', 'start')
s.t(400, 500, 'One line gets a bead, a differential pair gets a choke', 18, A2, 'bold')
fig(slug, 'ferrite-bead-vs-common-mode-choke-diagram',
    'Ferrite Bead vs Common Mode Choke diagram with one wire bead and two winding choke flux',
    'Diagram by Instrumentation Blog comparing a ferrite bead on a single wire with a common mode choke, where differential flux cancels and common mode flux adds.',
    'Ferrite Bead vs Common Mode Choke', s.svg())

s = S(590, 'Flowchart choosing a ferrite bead or common mode choke from whether the line is a differential pair carrying a wanted signal')
s.head('Common Mode Choke vs Ferrite Bead Selection', A2)
s.box(250, 58, 300, 50, ['Noise found on a line'], L, A2, size=18)
s.ar(400, 108, 400, 132, A2)
s.dia(400, 195, 400, 120, ['Differential pair with', 'a wanted signal?'], '#fff7e6', A2, 17)
s.ar(210, 195, 210, 290, A2); s.t(195, 245, 'No', 17, A2, 'bold', 'end')
s.ar(590, 195, 590, 290, A2); s.t(605, 245, 'Yes', 17, A2, 'bold', 'start')
s.box(50, 292, 320, 60, ['Ferrite bead', 'one wire through core'], L, A, size=17)
s.ar(210, 352, 210, 378, A2)
s.box(50, 380, 320, 84, ['Match peak impedance', 'to the noise frequency', '(rated at 100 MHz)'], '#ffffff', A2, size=17)
s.ar(210, 464, 210, 490, A2)
s.box(50, 492, 320, 66, ['Mostly resistive there', 'so noise turns to heat'], '#ffffff', A2, size=17)
s.box(430, 292, 320, 60, ['Common mode choke', 'matched windings'], L, A, size=17)
s.ar(590, 352, 590, 378, A2)
s.box(430, 380, 320, 84, ['Rated current above load', 'so the core never saturates', 'CM impedance in noise band'], '#ffffff', A2, size=17)
s.ar(590, 464, 590, 490, A2)
s.box(430, 492, 320, 66, ['Check winding polarity', 'before EMI testing'], '#ffffff', A2, size=17)
fig(slug, 'ferrite-bead-vs-common-mode-choke-selection-flowchart',
    'Common mode choke vs ferrite bead selection flowchart based on single line or differential pair',
    'Diagram by Instrumentation Blog of a selection flow: a single line gets a ferrite bead matched by impedance, a differential pair gets a common mode choke checked for current and polarity.',
    'Ferrite Bead vs Common Mode Choke: Quick Selection Guide', s.svg())

s = S(500, 'Ferrite bead vs common mode choke comparison table of conductors, differential loss, common mode attenuation, DC current, placement and cost')
s.head('Ferrite Bead vs Choke: Key Differences', A2)
table(s, 25, 62, [(250, 'Property'), (250, 'Ferrite bead'), (250, 'Common mode choke')],
      [('Conductors', 'One', 'Two or more, matched'),
       ('Differential loss', 'Present', 'Very low by design'),
       ('CM attenuation', 'Limited', 'High, main purpose'),
       ('DC current', 'Can saturate', 'Flux cancels'),
       ('Placement', 'Single trace', 'USB, Ethernet, AC input'),
       ('Cost', 'Lower', 'Higher per line')], A, A2, L, rh=48)
s.t(400, 438, 'Many boards use both: beads on single lines,', 17, A2, 'bold')
s.t(400, 464, 'chokes on differential pairs', 17, A2, 'bold')
fig(slug, 'ferrite-bead-vs-common-mode-choke-comparison-infographic',
    'Comparison table of ferrite bead and common mode choke conductors, losses, saturation and cost',
    'Diagram by Instrumentation Blog comparing ferrite beads and common mode chokes on conductors, differential signal loss, common mode attenuation, DC saturation, placement and cost.',
    'Key Differences Between the Two', s.svg())


# ================= 6. Paramagnetic oxygen analyzer =================
slug = 'paramagnetic-oxygen-analyzer-working'
A, A2, L = '#2563eb', '#1e3a8a', '#dbeafe'

s = S(520, 'Paramagnetic oxygen analyzer dumbbell cell: magnet poles, nitrogen filled spheres on a fibre, mirror, light source, photocells, amplifier and feedback coil')
s.head('Dumbbell Paramagnetic Oxygen Analyzer Cell', A2)
s.box(30, 92, 140, 52, ['Light source'], '#fef9c3', '#a16207', size=17)
s.box(630, 88, 150, 60, ['Twin', 'photocells'], L, A2, size=17)
rect(s, 394, 78, 12, 8, A2, A2, 1)
s.ln(400, 86, 400, 228, '#6b7280', 1.5); s.ln(400, 252, 400, 330, '#6b7280', 1.5)
rect(s, 394, 330, 12, 8, A2, A2, 1)
rect(s, 392, 106, 16, 26, '#e5e7eb', A2, 2)
s.ar(172, 112, 390, 118, '#ca8a04', 2.5); s.ar(410, 118, 626, 112, '#ca8a04', 2.5)
s.t(430, 165, 'Mirror', 17, A2, 'bold', 'start')
poly(s, [(140, 170), (330, 215), (330, 265), (140, 310)], '#fca5a5', RED, 2.5)
poly(s, [(660, 170), (470, 215), (470, 265), (660, 310)], '#93c5fd', A2, 2.5)
s.t(200, 248, 'N', 28, RED, 'bold'); s.t(600, 248, 'S', 28, A2, 'bold')
s.ln(355, 240, 445, 240, A2, 3)
circ(s, 355, 240, 18, '#f1f5f9', A2, 2.5); circ(s, 445, 240, 18, '#f1f5f9', A2, 2.5)
rect(s, 389, 229, 22, 22, ORANGE, A2, 1.5)
s.t(250, 352, 'Nitrogen filled', 17, A2, 'bold'); s.t(250, 374, 'glass spheres', 17, A2, 'bold')
s.ln(290, 340, 345, 256, A2, 1.5)
s.ar(720, 148, 720, 358, A2, 2.5)
s.box(600, 360, 180, 56, ['Amplifier'], L, A2, size=18)
s.pl([(600, 388), (420, 388), (420, 254)], ORANGE, 2.5)
s.t(432, 378, 'Feedback current', 17, ORANGE, 'bold', 'start')
s.ar(690, 416, 690, 436, A2, 2.5)
s.box(600, 438, 180, 52, ['Output to display'], '#ffffff', A2, size=17, bold_first=False)
s.t(30, 464, 'Oxygen is pulled into the strong field', 17, A2, 'bold', 'start')
s.t(30, 489, 'and turns the dumbbell; current to null it', 17, A2, 'bold', 'start')
s.t(30, 514, 'is proportional to oxygen', 17, A2, 'bold', 'start')
fig(slug, 'paramagnetic-oxygen-analyzer-dumbbell-cell-diagram',
    'Paramagnetic oxygen analyzer dumbbell cell diagram with magnet poles, mirror, photocells and feedback coil',
    'Diagram by Instrumentation Blog of a dumbbell paramagnetic oxygen cell, where oxygen turns nitrogen filled spheres and a feedback current proportional to oxygen holds them at null.',
    'Dumbbell Type Paramagnetic Oxygen Analyzer', s.svg())

s = S(560, 'Paramagnetic oxygen analyzer sample system flowchart: probe and filter, heated line, sample cooler, pump and flow, analyzer at 55 C, vent')
s.head('Paramagnetic Analyzer Sample System Flow', A2)
rows = [('Probe and filter', 'Heated, at the stack or tap'), ('Heated line', 'Keeps gas above dew point'),
        ('Sample cooler', 'Removes water: dry basis'), ('Pump and flow', '300 to 900 ml/min, rotameter'),
        ('Analyzer cell', 'Held at constant 55 °C'), ('Vent', 'Short, open, no back pressure')]
for i, (a, b) in enumerate(rows):
    y = 58 + i * 76
    s.box(60, y, 260, 54, [a], L if i % 2 == 0 else '#ffffff', A2, size=18)
    s.t(350, y + 33, b, 17, A2, 'normal', 'start')
    if i < 5: s.ar(190, y + 54, 190, y + 74, A2)
s.t(400, 534, 'An air leak or a blocked vent makes the reading high', 17, RED, 'bold')
fig(slug, 'paramagnetic-oxygen-analyzer-sample-system-flowchart',
    'Sample system flowchart from probe and heated line through cooler and pump to the oxygen analyzer',
    'Diagram by Instrumentation Blog of an extractive sample system for a paramagnetic oxygen analyzer, from heated probe and cooler to the 55 degree cell and a free vent.',
    'Sample System and Installation', s.svg())

s = S(480, 'Excess air from dry oxygen: 3.0 percent O2 gives 16.76 percent excess air and air ratio 1.168, pressure correction 4.20 to 4.30 percent')
s.head('Excess Air From a Paramagnetic O₂ Reading', A2)
s.t(400, 86, 'Excess air (%) = O₂ ÷ (20.9 minus O₂) × 100', 20, A2, 'bold')
card(s, 40, 108, 220, 100, '3.0 %', ['Dry O₂ reading'], A, L)
card(s, 290, 108, 220, 100, '17.9', ['20.9 minus 3.0'], A, L)
card(s, 540, 108, 220, 100, '16.76 %', ['3.0 ÷ 17.9 × 100'], RED, '#fee2e2')
rect(s, 40, 236, 340, 130, '#ffffff', A2, 2.5, 10)
s.t(210, 268, 'Air ratio λ', 18, A2, 'bold'); s.t(210, 312, '1.168', 30, A, 'bold'); s.t(210, 348, '20.9 ÷ 17.9', 17, A2)
rect(s, 420, 236, 340, 130, '#ffffff', A2, 2.5, 10)
s.t(590, 268, 'Pressure correction', 18, A2, 'bold'); s.t(590, 312, '4.30 %', 30, A, 'bold'); s.t(590, 348, '4.20 × 1013 ÷ 990', 17, A2)
s.t(400, 408, 'Calibrated at 1013 hPa, now venting at 990 hPa and showing 4.20 %', 17, GREY)
s.t(400, 444, 'Paramagnetic reads dry basis; a wet basis zirconia reads slightly lower', 17, A2, 'bold')
fig(slug, 'paramagnetic-oxygen-analyzer-excess-air-infographic',
    'Excess air calculation from 3 percent dry oxygen giving 16.76 percent and air ratio 1.168',
    'Diagram by Instrumentation Blog of the excess air worked example, where 3.0 percent dry oxygen gives 16.76 percent excess air, plus a barometric correction from 4.20 to 4.30 percent.',
    'Excess Air Calculator From Dry Oxygen', s.svg())

# ================= 7. Sensor selection criteria =================
slug = 'sensor-selection-criteria'
A, A2, L = '#65a30d', '#365314', '#ecfccb'

s = S(520, 'Sensor process protection types: direct contact orifice plate, sheath protected thermocouple in thermowell, sample extraction to an analyzer')
s.head('Sensor Protection Type and Response Time', A2)
titles = ['Direct contact', 'Sheath protection', 'Sample extraction']
ex = [('Orifice plates,', 'level floats'), ('Thermocouples,', 'pressure diaphragms'), ('On stream', 'analyzers')]
eff = [('Fastest response', GREEN), ('Slower response', ORANGE), ('Longest delay', RED)]
for i in range(3):
    x0 = 25 + i * 255; cx = x0 + 120
    rect(s, x0, 60, 240, 380, '#ffffff', A2, 2, 12)
    s.t(cx, 92, titles[i], 20, A2, 'bold')
    xe = cx + 100 if i < 2 else cx - 10
    s.ln(cx - 100, 180, xe, 180, A2, 4); s.ln(cx - 100, 270, xe, 270, A2, 4)
    rect(s, cx - 100, 182, xe - cx + 100, 86, '#e0f2fe', '#e0f2fe', 0)
    s.ar(cx - 95, 225, cx - 55, 225, '#2563eb', 2.5)
    if i == 0:
        rect(s, cx - 4, 182, 8, 30, A2, A2, 1); rect(s, cx - 4, 238, 8, 30, A2, A2, 1)
        s.ln(cx - 30, 178, cx - 30, 140, A2, 2.5); s.ln(cx + 30, 178, cx + 30, 140, A2, 2.5)
        s.box(cx - 50, 112, 100, 30, ['DP'], L, A2, size=17)
    elif i == 1:
        rect(s, cx - 12, 130, 24, 118, '#d1d5db', A2, 2, 10)
        s.ln(cx, 118, cx, 236, RED, 3)
        s.box(cx - 32, 104, 64, 30, ['TC'], L, A2, size=17)
    else:
        s.pl([(cx - 60, 178), (cx - 60, 130), (cx + 55, 130), (cx + 55, 190)], A2, 2.5, True, '7 5')
        s.box(cx + 5, 192, 100, 56, ['Analyzer'], L, A2, size=17)
    s.t(cx, 320, ex[i][0], 17, A2, 'bold'); s.t(cx, 344, ex[i][1], 17, A2, 'bold')
    s.t(cx, 395, eff[i][0], 18, eff[i][1], 'bold')
s.ar(80, 468, 720, 468, GREY, 3)
s.t(400, 500, 'Delay grows as the sensor moves away from the process', 17, A2, 'bold')
fig(slug, 'sensor-selection-criteria-protection-response-diagram',
    'Sensor selection criteria diagram of direct contact, sheath protection and sample extraction response',
    'Diagram by Instrumentation Blog of three ways to protect a sensor from the process: direct contact responds fastest, a sheath is slower and sample extraction adds the longest delay.',
    'Process Environment Protection Affects Response Time Too', s.svg())

s = S(600, 'Sensor selection flowchart: rank criteria, set range, accuracy and reproducibility, protection and response, safety and backup, lifetime cost')
s.head('How to Select a Sensor: Step by Step', A2)
steps = ['Rank the criteria that matter for this duty', 'Range: smallest round span that covers the process',
         'Accuracy, repeatability and long term reproducibility', 'Protection vs response: contact, sheath or extraction',
         'Safety: flammable area design and a backup sensor', 'Price the full life: buy, install, wire and maintain']
for i, t in enumerate(steps):
    y = 56 + i * 62
    num(s, 75, y + 23, i + 1, A)
    s.box(110, y, 580, 46, [t], L if i % 2 == 0 else '#ffffff', A2, size=17, bold_first=False)
    s.ar(400, y + 46, 400, y + 60 if i < 5 else y + 74, A2)
s.dia(400, 474, 360, 84, ['Fits the need at the', 'lowest life cost?'], '#fff7e6', A2, 17)
s.pl([(580, 474), (760, 474), (760, 79), (692, 79)], A2, 2.5)
s.t(600, 464, 'No', 17, A2, 'bold', 'start')
s.ar(400, 516, 400, 538, A2); s.t(415, 532, 'Yes', 17, A2, 'bold', 'start')
s.box(250, 540, 300, 44, ['Specify the sensor'], A, A2, '#ffffff', size=18)
fig(slug, 'sensor-selection-criteria-flowchart',
    'Sensor selection criteria flowchart from ranking criteria and range to safety and lifetime cost',
    'Diagram by Instrumentation Blog of a six step sensor selection flow covering range, accuracy, protection, safety and full life cost, looping back until the choice fits.',
    'Dynamics, Maintenance, and Safety Considerations', s.svg())

s = S(470, 'Six sensor selection criteria infographic: accuracy, repeatability, range, reliability, linearity and cost')
s.head('6 Core Sensor Selection Criteria', A2)
cards = [('Accuracy', 'Closeness to the', 'true value'), ('Repeatability', 'Same result in', 'repeated trials'),
         ('Range', 'Lower and upper', 'measurement limits'), ('Reliability', 'Keeps working over', 'its service period'),
         ('Linearity', 'Output tracks a', 'straight line'), ('Cost', 'Purchase, install and', 'lifetime maintenance')]
for i, (t, a, b) in enumerate(cards):
    x = 25 + (i % 3) * 255; y = 62 + (i // 3) * 165
    rect(s, x, y, 240, 148, L if i % 2 == 0 else '#ffffff', A2, 2.5, 12)
    num(s, x + 120, y + 26, i + 1, A)
    s.t(x + 120, y + 74, t, 20, A2, 'bold')
    s.t(x + 120, y + 104, a, 17, A2); s.t(x + 120, y + 127, b, 17, A2)
s.t(400, 422, 'Higher performance costs more to buy and to maintain', 17, A2, 'bold')
s.t(400, 450, 'Prefer a round span such as 250 to 350 °C over 250 to 318 °C', 17, GREY)
fig(slug, 'sensor-selection-criteria-infographic',
    'Sensor selection criteria infographic of accuracy, repeatability, range, reliability, linearity and cost',
    'Diagram by Instrumentation Blog of the six core sensor selection criteria, from accuracy and repeatability to range, reliability, linearity and total lifetime cost.',
    '6 Core Sensor Selection Criteria to Weigh First', s.svg())

# ================= 8. RS485 termination =================
slug = 'rs485-termination-biasing-resistors'
A, A2, L = '#7c3aed', '#4c1d95', '#ede9fe'

s = S(520, 'RS485 termination wiring diagram: 120 ohm terminators at both ends, 680 ohm bias resistors at the master, daisy chain nodes and common reference wire')
s.head('RS485 Termination and Bias Resistor Wiring', A2)
s.ln(60, 190, 770, 190, RED, 3.5); s.ln(60, 240, 770, 240, '#1f2937', 3.5)
s.t(50, 196, 'A', 18, RED, 'bold', 'end'); s.t(50, 246, 'B', 18, '#1f2937', 'bold', 'end')
for x in (90, 740):
    dot(s, x, 190, A2, 5); dot(s, x, 240, A2, 5)
    rect(s, x - 8, 198, 16, 34, '#fde68a', A2, 2)
    s.t(x, 170, '120 Ω', 17, A2, 'bold')
s.ln(200, 105, 200, 112, A2, 2.5); s.t(200, 98, '+5 V', 17, A2, 'bold')
rect(s, 192, 112, 16, 52, '#fde68a', A2, 2); s.ln(200, 164, 200, 190, A2, 2.5); dot(s, 200, 190, A2, 5)
s.t(218, 144, '680 Ω pull up', 17, A2, 'bold', 'start')
s.ln(200, 240, 200, 256, A2, 2.5); dot(s, 200, 240, A2, 5)
rect(s, 192, 256, 16, 52, '#fde68a', A2, 2); s.ln(200, 308, 200, 318, A2, 2.5); ground(s, 200, 318, A2)
s.t(218, 288, '680 Ω pull down', 17, A2, 'bold', 'start')
for x0, nm in ((40, 'Master'), (330, 'Node 2'), (590, 'Last node')):
    s.ln(x0 + 70, 190, x0 + 70, 370, RED, 2.5); s.ln(x0 + 90, 240, x0 + 90, 370, '#1f2937', 2.5)
    dot(s, x0 + 70, 190, RED, 5); dot(s, x0 + 90, 240, '#1f2937', 5)
    s.box(x0, 370, 160, 56, [nm], L, A2, size=18)
    s.ln(x0 + 80, 426, x0 + 80, 452, '#6b7280', 2.5, '6 4')
s.ln(120, 452, 670, 452, '#6b7280', 2.5, '6 4')
s.t(400, 480, 'Common reference wire', 17, GREY, 'bold')
s.t(560, 300, 'Daisy chain, short stubs', 17, A2, 'bold')
s.t(400, 508, 'Bias once at the master, terminate only the two ends', 17, A2, 'bold')
fig(slug, 'rs485-termination-wiring-diagram',
    'RS485 termination wiring diagram with 120 ohm terminators, 680 ohm bias resistors and daisy chain nodes',
    'Diagram by Instrumentation Blog of an RS485 daisy chain with 120 ohm terminators at both ends, 680 ohm failsafe bias at the master and a common reference wire.',
    'What Is RS485 Termination?', s.svg())

s = S(580, 'RS485 bias resistor sizing flowchart: Rt 60 ohm, Rbias max 720 ohm at 5 V, choose 680 ohm, idle voltage 211 mV, check 200 mV')
s.head('RS485 Bias Resistors: Sizing Steps', A2)
steps = ['Rt = two 120 Ω terminators in parallel = 60 Ω', 'Rbias max = (Vcc × Rt ÷ 0.2 minus Rt) ÷ 2',
         '5 V: (5 × 60 ÷ 0.2 minus 60) ÷ 2 = 720 Ω', 'Choose a standard value below it: 680 Ω',
         'V diff = 5 × 60 ÷ (2 × 680 + 60) = 211 mV']
for i, t in enumerate(steps):
    y = 58 + i * 68
    s.box(60, y, 560, 50, [t], L if i % 2 == 0 else '#ffffff', A2, size=17, bold_first=False)
    s.ar(340, y + 50, 340, y + 66 if i < 4 else y + 70, A2)
s.dia(340, 444, 300, 84, ['At least', '200 mV idle?'], '#fff7e6', A2, 17)
s.pl([(490, 444), (700, 444), (700, 287), (622, 287)], A2, 2.5)
s.t(510, 470, 'No: lower Rbias', 17, A2, 'bold', 'start')
s.ar(340, 486, 340, 508, A2); s.t(355, 502, 'Yes', 17, A2, 'bold', 'start')
s.box(160, 510, 360, 50, ['Bias OK: fit once, at the master'], '#dcfce7', GREEN, size=17, bold_first=False)
s.t(700, 540, '3.3 V: max 465 Ω', 17, GREY, 'bold')
fig(slug, 'rs485-termination-bias-resistors-sizing-flowchart',
    'RS485 bias resistors sizing flowchart giving 720 ohm maximum and 211 mV idle with 680 ohm',
    'Diagram by Instrumentation Blog of the RS485 bias resistor calculation: 60 ohm of termination at 5 V allows up to 720 ohm, and 680 ohm gives 211 mV idle.',
    'Bias Resistor Formula', s.svg())

s = S(500, 'When RS485 termination matters table: long cable high baud yes, short cable 9600 baud optional, many nodes yes, star wiring fix first')
s.head('When RS485 Termination Is Needed', A2)
table(s, 20, 60, [(300, 'Condition'), (170, 'Terminate?'), (290, 'Reason')],
      [('Long cable, high baud', 'Yes', 'Reflections distort bits'),
       ('Short cable, 9600 baud', 'Often optional', 'Settles within each bit'),
       ('Many nodes spread out', 'Yes', 'Longer electrical length'),
       ('Star wiring', 'Fix wiring', 'Cannot cure stubs')], A, A2, L, rh=48)
card(s, 20, 320, 240, 100, '120 Ω', ['At both ends only'], A, L)
card(s, 280, 320, 240, 100, '200 mV', ['Minimum idle bias'], A, L)
card(s, 540, 320, 240, 100, '32 to 256', ['Unit loads per bus'], A, L)
s.t(400, 462, 'Signals travel at about two thirds of light speed in copper', 17, A2, 'bold')
fig(slug, 'rs485-termination-when-needed-infographic',
    'RS485 termination table showing when terminators are needed by cable length, baud rate and wiring',
    'Diagram by Instrumentation Blog of when RS485 termination is needed, with 120 ohm ends, a 200 mV idle bias target and 32 to 256 unit loads per bus.',
    'When RS485 Termination Matters', s.svg())

# ================= 9. Calculating network speed =================
slug = 'calculating-network-speed-bandwidth-and-throughput'
A, A2, L = '#0284c7', '#0c4a6e', '#e0f2fe'

s = S(500, 'Plant network diagram: historian export, camera feed and software update share a 100 Mbps switch port to the reporting server, with a network analyzer')
s.head('Plant Network Bandwidth Shared on One Link', A2)
devs = [('Historian export', '20.5 Mbps'), ('Camera feed', 'live stream'), ('Software update', 'background')]
for i, (a, b) in enumerate(devs):
    y = 80 + i * 120
    s.box(20, y, 210, 64, [a, b], L, A2, size=17)
    s.ar(230, y + 32, 318, 245 + (i - 1) * 18, A2, 2.5)
s.box(320, 210, 180, 70, ['Plant switch', 'uplink port'], '#ffffff', A2, size=18)
s.ln(500, 245, 590, 245, A, 6)
s.t(545, 228, '100 Mbps', 17, A, 'bold')
s.box(590, 212, 190, 66, ['Reporting', 'server'], L, A2, size=18)
s.ln(410, 280, 410, 368, GREY, 2.5, '6 4')
s.box(310, 370, 200, 64, ['Network analyzer', 'measures throughput'], '#fef9c3', '#a16207', size=17)
s.t(400, 476, 'All traffic must fit within the rated bandwidth of the port', 17, A2, 'bold')
fig(slug, 'calculating-network-speed-plant-network-diagram',
    'Plant network diagram with historian, camera and updates sharing one 100 Mbps link',
    'Diagram by Instrumentation Blog of plant traffic, including a 20.5 Mbps historian export, sharing one 100 Mbps uplink while a network analyzer measures real throughput.',
    'Why This Matters on a Plant Network', s.svg())

s = S(560, 'Network speed calculation flowchart: 500 KB/s times 1024 is 512,000 bytes/s, times 8 is 4,096,000 bits/s, divide by 1000 twice is 4.1 Mbps')
s.head('Calculating Network Speed in Mbps', A2)
steps = ['Step 1: 500 KB/s measured', 'Step 2: × 1024 = 512,000 bytes/s',
         'Step 3: × 8 = 4,096,000 bits/s', 'Step 4: ÷ 1000 twice = about 4.1 Mbps']
for i, t in enumerate(steps):
    y = 58 + i * 72
    s.box(180, y, 440, 52, [t], L if i % 2 == 0 else '#ffffff', A2, size=18, bold_first=False)
    s.ar(400, y + 52, 400, y + 70 if i < 3 else y + 74, A2)
s.dia(400, 396, 360, 96, ['Headroom left below', 'rated bandwidth?'], '#fff7e6', A2, 17)
s.pl([(220, 396), (130, 396), (130, 470)], A2, 2.5); s.t(150, 386, 'Yes', 17, A2, 'bold', 'start')
s.pl([(580, 396), (670, 396), (670, 470)], A2, 2.5); s.t(650, 386, 'No', 17, A2, 'bold', 'end')
s.box(20, 472, 220, 62, ['Room for', 'other traffic'], '#dcfce7', GREEN, size=17)
s.box(560, 472, 220, 62, ['Plan an upgrade', 'or cut the load'], '#fee2e2', RED, size=17)
fig(slug, 'calculating-network-speed-flowchart',
    'Calculating network speed flowchart converting 500 KB/s to bytes, bits and 4.1 Mbps',
    'Diagram by Instrumentation Blog of the four step network speed calculation, turning 500 KB/s into 512,000 bytes, 4,096,000 bits and about 4.1 Mbps.',
    'Steps for Calculating Network Speed', s.svg())

s = S(480, 'Bandwidth vs throughput bar chart: 100 Mbps port, 20.5 Mbps historian export, 10 Mbps per user for 10 users, 4.1 Mbps transfer')
s.head('Bandwidth vs Throughput: Example Numbers', A2)
def bx(v): return 230 + v * 5
for v in (0, 25, 50, 75, 100):
    s.ln(bx(v), 70, bx(v), 340, '#e5e7eb', 1.5); s.t(bx(v), 364, str(v), 17, GREY)
s.t(bx(50), 390, 'Mbps', 17, A2, 'bold')
bars = [('Port bandwidth', 100, A2), ('Historian export', 20.5, A), ('Per user, 10 users', 10, A), ('Transfer log', 4.1, A)]
for i, (nm, v, c) in enumerate(bars):
    y = 82 + i * 64
    s.t(215, y + 24, nm, 17, A2, 'bold', 'end')
    rect(s, bx(0), y, bx(v) - bx(0), 36, c, c, 1, 4)
    if v > 90: s.t(bx(v) - 10, y + 24, f'{v:g}', 17, '#ffffff', 'bold', 'end')
    else: s.t(bx(v) + 10, y + 24, f'{v:g}', 17, A2, 'bold', 'start')
s.ln(230, 340, 730, 340, A2, 2.5)
s.t(400, 428, 'Headroom during the export: 100 minus 20.5 = 79.5 Mbps', 17, A2, 'bold')
s.t(400, 456, '1 megabyte = 8 megabits, so MB/s × 8 = Mbps', 17, GREY)
fig(slug, 'calculating-network-speed-bandwidth-vs-throughput-chart',
    'Bandwidth vs throughput bar chart comparing a 100 Mbps port with 20.5 and 4.1 Mbps transfers',
    'Diagram by Instrumentation Blog comparing a 100 Mbps rated port with measured throughput of 20.5 Mbps and 4.1 Mbps, and a 10 Mbps share for ten users.',
    'Bandwidth vs Actual Speed', s.svg())

# ================= 10. Alternator working principle =================
slug = 'alternator-working-principle-explained'
A, A2, L = '#c2410c', '#7c2d12', '#ffedd5'

s = S(520, 'Alternator cross section: stator with three phase coils A, B, C 120 degrees apart and a two pole rotor with DC field winding')
s.head('Alternator Working Principle: Rotor and Stator', A2)
cx, cy = 250, 290
circ(s, cx, cy, 190, '#e5e7eb', '#4b5563', 3); circ(s, cx, cy, 135, '#ffffff', '#4b5563', 2.5)
cols = {'A': RED, 'B': '#ca8a04', 'C': '#2563eb'}
for nm, ang in (('A', -90), ('B', 30), ('C', 150)):
    for k, lb in ((0, nm), (180, nm + "'")):
        a = math.radians(ang + k); x = cx + 162 * math.cos(a); y = cy + 162 * math.sin(a)
        circ(s, round(x), round(y), 17, '#ffffff', cols[nm], 3); s.t(round(x), round(y) + 6, lb, 17, cols[nm], 'bold')
rect(s, cx - 42, cy - 115, 84, 230, '#d6d3d1', A2, 2.5, 30)
for y in (cy - 70, cy - 58, cy + 58, cy + 70): s.ln(cx - 42, y, cx + 42, y, ORANGE, 4)
s.t(cx, cy - 84, 'N', 22, RED, 'bold'); s.t(cx, cy + 102, 'S', 22, '#2563eb', 'bold')
circ(s, cx, cy, 14, '#4b5563', A2, 2)
s.raw(f'<path d="M{cx + 72} {cy - 70} A 100 100 0 0 1 {cx + 72} {cy + 70}" fill="none" stroke="{A2}" stroke-width="3" marker-end="url(#ah)"/>')
s.t(50, 110, 'Stator', 18, '#4b5563', 'bold', 'start')
items = [('Stator coils A, B, C', 'and A\', B\', C\' return sides', A2), ('120° electrical apart', 'gives 3 phase output', A2),
         ('Rotor poles N and S', 'spun by the prime mover', A2), ('DC field winding', 'fed by the exciter', ORANGE),
         ('AVR trims field current', 'to hold output voltage', A2)]
for i, (a, b, c) in enumerate(items):
    y = 110 + i * 78
    s.t(480, y, a, 18, c, 'bold', 'start'); s.t(480, y + 24, b, 17, '#374151', 'normal', 'start')
fig(slug, 'alternator-working-principle-diagram',
    'Alternator working principle diagram with rotor poles, DC field winding and three phase stator coils',
    'Diagram by Instrumentation Blog of an alternator cross section, where a DC excited two pole rotor spins inside a stator holding phase coils A, B and C set 120 degrees apart.',
    'Main Components', s.svg())

s = S(570, 'Alternator voltage regulation flowchart: load added, voltage dips, AVR compares with reference, raises field current, voltage recovers')
s.head('Alternator Voltage Regulation Under Load', A2)
s.box(80, 58, 400, 50, ['Load added to the alternator'], L, A2, size=17, bold_first=False)
s.ar(280, 108, 280, 128, A2)
s.box(80, 130, 400, 50, ['Output voltage dips'], '#ffffff', A2, size=17, bold_first=False)
s.ar(280, 180, 280, 200, A2)
s.box(80, 202, 400, 50, ['AVR compares voltage with reference'], L, A2, size=17, bold_first=False)
s.ar(280, 252, 280, 268, A2)
s.dia(280, 314, 300, 92, ['Below', 'reference?'], '#fff7e6', A2, 17)
s.ar(430, 314, 558, 314, A2); s.t(445, 304, 'No', 17, A2, 'bold', 'start')
s.box(560, 284, 220, 60, ['Voltage OK', 'hold field current'], '#dcfce7', GREEN, size=17)
s.ar(280, 360, 280, 384, A2); s.t(295, 378, 'Yes', 17, A2, 'bold', 'start')
s.box(80, 386, 400, 50, ['Raise field current through the exciter'], '#ffffff', A2, size=17, bold_first=False)
s.ar(280, 436, 280, 456, A2)
s.box(80, 458, 400, 50, ['Rotor flux rises, voltage recovers'], L, A2, size=17, bold_first=False)
s.pl([(80, 483), (40, 483), (40, 227), (78, 227)], A2, 2.5)
s.t(400, 548, 'Meanwhile the governor adds fuel to hold speed and frequency', 17, GREY, 'bold')
fig(slug, 'alternator-working-principle-avr-voltage-flowchart',
    'Alternator voltage regulation flowchart where the AVR raises field current after a load step',
    'Diagram by Instrumentation Blog of the AVR loop on an alternator: a load step dips voltage, the regulator raises field current and the voltage recovers.',
    'Voltage Regulation Under Load', s.svg())

s = S(430, 'Alternator frequency formula f equals poles times rpm over 120: 2 pole 3000 rpm and 4 pole 1500 rpm both give 50 Hz, three phase waves 120 degrees apart')
s.head('Alternator Frequency and Speed: f = P × N ÷ 120', A2)
table(s, 30, 70, [(110, 'Poles'), (150, 'Speed, rpm'), (130, 'Frequency')],
      [('2', '3000', '50 Hz'), ('4', '1500', '50 Hz'), ('6', '1000', '50 Hz')], A, A2, L, rh=50)
s.t(225, 300, '4 × 1500 ÷ 120 = 50 Hz', 20, A2, 'bold')
x0, x1, ym, amp = 460, 770, 175, 70
s.ln(x0, ym, x1, ym, '#9ca3af', 1.5); s.ln(x0, ym - 90, x0, ym + 90, '#9ca3af', 1.5)
for k, (nm, c) in enumerate((('A', RED), ('B', '#ca8a04'), ('C', '#2563eb'))):
    pts = [(x0 + i * 3, round(ym - amp * math.sin(math.radians(i * 3 * 720 / (x1 - x0) - k * 120)), 1)) for i in range((x1 - x0) // 3 + 1)]
    s.pl(pts, c, 3, False)
    s.t(510 + k * 105, ym + 120, f'Phase {nm}', 17, c, 'bold')
s.t(615, ym + 150, 'Waves 120° apart', 17, A2, 'bold')
s.t(400, 375, 'More poles mean lower speed for the same frequency', 17, A2, 'bold')
s.t(400, 405, 'Speed drift shows up directly as frequency error', 17, GREY)
fig(slug, 'alternator-working-principle-frequency-infographic',
    'Alternator frequency formula chart for 2, 4 and 6 pole machines at 50 Hz',
    'Diagram by Instrumentation Blog of the alternator frequency formula, where a 2 pole machine at 3000 rpm and a 4 pole machine at 1500 rpm both give 50 Hz.',
    'Frequency and Speed Relationship', s.svg())

main()
