import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
CAP = 'Diagram by Instrumentation Blog '

def rect(s, x, y, w, h, fill, stroke, sw=2, r=8, extra=''):
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{extra}/>')

def circ(s, x, y, r, fill, stroke, sw=2):
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

def dbl(s, x1, y1, x2, y2, c, w=2.5):
    s.raw(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" marker-start="url(#ah)" marker-end="url(#ah)"/>')

# ================= 1. Equipotential bonding =================
slug = 'equipotential-bonding-electrical-safety'
A, A2, L = '#15803d', '#14532d', '#f0fdf4'
CU = '#15803d'
s = S(560, 'Main and supplementary equipotential bonding of pipes, steel and bathroom metalwork to the main earthing terminal')
s.head('Main and Supplementary Equipotential Bonding', A2)
# building outline
rect(s, 30, 60, 740, 400, '#ffffff', GREY, 2, 6)
s.t(50, 84, 'Building', 17, GREY, 'bold', 'start')
# MET bar
rect(s, 300, 390, 200, 34, A, A2, 2, 4)
s.t(400, 413, 'Main earthing terminal', 17, '#ffffff', 'bold')
# earthing conductor to electrode
s.ln(400, 424, 400, 470, A2, 4)
s.raw(f'<line x1="380" y1="470" x2="420" y2="470" stroke="{A2}" stroke-width="3"/><line x1="387" y1="478" x2="413" y2="478" stroke="{A2}" stroke-width="3"/><line x1="394" y1="486" x2="406" y2="486" stroke="{A2}" stroke-width="3"/>')
s.t(430, 482, 'Earthing conductor to earth electrode', 17, A2, 'normal', 'start')
# services entering from left
pipes = [(150, 'Water pipe', '#2563eb'), (230, 'Gas pipe', '#ca8a04')]
for y, name, c in pipes:
    s.ln(0, y, 230, y, c, 10)
    s.t(10, y - 22, name, 17, c, 'bold', 'start')
    rect(s, 120, y - 10, 18, 20, '#ffffff', A2, 2, 3)  # clamp
# meter on water pipe
rect(s, 60, 132, 36, 36, '#ffffff', '#1d4ed8', 2, 18)
s.t(78, 156, 'M', 18, '#1d4ed8', 'bold')
s.t(40, 305, 'Water bond within', 17, A2, 'normal', 'start'); s.t(40, 327, '600 mm of meter', 17, A2, 'normal', 'start')
# bonding conductors from clamps to MET
s.pl([(129, 160), (129, 175), (270, 175), (270, 400), (300, 400)], CU, 3, False)
s.pl([(129, 240), (129, 255), (250, 255), (250, 412), (300, 412)], CU, 3, False)
# structural steel column
rect(s, 330, 110, 26, 230, '#d1d5db', GREY, 2, 2)
s.t(343, 102, 'Structural steel', 17, GREY, 'bold')
s.pl([(343, 340), (343, 390)], CU, 3, False)
# bathroom
rect(s, 520, 100, 230, 250, L, A, 2, 6)
s.t(635, 124, 'Bathroom', 18, A2, 'bold')
# tap pipe and heater
s.ln(560, 150, 560, 320, '#2563eb', 8)
s.t(575, 160, 'Metal tap pipe', 17, '#1d4ed8', 'normal', 'start')
rect(s, 640, 200, 80, 90, '#ffffff', A2, 2, 6)
s.t(680, 240, 'Heater', 17, A2, 'bold'); s.t(680, 262, 'frame', 17, A2)
s.pl([(560, 245), (640, 245)], CU, 3, False, '6 4')
s.t(635, 330, 'Supplementary bond', 17, A2, 'bold')
s.pl([(560, 300), (480, 300), (480, 400), (500, 400)], CU, 3, False)
num(s, 200, 175, 1, A); num(s, 200, 255, 2, A); num(s, 372, 360, 3, A); num(s, 600, 270, 4, A)
s.t(40, 525, '1, 2 Main bonding of services', 17, A2, 'bold', 'start'); s.t(330, 525, '3 Steel bond', 17, A2, 'bold', 'start'); s.t(480, 525, '4 Local bond in wet room', 17, A2, 'bold', 'start')
fig(slug, 'equipotential-bonding-main-and-supplementary-diagram',
    'equipotential bonding diagram with water pipe, gas pipe, steel and bathroom bonds to main earthing terminal',
    CAP + 'of main equipotential bonding of water, gas and steel to the main earthing terminal, plus a supplementary bond joining a bathroom tap pipe and heater frame.',
    'Types of Equipotential Bonding in an Installation', s.svg())

s = S(580, 'Flowchart for testing equipotential bonding continuity on site')
s.head('Testing Equipotential Bonding Step by Step', A2)
steps = [['1 Isolate and', 'prove dead'], ['2 Null the', 'test leads'], ['3 Measure MET', 'to each clamp']]
xs = [40, 290, 540]
for i, st in enumerate(steps):
    s.box(xs[i], 60, 220, 80, st, L, A, size=18)
    if i < 2: s.ar(xs[i] + 220, 100, xs[i + 1] - 2, 100)
s.pl([(650, 140), (650, 165), (400, 165), (400, 180)])
s.dia(400, 250, 360, 130, ['Reading at or below', 'design limit or 50 V ÷ Ia?'], '#fff7e6', A2, 17)
s.pl([(220, 250), (130, 250), (130, 330)]); s.t(175, 240, 'Yes', 18, A, 'bold')
s.pl([(580, 250), (670, 250), (670, 330)]); s.t(625, 240, 'No', 18, '#b91c1c', 'bold')
s.box(30, 332, 200, 100, ['4 Check clamps', 'tight, clean', 'and labelled'], L, A, size=17)
s.box(560, 332, 220, 100, ['Clean or replace', 'clamp, check', 'conductor run'], '#fef2f2', '#b91c1c', size=17)
s.pl([(780, 382), (790, 382), (790, 80), (762, 80)], '#b91c1c', 2.5, True, '6 4')
s.t(700, 52, 'Retest', 17, '#b91c1c', 'bold')
s.ar(230, 382, 268, 382)
s.box(270, 332, 260, 100, ['5 Bond on consumer', 'side of meters and', 'insulating joints'], L, A, size=17)
s.ar(400, 432, 400, 466)
s.box(200, 468, 400, 70, ['6 Record every reading', 'on the test certificate'], A, A2, '#ffffff', size=18)
fig(slug, 'equipotential-bonding-continuity-test-flowchart',
    'flowchart for testing equipotential bonding continuity with the 50 V divided by Ia check',
    CAP + 'of the site test for bonding: isolate, null the leads, measure from the main earthing terminal to each clamp, compare with the limit and record the result.',
    'Testing Equipotential Bonding on Site', s.svg())

s = S(560, 'Equipotential bonding conductor size and supplementary bond resistance formula card')
s.head('Equipotential Bonding Sizes and Resistance Limits', A2)
rect(s, 30, 60, 360, 470, L, A, 2.5, 14)
s.t(210, 94, 'Main bonding conductor', 20, A2, 'bold')
s.box(55, 112, 310, 70, ['S ≥ 0.5 × S earthing', 'conductor'], A, A2, '#ffffff', size=19)
for i, ln in enumerate(['Minimum 6 mm² copper', 'Need not exceed 25 mm² copper', 'Or 16 mm² aluminium, 50 mm² steel']):
    s.t(210, 220 + i * 34, ln, 18)
s.t(210, 340, 'Example', 19, A2, 'bold')
s.box(55, 356, 310, 110, ['16 mm² earthing conductor', '0.5 × 16 = 8 mm²', 'bonding, at least 8 mm²'], '#ffffff', A, size=18)
s.t(210, 500, 'IEC 60364 5 54', 17, GREY)
rect(s, 410, 60, 360, 470, '#ffffff', A, 2.5, 14)
s.t(590, 94, 'Supplementary bond', 20, A2, 'bold')
s.box(435, 112, 310, 70, ['R ≤ 50 V ÷ Ia  (AC)', 'R ≤ 120 V ÷ Ia  (DC)'], A, A2, '#ffffff', size=19)
s.t(590, 222, '32 A Type B MCB, trip at 5 × In', 17, A2, 'bold')
s.t(590, 252, 'Ia = 5 × 32 = 160 A', 18)
s.box(435, 266, 310, 52, ['R ≤ 50 ÷ 160 = 0.313 Ω'], L, A, size=18)
s.t(590, 352, '30 mA RCD bathroom circuit', 17, A2, 'bold')
s.t(590, 382, 'Ia = 0.03 A', 18)
s.box(435, 396, 310, 52, ['R ≤ 50 ÷ 0.03 = 1666.7 Ω'], L, A, size=18)
s.t(590, 486, 'Type C uses 10 × In, Type D 20 × In', 17, GREY)
fig(slug, 'equipotential-bonding-size-and-resistance-infographic',
    'equipotential bonding conductor size rule and 0.313 ohm and 1666.7 ohm bond resistance examples',
    CAP + 'of bonding sizes: main bonds at least half the earthing conductor, 6 to 25 mm² copper, and supplementary bond limits of 0.313 Ω and 1666.7 Ω.',
    'Equipotential Bonding Conductor Sizes and Formula', s.svg())

# ================= 2. Excitation system =================
slug = 'generator-excitation-system-avr'
A, A2, L = '#c2410c', '#7c2d12', '#fff7ed'
s = S(560, 'Brushless excitation system block diagram with PT, AVR, exciter, rotating diodes, main field and PMG')
s.head('Brushless Excitation System Block Diagram', A2)
# rotating dashed area
rect(s, 230, 70, 540, 150, '#fffaf5', A, 2, 10, ' stroke-dasharray="8 5"')
s.t(500, 92, 'Rotating with the shaft, no brushes', 17, A, 'bold')
s.box(250, 110, 150, 90, ['Exciter', 'armature', 'AC'], '#ffffff', A2, size=17)
s.box(425, 110, 150, 90, ['Rotating', 'diode', 'rectifier'], '#ffffff', A2, size=17)
s.box(600, 110, 150, 90, ['Main rotor', 'field', 'DC'], A, A2, '#ffffff', size=17)
s.ar(400, 155, 423, 155); s.ar(575, 155, 598, 155)
# stationary
s.box(250, 270, 150, 80, ['Exciter field', 'stator'], L, A, size=17)
s.ar(325, 270, 325, 202, A2, 2.5, '6 4')
s.t(335, 245, 'magnetic', 17, GREY, 'normal', 'start')
s.box(600, 270, 150, 80, ['Main stator', 'output'], L, A, size=17)
s.ar(675, 200, 675, 268, A2, 2.5, '6 4')
s.t(685, 245, 'flux', 17, GREY, 'normal', 'start')
s.ar(750, 310, 790, 310); s.t(772, 296, 'Load', 17, A2, 'bold')
s.box(600, 400, 150, 70, ['PT senses', 'voltage'], L, A, size=17)
s.ar(675, 350, 675, 398)
s.box(250, 400, 150, 90, ['AVR', 'compares with', 'set point'], A, A2, '#ffffff', size=17)
s.ar(598, 435, 402, 435)
s.ar(325, 400, 325, 352)
s.t(335, 385, 'field current', 17, A2, 'normal', 'start')
s.box(30, 270, 170, 80, ['PMG on shaft', 'powers AVR'], '#ffffff', A2, size=17)
s.pl([(115, 350), (115, 445), (248, 445)], A2, 2.5, True, '6 4')
s.t(30, 520, 'Self excited sets feed the AVR from the stator terminals instead of a PMG.', 17, GREY, 'normal', 'start')
fig(slug, 'excitation-system-brushless-block-diagram',
    'excitation system block diagram with AVR, exciter, rotating diode rectifier, rotor field and PMG',
    CAP + 'of a brushless excitation system: the AVR drives the exciter field, the rotating diodes feed DC to the rotor field, and a PMG can power the AVR.',
    'What Is an Excitation System?', s.svg())

s = S(580, 'AVR control loop flowchart for an excitation system during a load change')
s.head('How the AVR Holds Generator Voltage', A2)
s.box(270, 56, 260, 66, ['Load change, for example', 'a large motor starts'], '#ffffff', A2, size=17, bold_first=False)
s.ar(400, 122, 400, 146)
s.box(270, 148, 260, 60, ['1 PTs sense terminal voltage'], L, A, size=17, bold_first=False)
s.ar(400, 208, 400, 232)
s.box(270, 234, 260, 60, ['2 AVR compares with set point'], L, A, size=17, bold_first=False)
s.ar(400, 294, 400, 312)
s.dia(400, 368, 300, 110, ['Voltage below', 'set point?'], '#fff7e6', A2)
s.pl([(250, 368), (140, 368), (140, 412)]); s.t(195, 358, 'Yes', 18, A, 'bold')
s.pl([(550, 368), (660, 368), (660, 412)]); s.t(605, 358, 'No, above', 18, A2, 'bold')
s.box(30, 414, 220, 80, ['3 PID raises field', 'current toward ceiling'], A, A2, '#ffffff', size=17)
s.box(550, 414, 220, 80, ['3 PID lowers', 'field current'], L, A, size=17)
s.pl([(140, 494), (140, 540), (310, 540)]); s.pl([(660, 494), (660, 540), (490, 540)])
s.box(310, 510, 180, 56, ['4 Voltage restored'], '#ffffff', A2, size=17)
s.pl([(310, 538), (290, 538)], A2, 0.1, False)
s.pl([(490, 525), (790, 525), (790, 178), (532, 178)], GREY, 2, True, '6 4')
s.t(785, 560, 'loop repeats', 17, GREY, 'normal', 'end')
fig(slug, 'excitation-system-avr-control-loop-flowchart',
    'AVR control loop flowchart showing sensing, comparison and raising or lowering field current',
    CAP + 'of the AVR loop: PTs sense terminal voltage, the AVR compares it with the set point and its PID action raises or lowers field current until voltage recovers.',
    'How the AVR Control Loop Works', s.svg())

s = S(560, 'Excitation system EMF formula worked example and comparison of four excitation types')
s.head('Excitation System: Formula and 4 Types', A2)
s.box(40, 60, 720, 110, ['E = 4.44 × f × N × Φ', 'f = 50 Hz, N = 100 turns, Φ = 0.02 Wb', 'E = 4.44 × 50 × 100 × 0.02 = 444 V'], A, A2, '#ffffff', size=19)
s.t(400, 200, 'Speed fixed, so field flux Φ sets the voltage', 18, A2, 'bold')
rows = [('Type', 'Feeds the field via', 'Brushes'), ('DC exciter', 'DC generator, slip rings', 'Yes'),
        ('Brushless AC', 'Rotating diode rectifier', 'No'), ('Static', 'Thyristors from terminals', 'Yes, slip rings'),
        ('PMG supported', 'PMG powers the AVR', 'No')]
y0 = 220
for i, r in enumerate(rows):
    fill = A2 if i == 0 else (L if i % 2 else '#ffffff')
    tc = '#ffffff' if i == 0 else '#1a2b4a'
    rect(s, 40, y0 + i * 50, 720, 50, fill, A, 1.5, 0)
    s.t(140, y0 + i * 50 + 32, r[0], 18, tc, 'bold')
    s.t(420, y0 + i * 50 + 32, r[1], 18, tc, 'bold' if i == 0 else 'normal')
    s.t(670, y0 + i * 50 + 32, r[2], 18, tc, 'bold' if i == 0 else 'normal')
s.t(400, 500, 'Static systems respond fastest: no rotating exciter time constant.', 17, A2, 'bold')
s.t(400, 530, 'PMG keeps the AVR powered during faults and motor starts.', 17, GREY)
fig(slug, 'excitation-system-emf-formula-types-infographic',
    'excitation system EMF formula 444 V example and table of DC, brushless, static and PMG types',
    CAP + 'of the EMF formula E = 4.44 f N Φ giving 444 V, with a comparison of DC, brushless, static and PMG supported excitation systems.',
    '4 Powerful Excitation System Types', s.svg())

# ================= 3. Vacuum pressure =================
slug = 'how-to-calculate-vacuum-pressure'
A, A2, L = '#1d4ed8', '#1e3a8a', '#eff6ff'
s = S(560, 'Pressure scale showing perfect vacuum, absolute pressure, atmospheric pressure, vacuum and gauge pressure')
s.head('Absolute, Gauge and Vacuum on One Scale', A2)
X = 330
yz, ya, yp = 500, 160, 383  # 0 kPa, 101.3 kPa, 35 kPa (scale 3.36 px per kPa)
s.raw(f'<rect x="{X-20}" y="{ya-70}" width="40" height="{yz-ya+70}" fill="{L}" stroke="{A2}" stroke-width="2"/>')
s.ln(X - 80, yz, X + 380, yz, '#111827', 3)
s.t(X - 90, yz + 6, '0 kPa abs', 17, '#111827', 'bold', 'end')
s.t(X + 380, yz + 28, 'Perfect vacuum', 17, '#111827', 'bold', 'end')
s.ln(X - 80, ya, X + 380, ya, '#059669', 3, '8 5')
s.t(X - 90, ya + 6, '101.3 kPa', 17, '#047857', 'bold', 'end')
s.t(X + 380, ya - 10, 'Atmospheric pressure', 17, '#047857', 'bold', 'end')
s.ln(X - 80, yp, X + 120, yp, '#dc2626', 3)
circ(s, X, yp, 9, '#dc2626', '#7f1d1d')
s.t(X - 90, yp + 6, '35 kPa abs', 17, '#b91c1c', 'bold', 'end')
s.t(X + 130, yp + 6, 'Vessel under vacuum', 17, '#b91c1c', 'bold', 'start')
# absolute arrow
dbl(s, X - 55, yz - 4, X - 55, yp + 4, A)
s.t(X - 70, (yz + yp) / 2 - 4, 'Absolute', 17, A, 'bold', 'end')
s.t(X - 70, (yz + yp) / 2 + 18, '35 kPa', 17, A, 'normal', 'end')
# vacuum arrow
dbl(s, X + 70, ya + 4, X + 70, yp - 4, '#b91c1c')
s.t(X + 90, 255, 'Vacuum = 101.3 − 35', 18, '#b91c1c', 'bold', 'start')
s.t(X + 90, 280, '= 66.3 kPa', 18, '#b91c1c', 'bold', 'start')
s.t(X + 90, 312, 'Gauge reads −66.3 kPa', 17, A2, 'normal', 'start')
# above atmosphere
circ(s, X, 110, 8, '#059669', '#065f46')
s.t(X + 20, 116, 'Above atmosphere: gauge reads positive', 17, '#047857', 'normal', 'start')
fig(slug, 'how-to-calculate-vacuum-pressure-scale-diagram',
    'how to calculate vacuum pressure on a scale from perfect vacuum to atmospheric pressure',
    CAP + 'of one pressure scale: a vessel at 35 kPa absolute sits 66.3 kPa below the 101.3 kPa atmosphere, so a gauge reads minus 66.3 kPa.',
    'What is Vacuum Pressure?', s.svg())

s = S(580, 'Flowchart for calculating vacuum pressure from an absolute or gauge reading')
s.head('Vacuum Pressure Calculation Flow', A2)
s.box(240, 56, 320, 60, ['1 Note local atmospheric pressure'], L, A, size=17, bold_first=False)
s.ar(400, 116, 400, 140)
s.dia(400, 200, 340, 110, ['What does the', 'instrument read?'], '#fff7e6', A2)
s.pl([(230, 200), (130, 200), (130, 250)]); s.t(180, 190, 'Absolute', 17, A2, 'bold')
s.pl([(570, 200), (670, 200), (670, 250)]); s.t(620, 190, 'Gauge', 17, A2, 'bold')
s.box(20, 252, 240, 96, ['Vacuum =', 'Atmospheric', '− Absolute'], A, A2, '#ffffff', size=18)
s.box(540, 252, 240, 96, ['Vacuum = −Gauge', 'since Gauge =', 'Absolute − Atm'], A, A2, '#ffffff', size=17)
s.pl([(140, 348), (140, 390), (300, 390)]); s.pl([(660, 348), (660, 390), (500, 390)])
s.box(300, 362, 200, 56, ['2 Check units'], L, A, size=18)
s.ar(400, 418, 400, 442)
s.box(170, 444, 460, 56, ['3 Convert: 1 atm = 101.325 kPa = 14.696 psi'], '#ffffff', A2, size=17, bold_first=False)
s.ar(400, 500, 400, 518)
s.box(190, 520, 420, 52, ['4 Report as kPa vacuum, a positive number'], L, A, size=17, bold_first=False)
fig(slug, 'how-to-calculate-vacuum-pressure-calculation-flowchart',
    'flowchart of how to calculate vacuum pressure from absolute or gauge readings',
    CAP + 'of the vacuum calculation: note atmospheric pressure, subtract absolute pressure or change the sign of a gauge reading, convert units and report a positive vacuum.',
    'Vacuum Pressure Formula', s.svg())

s = S(560, 'Vacuum pressure worked examples in kPa, bar and psi with 1 atm unit conversions')
s.head('Vacuum Pressure Examples and Unit Conversions', A2)
cards = [('kPa', 'Atm 101.3, Abs 35', 'Vacuum = 66.3 kPa'), ('bar', 'Atm 1.013, Abs 0.40', 'Vacuum = 0.613 bar'),
         ('psi', 'Atm 14.7, Abs 6', 'Vacuum = 8.7 psi')]
for i, (u, g, r) in enumerate(cards):
    x = 30 + i * 255
    rect(s, x, 60, 230, 190, L if i != 1 else '#ffffff', A, 2.5, 14)
    s.t(x + 115, 98, 'In ' + u, 22, A2, 'bold')
    s.t(x + 115, 140, g, 17, '#1a2b4a')
    s.box(x + 15, 166, 200, 60, [r], A, A2, '#ffffff', size=17)
s.t(400, 290, '1 atm equals', 20, A2, 'bold')
conv = [('101.325', 'kPa'), ('1.01325', 'bar'), ('14.696', 'psi'), ('760', 'mmHg'), ('760', 'Torr')]
for i, (v, u) in enumerate(conv):
    x = 30 + i * 150
    rect(s, x, 310, 140, 90, '#ffffff', A, 2, 10)
    s.t(x + 70, 350, v, 20, A2, 'bold'); s.t(x + 70, 380, u, 18, GREY)
s.box(60, 430, 680, 90, ['Gauge example: Absolute 60 kPa, Atm 101.3 kPa', 'Gauge = 60 − 101.3 = −41.3 kPa, so vacuum is 41.3 kPa'], L, A, size=18)
fig(slug, 'how-to-calculate-vacuum-pressure-units-examples-infographic',
    'vacuum pressure examples in kPa, bar and psi with 1 atm unit conversion values',
    CAP + 'of vacuum pressure examples in kPa, bar and psi from the article, the 1 atm conversion values and a gauge reading of minus 41.3 kPa.',
    'Common Vacuum-Pressure Units', s.svg())

# ================= 4. Insulation resistance testing =================
slug = 'insulation-resistance-testing-with-a-megger'
A, A2, L = '#7e22ce', '#581c87', '#faf5ff'
s = S(560, 'Megger connected for insulation resistance testing of a motor winding to frame')
s.head('Insulation Resistance Testing Connection', A2)
# megger
rect(s, 40, 80, 250, 260, L, A, 2.5, 14)
s.t(165, 112, 'Megger', 22, A2, 'bold')
rect(s, 70, 130, 190, 70, '#ffffff', A2, 2, 6)
s.t(165, 160, 'Reads MΩ', 22, A2, 'bold'); s.t(165, 187, 'applies DC voltage', 17, GREY)
for i, (lab, c) in enumerate([('LINE', '#dc2626'), ('GUARD', '#2563eb'), ('EARTH', '#111827')]):
    cx = 85 + i * 80
    circ(s, cx, 270, 14, c, '#111827')
    s.t(cx, 312, lab, 17, c, 'bold')
# motor
rect(s, 470, 150, 250, 190, '#e5e7eb', GREY, 2.5, 12)
s.t(595, 178, 'Motor frame', 18, '#374151', 'bold')
s.raw(f'<path d="M520 230 q15 -30 30 0 q15 30 30 0 q15 -30 30 0 q15 30 30 0" fill="none" stroke="#b45309" stroke-width="4"/>')
s.t(560, 274, 'Winding', 17, '#92400e', 'bold')
rect(s, 500, 205, 190, 50, 'none', A, 2, 8, ' stroke-dasharray="5 4"')
s.t(595, 320, 'Insulation layer', 17, A, 'bold')
# leads
s.pl([(85, 284), (85, 380), (420, 380), (420, 230), (518, 230)], '#dc2626', 3, False)
s.pl([(245, 284), (245, 420), (740, 420), (740, 300), (720, 300)], '#111827', 3, False)
s.pl([(165, 284), (165, 400), (460, 400), (460, 248)], '#2563eb', 3, False, '6 4')
rect(s, 430, 214, 60, 34, '#ffffff', '#374151', 2, 4)
s.t(440, 205, 'Terminal', 17, '#374151', 'bold')
s.t(400, 455, 'Guard lead to termination surface diverts surface leakage', 17, '#1d4ed8', 'normal')
# leakage arrows
s.ar(665, 258, 665, 300, A, 2.5)
s.t(655, 298, 'leakage', 17, A, 'normal', 'end')
num(s, 120, 340, 1, A); num(s, 440, 370, 2, A); num(s, 760, 380, 3, A)
s.t(40, 505, '1 Set test voltage', 17, A2, 'bold', 'start'); s.t(240, 505, '2 Line lead to conductor', 17, A2, 'bold', 'start'); s.t(500, 505, '3 Earth lead to frame', 17, A2, 'bold', 'start')
s.t(40, 535, 'Equipment isolated, locked out and discharged first', 17, '#b91c1c', 'bold', 'start')
fig(slug, 'insulation-resistance-testing-megger-connection-diagram',
    'insulation resistance testing diagram with megger line, guard and earth leads on a motor',
    CAP + 'of a megger connected for an IR test: line lead to the winding, earth lead to the frame and guard lead diverting surface leakage.',
    'Insulation Resistance Testing', s.svg())

s = S(600, 'Insulation resistance test procedure flowchart with polarization index decision')
s.head('IR Testing Step by Step', A2)
steps = [['1 Isolate,', 'lock out, tag'], ['2 Discharge', 'to earth'], ['3 Disconnect', 'drives, electronics'],
         ['4 Select', 'test voltage'], ['5 Connect', 'line and earth'], ['6 Read at', '1 and 10 min']]
for i, st in enumerate(steps):
    col, row = i % 3, i // 3
    x, y = 30 + col * 255, 60 + row * 120
    s.box(x, y, 230, 86, st, L if i < 5 else A, A, '#1a2b4a' if i < 5 else '#ffffff', size=17)
    if col < 2: s.ar(x + 230, y + 43, x + 253, y + 43)
s.pl([(715, 146), (715, 160), (145, 160), (145, 178)])
s.ar(655, 266, 655, 300)
s.pl([(655, 300), (400, 300), (400, 312)])
s.dia(400, 370, 340, 110, ['PI = R10 ÷ R1', 'above 2?'], '#fff7e6', A2)
s.pl([(230, 370), (130, 370), (130, 420)]); s.t(180, 360, 'Yes', 18, A, 'bold')
s.pl([(570, 370), (670, 370), (670, 420)]); s.t(620, 360, 'No', 18, '#b91c1c', 'bold')
s.box(20, 422, 230, 80, ['Insulation dry,', 'record vs baseline'], L, A, size=17)
s.box(550, 422, 230, 80, ['Clean, dry out,', 'check temperature'], '#fef2f2', '#b91c1c', size=17)
s.pl([(135, 502), (135, 535), (250, 535)]); s.pl([(665, 502), (665, 535), (550, 535)])
s.box(250, 510, 300, 60, ['7 Discharge again, record'], A, A2, '#ffffff', size=17)
fig(slug, 'insulation-resistance-testing-procedure-flowchart',
    'flowchart of seven IR testing steps with polarization index above 2 decision',
    CAP + 'of the seven IR test steps from isolation and discharge to readings at 1 and 10 minutes, with a polarization index check above 2.',
    'IR Testing Step by Step', s.svg())

s = S(560, 'Insulation resistance test voltage selection and reading interpretation card')
s.head('IR Test Voltage and How to Read the Result', A2)
rows = [('Equipment rating', 'Test voltage'), ('Up to 500 V', '500 V DC'), ('500 V to 1000 V', '1000 V DC'), ('Above 1000 V', '2500 V DC or more')]
for i, r in enumerate(rows):
    fill = A2 if i == 0 else (L if i % 2 else '#ffffff'); tc = '#ffffff' if i == 0 else '#1a2b4a'
    rect(s, 40, 60 + i * 46, 720, 46, fill, A, 1.5, 0)
    s.t(220, 60 + i * 46 + 30, r[0], 18, tc, 'bold' if i == 0 else 'normal')
    s.t(580, 60 + i * 46 + 30, r[1], 18, tc, 'bold')
cards = [('IEEE 43 minimum', 'kV rating + 1 MΩ'), ('Low voltage motor', 'above 5 MΩ healthy'),
         ('Polarization index', 'R10 ÷ R1 above 2'), ('Absorption ratio', 'R60 ÷ R30 above 1.4')]
for i, (h, v) in enumerate(cards):
    x = 40 + (i % 2) * 370; y = 270 + (i // 2) * 105
    rect(s, x, y, 350, 90, '#ffffff', A, 2.5, 12)
    s.t(x + 175, y + 36, h, 19, A2, 'bold'); s.t(x + 175, y + 68, v, 18)
s.box(40, 486, 720, 58, ['Reading roughly halves for every 10 °C rise in winding temperature'], L, A, size=17, bold_first=False)
fig(slug, 'insulation-resistance-testing-voltage-reading-infographic',
    'IR test voltage table with IEEE 43 minimum, polarization index and absorption ratio limits',
    CAP + 'of IR test voltages of 500, 1000 and 2500 V DC and how to read the result: kV plus 1 MΩ, PI above 2, DAR above 1.4.',
    'Interpreting the Reading', s.svg())

# ================= 5. Ladder logic =================
slug = 'ladder-logic-for-beginners'
A, A2, L = '#0e7490', '#164e63', '#ecfeff'
def contact(s, x, y, nc=False, c='#111827'):
    s.ln(x - 30, y, x - 10, y, c, 3); s.ln(x + 10, y, x + 30, y, c, 3)
    s.ln(x - 10, y - 18, x - 10, y + 18, c, 3); s.ln(x + 10, y - 18, x + 10, y + 18, c, 3)
    if nc: s.ln(x - 16, y + 18, x + 16, y - 18, c, 3)
def coil(s, x, y, c='#111827', letter=''):
    s.ln(x - 30, y, x - 18, y, c, 3); s.ln(x + 18, y, x + 30, y, c, 3)
    s.raw(f'<path d="M{x-10} {y-18} q-12 18 0 36" fill="none" stroke="{c}" stroke-width="3"/><path d="M{x+10} {y-18} q12 18 0 36" fill="none" stroke="{c}" stroke-width="3"/>')
    if letter: s.t(x, y + 7, letter, 18, c, 'bold')
s = S(520, 'Ladder logic motor start stop rung with seal in contact')
s.head('Motor Start Stop Rung with Seal In', A2)
s.ln(60, 70, 60, 420, '#111827', 5); s.ln(740, 70, 740, 420, '#111827', 5)
s.t(60, 450, 'Left rail', 17, GREY); s.t(740, 450, 'Right rail', 17, GREY)
y1, y2 = 170, 300
s.ln(60, y1, 170, y1, '#111827', 3); contact(s, 200, y1); s.ln(230, y1, 340, y1, '#111827', 3)
contact(s, 370, y1, nc=True); s.ln(400, y1, 560, y1, '#111827', 3); coil(s, 590, y1, A); s.ln(620, y1, 740, y1, '#111827', 3)
s.ln(120, y1, 120, y2, '#111827', 3); s.ln(120, y2, 170, y2, '#111827', 3); contact(s, 200, y2, c=A)
s.ln(230, y2, 290, y2, '#111827', 3); s.ln(290, y2, 290, y1, '#111827', 3)
s.t(200, y1 - 56, 'I0.0', 18, A2, 'bold'); s.t(200, y1 - 32, 'Start PB', 17, GREY)
s.t(370, y1 - 56, 'I0.1', 18, A2, 'bold'); s.t(370, y1 - 32, 'Stop PB (NC)', 17, GREY)
s.t(590, y1 - 56, 'Q0.0', 18, A2, 'bold'); s.t(590, y1 - 32, 'Motor run', 17, GREY)
s.t(200, y2 + 46, 'Q0.0 seal in', 18, A, 'bold')
s.box(380, 250, 330, 140, ['Press Start: coil ON', 'Release Start: seal in holds', 'Press Stop: NC opens, OFF', 'Release Stop: stays OFF'], L, A, size=17, bold_first=False)
s.t(400, 495, 'Stop button wired NC, so its input bit is 1 until pressed', 17, A2, 'bold')
fig(slug, 'ladder-logic-motor-start-stop-seal-in-diagram',
    'ladder logic motor start stop rung with NO start, NC stop and seal in contact',
    CAP + 'of the ladder logic start stop rung: I0.0 start in parallel with the Q0.0 seal in contact, in series with the I0.1 stop contact, driving coil Q0.0.',
    'The Motor Start/Stop Circuit (The Most Important Ladder Example)', s.svg())

s = S(570, 'PLC scan cycle flowchart for executing ladder logic')
s.head('How the PLC Scans Ladder Logic', A2)
cx, cy = 400, 300
pos = [(400, 120), (640, 300), (400, 470), (160, 300)]
txt = [['1 Input scan', 'inputs to image table'], ['2 Program execution', 'top to bottom,', 'left to right'],
       ['3 Output update', 'image table to outputs'], ['4 Housekeeping', 'watchdog, comms,', 'diagnostics']]
for (x, y), t in zip(pos, txt):
    s.box(x - 135, y - 52, 270, 104, t, L if t[0][0] != '2' else A, A, '#1a2b4a' if t[0][0] != '2' else '#ffffff', size=17)
s.pl([(535, 120), (640, 120), (640, 246)]); s.pl([(640, 354), (640, 470), (537, 470)])
s.pl([(265, 470), (160, 470), (160, 354)]); s.pl([(160, 246), (160, 120), (263, 120)])
circ(s, cx, cy, 75, '#ffffff', A2, 2.5)
s.t(cx, cy - 8, 'Scan time', 18, A2, 'bold'); s.t(cx, cy + 18, '1 to 50 ms', 18, A2, 'bold')
s.t(400, 555, 'Inputs are read once per scan; a shorter pulse can be missed', 17, '#b91c1c', 'bold')
fig(slug, 'ladder-logic-plc-scan-cycle-flowchart',
    'ladder logic PLC scan cycle flowchart with input scan, execution, output update and housekeeping',
    CAP + 'of the PLC scan cycle: read inputs, execute every rung top to bottom, update outputs, then housekeeping, typically every 1 to 50 ms.',
    'How the PLC Executes Ladder Logic (The Scan Cycle)', s.svg())

s = S(550, 'Ladder logic basic symbols NO contact, NC contact, coil, set, reset and rising edge')
s.head('Ladder Logic Symbols at a Glance', A2)
items = [('NO contact', 'Passes power when bit = 1', 'no'), ('NC contact', 'Passes power when bit = 0', 'nc'),
         ('Output coil', 'ON while rung is true', 'coil'), ('Set coil (S)', 'Latches output ON', 'S'),
         ('Reset coil (R)', 'Unlatches the output', 'R'), ('Edge contact (P)', 'ON for one scan only', 'P')]
for i, (n, d, k) in enumerate(items):
    col, row = i % 2, i // 2
    x, y = 30 + col * 380, 60 + row * 115
    rect(s, x, y, 360, 100, L if (row + col) % 2 == 0 else '#ffffff', A, 2, 12)
    sx, sy = x + 70, y + 50
    if k == 'no': contact(s, sx, sy, c=A2)
    elif k == 'nc': contact(s, sx, sy, True, A2)
    elif k == 'coil': coil(s, sx, sy, A2)
    elif k == 'P': contact(s, sx, sy, c=A2); s.t(sx, sy + 7, 'P', 18, A2, 'bold')
    else: coil(s, sx, sy, A2, k)
    s.t(x + 130, y + 42, n, 19, A2, 'bold', 'start'); s.t(x + 130, y + 72, d, 17, '#1a2b4a', 'normal', 'start')
s.box(30, 418, 740, 110, ['AND = contacts in series: both must be ON', 'OR = contacts in parallel: either one is enough', 'NOT = NC contact: output ON when input is OFF'], '#ffffff', A2, size=18, bold_first=False)
fig(slug, 'ladder-logic-basic-symbols-infographic',
    'ladder logic basic symbols chart with contacts, coils, set, reset and AND OR NOT logic',
    CAP + 'of the basic ladder symbols: NO and NC contacts, output, set and reset coils, the rising edge contact, and how series and parallel contacts make AND and OR.',
    'Ladder Logic Basic Symbols Explained', s.svg())

# ================= 6. LC resonance =================
slug = 'lc-resonant-circuit-frequency'
A, A2, L = '#4338ca', '#312e81', '#eef2ff'
def ind_h(s, x, y, n=4, c='#111827'):
    d = f'M{x} {y}' + ''.join(' a10 10 0 0 1 20 0' for _ in range(n))
    s.raw(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="3"/>')
def cap_v(s, x, y, c='#111827'):
    s.ln(x - 18, y, x + 18, y, c, 3.5); s.ln(x - 18, y + 12, x + 18, y + 12, c, 3.5)
def src(s, x, y):
    circ(s, x, y, 24, '#ffffff', '#111827', 2.5); s.raw(f'<path d="M{x-12} {y} q6 -12 12 0 q6 12 12 0" fill="none" stroke="#111827" stroke-width="2.5"/>')
s = S(540, 'Series LC acceptor circuit and parallel LC tank rejector circuit compared')
s.head('LC Resonant Circuits: Series vs Parallel', A2)
rect(s, 20, 60, 370, 380, L, A, 2, 12); rect(s, 410, 60, 370, 380, '#ffffff', A, 2, 12)
s.t(205, 92, 'Series LC (acceptor)', 20, A2, 'bold'); s.t(595, 92, 'Parallel tank (rejector)', 20, A2, 'bold')
# series: source left, L top, C right, R bottom
src(s, 70, 240)
s.ln(70, 216, 70, 150, '#111827', 3); s.ln(70, 150, 130, 150, '#111827', 3); ind_h(s, 130, 150); s.ln(210, 150, 300, 150, '#111827', 3)
s.ln(300, 150, 300, 224, '#111827', 3); cap_v(s, 300, 224); s.ln(300, 236, 300, 330, '#111827', 3)
s.raw('<rect x="160" y="320" width="60" height="20" fill="#ffffff" stroke="#111827" stroke-width="3"/>')
s.ln(300, 330, 220, 330, '#111827', 3); s.ln(160, 330, 70, 330, '#111827', 3); s.ln(70, 330, 70, 264, '#111827', 3)
s.t(170, 130, 'L', 19, A2, 'bold'); s.t(335, 236, 'C', 19, A2, 'bold'); s.t(190, 365, 'R', 19, A2, 'bold')
s.t(205, 400, 'At f0: Z = R (minimum)', 18, A, 'bold'); s.t(205, 425, 'current maximum', 17, GREY)
# parallel: source left, L and C in parallel on right
src(s, 460, 240)
s.ln(460, 216, 460, 150, '#111827', 3); s.ln(460, 150, 720, 150, '#111827', 3)
s.ln(460, 264, 460, 330, '#111827', 3); s.ln(460, 330, 720, 330, '#111827', 3)
s.ln(600, 150, 600, 200, '#111827', 3)
s.raw('<path d="M600 200 a10 10 0 0 1 0 20 a10 10 0 0 1 0 20 a10 10 0 0 1 0 20 a10 10 0 0 1 0 20" fill="none" stroke="#111827" stroke-width="3"/>')
s.ln(600, 280, 600, 330, '#111827', 3)
s.ln(720, 150, 720, 234, '#111827', 3); cap_v(s, 720, 234); s.ln(720, 246, 720, 330, '#111827', 3)
s.t(630, 246, 'L', 19, A2, 'bold'); s.t(755, 246, 'C', 19, A2, 'bold')
s.raw('<path d="M640 190 a40 50 0 1 1 0 100" fill="none" stroke="#4338ca" stroke-width="2" stroke-dasharray="5 4" marker-end="url(#ah)"/>')
s.t(595, 400, 'At f0: Z = L ÷ (C × R) (maximum)', 18, A, 'bold'); s.t(595, 425, 'line current minimum', 17, GREY)
s.box(60, 460, 680, 64, ['Both resonate at f0 = 1 ÷ (2π√(LC)), where XL = XC'], A, A2, '#ffffff', size=18)
fig(slug, 'lc-resonant-series-vs-parallel-tank-diagram',
    'LC resonant series acceptor and parallel tank rejector circuits with impedance at f0',
    CAP + 'of LC resonance in a series circuit, where impedance falls to R, and in a parallel tank, where impedance peaks at L divided by C times R.',
    'Series vs Parallel LC Resonance', s.svg())

s = S(560, 'Step by step LC tank circuit design flowchart with Q check')
s.head('Designing an LC Tank Step by Step', A2)
steps = [['1 Fix f0', 'and bandwidth'], ['2 Choose L', 'with good coil Q'], ['3 Calculate C', '1 ÷ ((2πf0)² × L)']]
for i, st in enumerate(steps):
    x = 30 + i * 255
    s.box(x, 60, 230, 90, st, L, A, size=17)
    if i < 2: s.ar(x + 230, 105, x + 253, 105)
s.pl([(655, 150), (655, 175), (400, 175), (400, 190)])
s.dia(400, 260, 380, 130, ['Q = (1 ÷ R) × √(L ÷ C)', 'gives the bandwidth?'], '#fff7e6', A2, 17)
s.pl([(210, 260), (120, 260), (120, 340)]); s.t(165, 250, 'Yes', 18, A, 'bold')
s.pl([(590, 260), (690, 260), (690, 340)]); s.t(640, 250, 'No', 18, '#b91c1c', 'bold')
s.box(570, 342, 210, 90, ['Better coil or', 'new L and C'], '#fef2f2', '#b91c1c', size=17)
s.pl([(780, 387), (790, 387), (790, 105), (760, 105)], '#b91c1c', 2.5, True, '6 4')
s.box(20, 342, 220, 90, ['4 Add trimmer', 'for tolerance'], L, A, size=17)
s.ar(240, 387, 278, 387)
s.box(280, 342, 260, 90, ['5 Include 5 to 20 pF', 'stray capacitance'], L, A, size=17)
s.ar(410, 432, 410, 462)
s.box(220, 464, 380, 80, ['6 Sweep and measure', 'the real peak on the bench'], A, A2, '#ffffff', size=17)
fig(slug, 'lc-resonant-tank-circuit-design-flowchart',
    'LC resonant tank circuit design flowchart from frequency to Q check and bench test',
    CAP + 'of LC tank design: fix f0, choose L, calculate C, check Q against the bandwidth, add a trimmer and stray capacitance, then measure the peak.',
    'Step by Step Tank Circuit Design', s.svg())

s = S(580, 'LC resonant frequency, Q and bandwidth worked examples')
s.head('LC Resonant Formulas with Worked Examples', A2)
rect(s, 40, 58, 720, 70, A, A2, 2, 10)
for xx, ff in [(150, 'f0 = 1 ÷ (2π√(LC))'), (420, 'Q = (1 ÷ R) × √(L ÷ C)'), (660, 'BW = f0 ÷ Q')]: s.t(xx, 100, ff, 19, '#ffffff', 'bold')
rect(s, 40, 150, 350, 410, L, A, 2.5, 14); rect(s, 410, 150, 350, 410, '#ffffff', A, 2.5, 14)
s.t(215, 184, 'Example 1', 20, A2, 'bold'); s.t(585, 184, 'Example 2: radio stage', 20, A2, 'bold')
e1 = ['L = 100 µH, C = 100 pF', 'R = 10 Ω', '√(LC) = 0.1 µs', 'f0 = 1591.55 kHz', '√(L ÷ C) = 1000 Ω']
e2 = ['f = 1000 kHz, L = 250 µH', 'C = 1 ÷ ((2πf)² × L)', 'C ≈ 101.3 pF', 'R = 20 Ω', '√(L ÷ C) ≈ 1571 Ω']
for i, ln in enumerate(e1): s.t(215, 222 + i * 34, ln, 18)
for i, ln in enumerate(e2): s.t(585, 222 + i * 34, ln, 18)
s.box(65, 420, 300, 110, ['Q = 1000 ÷ 10 = 100', 'BW = 15.92 kHz'], A, A2, '#ffffff', size=19)
s.box(435, 420, 300, 110, ['Q ≈ 79', 'BW ≈ 12.7 kHz'], A, A2, '#ffffff', size=19)
fig(slug, 'lc-resonant-frequency-q-bandwidth-infographic',
    'LC resonant frequency formula card with 1591.55 kHz and 101.3 pF worked examples',
    CAP + 'of the LC resonance formulas with two worked examples: 100 µH and 100 pF give 1591.55 kHz and Q of 100, and a 250 µH coil needs 101.3 pF.',
    '5 Essential LC Resonance Formulas', s.svg())

# ================= 7. Motor protection relay =================
slug = 'motor-protection-relay-types'
A, A2, L = '#dc2626', '#7f1d1d', '#fef2f2'
s = S(560, 'Motor protection relay connection with CTs, core balance CT, contactor and trip circuit')
s.head('Motor Protection Relay Connection', A2)
xs = [90, 130, 170]
s.t(130, 70, '3 phase supply', 17, A2, 'bold')
for x in xs: s.ln(x, 80, x, 470, '#111827', 3)
s.box(60, 110, 140, 50, ['Breaker'], '#ffffff', GREY, size=17)
s.box(60, 190, 140, 50, ['Contactor'], '#ffffff', GREY, size=17)
for i, x in enumerate(xs):
    s.raw(f'<ellipse cx="{x}" cy="290" rx="16" ry="9" fill="none" stroke="{A}" stroke-width="3"/>')
s.t(205, 296, '3 phase CTs', 17, A, 'bold', 'start')
s.raw(f'<ellipse cx="130" cy="350" rx="62" ry="14" fill="none" stroke="#2563eb" stroke-width="3"/>')
s.t(210, 356, 'Core balance CT', 17, '#1d4ed8', 'bold', 'start')
circ(s, 130, 490, 40, '#e5e7eb', '#111827', 3); s.t(130, 497, 'M', 22, '#111827', 'bold')
# relay
rect(s, 440, 90, 330, 330, L, A, 2.5, 14)
s.t(605, 122, 'Motor protection relay', 19, A2, 'bold')
fun = [('49', 'Thermal overload'), ('50', 'Short circuit'), ('51N', 'Earth fault'), ('46', 'Phase loss')]
for i, (c, n) in enumerate(fun):
    y = 145 + i * 62
    rect(s, 460, y, 290, 50, '#ffffff', A, 2, 8)
    s.t(505, y + 32, c, 19, A, 'bold'); s.t(545, y + 32, n, 18, '#1a2b4a', 'normal', 'start')
s.pl([(325, 290), (438, 290)], A, 2.5); s.pl([(360, 350), (390, 350), (390, 380), (438, 380)], '#2563eb', 2.5)
s.pl([(438, 215), (204, 215)], '#111827', 2.5, True, '7 5')
s.t(320, 205, 'Trip', 17, '#111827', 'bold')
s.t(605, 455, 'Trip contact opens the contactor', 17, '#111827', 'bold')
fig(slug, 'motor-protection-relay-connection-diagram',
    'motor protection relay connection diagram with phase CTs, core balance CT and contactor trip',
    CAP + 'of a motor protection relay fed by three phase CTs and a core balance CT, with overload, short circuit, earth fault and phase loss tripping the contactor.',
    'Motor Protection Relay: How Each Function Connects', s.svg())

s = S(600, 'Flowchart for setting motor protection relay functions from nameplate data')
s.head('Setting a Motor Protection Relay', A2)
s.box(250, 56, 300, 50, ['1 FLC from nameplate'], L, A, size=18)
s.ar(400, 106, 400, 122)
s.box(250, 124, 300, 50, ['2 Overload Ip = 1.05 × FLC'], L, A, size=17, bold_first=False)
s.ar(400, 174, 400, 188)
s.dia(400, 238, 320, 100, ['High inertia', 'load?'], '#fff7e6', A2)
s.pl([(240, 238), (130, 238), (130, 268)]); s.t(185, 228, 'No', 18, A2, 'bold')
s.pl([(560, 238), (670, 238), (670, 268)]); s.t(615, 228, 'Yes', 18, A2, 'bold')
s.box(30, 270, 200, 50, ['Class 10'], '#ffffff', A, size=18)
s.box(570, 270, 200, 50, ['Class 20 or 30'], '#ffffff', A, size=18)
s.pl([(130, 320), (130, 351), (248, 351)]); s.pl([(670, 320), (670, 351), (552, 351)])
s.box(250, 326, 300, 50, ['3 Is = 8 to 12 × FLC'], L, A, size=18, bold_first=False)
s.t(565, 384, 'VFD or soft start:', 17, GREY, 'normal', 'start'); s.t(565, 406, '4 to 6 × FLC', 17, GREY, 'normal', 'start')
s.ar(400, 376, 400, 394)
s.box(150, 396, 400, 50, ['4 Ie = 5 to 20% FLC, 0.1 to 0.5 s'], L, A, size=17, bold_first=False)
s.ar(350, 446, 350, 462)
s.box(150, 464, 400, 50, ['5 Phase loss at 15 to 20% unbalance'], L, A, size=17, bold_first=False)
s.ar(350, 514, 350, 530)
s.box(150, 532, 400, 50, ['6 Secondary injection test'], A, A2, '#ffffff', size=18)
fig(slug, 'motor-protection-relay-setting-steps-flowchart',
    'motor protection relay setting flowchart for overload, trip class, short circuit and earth fault',
    CAP + 'of motor protection relay setting: FLC from the nameplate, overload at 1.05 × FLC, trip class by inertia, short circuit, earth fault, phase loss and injection test.',
    'How to Set Each Protection Function', s.svg())

s = S(560, 'Motor protection relay overload trip class times and protection settings chart')
s.head('Motor Protection Relay Settings and Trip Classes', A2)
rows = [('Overload', 'Class 10', 'Class 20', 'Class 30'), ('2 × FLC', '60 to 120 s', '120 to 240 s', '200 to 360 s'),
        ('6 × FLC', '10 s', '20 s', '30 s')]
for i, r in enumerate(rows):
    fill = A2 if i == 0 else (L if i % 2 else '#ffffff'); tc = '#ffffff' if i == 0 else '#1a2b4a'
    rect(s, 40, 60 + i * 48, 720, 48, fill, A, 1.5, 0)
    for j, c in enumerate(r):
        s.t(130 + j * 180, 60 + i * 48 + 31, c, 18, tc, 'bold' if (i == 0 or j == 0) else 'normal')
s.t(400, 232, 'Trip class = maximum trip time at 6 × pickup current', 17, A2, 'bold')
cards = [('ANSI 49', '100 to 125% FLC'), ('ANSI 50', '8 to 12 × FLC, instant'), ('ANSI 51N', '5 to 20% FLC, 0.1 to 0.5 s'), ('ANSI 46', 'unbalance 15 to 20%')]
for i, (h, v) in enumerate(cards):
    x = 40 + (i % 2) * 370; y = 256 + (i // 2) * 100
    rect(s, x, y, 350, 86, '#ffffff', A, 2.5, 12)
    s.t(x + 175, y + 34, h, 20, A, 'bold'); s.t(x + 175, y + 66, v, 18)
s.box(40, 470, 720, 70, ['Is sits above the DOL starting peak of 6 to 7 × FLC', 'Example: 20 A motor, Is at least 8 × 20 = 160 A'], L, A, size=17, bold_first=False)
fig(slug, 'motor-protection-relay-trip-class-settings-infographic',
    'motor protection relay trip class chart with ANSI 49, 50, 51N and 46 setting ranges',
    CAP + 'of motor protection relay settings: Class 10, 20 and 30 trip times at 2 and 6 × FLC, and typical ANSI 49, 50, 51N and 46 setting ranges.',
    'The 4 Motor Protection Functions Every Engineer Should Know', s.svg())

# ================= 8. PLC programming languages =================
slug = 'plc-programming-languages'
A, A2, L = '#4d7c0f', '#365314', '#f7fee7'
s = S(540, 'IEC 61131 3 PLC programming language family tree with graphical and text languages')
s.head('IEC 61131 3: Five PLC Programming Languages', A2)
s.box(280, 60, 240, 60, ['IEC 61131 3'], A, A2, '#ffffff', size=20)
s.pl([(400, 120), (400, 140), (205, 140), (205, 160)], A2, 2.5); s.pl([(400, 140), (610, 140), (610, 160)], A2, 2.5)
s.box(40, 162, 330, 50, ['Graphical'], L, A, size=19)
s.box(450, 162, 320, 50, ['Text based'], L, A, size=19)
cols = [(40, 'LD', ['Ladder', 'Diagram'], 'Discrete'), (155, 'FBD', ['Function', 'Block'], 'PID loops'), (270, 'SFC', ['Sequential', 'Function', 'Chart'], 'Batch')]
for x, ab, nm, use in cols:
    s.ln(x + 52, 212, x + 52, 240, A2, 2.5)
    rect(s, x, 242, 105, 200, '#ffffff', A, 2, 10)
    s.t(x + 52, 276, ab, 22, A, 'bold')
    for k, w in enumerate(nm): s.t(x + 52, 310 + k * 24, w, 17)
    s.t(x + 52, 470, use, 17, A2, 'bold')
s.ln(530, 212, 530, 240, A2, 2.5); s.ln(690, 212, 690, 240, A2, 2.5)
rect(s, 460, 242, 140, 200, '#ffffff', A, 2, 10)
s.t(530, 276, 'ST', 22, A, 'bold'); s.t(530, 310, 'Structured', 17); s.t(530, 334, 'Text', 17); s.t(530, 370, 'IF, CASE,', 17, GREY); s.t(530, 394, 'FOR, WHILE', 17, GREY)
rect(s, 620, 242, 140, 200, '#f3f4f6', '#9ca3af', 2, 10, ' stroke-dasharray="6 4"')
s.t(690, 276, 'IL', 22, '#6b7280', 'bold'); s.t(690, 310, 'Instruction', 17, '#6b7280'); s.t(690, 334, 'List', 17, '#6b7280')
s.t(690, 370, 'Deprecated', 17, '#b91c1c', 'bold'); s.t(690, 394, 'in 2013', 17, '#b91c1c', 'bold')
s.t(530, 470, 'Calculations', 17, A2, 'bold'); s.t(690, 470, 'Legacy only', 17, '#6b7280', 'bold')
s.t(400, 520, 'All five can be mixed in one project, one language per program unit', 17, A2, 'bold')
fig(slug, 'plc-programming-language-iec-61131-family-diagram',
    'PLC programming language family under IEC 61131 3: LD, FBD, SFC, ST and IL',
    CAP + 'of the five IEC 61131 3 PLC programming languages: graphical LD, FBD and SFC, text based ST, and Instruction List deprecated in 2013.',
    'PLC Programming Languages Defined by IEC 61131-3', s.svg())

s = S(560, 'Flowchart to choose a PLC programming language by application type')
s.head('Which PLC Programming Language to Use?', A2)
s.box(260, 56, 280, 56, ['What is the task?'], A, A2, '#ffffff', size=19)
opts = [('Discrete on/off,', 'motors, interlocks', 'Ladder (LD)'), ('Continuous PID,', 'cascade, ratio', 'Function Block'),
        ('Batch steps,', 'machine cycles', 'SFC'), ('Formulas, arrays,', 'algorithms', 'Structured Text')]
xs = [20, 215, 410, 605]
s.ln(115, 140, 700, 140, A2, 2.5); s.ln(400, 112, 400, 140, A2, 2.5)
for i, (a, b, r) in enumerate(opts):
    x = xs[i]
    s.ar(x + 87, 140, x + 87, 168)
    s.box(x, 170, 175, 90, [a, b], L, A, size=17, bold_first=False)
    s.ar(x + 87, 260, x + 87, 300)
    s.box(x, 302, 175, 64, [r], A, A2, '#ffffff', size=18)
s.box(60, 410, 680, 120, ['New project and Instruction List?', 'Use Structured Text instead: IL was', 'deprecated in IEC 61131 3 in 2013'], '#fff7e6', A2, size=18)
fig(slug, 'plc-programming-language-selection-flowchart',
    'flowchart to select a PLC programming language for discrete, PID, batch or calculation tasks',
    CAP + 'of PLC language selection: ladder for discrete logic, function blocks for PID loops, SFC for batch steps and Structured Text for calculations.',
    'Application Matching Guide', s.svg())

s = S(590, 'Mixed language PLC project with SFC main program calling LD, FBD and ST units')
s.head('Mixing PLC Languages in One Project', A2)
rect(s, 30, 60, 300, 470, L, A, 2.5, 14)
s.t(180, 92, 'Main program in SFC', 19, A2, 'bold')
steps = ['Charge', 'Heat', 'React', 'Cool', 'Discharge']
for i, st in enumerate(steps):
    y = 115 + i * 80
    rect(s, 105, y, 150, 46, '#ffffff', A2, 2.5, 4)
    s.t(180, y + 30, f'Step {i+1} {st}', 17, A2, 'bold')
    if i < 4:
        s.ln(180, y + 46, 180, y + 80, A2, 2.5); s.ln(160, y + 63, 200, y + 63, A2, 4)
units = [(110, 'Ladder Diagram', 'Discrete I/O logic', 'subroutines'), (250, 'Function Block', 'Continuous control', 'loops'),
         (390, 'Structured Text', 'Complex alarm', 'calculations')]
for y, n, a, b in units:
    rect(s, 420, y, 350, 110, '#ffffff', A, 2.5, 12)
    s.t(595, y + 36, n, 19, A, 'bold'); s.t(595, y + 66, a, 17); s.t(595, y + 90, b, 17)
s.ar(255, 138, 418, 158); s.ar(255, 218, 418, 300); s.ar(255, 298, 418, 440)
s.t(400, 568, 'Do not mix languages inside one rung or block', 17, '#b91c1c', 'bold')
fig(slug, 'plc-programming-language-mixed-project-infographic',
    'mixed PLC project with SFC batch steps calling ladder, function block and structured text',
    CAP + 'of a batch project using one PLC programming language per unit: SFC sequences the batch and calls ladder logic, control loop blocks and Structured Text calculations.',
    'Mixing Languages in One Project', s.svg())

# ================= 9. HMI screen design =================
slug = 'scada-hmi-screen-design-isa-101-best-practices'
A, A2, L = '#475569', '#1e293b', '#f1f5f9'
s = S(560, 'ISA 101 four level HMI display hierarchy from plant overview to equipment detail')
s.head('ISA 101 Four Level Display Hierarchy', A2)
lv = [('Level 1', 'Plant Overview', 'KPIs and abnormal conditions only'), ('Level 2', 'Unit Overview', 'Main flows, key variables, alarms'),
      ('Level 3', 'Unit Detail', 'Loops, faceplates, valve positions'), ('Level 4', 'Equipment Detail', 'Interlocks, set points, diagnosis')]
for i, (a, b, c) in enumerate(lv):
    w = 300 + i * 100; x = 400 - w / 2; y = 66 + i * 110
    rect(s, x, y, w, 90, ['#e2e8f0', '#cbd5e1', '#f1f5f9', '#ffffff'][i], A2, 2.5, 10)
    s.t(400, y + 32, f'{a}: {b}', 20, A2, 'bold'); s.t(400, y + 64, c, 17, '#1a2b4a')
s.t(755, 100, 'Scan', 17, GREY, 'bold')
s.t(755, 470, 'Diagnose', 17, GREY, 'bold')
s.ar(755, 112, 755, 446, GREY, 2.5)
s.t(400, 530, 'Progressive disclosure: more detail only when the operator asks', 17, A2, 'bold')
fig(slug, 'hmi-screen-design-isa-101-four-level-hierarchy-diagram',
    'HMI screen design ISA 101 four level display hierarchy from plant overview to equipment detail',
    CAP + 'of the ISA 101 four level display hierarchy: plant overview, unit overview, unit detail and equipment detail, adding detail only when needed.',
    '7 Essential HMI Screen Design Principles from ISA 101', s.svg())

s = S(580, 'Flowchart for converting a legacy HMI to ISA 101 screen design')
s.head('Converting a Legacy HMI to ISA 101', A2)
steps = [['1 Lock a global', 'template: header,', 'footer, navigation'], ['2 Remove animated', 'fills and', 'decoration'],
         ['3 Normal equipment', 'to medium grey,', 'pipes dark grey'], ['4 Run one week', 'with the', 'operator shift']]
for i, st in enumerate(steps):
    col, row = i % 2, i // 2
    x, y = 60 + col * 370, 60 + row * 140
    s.box(x, y, 310, 110, st, L, A, size=17)
s.ar(370, 115, 428, 115); s.pl([(585, 170), (585, 185), (215, 185), (215, 198)])
s.ar(370, 255, 428, 255)
s.pl([(585, 310), (585, 330), (400, 330), (400, 340)])
s.dia(400, 395, 340, 110, ['Operators adapted', 'to grey screens?'], '#fff7e6', A2)
s.pl([(570, 395), (690, 395), (690, 312)], '#b91c1c', 2.5, True, '6 4'); s.t(640, 385, 'Not yet', 17, '#b91c1c', 'bold')
s.ar(400, 450, 400, 476); s.t(415, 470, 'Yes', 18, A2, 'bold', 'start')
s.box(130, 478, 540, 80, ['5 Add alarm colour states: colour only', 'for abnormal conditions'], A, A2, '#ffffff', size=18)
fig(slug, 'hmi-screen-design-legacy-to-isa-101-flowchart',
    'flowchart for converting legacy HMI screen design to ISA 101 grey screens step by step',
    CAP + 'of an incremental ISA 101 conversion: lock a global template, remove decoration, turn normal equipment grey, run with operators, then add alarm colours.',
    'Legacy HMI vs ISA 101 HMI Screen Design: Key Differences', s.svg())

s = S(560, 'ISA 101 HMI key numbers and colour meanings')
s.head('ISA 101 HMI Screen Design Key Numbers', A2)
kn = [('90%', 'of the screen in grey'), ('1.0 s', 'max screen refresh'), ('0.5 s', 'alarm data, faceplates'), ('150', 'max alarms per hour')]
for i, (v, t) in enumerate(kn):
    x = 30 + i * 188
    rect(s, x, 60, 176, 150, L, A, 2.5, 14)
    s.t(x + 88, 125, v, 34, A2, 'bold'); s.t(x + 88, 170, t.split(' ', 1)[0] if False else '', 17)
    words = t.split(' '); half = len(words) // 2
    s.t(x + 88, 165, ' '.join(words[:half + (len(words) % 2)]), 17); s.t(x + 88, 189, ' '.join(words[half + (len(words) % 2):]), 17)
s.t(400, 250, 'Colour only when something needs attention', 20, A2, 'bold')
cols = [('#9ca3af', 'Grey', 'normal'), ('#eab308', 'Yellow', 'advisory'), ('#dc2626', 'Red', 'active alarm'), ('#2563eb', 'Blue', 'action needed'), ('#06b6d4', 'Cyan', 'suppressed')]
for i, (c, n, m) in enumerate(cols):
    x = 30 + i * 150
    rect(s, x, 272, 140, 60, c, A2, 2, 8)
    s.t(x + 70, 309, n, 19, '#ffffff' if n not in ('Yellow', 'Cyan', 'Grey') else '#1a2b4a', 'bold')
    s.t(x + 70, 360, m, 17)
s.box(60, 400, 680, 130, ['Alarm rate per operator per hour', 'Below 150 acceptable, 150 to 300 high', 'Above 300 likely unmanageable'], '#ffffff', A2, size=18)
fig(slug, 'hmi-screen-design-isa-101-key-numbers-infographic',
    'ISA 101 HMI key numbers: 90 percent grey, 1 second refresh, alarm rate and colours',
    CAP + 'of ISA 101 targets from the article: 90 percent grey screens, 1 s refresh, 0.5 s alarm data, under 150 alarms per hour and colour meanings.',
    'Why ISA 101 HMI Screen Design Matters', s.svg())

# ================= 10. Static vs differential =================
slug = 'static-pressure-vs-differential-pressure'
A, A2, L = '#a16207', '#713f12', '#fefce8'
FK = 'static-pressure-vs-differential-pressure'
s = S(540, 'Static pressure gauge with one port and DP transmitter with two ports across a filter')
s.head('One Tapping Point vs Two Tapping Points', A2)
s.raw('<rect x="20" y="300" width="760" height="50" fill="#dbeafe" stroke="#1e3a8a" stroke-width="2.5"/>')
s.ar(40, 325, 110, 325, '#1e3a8a', 3); s.t(130, 380, 'Flow', 17, '#1e3a8a', 'bold')
rect(s, 430, 290, 70, 70, '#e5e7eb', '#374151', 2.5, 4)
for k in range(5): s.ln(440 + k * 13, 296, 440 + k * 13, 354, '#6b7280', 2)
s.t(465, 390, 'Filter', 17, '#374151', 'bold')
# static gauge
s.ln(200, 300, 200, 230, '#111827', 3)
circ(s, 200, 190, 40, '#ffffff', '#111827', 3)
s.raw('<line x1="200" y1="190" x2="222" y2="165" stroke="#dc2626" stroke-width="3"/>')
s.t(200, 128, 'Static pressure gauge', 18, A2, 'bold'); s.t(200, 254, '', 17)
s.t(200, 440, 'One port: 6 bar here', 17, A2, 'bold')
# DP transmitter
rect(s, 520, 90, 150, 80, L, A, 2.5, 10)
s.t(595, 124, 'DP', 20, A2, 'bold'); s.t(595, 150, 'transmitter', 17, A2)
s.pl([(390, 300), (390, 230), (545, 230), (545, 172)], '#dc2626', 3, False)
s.pl([(560, 300), (560, 260), (645, 260), (645, 172)], '#2563eb', 3, False)
s.t(380, 222, 'H: 6 bar', 17, '#b91c1c', 'bold', 'end')
s.t(660, 276, 'L: 4 bar', 17, '#1d4ed8', 'bold', 'start')
s.box(500, 420, 270, 60, ['ΔP = 6 − 4 = 2 bar'], A, A2, '#ffffff', size=19)
s.t(400, 515, 'Rising ΔP across the filter shows clogging', 17, A2, 'bold')
fig(slug, FK + '-tapping-points-diagram',
    'static pressure vs differential pressure diagram with gauge and DP transmitter across a filter',
    CAP + 'comparing one port static pressure measurement with a DP transmitter across a filter: 6 bar inlet and 4 bar outlet give 2 bar differential pressure.',
    'What Is Differential Pressure?', s.svg())

s = S(540, 'Decision flowchart for choosing static or differential pressure measurement')
s.head('Static or Differential? Decision Rule', A2)
s.box(250, 56, 300, 60, ['What do you need to know?'], A, A2, '#ffffff', size=18)
s.ar(400, 116, 400, 140)
s.dia(400, 200, 360, 110, ['Pressure at one', 'point only?'], '#fff7e6', A2)
s.pl([(220, 200), (130, 200), (130, 250)]); s.t(175, 190, 'Yes', 18, A, 'bold')
s.pl([(580, 200), (670, 200), (670, 250)]); s.t(625, 190, 'No', 18, A2, 'bold')
s.box(20, 252, 240, 110, ['Static pressure', 'one tapping point', 'safety, monitoring'], L, A, size=17)
s.box(540, 252, 240, 110, ['Differential pressure', 'two tapping points', 'flow, level, filters'], L, A, size=17)
s.ar(140, 362, 140, 392); s.ar(660, 362, 660, 392)
s.box(20, 394, 240, 110, ['Gauge, pressure', 'transmitter or', 'pressure switch'], '#ffffff', A2, size=17, bold_first=False)
s.box(540, 394, 240, 110, ['DP transmitter for', 'flow, level, filter', 'or blockage'], '#ffffff', A2, size=17, bold_first=False)
s.t(400, 450, 'Wrong transmitter', 17, '#b91c1c', 'bold'); s.t(400, 474, 'type gives wrong', 17, '#b91c1c', 'bold'); s.t(400, 498, 'measurement', 17, '#b91c1c', 'bold')
fig(slug, FK + '-selection-flowchart',
    'decision flowchart for static pressure vs differential pressure measurement and instrument choice',
    CAP + 'of the decision rule: pressure at one point needs a static gauge or transmitter, while pressure loss, flow, level or blockage needs a DP transmitter.',
    'How to Decide: Static or Differential?', s.svg())

s = S(560, 'Static and differential pressure formulas for liquid head, filter, flow and level')
s.head('Static and Differential Pressure Formulas', A2)
cards = [('Static head', 'P = ρ × g × h', 'Taller column, higher', 'bottom pressure'),
         ('Differential', 'ΔP = P1 − P2', 'Filter: 6 − 4', '= 2 bar'),
         ('DP flow', 'Flow = k × √ΔP', 'ΔP 4 times higher', 'gives flow 2 times'),
         ('DP level', 'ΔP = ρ × g × h', 'Bottom minus top', 'of pressurised tank')]
for i, (h, f, a, b) in enumerate(cards):
    x = 30 + (i % 2) * 380; y = 60 + (i // 2) * 230
    rect(s, x, y, 360, 210, L if i in (0, 3) else '#ffffff', A, 2.5, 14)
    s.t(x + 180, y + 38, h, 20, A2, 'bold')
    s.box(x + 30, y + 58, 300, 56, [f], A, A2, '#ffffff', size=20)
    s.t(x + 180, y + 150, a, 18); s.t(x + 180, y + 178, b, 18)
s.t(400, 535, 'ρ = liquid density, g = gravity, h = liquid height', 17, GREY)
fig(slug, FK + '-formulas-infographic',
    'formula card for static pressure vs differential pressure with head, filter, flow and level',
    CAP + 'of the formulas from the article: P = ρgh for static head, ΔP = P1 minus P2 across a filter, flow rising with √ΔP and DP level.',
    'Flow Measurement Using Differential Pressure (With Formula)', s.svg())

if __name__ == '__main__': main()
