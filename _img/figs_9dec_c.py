import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'
INK = '#1a2b4a'

def dot(s, x, y, c=INK, r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def rect(s, x, y, w, h, fill='#ffffff', stroke=INK, sw=2.5, rx=0, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def circ(s, x, y, r, fill='#ffffff', stroke=INK, sw=2.5, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def ground(s, x, y, c=INK):
    s.ln(x - 18, y, x + 18, y, c, 3); s.ln(x - 11, y + 8, x + 11, y + 8, c, 3); s.ln(x - 4, y + 16, x + 4, y + 16, c, 3)
def card(s, x, y, w, h, big, lines, c, fill='#ffffff', bsize=24):
    rect(s, x, y, w, h, fill, c, 2.5, 10)
    s.t(x + w / 2, y + 36, big, bsize, c, 'bold')
    for i, ln in enumerate(lines): s.t(x + w / 2, y + 64 + i * 23, ln, 17, INK)
def zz_v(s, x, y1, y2, c, n=6, a=10):
    st = (y2 - y1) / n
    pts = [(x, y1)] + [(x + (a if i % 2 == 0 else -a), y1 + st * (i + 0.5)) for i in range(n)] + [(x, y2)]
    s.pl(pts, c, 2.5, False)
def zz_h(s, x1, x2, y, c, n=6, a=10):
    st = (x2 - x1) / n
    pts = [(x1, y)] + [(x1 + st * (i + 0.5), y + (a if i % 2 == 0 else -a)) for i in range(n)] + [(x2, y)]
    s.pl(pts, c, 2.5, False)
def table(s, x0, y0, cols, rows, A2, L, rh=46, size=17):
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

# ================= 1. Earthing transformer =================
slug = 'earthing-transformer-zigzag'
A, A2, L = '#b45309', '#78350f', '#fffbeb'

s = S(560, 'Zigzag earthing transformer on a delta bus with neutral earthing resistor, neutral CT and earth fault return path')
s.head('Zigzag Earthing Transformer With NER on a Delta Bus', A2)
rect(s, 30, 62, 160, 110, L, A2, 2.5, 8)
s.t(110, 108, 'Delta winding', 17, A2, 'bold'); s.t(110, 134, 'no neutral', 17, A2)
for i, (ph, y) in enumerate([('A', 85), ('B', 117), ('C', 149)]):
    s.ln(190, y, 770, y, A2, 3)
    s.t(212, y - 7, ph, 17, A2, 'bold')
legs = [300, 400, 500]
for x in legs:
    rect(s, x - 10, 200, 20, 190, '#d6d3d1', '#78716c', 1.5, 2)
top = ['A1', 'B1', 'C1']; bot = ['C2', 'A2', 'B2']
for i, x in enumerate(legs):
    rect(s, x - 30, 212, 60, 56, '#fde68a', A, 2.5, 6); s.t(x, 246, top[i], 18, A2, 'bold')
    rect(s, x - 30, 322, 60, 56, '#fed7aa', A, 2.5, 6); s.t(x, 356, bot[i], 18, A2, 'bold')
# phase drops to top coils
for x, y in zip(legs, [85, 117, 149]):
    s.ln(x, y, x, 212, A2, 3); dot(s, x, y, A2)
# cross connections: top coil bottom of leg k to lower coil of leg k+1
s.ln(300, 268, 400, 322, A, 2.5)
s.ln(400, 268, 500, 322, A, 2.5)
s.pl([(500, 268), (500, 280), (545, 280), (545, 300), (255, 300), (255, 312), (300, 312), (300, 322)], A, 2.5, False)
# lower coils to neutral bar
for x in legs: s.ln(x, 378, x, 405, A2, 3)
s.ln(300, 405, 500, 405, A2, 3); dot(s, 400, 405, A2, 6)
s.t(420, 430, 'N', 18, A2, 'bold', 'start')
s.ln(400, 405, 400, 470, A2, 3)
circ(s, 400, 448, 13, '#ffffff', RED, 3)
s.ln(413, 448, 470, 448, RED, 2, '5 4')
rect(s, 470, 425, 150, 46, '#fee2e2', RED, 2, 6); s.t(545, 454, 'Neutral CT relay', 17, RED, 'bold')
zz_v(s, 400, 470, 512, A2, 6, 9)
s.t(380, 497, 'NER', 18, A2, 'bold', 'end')
ground(s, 400, 515, A2)
# fault
s.ln(690, 149, 690, 470, RED, 3, '7 5'); dot(s, 690, 149, RED)
s.raw('<polygon points="680,300 700,300 686,322 704,322 676,352 688,326 672,326" fill="#ef4444"/>')
s.t(706, 320, 'Earth', 17, RED, 'bold', 'start'); s.t(706, 342, 'fault', 17, RED, 'bold', 'start')
ground(s, 690, 473, RED)
s.pl([(690, 500), (690, 540), (414, 540)], RED, 2.5, True, '6 4')
s.t(560, 532, 'fault current returns', 17, RED, 'normal')
# info card
rect(s, 30, 200, 200, 175, '#ffffff', A, 2, 10)
s.t(130, 228, 'Each leg carries', 17, A2, 'bold'); s.t(130, 251, 'IN ÷ 3', 17, A2)
s.t(130, 285, 'NER R ≈ VLG ÷ IN', 17, A2, 'bold')
s.t(130, 318, '33 kV, 400 A, 10 s', 17, A2); s.t(130, 345, 'R ≈ 47.63 Ω', 17, A2, 'bold')
s.t(600, 230, 'Zigzag unit', 17, A2, 'bold', 'start')
fig(slug, 'earthing-transformer-zigzag-ner-zero-sequence-diagram',
    'Zigzag earthing transformer wiring with NER, neutral CT and earth fault return path',
    'Diagram by Instrumentation Blog of a zigzag earthing transformer on a delta bus, with crossed half windings, the NER and neutral CT, and the earth fault current return path.',
    'Zero Sequence Path Through an Earthing Transformer and NER', s.svg())

s = S(530, 'Six steps to size an earthing transformer with the 33 kV solar bus worked example values')
s.head('6 Steps to Size an Earthing Transformer', A2)
steps = [('Confirm the need', 'bus fed only by delta windings'), ('Set fault current', 'earth fault limit on MV bus'),
         ('Choose time rating', '10 s or 1 min, above backup relay'), ('Calculate kVA', 'zigzag S = VLL × IN ÷ 3'),
         ('Check continuous duty', 'add standing unbalance current'), ('Size NER and CT', 'R ≈ VLG ÷ IN, relay settings')]
ex = ['33 kV delta collector bus', 'IN = 400 A', '10 s unit', '33 × 400 ÷ 3 = 4400 kVA', '3 % of 4400 = 132 kVA', 'R ≈ 47.63 Ω, 400 A, 10 s']
for i, (h, d) in enumerate(steps):
    y = 62 + i * 76
    s.box(70, y, 390, 58, [h, d], L, A2, size=17)
    num(s, 42, y + 29, i + 1, A, 16)
    if i < 5: s.ar(265, y + 58, 265, y + 74, A2)
    s.ln(460, y + 29, 500, y + 29, A, 2, '5 4')
    rect(s, 500, y + 6, 270, 46, '#ffffff', A, 2, 8)
    s.t(635, y + 35, ex[i], 17, A2, 'bold')
s.t(635, 522, 'Example: 33 kV solar plant bus', 17, GREY)
fig(slug, 'earthing-transformer-zigzag-sizing-steps-flowchart',
    'Earthing transformer sizing flowchart with six steps and 33 kV worked example values',
    'Diagram by Instrumentation Blog of the six steps to size an earthing transformer, with the 33 kV, 400 A, 10 s example giving 4400 kVA, 132 kVA and 47.63 ohm.',
    '6 Essential Steps to Size an Earthing Transformer', s.svg())

s = S(560, 'Earthing transformer rating formulas with the 33 kV and 11 kV worked examples and continuous rating percentages')
s.head('Earthing Transformer Rating Formulas and Examples', A2)
rect(s, 30, 60, 740, 130, L, A, 2.5, 10)
s.t(400, 95, 'Zigzag short time rating  S = VLL × IN ÷ 3', 20, A2, 'bold')
s.t(400, 130, 'Star delta bank  S = VLG × IN', 18, A2)
s.t(400, 165, 'NER resistance  R ≈ VLG ÷ IN', 18, A2)
for i, (t, rows) in enumerate([('33 kV solar bus', ['400 A for 10 s', '33 × 400 ÷ 3', '= 4400 kVA short time', 'Continuous 132 kVA', 'NER ≈ 47.63 Ω']),
                                ('11 kV plant bus', ['300 A for 10 s', '11 × 300 ÷ 3', '= 1100 kVA short time', 'Continuous 33 kVA', 'NER ≈ 21.17 Ω'])]):
    x = 30 + i * 380
    rect(s, x, 210, 360, 210, '#ffffff', A, 2.5, 10)
    rect(s, x, 210, 360, 44, A, A, 2.5, 10); s.t(x + 180, 240, t, 20, '#ffffff', 'bold')
    for j, r in enumerate(rows): s.t(x + 180, 282 + j * 30, r, 18, A2, 'bold' if j in (2, 4) else 'normal')
for i, (big, l1, l2) in enumerate([('3 %', 'continuous rating', 'of a 10 s unit'), ('7 %', 'continuous rating', 'of a 1 min unit'), ('IN ÷ 3', 'current in', 'each leg')]):
    x = 30 + i * 250
    rect(s, x, 440, 240, 100, '#ffffff', A2, 2, 10)
    s.t(x + 120, 478, big, 26, A, 'bold'); s.t(x + 120, 504, l1, 17, A2); s.t(x + 120, 526, l2, 17, A2)
fig(slug, 'earthing-transformer-zigzag-rating-formula-infographic',
    'Earthing transformer rating formulas with 33 kV and 11 kV zigzag sizing examples',
    'Diagram by Instrumentation Blog of the earthing transformer rating formulas, with worked 33 kV and 11 kV examples and the 3 percent and 7 percent continuous ratings.',
    'Earthing Transformer Rating Formulas', s.svg())

# ================= 2. Eddy current loss =================
slug = 'eddy-current-loss-hysteresis-loss'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'

s = S(500, 'Solid core with large eddy current loops compared with a laminated core where thin insulated sheets break the eddy paths')
s.head('Eddy Current Loss: Solid Core vs Laminated Core', A2)
# solid core
rect(s, 60, 110, 280, 220, '#e5e7eb', '#6b7280', 2.5, 4)
s.raw(f'<ellipse cx="200" cy="220" rx="105" ry="75" fill="none" stroke="{RED}" stroke-width="3"/>')
s.raw(f'<ellipse cx="200" cy="220" rx="60" ry="40" fill="none" stroke="{RED}" stroke-width="3"/>')
s.ar(200, 145, 215, 145, RED, 3); s.ar(200, 180, 185, 180, RED, 3)
s.t(200, 365, 'Solid core', 20, A2, 'bold')
s.t(200, 392, 'one large eddy loop', 17, INK); s.t(200, 416, 'high I²R heat', 17, RED, 'bold')
# laminated
n = 7; x0 = 460; w = 280 / n
for i in range(n):
    x = x0 + i * w
    rect(s, x + 3, 110, w - 6, 220, '#e5e7eb', '#6b7280', 2, 2)
    s.raw(f'<ellipse cx="{x + w / 2}" cy="220" rx="{w / 2 - 10}" ry="80" fill="none" stroke="{RED}" stroke-width="2"/>')
s.t(600, 365, 'Laminated core', 20, A2, 'bold')
s.t(600, 392, 'thin insulated sheets', 17, INK); s.t(600, 416, 'eddy loss falls with t²', 17, GREEN, 'bold')
# flux arrows
for cx in (200, 600):
    circ(s, cx - 110, 82, 11, '#ffffff', A, 2.5); s.ln(cx - 118, 74, cx - 102, 90, A, 2.5); s.ln(cx - 118, 90, cx - 102, 74, A, 2.5)
    s.t(cx - 92, 88, 'AC flux into the page', 17, A, 'bold', 'start')
rect(s, 60, 440, 680, 46, L, A, 2, 8)
s.t(400, 470, 'Halve the lamination thickness: eddy loss falls to one quarter', 17, A2, 'bold')
fig(slug, 'eddy-current-loss-solid-vs-laminated-core-diagram',
    'Eddy current loss in a solid core compared with a laminated transformer core',
    'Diagram by Instrumentation Blog comparing a solid core with one large eddy loop and a laminated core whose thin insulated sheets break the eddy paths.',
    'What Is Eddy Current Loss?', s.svg())

s = S(520, 'Hysteresis loss sequence from AC flux and domain reversal to loop area and heat, with a B H loop sketch')
s.head('How Hysteresis Loss Turns Into Core Heat', A2)
steps = [('AC flux', 'core magnetised one way'), ('Domain reversal', 'domains flip every half cycle'), ('Residual magnetism', 'extra energy to reverse'),
         ('Loop area', 'energy lost per cycle'), ('Heat', 'core temperature rises')]
for i, (h, d) in enumerate(steps):
    y = 62 + i * 88
    s.box(60, y, 320, 64, [h, d], L if i < 4 else '#fee2e2', A2 if i < 4 else RED, size=17)
    num(s, 36, y + 32, i + 1, A, 15)
    if i < 4: s.ar(220, y + 64, 220, y + 86, A2)
# BH loop
cx, cy = 600, 290
s.ln(430, cy, 770, cy, GREY, 2); s.ln(cx, 90, cx, 490, GREY, 2)
s.t(762, cy - 10, 'H', 18, GREY, 'bold', 'end'); s.t(cx + 10, 104, 'B', 18, GREY, 'bold', 'start')
s.raw(f'<path d="M 740 140 C 680 150, 620 170, 600 190 C 580 215, 560 260, 550 290 C 535 340, 500 420, 460 440 C 520 430, 580 410, 600 390 C 620 365, 640 320, 650 290 C 665 240, 700 160, 740 140 Z" fill="#ede9fe" stroke="{A}" stroke-width="3"/>')
s.ln(628, 330, 668, 372, A2, 2)
s.t(665, 392, 'loop area', 17, A2, 'bold', 'start')
s.t(665, 414, '= energy lost', 17, A2, 'normal', 'start')
s.t(665, 436, 'per cycle', 17, A2, 'normal', 'start')
s.t(600, 505, 'Narrow loop = low loss', 17, GREY)
fig(slug, 'eddy-current-loss-hysteresis-bh-loop-flowchart',
    'Hysteresis loss flowchart from domain reversal to heat with B H loop area',
    'Diagram by Instrumentation Blog of how hysteresis loss forms: domains reverse every half cycle, the B H loop area is the energy lost per cycle and it becomes heat.',
    'What Is Hysteresis Loss?', s.svg())

s = S(560, 'Core loss formulas for hysteresis and eddy current loss with frequency and lamination thickness effects and the NYU split')
s.head('Core Loss Formulas: Hysteresis vs Eddy Current Loss', A2)
card(s, 30, 60, 360, 130, 'Ph = Kh × Bm^1.6 × f × V', ['hysteresis loss', 'proportional to f'], A2, L, 20)
card(s, 410, 60, 360, 130, 'Pe = Ke × Bm² × f² × t² × V', ['eddy current loss', 'proportional to f² and t²'], RED, '#fff1f2', 20)
s.t(400, 225, 'Double the frequency', 20, A2, 'bold')
def bar(y, lab, val, c, mx=4):
    s.t(190, y + 24, lab, 17, INK, 'normal', 'end')
    rect(s, 200, y, 120 * val, 36, c, c, 1, 4)
    s.t(210 + 120 * val, y + 24, f'× {val}' if val >= 1 else '× 1/4', 18, c, 'bold', 'start')
bar(240, 'Hysteresis', 2, A)
bar(285, 'Eddy loss', 4, RED)
s.t(400, 360, 'Halve the lamination thickness', 20, A2, 'bold')
bar(375, 'Eddy loss', 0.25, RED)
s.t(400, 450, 'NYU 15 kVA transformer, share of no load loss', 18, A2, 'bold')
rect(s, 60, 465, 680 * 0.615, 44, RED, RED, 1, 0); rect(s, 60 + 680 * 0.615, 465, 680 * 0.385, 44, A, A, 1, 0)
s.t(60 + 680 * 0.615 / 2, 494, 'Eddy 61.5 %', 18, '#ffffff', 'bold')
s.t(60 + 680 * 0.615 + 680 * 0.385 / 2, 494, 'Hysteresis 38.5 %', 18, '#ffffff', 'bold')
s.t(400, 540, 'Bm peak flux density, f frequency, t thickness, V volume', 17, GREY)
fig(slug, 'eddy-current-loss-core-loss-formula-infographic',
    'Eddy current loss and hysteresis loss formulas with frequency and thickness effects',
    'Diagram by Instrumentation Blog of the core loss formulas, showing how doubling frequency and halving lamination thickness change each loss, plus the NYU 61.5 percent eddy share.',
    'Core Loss Formulas', s.svg())

# ================= 3. DCS migration =================
slug = 'dcs-migration-and-obsolescence-management'
A, A2, L = '#1d4ed8', '#1e3a8a', '#eff6ff'

s = S(560, 'Hybrid gateway DCS migration architecture with legacy and new systems bridged by OPC servers and reused marshalling cabinets')
s.head('DCS Migration Architecture: Hybrid Gateway Cutover', A2)
rect(s, 30, 62, 330, 300, '#f3f4f6', GREY, 2.5, 10, '8 5')
s.t(195, 90, 'Legacy DCS', 20, GREY, 'bold')
s.box(55, 110, 280, 64, ['Old operator stations', 'unsupported OS'], '#ffffff', GREY, size=17)
s.box(55, 200, 280, 64, ['Legacy controllers', 'spares running out'], '#ffffff', GREY, size=17)
s.t(195, 310, 'end of life platform', 17, RED, 'bold')
rect(s, 440, 62, 330, 300, L, A, 2.5, 10)
s.t(605, 90, 'New DCS', 20, A, 'bold')
s.box(465, 110, 280, 64, ['Virtualized servers', 'and new HMI'], '#ffffff', A, size=17)
s.box(465, 200, 280, 64, ['New controllers', 'loop by loop cutover'], '#ffffff', A, size=17)
s.t(605, 310, 'converted tags and logic', 17, A2)
s.box(320, 380, 160, 64, ['OPC', 'gateway'], '#fef3c7', '#b45309', size=18)
s.pl([(195, 362), (195, 412), (320, 412)], '#b45309', 2.5, False)
s.pl([(605, 362), (605, 412), (480, 412)], '#b45309', 2.5, False)
s.box(140, 468, 520, 64, ['Existing marshalling cabinets and', 'field wiring reused'], '#ecfccb', GREEN, size=17)
s.ln(160, 362, 160, 468, GREY, 2.5, '6 4'); s.ln(640, 362, 640, 468, A, 3)
s.t(168, 452, 'cut over', 17, GREY, 'normal', 'start'); s.t(632, 452, 'live', 17, A, 'bold', 'end')
fig(slug, 'dcs-migration-and-obsolescence-management-gateway-diagram',
    'DCS migration and obsolescence management architecture with OPC hybrid gateway and reused field wiring',
    'Diagram by Instrumentation Blog of a hybrid gateway DCS migration, where OPC servers bridge the legacy and new systems while marshalling cabinets and field wiring are reused.',
    'Three Migration Strategies Compared', s.svg())

s = S(560, 'DCS migration planning flowchart from obsolescence risk audit to roadmap, vendor choice, wiring reuse, FAT, SAT and phased hot cutover')
s.head('DCS Migration Planning Steps, Audit to Cutover', A2)
steps = [('Obsolescence risk audit', 'hardware age, lifecycle, spares'), ('Multi year roadmap', 'tied to scheduled turnarounds'),
         ('Select the vendor', 'longevity and migration tools'), ('Plan wiring reuse', 'keep marshalling cabinets'),
         ('Factory acceptance test', 'validate the new system offline'), ('Site acceptance test', 'confirm it once installed'),
         ('Phased hot cutover', 'loop by loop with fallback plan'), ('Management of change', 'document every cutover')]
for i, (h, d) in enumerate(steps):
    col, row = divmod(i, 4)
    x = 40 + col * 390; y = 62 + row * 120
    s.box(x + 20, y, 330, 76, [h, d], L if i not in (4, 5) else '#fef3c7', A2 if i not in (4, 5) else '#b45309', size=17)
    num(s, x + 20, y, i + 1, A, 15)
    if row < 3: s.ar(x + 185, y + 76, x + 185, y + 116, A2)
s.pl([(225, 498), (225, 525), (410, 525), (410, 100), (448, 100)], A2, 2.5, True)
s.t(400, 552, 'Keep legacy spares in stock until the final cutover', 17, RED, 'bold')
fig(slug, 'dcs-migration-and-obsolescence-management-steps-flowchart',
    'DCS migration planning flowchart from risk audit and roadmap to FAT, SAT and hot cutover',
    'Diagram by Instrumentation Blog of the DCS migration planning steps: risk audit, roadmap, vendor selection, wiring reuse, FAT, SAT, phased hot cutover and management of change.',
    'Key Planning Steps for a Migration Project', s.svg())

s = S(540, 'Comparison of rip and replace, phased hot cutover and hybrid gateway DCS migration timelines, tradeoffs and cost drivers')
s.head('DCS Migration Timeline and Cost Comparison', A2)
data = [('Rip and replace', RED, '#fee2e2', ['Weeks to months', 'of outage work', 'Fastest, but needs a', 'long shutdown window']),
        ('Phased hot cutover', A, L, ['Often 3 to 7 years', 'across turnarounds', 'No full shutdown,', 'longer project']),
        ('Hybrid gateway', '#b45309', '#fffbeb', ['Extended transition', 'beside legacy system', 'Less disruption, more', 'integration work'])]
for i, (t, c, f, lines) in enumerate(data):
    x = 30 + i * 250
    rect(s, x, 62, 240, 260, f, c, 2.5, 10)
    rect(s, x, 62, 240, 50, c, c, 2.5, 10); s.t(x + 120, 95, t, 19, '#ffffff', 'bold')
    for j, ln in enumerate(lines):
        s.t(x + 120, 150 + j * 30 + (20 if j >= 2 else 0), ln, 17, INK, 'bold' if j < 2 else 'normal')
s.t(400, 362, 'What drives migration cost', 20, A2, 'bold')
for i, (big, l1) in enumerate([('I/O count', 'total signals'), ('Reuse', 'wiring and cabinets'), ('Legacy', 'controllers kept longer')]):
    x = 30 + i * 250
    rect(s, x, 380, 240, 100, '#ffffff', A2, 2, 10)
    s.t(x + 120, 420, big, 22, A, 'bold'); s.t(x + 120, 452, l1, 17, A2)
s.t(400, 520, 'Most large continuous plants choose the staged approach', 17, GREY)
fig(slug, 'dcs-migration-and-obsolescence-management-timeline-infographic',
    'DCS migration timeline comparison of rip and replace, hot cutover and hybrid gateway',
    'Diagram by Instrumentation Blog comparing rip and replace, phased hot cutover over 3 to 7 years and hybrid gateway migrations, with the main cost drivers.',
    'Timeline and Cost Considerations', s.svg())

def lab(s, x, y, txt, c, size=17, weight='bold', anchor='middle'):
    w = len(txt) * 0.55 * size + 10
    x0 = x - w / 2 if anchor == 'middle' else (x - 5 if anchor == 'start' else x - w + 5)
    s.raw(f'<rect x="{x0}" y="{y - size}" width="{w}" height="{size + 7}" fill="#ffffff"/>')
    s.t(x, y, txt, size, c, weight, anchor)

# ================= 4. Limit switch box =================
slug = 'valve-limit-switch-box'
A, A2, L = '#c2410c', '#7c2d12', '#fff7ed'

s = S(560, 'Cross section of a valve limit switch box on a quarter turn actuator showing indicator, cams, switches, coupler, NAMUR shaft and terminal strip')
s.head('Inside a Valve Limit Switch Box', A2)
rect(s, 70, 470, 330, 44, '#e5e7eb', GREY, 2, 0)
circ(s, 250, 492, 38, '#d1d5db', GREY, 2.5); circ(s, 250, 492, 22, '#ffffff', GREY, 2)
s.ln(250, 454, 250, 400, GREY, 5)
rect(s, 140, 330, 220, 70, '#e5e7eb', GREY, 2.5, 6)
s.t(250, 371, 'Actuator', 17, INK, 'bold')
s.ln(160, 290, 160, 330, A2, 4); s.ln(340, 290, 340, 330, A2, 4)
rect(s, 240, 300, 20, 30, '#9ca3af', GREY, 2, 2)
rect(s, 130, 110, 240, 180, L, A, 3, 10)
rect(s, 244, 128, 12, 152, '#9ca3af', GREY, 1.5, 2)
rect(s, 232, 266, 36, 24, '#fdba74', A2, 2, 3)
for y in (180, 226):
    rect(s, 216, y, 68, 14, '#fb923c', A2, 2, 7)
    rect(s, 296, y - 10, 56, 34, '#ffffff', A2, 2, 4)
    s.ln(284, y + 7, 296, y + 7, A2, 2.5)
rect(s, 146, 140, 44, 110, '#ffffff', A2, 2, 4)
for i in range(4): dot(s, 168, 158 + i * 25, A2, 5)
s.raw(f'<path d="M 200 110 A 50 42 0 0 1 300 110 Z" fill="#fde68a" stroke="{A}" stroke-width="2.5"/>')
s.t(250, 102, 'OPEN', 17, A2, 'bold')
s.pl([(146, 195), (60, 195), (60, 222)], A2, 2.5, False)
s.t(60, 245, 'to DCS', 17, A2, 'bold'); s.t(60, 267, 'DI card', 17, A2, 'bold')
labs = [(88, 'Indicator dome', (300, 92)), (190, 'Open cam and switch', (352, 187)), (236, 'Closed cam and switch', (352, 233)),
        (280, 'Coupler on the spindle', (268, 278)), (322, 'NAMUR slot shaft', (260, 315)), (366, 'Turns 90 degrees', (360, 366)),
        (493, 'Quarter turn valve', (288, 492))]
for y, t, (px, py) in labs:
    s.ln(px, py, 425, y - 6, GREY, 1.5)
    s.t(430, y, t, 17, INK, 'normal', 'start')
s.t(125, 312, 'VDI/VDE 3845', 17, A2, 'bold', 'end'); s.t(125, 334, 'bracket', 17, A2, 'bold', 'end')
s.ln(130, 318, 158, 312, GREY, 1.5)
fig(slug, 'limit-switch-box-inside-cams-switches-diagram',
    'Limit switch box parts diagram with indicator dome, cams, switches, coupler and NAMUR shaft',
    'Diagram by Instrumentation Blog of the inside of a valve limit switch box: indicator dome, open and closed cams with switches, coupler, NAMUR shaft and terminal strip.',
    'Inside the Enclosure: How Position Is Sensed', s.svg())

s = S(520, 'Seven steps to mount a limit switch box on a valve actuator and set the open and closed cams')
s.head('7 Steps to Mount and Set a Limit Switch Box', A2)
steps = [('Check nameplate', ['Ex marking, IP', 'rating, switch', 'type, voltage']), ('Fit the bracket', ['VDI/VDE 3845', 'bracket at the', 'right height']),
         ('Align coupler', ['engage the slot,', 'keep spindle', 'square, centred']), ('Set closed cam', ['drive fully', 'closed, turn cam', 'to switch point']),
         ('Set open cam', ['stroke fully', 'open, repeat for', 'second switch']), ('Wire and seal', ['certified glands', 'or plugs, close', 'cover evenly']),
         ('Stroke and verify', ['cycle the valve,', 'check states', 'on the DCS'])]
pos = [(15, 70), (203, 70), (391, 70), (579, 70), (579, 260), (391, 260), (203, 260)]
for i, ((h, d), (x, y)) in enumerate(zip(steps, pos)):
    hl = i in (3, 4)
    s.box(x, y, 175, 130, [h] + d, '#ffedd5' if hl else L, A if hl else A2, size=17)
    num(s, x + 14, y + 2, i + 1, A, 15)
for i in range(3): s.ar(pos[i][0] + 175, 135, pos[i + 1][0] - 2, 135, A2)
s.ar(666, 200, 666, 257, A2)
s.ar(579, 325, 568, 325, A2)
s.ar(391, 325, 380, 325, A2)
rect(s, 30, 420, 740, 80, '#fee2e2', RED, 2, 10)
s.t(400, 452, 'Never set the cams with the valve only close to its end stop:', 17, RED, 'bold')
s.t(400, 478, 'a partly open valve would then report closed', 17, RED)
fig(slug, 'limit-switch-box-mounting-cam-setting-flowchart',
    'Limit switch box mounting and cam setting flowchart in seven steps',
    'Diagram by Instrumentation Blog of the seven steps to mount a limit switch box and set its closed and open cams, from nameplate check to stroking and verifying on the DCS.',
    '7 Essential Steps to Mount and Set the Switches', s.svg())

s = S(540, 'Valve feedback timeout formula with the 8 s utility valve and 3 s ESD valve examples and the limit switch life calculation')
s.head('Limit Switch Feedback Timeout and Switch Life', A2)
rect(s, 30, 58, 740, 62, L, A, 2.5, 10)
s.t(400, 96, 'Timeout = Stroke time × (1 + Margin ÷ 100) + Scan delay', 19, A2, 'bold')
def tbar(y, title, segs, total):
    s.t(40, y - 12, title, 18, A2, 'bold', 'start')
    x = 40
    for v, c, t in segs:
        w = v * 50
        rect(s, x, y, w, 44, c, c, 1, 0)
        if t: s.t(x + w / 2, y + 28, t, 17, '#ffffff', 'bold')
        x += w
    s.t(x + 10, y + 28, f'= {total} s', 20, A2, 'bold', 'start')
tbar(170, 'Utility valve: 8 s stroke, 50 % margin, 0.5 s delay', [(8, A, 'stroke 8 s'), (4, '#fb923c', 'margin 4 s'), (0.5, GREY, '')], '12.5')
s.t(40, 240, 'grey = scan and filter delay', 17, GREY, 'normal', 'start')
tbar(300, 'ESD valve: 3 s stroke, 100 % margin, 0.25 s delay', [(3, A, '3 s'), (3, '#fb923c', '3 s'), (0.25, GREY, '')], '6.25')
s.t(40, 375, 'Utility: 8 × 1.5 + 0.5 = 12.5 s', 18, A2, 'bold', 'start'); s.t(430, 375, 'ESD: 3 × 2 + 0.25 = 6.25 s', 18, A2, 'bold', 'start')
rect(s, 30, 405, 740, 115, '#ffffff', A2, 2, 10)
s.t(400, 440, 'Switch life = Rated operations ÷ (Cycles per day × 365)', 18, A2, 'bold')
s.t(400, 472, '1000000 ÷ (100 × 365) = 27.4 years', 20, A, 'bold')
s.t(400, 502, 'for 100 full valve cycles per day', 17, GREY)
fig(slug, 'limit-switch-box-feedback-timeout-infographic',
    'Valve limit switch feedback timeout formula with utility and ESD valve examples',
    'Diagram by Instrumentation Blog of the valve feedback timeout formula, with the 12.5 s utility valve and 6.25 s ESD valve examples and the 27.4 year switch life result.',
    'Feedback Timeout Formula', s.svg())

# ================= 5. Radar level =================
slug = 'radar-level-selection-non-contact-vs-guided-wave'
A, A2, L = '#0891b2', '#155e75', '#ecfeff'
LIQ = '#bae6fd'

s = S(540, 'Non contact radar and guided wave radar level transmitters measuring level by time of flight in two tanks')
s.head('Radar Level Time of Flight: Non Contact vs GWR', A2)
for x0 in (60, 470):
    rect(s, x0, 110, 270, 310, '#ffffff', A2, 3, 6)
    rect(s, x0 + 2, 300, 266, 118, LIQ, LIQ, 0, 0)
    s.ln(x0, 300, x0 + 270, 300, '#0369a1', 2.5)
rect(s, 180, 78, 30, 32, '#e5e7eb', A2, 2.5, 3)
rect(s, 62, 142, 266, 32, '#fee2e2', '#fee2e2', 0, 0)
s.raw(f'<polygon points="182,110 208,110 222,142 168,142" fill="#cbd5e1" stroke="{A2}" stroke-width="2"/>')
s.t(280, 164, 'blind zone', 17, RED, 'bold')
s.ln(168, 142, 112, 300, A, 2, '6 4'); s.ln(222, 142, 278, 300, A, 2, '6 4')
s.ar(185, 180, 185, 296, A, 3); s.ar(205, 296, 205, 182, A, 3)
s.ar(84, 140, 84, 297, GREY, 2); s.ar(84, 297, 84, 114, GREY, 2)
s.t(94, 232, 'd', 20, INK, 'bold', 'start')
s.t(195, 368, 'liquid', 17, '#0c4a6e', 'bold')
s.t(195, 448, 'Non contact radar', 19, A2, 'bold'); s.t(195, 472, 'beam through vapour, FMCW', 17, INK)
rect(s, 585, 78, 40, 32, '#e5e7eb', A2, 2.5, 3)
s.ln(605, 110, 605, 405, '#374151', 6)
for i in range(11):
    cx = 486 + i * 22
    if abs(cx - 605) > 14: circ(s, cx, 292, 7, '#ffffff', '#94a3b8', 1.5)
s.ar(590, 120, 590, 296, A, 3); s.ar(620, 296, 620, 122, A, 3)
s.t(700, 270, 'foam', 17, GREY, 'normal')
s.t(540, 368, 'liquid', 17, '#0c4a6e', 'bold')
s.t(605, 448, 'Guided wave radar', 19, A2, 'bold'); s.t(605, 472, 'pulse along the probe, TDR', 17, INK)
rect(s, 60, 490, 680, 40, L, A, 2, 8)
s.t(230, 516, 'd = c × t ÷ 2', 18, A2, 'bold'); s.t(540, 516, 'level = tank height minus d', 18, A2, 'bold')
fig(slug, 'radar-level-time-of-flight-non-contact-gwr-diagram',
    'Radar level time of flight diagram comparing non contact radar beam and guided wave radar probe',
    'Diagram by Instrumentation Blog of non contact radar sending a beam through vapour and guided wave radar sending a pulse along a probe, both timing the echo from the surface.',
    'Radar Level Transmitter: Time-of-Flight Principle', s.svg())

s = S(610, 'Radar level transmitter selection flowchart using bulk solids, interface, dielectric constant and foam questions')
s.head('Radar Level Selection: Non Contact or Guided Wave', A2)
qs = [(['Bulk solid in', 'silo or hopper?'], ['Non contact radar', 'wide beam antenna']),
      (['Interface between', 'two liquids?'], ['Guided wave radar', 'coaxial probe']),
      (['Dielectric constant', 'below 2.0?'], ['Guided wave radar', 'works from εr 1.4']),
      (['Foam, agitation or', 'dense vapour?'], ['Guided wave radar', 'immune to foam'])]
for i, (q, r) in enumerate(qs):
    cy = 110 + i * 105
    s.dia(230, cy, 300, 84, q, '#fff7e6', A2, 17)
    s.ar(380, cy, 466, cy, A2); s.t(423, cy - 8, 'Yes', 17, GREEN, 'bold')
    nc = i == 0
    s.box(470, cy - 32, 300, 64, r, L if not nc else '#fef3c7', A if not nc else '#b45309', size=17)
    s.ar(230, cy + 42, 230, cy + 61 if i < 3 else 526, A2); s.t(242, cy + 58, 'No', 17, RED, 'bold', 'start')
s.box(80, 528, 300, 64, ['Non contact radar', '80 GHz preferred'], '#fef3c7', '#b45309', size=17)
rect(s, 440, 528, 330, 64, '#ffffff', GREY, 2, 10, '6 4')
s.t(605, 554, 'Agitators, coils or pipes inside:', 17, GREY, 'bold'); s.t(605, 578, 'consider GWR in a bypass chamber', 17, GREY)
fig(slug, 'radar-level-selection-guide-flowchart',
    'Radar level transmitter selection flowchart for non contact or guided wave radar',
    'Diagram by Instrumentation Blog of a radar level selection flow: bulk solids need non contact radar, while interface, low dielectric and foam point to guided wave radar.',
    '7 Factors for Radar Level Transmitter Selection', s.svg())

s = S(530, 'Comparison table of non contact radar and guided wave radar level transmitters with dielectric, nozzle, blind zone and range values')
s.head('Non Contact vs Guided Wave Radar Level: Key Numbers', A2)
table(s, 30, 58, [(220, 'Parameter'), (260, 'Non contact'), (260, 'Guided wave')],
      [('Minimum εr', '1.6 to 2.0', '1.4'), ('Nozzle size', '50 mm or larger', '25 mm and above'),
       ('Blind zone', '150 to 300 mm', 'a few centimetres'), ('Maximum range', '70 m, solids 100 m', '75 m cable probe'),
       ('Foam, vapour', 'can scatter beam', 'not affected'), ('Interface', 'not suitable', 'yes, coaxial probe'),
       ('Bulk solids', 'yes, wide beam', 'limited')], A2, L, 44)
card(s, 30, 420, 360, 96, '26 GHz', ['beam angle 10 degrees'], GREY, '#f9fafb', 24)
card(s, 410, 420, 360, 96, '80 GHz', ['beam angle 3 degrees, preferred'], A, L, 24)
fig(slug, 'radar-level-non-contact-vs-guided-wave-infographic',
    'Non contact vs guided wave radar level comparison of dielectric, nozzle, blind zone and range',
    'Diagram by Instrumentation Blog comparing non contact and guided wave radar level transmitters by minimum dielectric, nozzle size, blind zone, range, foam and interface ability.',
    'Non-Contact vs Guided Wave Radar Level Transmitter: Full Comparison', s.svg())

# ================= 6. Instrument location plan =================
slug = 'instrument-location-plan-layout'
A, A2, L = '#15803d', '#14532d', '#f0fdf4'
def ex(E): return 120 + (E - 105) * 20
def ny(N): return 470 - (N - 335) * 15

s = S(530, 'Instrument location plan view with plant grid coordinates, instrument stand, tapping point, junction box and cable route')
s.head('Instrument Location Plan: Grid, Tags, JB and Route', A2)
for E in (110, 115, 120, 125, 130):
    s.ln(ex(E), 170, ex(E), 470, '#d1d5db', 1.5, '6 5'); s.t(ex(E), 495, f'E {E}', 17, GREY)
for N in (340, 345, 350, 355):
    s.ln(120, ny(N), 620, ny(N), '#d1d5db', 1.5, '6 5'); s.t(112, ny(N) + 6, f'N {N}', 17, GREY, 'normal', 'end')
rect(s, 120, 170, 500, 300, 'none', GREY, 1.5)
py = ny(343)
s.ln(120, py, 620, py, '#475569', 8)
lab(s, 170, py + 26, 'process line', '#475569', 17, 'normal')
ix, iy = ex(125.5), ny(340)
jx, jy = ex(110), ny(352)
s.ln(ix, iy - 18, ix, jy, A, 4, '10 6'); s.ln(ix, jy, jx + 24, jy, A, 4, '10 6')
dot(s, ix + 14, py, RED, 6); s.ln(ix + 14, py, ix + 10, iy - 14, RED, 2, '3 3')
circ(s, ix, iy, 18, '#ffffff', A2, 2.5); s.t(ix, iy + 6, 'PT', 17, A2, 'bold')
rect(s, jx - 24, jy - 16, 48, 32, '#fef3c7', '#b45309', 2.5, 3); s.t(jx, jy + 6, 'JB', 17, '#b45309', 'bold')
lab(s, (ix + jx) / 2, jy - 12, 'ΔE 15.5 m', A, 17)
lab(s, ix - 12, 290, 'ΔN 12.0 m', A, 17, 'bold', 'end')
lab(s, ix + 24, py + 26, 'tap', RED, 17, 'bold', 'start')
for k, (t, rows, c, y) in enumerate([('Instrument', ['E 125.5', 'N 340.0', 'EL 104.2'], A2, 150), ('JB', ['E 110.0', 'N 352.0', 'EL 101.5'], '#b45309', 310)]):
    rect(s, 645, y, 135, 140, '#ffffff', c, 2, 8)
    s.t(712, y + 30, t, 18, c, 'bold')
    for j, r in enumerate(rows): s.t(712, y + 62 + j * 26, r, 17, INK)
s.ar(712, 136, 712, 70, A2, 3); s.t(700, 96, 'N', 18, A2, 'bold', 'end')
s.t(400, 522, 'Cable route follows trays at right angles', 17, GREY)
fig(slug, 'instrument-location-plan-grid-jb-cable-route-diagram',
    'Instrument location plan drawing with grid coordinates, elevations, junction box and cable route',
    'Diagram by Instrumentation Blog of an instrument location plan with plant grid, instrument stand and tap, junction box, elevations and the right angle cable route.',
    'What an Instrument Location Plan Shows', s.svg())

s = S(545, 'Seven steps to prepare an instrument location plan from input documents to review and issue for construction')
s.head('7 Steps to Prepare an Instrument Location Plan', A2)
steps = [('Collect inputs', 'P&ID, plot plan, piping, index'), ('Set the base', 'grid, north and platform levels'),
         ('Place instruments', 'near the tap with service access'), ('Add elevations', 'instrument, stand and tap point'),
         ('Locate JBs and manifolds', 'group instruments around each JB'), ('Route cables', 'tray and trench routes to JBs'),
         ('Review and issue', '3D clash check, then issue')]
s.ln(400, 70, 400, 520, A, 4)
for i, (h, d) in enumerate(steps):
    y = 62 + i * 67
    left = i % 2 == 0
    x = 40 if left else 430
    s.box(x, y, 330, 58, [h, d], L, A2, size=17)
    circ(s, 400, y + 29, 15, A, '#ffffff', 2.5); s.t(400, y + 35, str(i + 1), 17, '#ffffff', 'bold')
    s.ln(370 if left else 415, y + 29, 385 if left else 430, y + 29, A, 2.5)
fig(slug, 'instrument-location-plan-preparation-steps-flowchart',
    'Instrument location plan preparation flowchart in seven steps from inputs to issue',
    'Diagram by Instrumentation Blog of the seven steps to prepare an instrument location plan, from collecting the P and ID and plot plan to the 3D review and issue.',
    '7 Smart Steps to Prepare an Instrument Location Plan', s.svg())

s = S(500, 'Instrument to junction box cable length from plan coordinates, with route legs, 15 percent allowance and the worked example')
s.head('Cable Length From Instrument Location Plan Coordinates', A2)
rect(s, 30, 58, 740, 110, L, A, 2.5, 10)
s.t(400, 92, 'Route = |ΔE| + |ΔN| + |ΔEL|', 20, A2, 'bold')
s.t(400, 122, 'Cable length = Route × (1 + Allowance ÷ 100)', 18, A2)
s.t(215, 152, 'Instrument E 125.5, N 340.0, EL 104.2', 17, INK); s.t(600, 152, 'JB E 110.0, N 352.0, EL 101.5', 17, INK)
X0, k = 50, 19
segs = [(15.5, A, 'ΔE 15.5 m'), (12.0, '#22c55e', 'ΔN 12.0 m'), (2.7, '#b45309', ''), (4.53, GREY, '')]
x = X0
for v, c, t in segs:
    rect(s, x, 270, v * k, 50, c, c, 1, 0)
    if t: s.t(x + v * k / 2, 301, t, 17, '#ffffff', 'bold')
    x += v * k
x3 = X0 + (15.5 + 12.0) * k
s.ln(x3 + 2.7 * k / 2, 268, x3 + 2.7 * k / 2, 250, '#b45309', 2); s.t(x3 + 2.7 * k / 2, 244, 'ΔEL 2.7 m', 17, '#b45309', 'bold')
xa = X0 + 30.2 * k
s.ln(xa + 4.53 * k / 2, 322, xa + 4.53 * k / 2, 345, GREY, 2); s.t(xa + 4.53 * k / 2 + 10, 365, '15 % allowance', 17, GREY, 'bold', 'end')
s.pl([(X0, 230), (X0, 215), (xa, 215), (xa, 230)], A2, 2, False); s.t(X0 + 15.1 * k, 207, 'Route 30.2 m', 18, A2, 'bold')
s.pl([(X0, 335), (X0, 395), (X0 + 34.73 * k, 395), (X0 + 34.73 * k, 335)], A2, 2, False)
s.t(X0 + 15.1 * k, 420, 'Cable length 34.7 m', 18, A2, 'bold')
rect(s, 30, 440, 740, 46, '#ffffff', A2, 2, 8)
s.t(400, 470, '15.5 + 12.0 + 2.7 = 30.2 m, then 30.2 × 1.15 = 34.7 m', 19, A2, 'bold')
fig(slug, 'instrument-location-plan-cable-length-infographic',
    'Instrument location plan cable length calculation from coordinates with 15 percent allowance',
    'Diagram by Instrumentation Blog of the cable length from plan coordinates: 15.5, 12.0 and 2.7 m legs give a 30.2 m route and 34.7 m with a 15 percent allowance.',
    'Cable Length From Coordinates', s.svg())

# ================= 7. Empty pipe detection =================
slug = 'magmeter-empty-pipe-detection'
A, A2, L = '#be123c', '#881337', '#fff1f2'
WATER = '#bfdbfe'

s = S(540, 'Magmeter tube cross sections, full of liquid with low electrode impedance and empty with high impedance, read by the converter test signal')
s.head('How Empty Pipe Detection Sees an Empty Magmeter', A2)
for cx, full in ((180, True), (620, False)):
    cy, r = 230, 105
    circ(s, cx, cy, r, WATER if full else '#ffffff', A2, 4)
    for yy in (cy - r - 30, cy + r + 8):
        rect(s, cx - 50, yy, 100, 22, '#e5e7eb', GREY, 2, 4); s.t(cx, yy + 17, 'coil', 17, INK)
    for ex_ in (cx - r, cx + r):
        rect(s, ex_ - 8, cy - 8, 16, 16, '#111827', '#111827', 1, 2)
    if full:
        s.t(cx, cy - 10, 'conductive', 17, '#1e3a8a', 'bold'); s.t(cx, cy + 14, 'liquid', 17, '#1e3a8a', 'bold')
    else:
        s.t(cx, cy - 10, 'air, open', 17, RED, 'bold'); s.t(cx, cy + 14, 'electrodes', 17, RED, 'bold')
        for ex_, sg in ((cx - r, 1), (cx + r, -1)):
            zz_h(s, ex_ + sg * 14, ex_ + sg * 50, cy + 45, RED, 4, 6)
s.pl([(285, 230), (330, 230), (330, 390)], A2, 2.5, False)
s.pl([(515, 230), (470, 230), (470, 390)], A2, 2.5, False)
s.box(300, 390, 200, 64, ['Converter', 'test signal'], L, A2, size=17)
s.t(180, 392, 'Full tube', 19, '#1e3a8a', 'bold'); s.t(180, 418, 'low impedance', 17, INK); s.t(180, 444, 'EP value 0.2', 17, '#1e3a8a', 'bold')
s.t(620, 392, 'Empty tube', 19, RED, 'bold'); s.t(620, 418, 'high impedance, noise', 17, INK); s.t(620, 444, 'EP value 80.0', 17, RED, 'bold')
rect(s, 60, 476, 680, 46, L, A, 2, 8)
s.t(400, 506, 'Electrodes sit on the horizontal axis, never at the crown', 17, A2, 'bold')
fig(slug, 'empty-pipe-detection-magmeter-electrode-impedance-diagram',
    'Empty pipe detection in a magmeter comparing full and empty tube electrode impedance',
    'Diagram by Instrumentation Blog of magmeter empty pipe detection: a full tube gives low electrode impedance and EP 0.2, an empty tube gives high impedance and EP 80.0.',
    'How a Magmeter Knows Its Tube Is Empty', s.svg())

s = S(570, 'Empty pipe detection logic flowchart from test signal and EP value to trigger level, EP counts, zero output and alarm')
s.head('Empty Pipe Detection Logic in a Magmeter', A2)
s.box(150, 58, 300, 56, ['Excite', 'inject a test signal'], L, A2, size=17)
s.ar(300, 114, 300, 138, A2)
s.box(150, 140, 300, 56, ['Measure', 'read the EP value'], L, A2, size=17)
s.ar(300, 196, 300, 222, A2)
s.dia(300, 270, 320, 90, ['EP value above', 'trigger level?'], '#fff7e6', A2, 17)
s.ar(300, 315, 300, 352, A2); s.t(312, 340, 'Yes', 17, GREEN, 'bold', 'start')
s.dia(300, 400, 320, 90, ['Above limit for', 'EP counts in a row?'], '#fff7e6', A2, 17)
s.ar(300, 445, 300, 474, A2); s.t(312, 466, 'Yes', 17, GREEN, 'bold', 'start')
s.box(130, 476, 340, 76, ['Act', 'flow output to zero,', 'totalizer frozen, alarm'], '#fee2e2', RED, size=17)
s.pl([(140, 270), (60, 270), (60, 86), (148, 86)], A2, 2.5, True); s.t(70, 262, 'No', 17, RED, 'bold', 'start')
s.pl([(140, 400), (95, 400), (95, 168), (148, 168)], A2, 2.5, True); s.t(103, 392, 'No', 17, RED, 'bold', 'start')
s.box(510, 140, 260, 80, ['EP trigger level', 'default 100', 'range 3 to 2000'], '#ffffff', A, size=17)
s.box(510, 270, 260, 80, ['EP counts', 'default 5', 'range 5 to 50'], '#ffffff', A, size=17)
s.box(510, 400, 260, 104, ['On a 4 to 20 mA loop', 'output reads 4 mA, so', 'the DCS must read the', 'digital status bit'], '#ffffff', GREY, size=17)
fig(slug, 'empty-pipe-detection-alarm-logic-flowchart',
    'Empty pipe detection alarm logic flowchart with trigger level and EP counts',
    'Diagram by Instrumentation Blog of magmeter empty pipe detection logic: the EP value must exceed the trigger level for the set EP counts before output goes to zero.',
    'What Is Empty Pipe Detection?', s.svg())

def epx(v): return 60 + v * 8.5
s = S(500, 'Empty pipe trigger level set between the full and empty EP values with the worked example margins')
s.head('Setting the Empty Pipe Detection Trigger Level', A2)
rect(s, 30, 58, 740, 92, L, A, 2.5, 10)
s.t(400, 92, 'Trigger = EP full + k × (EP empty minus EP full)', 19, A2, 'bold')
s.t(400, 126, '0.2 + 0.30 × (80.0 minus 0.2) = 0.2 + 23.94 = 24.14', 18, A2)
rect(s, epx(0.2), 250, epx(24.14) - epx(0.2), 46, '#bbf7d0', GREEN, 2, 0)
rect(s, epx(24.14), 250, epx(80) - epx(24.14), 46, '#fecdd3', A, 2, 0)
s.t((epx(0.2) + epx(24.14)) / 2, 279, '23.94', 18, GREEN, 'bold')
s.t((epx(24.14) + epx(80)) / 2, 279, 'margin below empty 55.86', 18, A2, 'bold')
for v, t, c in ((0.2, 'Full 0.2', '#1e3a8a'), (24.14, 'Trigger 24.14', A2), (80.0, 'Empty 80.0', RED)):
    s.ln(epx(v), 225, epx(v), 310, c, 4)
    s.t(epx(v), 215, t, 18, c, 'bold', 'start' if v < 1 else ('end' if v > 79 else 'middle'))
s.t(epx(12), 330, 'margin above full', 17, GREEN, 'normal')
s.t(400, 362, 'k = 30 percent of the span from full towards empty', 17, GREY)
card(s, 30, 385, 360, 100, 'Emerson example', ['full 0.2, empty 80.0', 'trigger 25.0, counts 10'], A2, '#ffffff', 20)
card(s, 410, 385, 360, 100, 'Small k', ['k near full: sensitive alarm', 'for clean liquids'], A, L, 20)
fig(slug, 'empty-pipe-detection-trigger-level-infographic',
    'Empty pipe trigger level example between full EP 0.2 and empty EP 80.0',
    'Diagram by Instrumentation Blog of setting the empty pipe trigger level: with EP full 0.2, EP empty 80.0 and k of 30 percent, the trigger is 24.14.',
    'Tuning the Empty Pipe Trigger Level', s.svg())

# ================= 8. PLC raw count =================
slug = 'plc-raw-count-calculation'
A, A2, L = '#4338ca', '#312e81', '#eef2ff'

s = S(480, 'Block diagram of a pressure transmitter 4 to 20 mA signal converted to a raw count by the PLC analog input card ADC and scaled by the CPU for the HMI')
s.head('How a PLC Turns 4 to 20 mA Into a Raw Count', A2)
s.box(30, 90, 140, 90, ['Pressure', 'transmitter'], L, A2, size=17)
rect(s, 270, 70, 210, 130, '#ffffff', A2, 2.5, 10)
s.t(375, 98, 'AI card', 18, A2, 'bold')
s.box(305, 112, 140, 68, ['ADC', '10 bit'], L, A, size=17)
s.box(580, 90, 190, 90, ['PLC CPU', 'LRV, URV, units'], L, A2, size=17)
s.ar(170, 135, 268, 135, A, 3); s.t(220, 124, '4 to 20 mA', 17, A, 'bold')
s.ar(480, 135, 578, 135, A, 3); s.t(530, 124, 'raw count', 17, A, 'bold')
s.ar(675, 180, 675, 286, A, 3); s.t(686, 238, 'pressure', 17, A, 'bold', 'start')
s.box(580, 290, 190, 70, ['HMI', 'shows the PV'], '#ffffff', A2, size=17)
s.t(100, 210, '0 to 1023 psi', 17, GREY)
rect(s, 30, 250, 500, 190, '#ffffff', A, 2, 10)
s.t(280, 282, '10 bit ADC: 4 mA = 0, 20 mA = 1023 counts', 17, A2, 'bold')
s.t(280, 320, '6.82 mA gives about 180 counts', 18, A, 'bold')
s.t(280, 358, '14.7 mA on a 0 to 1023 psi', 18, A, 'bold')
s.t(280, 386, 'transmitter gives 684.13 psi', 18, A, 'bold')
s.t(280, 422, 'Count = ((mA minus 4) ÷ 16) × 1023', 17, A2)
fig(slug, 'plc-raw-count-calculation-ai-card-adc-diagram',
    'PLC raw count calculation block diagram from 4 to 20 mA transmitter to ADC and CPU',
    'Diagram by Instrumentation Blog of how a PLC reads a pressure transmitter: the AI card ADC turns 4 to 20 mA into a raw count and the CPU scales it for the HMI.',
    'How PLC Reads Pressure Transmitter Signal', s.svg())

s = S(545, 'Step by step raw count calculation for a 6.82 mA input on a 10 bit ADC giving about 180 counts')
s.head('Raw Count Example: 6.82 mA on a 10 Bit ADC', A2)
steps = [('Input signal', 'x = 6.82 mA'), ('Remove the 4 mA live zero', '6.82 minus 4 = 2.82 mA'), ('Input span', '20 minus 4 = 16 mA'),
         ('Fraction of span', '2.82 ÷ 16 = 0.17625'), ('Multiply by count span', '0.17625 × 1023 = 180.3'), ('Raw count to the CPU', 'about 180 counts')]
for i, (h, d) in enumerate(steps):
    y = 60 + i * 78
    last = i == 5
    s.box(150, y, 500, 60, [h, d], '#e0e7ff' if last else L, A if last else A2, size=17)
    num(s, 125, y + 30, i + 1, A, 16)
    if i < 5: s.ar(400, y + 60, 400, y + 76, A2)
fig(slug, 'plc-raw-count-calculation-example-flowchart',
    'PLC raw count calculation flowchart for 6.82 mA giving about 180 counts',
    'Diagram by Instrumentation Blog of the raw count example: 6.82 mA minus 4 mA is 2.82 mA, divided by the 16 mA span and multiplied by 1023 gives about 180 counts.',
    'Example for Better Understanding', s.svg())

def gx(mA): return 120 + (mA - 4) / 16 * 580
def gy(c): return 460 - c / 1023 * 340
s = S(580, 'Linear scaling graph of 4 to 20 mA input against 0 to 1023 raw counts with the 6.82 mA and 14.7 mA examples')
s.head('PLC Raw Count Scaling: 4 to 20 mA vs 0 to 1023', A2)
for m in (4, 8, 12, 16, 20):
    s.ln(gx(m), 120, gx(m), 460, '#e5e7eb', 1.5); s.t(gx(m), 486, str(m), 17, GREY)
for c in (0, 256, 512, 768, 1023):
    s.ln(120, gy(c), 700, gy(c), '#e5e7eb', 1.5); s.t(110, gy(c) + 6, str(c), 17, GREY, 'normal', 'end')
s.ln(120, 460, 700, 460, INK, 2.5); s.ln(120, 120, 120, 460, INK, 2.5)
s.ln(gx(4), gy(0), gx(20), gy(1023), A, 4)
for m, c, t, side in ((6.82, 180.3, '6.82 mA = 180 counts', 'start'), (14.7, 684.13, '14.7 mA = 684.13 psi', 'end')):
    s.ln(gx(m), gy(c), gx(m), 460, A2, 2, '6 4'); s.ln(120, gy(c), gx(m), gy(c), A2, 2, '6 4')
    circ(s, gx(m), gy(c), 7, '#ffffff', RED, 3)
    lab(s, gx(m) + (14 if side == 'start' else -14), gy(c) + (32 if side == 'start' else -12), t, RED, 17, 'bold', side)
s.t(410, 512, 'Input current, mA', 18, A2, 'bold')
s.t(130, 108, 'Raw count, or psi on a 0 to 1023 psi range', 18, A2, 'bold', 'start')
rect(s, 60, 525, 680, 44, L, A, 2, 8)
s.t(400, 554, 'Count = ((mA minus 4) ÷ 16) × 1023', 19, A2, 'bold')
fig(slug, 'plc-raw-count-calculation-scaling-graph-infographic',
    'PLC raw count calculation graph of 4 to 20 mA against 0 to 1023 counts',
    'Diagram by Instrumentation Blog of linear PLC scaling: 4 mA is 0 counts, 20 mA is 1023 counts, 6.82 mA is about 180 counts and 14.7 mA is 684.13.',
    'PLC Raw Count Calculation: Introduction', s.svg())

# ================= 9. Piezoresistive vs capacitive =================
slug = 'piezoresistive-vs-capacitive-pressure-sensor'
A, A2, L = '#a21caf', '#701a75', '#fdf4ff'
SI = '#e9d5ff'

s = S(600, 'Cross sections of a piezoresistive pressure sensor with four piezoresistors in a Wheatstone bridge and a capacitive sensor with diaphragm, gap and backplate')
s.head('Piezoresistive vs Capacitive Pressure Sensor Construction', A2)
s.t(210, 72, 'Piezoresistive', 20, A, 'bold'); s.t(590, 72, 'Capacitive', 20, A, 'bold')
for x in (130, 210, 290, 510, 590, 670): s.ar(x, 86, x, 134, GREY, 2.5)
s.t(400, 116, 'pressure', 17, GREY)
rect(s, 60, 150, 300, 14, SI, A2, 2)
rect(s, 60, 164, 50, 86, SI, A2, 2); rect(s, 310, 164, 50, 86, SI, A2, 2); rect(s, 60, 250, 300, 24, '#d1d5db', GREY, 2)
s.raw(f'<path d="M 110 164 Q 210 196 310 164" fill="none" stroke="{A}" stroke-width="2" stroke-dasharray="5 4"/>')
for x in (112, 186, 212, 286): rect(s, x, 142, 22, 8, RED, RED, 1)
s.t(210, 228, 'reference cavity', 17, A2)
s.t(210, 300, '4 piezoresistors at max stress', 17, A2, 'bold')
bx, by, h = 210, 410, 62
N = [(bx, by - h), (bx + h, by), (bx, by + h), (bx - h, by)]
for i in range(4):
    a, b = N[i], N[(i + 1) % 4]
    s.ln(a[0], a[1], b[0], b[1], A2, 2.5)
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    rect(s, mx - 19, my - 12, 38, 24, '#ffffff', RED, 2, 3); s.t(mx, my + 6, f'R{i + 1}', 17, RED, 'bold')
for p in N: dot(s, p[0], p[1], A2, 5)
s.t(bx + 12, by - h - 6, 'Vexc', 17, A2, 'bold', 'start'); s.t(bx + 12, by + h + 18, '0 V', 17, A2, 'bold', 'start')
s.pl([(bx - h, by), (bx - h - 40, by), (bx - h - 40, 525), (bx - 16, 525)], A2, 2, False)
s.pl([(bx + h, by), (bx + h + 40, by), (bx + h + 40, 525), (bx + 16, 525)], A2, 2, False)
circ(s, bx, 525, 16, '#ffffff', A2, 2.5); s.t(bx, 531, 'V', 17, A2, 'bold')
s.t(210, 575, 'Vout = Vexc × GF × ε', 18, A2, 'bold')
rect(s, 450, 150, 280, 14, SI, A2, 2)
rect(s, 450, 164, 22, 96, SI, A2, 2); rect(s, 708, 164, 22, 96, SI, A2, 2)
rect(s, 472, 232, 236, 16, '#6b7280', '#374151', 2); rect(s, 450, 260, 280, 22, '#d1d5db', GREY, 2)
s.raw(f'<path d="M 472 164 Q 590 196 708 164" fill="none" stroke="{A}" stroke-width="2" stroke-dasharray="5 4"/>')
s.ar(500, 198, 500, 167, A2, 2); s.ar(500, 198, 500, 229, A2, 2)
s.t(512, 205, 'gap d, 1 to 10 µm', 17, A2, 'bold', 'start')
s.t(590, 302, 'fixed backplate', 17, GREY)
rect(s, 430, 330, 330, 250, L, A, 2.5, 10)
s.t(595, 368, 'C = ε0 × εr × A ÷ d', 20, A2, 'bold')
s.t(595, 408, 'd down 10 %: C up about 11 %', 17, INK)
s.t(595, 444, 'baseline 10 to 100 pF', 17, INK)
s.t(595, 480, 'full scale change 1 to 20 pF', 17, INK)
s.t(595, 516, 'AC excitation 100 kHz to 5 MHz', 17, INK)
s.t(595, 552, 'gap contamination shifts C', 17, RED, 'bold')
fig(slug, 'piezoresistive-vs-capacitive-sensor-construction-diagram',
    'Piezoresistive vs capacitive pressure sensor construction with Wheatstone bridge and capacitor gap',
    'Diagram by Instrumentation Blog of a piezoresistive sensor with four piezoresistors in a Wheatstone bridge beside a capacitive sensor with diaphragm, gap and fixed backplate.',
    'Piezoresistive Pressure Sensor: Working Principle', s.svg())

s = S(540, 'Selection flowchart for choosing a piezoresistive or capacitive pressure sensor by range, dynamics and temperature stability')
s.head('Choosing Piezoresistive or Capacitive Sensing', A2)
qs = [(['Full scale below', '100 mbar?'], ['Capacitive', 'fine low pressure resolution'], False),
      (['Dynamic pressure', 'above 10 Hz?'], ['Piezoresistive', 'DC to several kHz'], True),
      (['Best temperature', 'stability needed?'], ['Capacitive', 'lower raw temperature drift'], False)]
for i, (q, r, pz) in enumerate(qs):
    cy = 110 + i * 120
    s.dia(230, cy, 300, 90, q, '#fff7e6', A2, 17)
    s.ar(380, cy, 466, cy, A2); s.t(423, cy - 8, 'Yes', 17, GREEN, 'bold')
    s.box(470, cy - 34, 300, 68, r, '#fae8ff' if pz else '#ffffff', A, size=17)
    s.ar(230, cy + 45, 230, cy + 73 if i < 2 else 428, A2); s.t(242, cy + 66, 'No', 17, RED, 'bold', 'start')
s.box(80, 430, 300, 76, ['Piezoresistive', 'lower cost, 1 to 1000 bar'], '#fae8ff', A, size=17)
rect(s, 430, 430, 340, 76, '#ffffff', GREY, 2, 10, '6 4')
s.t(600, 462, 'Humid vented gauge service:', 17, GREY, 'bold'); s.t(600, 486, 'sealed piezoresistive sensor', 17, GREY)
fig(slug, 'piezoresistive-vs-capacitive-selection-flowchart',
    'Piezoresistive vs capacitive pressure sensor selection flowchart by range, dynamics and temperature',
    'Diagram by Instrumentation Blog of a selection flow: below 100 mbar or best temperature stability favours capacitive, while dynamic pressure and low cost favour piezoresistive.',
    'When to Use a Piezoresistive Pressure Sensor vs Capacitive', s.svg())

s = S(535, 'Comparison table of piezoresistive and capacitive pressure sensors covering signal, bandwidth, resolution, humidity, overpressure and cost')
s.head('Piezoresistive vs Capacitive: Key Specifications', A2)
table(s, 30, 58, [(200, 'Feature'), (270, 'Piezoresistive'), (270, 'Capacitive')],
      [('Readout', 'Wheatstone bridge', 'capacitance change'), ('Signal', '10 to 100 mV at 10 V', '1 to 20 pF change'),
       ('Bandwidth', 'DC to several kHz', 'below 500 Hz'), ('Low range', 'moderate resolution', 'down to 0 to 1 mbar'),
       ('Humidity', 'less sensitive', 'gap contamination'), ('Overpressure', '10 to 100 times range', 'limited by backplate'),
       ('Cost', 'lower', 'higher')], A2, L, 46)
card(s, 30, 440, 740, 84, 'Gauge factor', ['silicon piezoresistors 100 to 175, metal foil gauges 2 to 4'], A, L, 22)
fig(slug, 'piezoresistive-vs-capacitive-comparison-infographic',
    'Piezoresistive vs capacitive pressure sensor comparison of signal, bandwidth and cost',
    'Diagram by Instrumentation Blog comparing piezoresistive and capacitive pressure sensors by readout, signal level, bandwidth, low range resolution, humidity, overpressure and cost.',
    'Piezoresistive Pressure Sensor vs Capacitive: Full Technical Comparison', s.svg())

# ================= 10. Pressure switch calibration =================
slug = 'pressure-switch-calibration-8-simple-steps-for-safe-trips'
A, A2, L = '#0d9488', '#134e4a', '#f0fdfa'

s = S(520, 'Pressure switch calibration setup with hand pump, tee, reference calibrator, pressure switch, vent valve and continuity meter')
s.head('Pressure Switch Calibration Test Setup', A2)
s.box(30, 270, 170, 70, ['Hand pump', 'fine vernier'], L, A2, size=17)
s.ln(200, 305, 600, 305, A2, 5)
dot(s, 400, 305, A2, 7); dot(s, 260, 305, A2, 7); dot(s, 600, 305, A2, 7)
s.ln(400, 305, 400, 232, A2, 5)
circ(s, 400, 175, 58, '#ffffff', A2, 3)
s.ln(400, 175, 432, 145, RED, 3); dot(s, 400, 175, A2, 6)
s.t(400, 210, 'bar', 17, GREY)
s.t(400, 100, 'Reference calibrator', 17, A2, 'bold')
s.ln(600, 305, 600, 250, A2, 5)
rect(s, 545, 150, 110, 100, L, A, 3, 8); s.t(600, 206, 'Pressure', 17, A2, 'bold'); s.t(600, 230, 'switch', 17, A2, 'bold')
s.ln(260, 305, 260, 360, A2, 5)
valve_v(s, 260, 380, A2)
s.ln(260, 391, 260, 420, A2, 3); s.t(275, 386, 'vent valve', 17, A2, 'normal', 'start')
for x, t, dx, an in ((570, 'C', -8, 'end'), (630, 'NO', 8, 'start')):
    dot(s, x, 150, RED, 5); s.t(x, 174, t, 17, RED, 'bold')
s.pl([(570, 150), (570, 125), (690, 125), (690, 380)], RED, 2.5, False)
s.pl([(630, 150), (630, 135), (720, 135), (720, 380)], RED, 2.5, False)
s.box(620, 380, 150, 70, ['Multimeter', 'continuity'], '#fee2e2', RED, size=17)
rect(s, 30, 466, 740, 42, L, A, 2, 8)
s.t(400, 494, 'Reference at least 4 times more accurate than the switch tolerance', 17, A2, 'bold')
fig(slug, 'pressure-switch-calibration-test-setup-diagram',
    'Pressure switch calibration setup with hand pump, reference calibrator and continuity meter',
    'Diagram by Instrumentation Blog of a pressure switch calibration setup: hand pump with vernier, reference calibrator, the switch, a vent valve and a continuity meter on C and NO.',
    'Equipment Needed for Pressure Switch Calibration', s.svg())

s = S(500, 'Eight step pressure switch calibration procedure from isolation to as left record and seal')
s.head('8 Step Pressure Switch Calibration Procedure', A2)
steps = [('Isolate safely', ['permit, approved', 'bypass, isolate', 'and vent']), ('Connect setup', ['hand pump,', 'reference and', 'switch, no leaks']),
         ('Wire continuity', ['meter across', 'C and NO or NC', 'terminals']), ('Zero reference', ['vent and zero', 'the reference', 'at atmosphere']),
         ('Rising test', ['fast to 90 %,', 'then creep to', 'the trip point']), ('Falling test', ['lower slowly,', 'record the', 'reset point']),
         ('Repeat, adjust', ['three cycles,', 'compare with', 'tolerance']), ('As left, seal', ['record as left,', 'seal adjuster,', 'restore loop'])]
pos = [(15, 66), (203, 66), (391, 66), (579, 66), (579, 256), (391, 256), (203, 256), (15, 256)]
for i, ((h, d), (x, y)) in enumerate(zip(steps, pos)):
    hl = i in (4, 5)
    s.box(x, y, 175, 128, [h] + d, '#ccfbf1' if hl else L, A if hl else A2, size=17)
    num(s, x + 14, y, i + 1, A, 15)
for i in range(3): s.ar(pos[i][0] + 175, 130, pos[i + 1][0] - 2, 130, A2)
s.ar(666, 194, 666, 252, A2)
for i in range(4, 7): s.ar(pos[i][0], 320, pos[i + 1][0] + 177, 320, A2)
rect(s, 30, 410, 740, 70, '#fff7ed', '#c2410c', 2, 10)
s.t(400, 440, 'Safety switches: do not exercise before the test,', 17, '#9a3412', 'bold')
s.t(400, 465, 'the very first operation is the as found result', 17, '#9a3412')
fig(slug, 'pressure-switch-calibration-8-steps-flowchart',
    'Pressure switch calibration flowchart with 8 steps from isolation to as left and seal',
    'Diagram by Instrumentation Blog of the 8 step pressure switch calibration procedure: isolate, connect, wire continuity, zero, rising and falling tests, repeat and seal.',
    '8 Steps of the Pressure Switch Calibration Procedure', s.svg())

def tx(t): return 90 + t * 43
def py_(p): return 440 - (p - 4.4) * 400
s = S(520, 'Pressure switch calibration ramp showing a 5.04 bar trip and 4.62 bar reset against a 5.00 bar setpoint with pass results')
s.head('Pressure Switch Trip, Reset and Deadband Check', A2)
rect(s, 90, py_(5.10), 430, py_(4.90) - py_(5.10), '#ccfbf1', '#ccfbf1', 0)
for p in (4.4, 4.6, 4.8, 5.0, 5.2):
    s.ln(90, py_(p), 520, py_(p), '#e5e7eb', 1.5); s.t(82, py_(p) + 6, f'{p:.1f}', 17, GREY, 'normal', 'end')
s.ln(90, py_(5.0), 520, py_(5.0), A, 2.5, '8 5')
s.t(515, py_(5.0) - 8, 'setpoint 5.00 ±0.10', 17, A, 'bold', 'end')
s.ln(90, 440, 520, 440, INK, 2.5); s.ln(90, 110, 90, 440, INK, 2.5)
s.t(96, 104, 'bar', 17, GREY, 'bold', 'start')
s.pl([(tx(0.1), 440), (tx(0.4), py_(4.5)), (tx(5), py_(5.04)), (tx(5.5), py_(5.06)), (tx(9), py_(4.62)), (tx(9.6), py_(4.58))], A2, 3.5, False)
circ(s, tx(5), py_(5.04), 8, '#ffffff', RED, 3); circ(s, tx(9), py_(4.62), 8, '#ffffff', RED, 3)
lab(s, tx(5) - 14, py_(5.04) - 14, 'trip 5.04', RED, 17, 'bold', 'end')
lab(s, tx(9) - 16, py_(4.62) + 30, 'reset 4.62', RED, 17, 'bold', 'end')
s.t(tx(0.4) + 14, py_(4.5) + 10, 'fast to 90 %, then slow', 17, GREY, 'normal', 'start')
s.ar(548, py_(4.62), 548, py_(5.04) + 2, A2, 2); s.ar(548, py_(5.04), 548, py_(4.62) - 2, A2, 2)
s.t(305, 470, 'time: slow ramp through the trip point', 17, GREY)
for i, (h, a, b, c) in enumerate([('Trip error', '5.04 minus 5.00', '= 0.04 bar', 'within ±0.10: PASS'), ('Deadband', '5.04 minus 4.62', '= 0.42 bar', '0.30 to 0.50: PASS')]):
    y = 80 + i * 175
    rect(s, 580, y, 200, 150, '#ffffff', A, 2.5, 10)
    s.t(680, y + 32, h, 19, A2, 'bold'); s.t(680, y + 66, a, 17, INK); s.t(680, y + 94, b, 18, A2, 'bold'); s.t(680, y + 126, c, 17, GREEN, 'bold')
s.t(400, 505, 'Trip error = trip minus setpoint, deadband = trip minus reset', 17, A2, 'bold')
fig(slug, 'pressure-switch-calibration-deadband-pass-fail-infographic',
    'Pressure switch calibration graph with trip, reset and deadband pass or fail check',
    'Diagram by Instrumentation Blog of a high setpoint switch test: trip at 5.04 bar and reset at 4.62 bar against a 5.00 bar setpoint give 0.04 bar error and 0.42 bar deadband.',
    'Pass or Fail Formula for Trip and Deadband', s.svg())

main()
