import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'

def vcoil(s, x, y0, n, step, c='#1a2b4a'):
    d = f'M{x} {y0} ' + ' '.join(f'a{step/2} {step/2} 0 0 1 0 {step}' for _ in range(n))
    s.raw(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="2.5"/>')

def hcoil(s, x0, y, n, step, c='#1a2b4a'):
    d = f'M{x0} {y} ' + ' '.join(f'a{step/2} {step/2} 0 0 1 {step} 0' for _ in range(n))
    s.raw(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="2.5"/>')

def dot(s, x, y, c='#1a2b4a', r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')

# ================= 1. APFC panel =================
slug = 'apfc-panel-working-sizing'
A, A2, L = '#0f766e', '#134e4a', '#f0fdfa'

s = S(580, 'APFC panel single line diagram with CT, relay and capacitor steps')
s.head('APFC Panel Single Line Diagram', A2)
s.box(40, 60, 160, 60, ['Supply', '415 V incomer'], L, A, size=17)
s.ln(120, 120, 120, 470)
s.raw('<circle cx="120" cy="170" r="14" fill="none" stroke="#1a2b4a" stroke-width="2.5"/>')
s.t(96, 176, 'CT', 18, A2, 'bold', 'end')
s.box(40, 470, 160, 60, ['Plant loads', 'motors'], L, A, size=17)
s.box(520, 60, 250, 80, ['APFC relay', 'reads PF, switches steps'], A, A2, '#ffffff', size=17)
s.pl([(134, 170), (645, 170), (645, 143)], A, 2, True, '6 4')
s.t(380, 162, 'CT current signal', 17, A, 'bold')
s.ln(120, 230, 720, 230, '#1a2b4a', 3.5); dot(s, 120, 230)
s.t(420, 222, 'capacitor bus', 17, GREY)
xs = [280, 420, 560, 700]; kv = ['25', '25', '50', '50']
s.pl([(770, 100), (785, 100), (785, 316), (280, 316)], A, 2, False, '6 4')
for i, x in enumerate(xs):
    dot(s, x, 230)
    s.ln(x, 230, x, 250)
    s.raw(f'<rect x="{x-8}" y="250" width="16" height="32" fill="#ffffff" stroke="#1a2b4a" stroke-width="2.5"/>'); s.ln(x, 250, x, 282, '#1a2b4a', 1.5)
    s.ln(x, 282, x, 300); s.ln(x, 332, x - 14, 302, '#1a2b4a', 3); dot(s, x, 300, '#1a2b4a', 3.5)
    s.ln(x, 332, x, 350); vcoil(s, x, 350, 4, 10, A2); s.ln(x, 390, x, 410)
    s.ln(x - 16, 410, x + 16, 410, '#1a2b4a', 4); s.ln(x - 16, 422, x + 16, 422, '#1a2b4a', 4)
    s.ln(x, 422, x, 455)
    s.pl([(x, 400), (x + 30, 400), (x + 30, 432), (x, 432)], '#1a2b4a', 2, False)
    s.raw(f'<rect x="{x+24}" y="404" width="12" height="24" fill="#ffffff" stroke="#1a2b4a" stroke-width="2"/>')
    s.t(x + 10, 482, f'{kv[i]} kVAR', 17, A2, 'bold')
s.ln(280, 455, 700, 455, '#1a2b4a', 2.5)
for lab, y in [('HRC fuse', 272), ('Contactor', 322), ('Reactor 7%', 376), ('Capacitor', 420)]:
    s.t(254, y, lab, 17, '#1a2b4a', 'normal', 'end')
s.t(490, 515, 'Steps in 1:1:2:2 ratio, discharge resistor across each capacitor', 17, GREY)
s.t(400, 560, 'CT is upstream of the capacitor tap off: it sees load plus capacitor current', 17, A2, 'bold')
fig(slug, 'apfc-panel-single-line-diagram',
    'APFC panel single line diagram with CT, relay, fuses, contactors, reactors and capacitors',
    'Diagram by Instrumentation Blog of an APFC panel: the incomer CT feeds the relay, which switches fused, detuned capacitor steps on the capacitor bus.',
    '7 Essential APFC Panel Parts', s.svg())

s = S(590, 'Flowchart of how an APFC relay measures power factor and switches capacitor steps')
s.head('How the APFC Relay Switches Steps', A2)
s.pl([(660, 95), (660, 75), (140, 75), (140, 98)], A2)
s.t(400, 66, 'No: hold steps, time delay', 17, A2, 'bold')
s.box(30, 100, 220, 90, ['1 Measure', 'V and CT current'], L, A, size=17)
s.box(290, 100, 220, 90, ['2 Calculate', 'kVAR for target PF'], L, A, size=17)
s.ar(250, 145, 288, 145); s.ar(510, 145, 543, 145)
s.dia(660, 145, 230, 100, ['Change', 'needed?'], '#ffffff', A2, size=17)
s.ar(660, 195, 660, 238); s.t(676, 224, 'Yes', 17, A2, 'bold', 'start')
s.box(550, 240, 220, 85, ['3 Choose step', 'best capacitor combo'], L, A, size=17)
s.ar(660, 325, 660, 348)
s.dia(660, 400, 230, 100, ['Step', 'discharged?'], '#ffffff', A2, size=17)
s.ar(545, 400, 512, 400); s.t(528, 388, 'Yes', 17, A2, 'bold')
s.box(290, 355, 220, 90, ['4 Switch', 'by contactor', 'or thyristor'], A, A2, '#ffffff', size=17)
s.ar(290, 400, 252, 400)
s.box(30, 355, 220, 90, ['5 Rotate', 'share equal steps'], L, A, size=17)
s.ar(140, 355, 140, 192)
s.ar(660, 450, 660, 478); s.t(676, 470, 'No', 17, A2, 'bold', 'start')
s.box(550, 480, 220, 70, ['Wait for discharge', 'to 50 V or less'], '#ffffff', A, size=17)
s.pl([(770, 515), (790, 515), (790, 400), (777, 400)], A2)
s.t(270, 520, 'IEC 60831: discharge to 50 V', 17, GREY)
s.t(270, 545, 'or less in about one minute', 17, GREY)
fig(slug, 'apfc-panel-step-switching-flowchart',
    'flowchart of APFC relay steps: measure, calculate kVAR, choose step, switch and rotate',
    'Diagram by Instrumentation Blog of the APFC controller cycle, including the time delay that stops hunting and the discharge wait before a step reconnects.',
    'How the Controller Switches Steps', s.svg())

s = S(580, 'APFC panel kVAR sizing worked example with power triangle and step plan')
s.head('APFC Panel Sizing: Worked Example', A2)
s.raw(f'<rect x="30" y="52" width="740" height="46" rx="10" fill="{A}"/>')
s.t(400, 83, 'kVAR = kW × (tan φ1 minus tan φ2)', 22, '#ffffff', 'bold')
# power triangle
bx0, by0, bx1 = 50, 440, 310
s.ln(bx0, by0, bx1, by0, '#1a2b4a', 3); s.ln(bx1, by0, bx1, 211, '#1a2b4a', 3)
s.ln(bx0, by0, bx1, 211, '#b45309', 3); s.ln(bx0, by0, bx1, 354.5, A, 3)
s.ln(bx1, 211, bx1, 354.5, RED, 7)
s.t(150, 300, 'PF 0.75', 18, '#b45309', 'bold', 'end')
s.t(232, 408, 'PF 0.95', 18, A2, 'bold')
s.t(180, 468, 'P = 500 kW', 18, '#1a2b4a', 'bold')
s.t(322, 278, 'Qc', 18, RED, 'bold', 'start'); s.t(322, 302, '276.6 kVAR', 18, RED, 'bold', 'start')
s.t(322, 400, 'remaining', 17, GREY, 'normal', 'start'); s.t(322, 422, 'kVAR', 17, GREY, 'normal', 'start')
# card
s.raw(f'<rect x="480" y="120" width="290" height="340" rx="12" fill="{L}" stroke="{A}" stroke-width="2"/>')
lines = [('tan φ1 = 0.882 (PF 0.75)', 0), ('tan φ2 = 0.329 (PF 0.95)', 0), ('0.882 minus 0.329 = 0.553', 0),
         ('kVAR = 500 × 0.553', 0), ('= 276.6 kVAR', 1), ('Choose about 300 kVAR', 1)]
for i, (tx, b) in enumerate(lines):
    s.t(625, 165 + i * 52, tx, 18, RED if (b and i == 4) else ('#1a2b4a' if not b else A2), 'bold' if b else 'normal')
# steps
s.t(400, 500, 'Step plan: 25 + 25 + 50 + 50 + 75 + 75 = 300 kVAR', 18, A2, 'bold')
x = 70
for k in [25, 25, 50, 50, 75, 75]:
    w = k * 2.2
    s.raw(f'<rect x="{x}" y="515" width="{w-4}" height="44" rx="6" fill="{A if k != 50 else "#14b8a6"}"/>')
    s.t(x + (w - 4) / 2, 543, str(k), 18, '#ffffff', 'bold'); x += w
fig(slug, 'apfc-panel-kvar-sizing-infographic',
    'APFC panel sizing example: 500 kW from 0.75 to 0.95 PF needs 276.6 kVAR',
    'Diagram by Instrumentation Blog of APFC panel sizing: power triangle, tan φ values, 276.6 kVAR result and a 300 kVAR six step capacitor plan.',
    'APFC Panel Sizing Formula', s.svg())

# ================= 2. Cable derating factors =================
slug = 'cable-derating-factors'
A, A2, L = '#c2410c', '#7c2d12', '#fff7ed'

s = S(560, 'Cable derating conditions for a cable tray in air and a buried cable')
s.head('Where Cable Derating Factors Apply', A2)
for x0, ttl in [(30, 'Cable on tray in air'), (410, 'Buried cable')]:
    s.raw(f'<rect x="{x0}" y="60" width="360" height="380" rx="12" fill="{L}" stroke="{A}" stroke-width="2"/>')
    s.t(x0 + 180, 92, ttl, 20, A2, 'bold')
s.t(210, 140, 'Air 40 °C: Ca = 0.91', 18, RED, 'bold')
s.t(210, 165, 'reference 30 °C', 17, GREY)
for gx in [130, 210, 290]:
    for k in range(3):
        xx = gx - 18 + k * 18
        s.raw(f'<path d="M{xx} 270 q6 -10 0 -20 t0 -20" fill="none" stroke="{RED}" stroke-width="2.5"/>')
s.pl([(80, 300), (80, 342), (340, 342), (340, 300)], '#1a2b4a', 4, False)
cols = ['#7c2d12', '#c2410c', '#f59e0b']
for gi, gx in enumerate([130, 210, 290]):
    for (dx, dy) in [(-15, 325), (15, 325), (0, 299)]:
        s.raw(f'<circle cx="{gx+dx}" cy="{dy}" r="14" fill="{cols[gi]}" stroke="#1a2b4a" stroke-width="1.5"/>')
s.t(210, 380, '3 circuits bunched: Cg = 0.70', 18, A2, 'bold')
s.t(210, 410, 'circuits heat each other', 17, GREY)
# buried
s.raw('<rect x="420" y="160" width="340" height="270" fill="#f5e6d3"/>')
s.ln(420, 160, 760, 160, '#78350f', 3)
s.t(690, 148, 'Ground surface', 17, GREY)
s.raw('<circle cx="600" cy="320" r="20" fill="#1f2937"/><circle cx="600" cy="320" r="9" fill="#f59e0b"/>')
s.ar(470, 300, 470, 164); s.ar(470, 300, 470, 316)
s.ln(455, 320, 485, 320, '#1a2b4a', 1.5)
s.t(482, 245, 'Depth', 18, '#1a2b4a', 'bold', 'start')
s.ar(600, 296, 600, 168, RED, 2.5, '6 4'); s.ar(620, 305, 700, 172, RED, 2.5, '6 4')
s.t(612, 240, 'Heat', 18, RED, 'bold', 'start')
s.t(590, 378, 'Soil resistivity ref 2.5 K.m/W', 17, A2, 'bold')
s.t(590, 412, 'Ground temperature ref 20 °C', 17, A2, 'bold')
s.box(30, 460, 360, 70, ['Tray in air', 'Ca × Cg'], '#ffffff', A, size=18)
s.box(410, 460, 360, 70, ['Buried in soil', 'ground temp, Cs, Cd, Cg'], '#ffffff', A, size=18)
fig(slug, 'cable-derating-factors-tray-vs-buried-diagram',
    'cable derating factors for a hot cable tray with bunched circuits and a buried cable',
    'Diagram by Instrumentation Blog showing which derating factors apply on a tray in air (ambient and grouping) and for a buried cable (ground temperature, soil, depth).',
    '5 Crucial Cable Derating Factors to Check', s.svg())

s = S(640, 'Flowchart for applying cable derating factors on a project')
s.head('Applying Cable Derating on a Project', A2)
steps = [['1 Fix installation method', 'tray, conduit or buried'], ['2 List route conditions', 'pick the hottest section'],
         ['3 Read factors', 'Ca, Cg, Cs, Cd from tables'], ['4 Multiply', 'Iz = It × Ca × Cg × Cs × Cd']]
for i, st in enumerate(steps):
    y = 65 + i * 110
    s.box(30, y, 340, 80, st, A if i == 3 else L, A2 if i == 3 else A, '#ffffff' if i == 3 else '#1a2b4a', size=17)
    if i < 3: s.ar(200, y + 80, 200, y + 108)
s.ar(370, 435, 458, 435)
s.dia(590, 435, 260, 110, ['Iz above', 'design current?'], '#ffffff', A2, size=17)
s.ar(590, 380, 590, 322); s.t(605, 362, 'Yes', 17, A2, 'bold', 'start')
s.box(430, 230, 320, 90, ['5 Check voltage drop', 'and short circuit withstand'], L, A, size=17)
s.ar(590, 230, 590, 182)
s.box(430, 90, 320, 90, ['Final size', 'largest of all checks', 'record in cable schedule'], A, A2, '#ffffff', size=17)
s.ar(590, 490, 590, 523); s.t(605, 512, 'No', 17, A2, 'bold', 'start')
s.box(430, 525, 320, 70, ['Larger size or', 'spread circuits apart'], '#ffffff', A, size=17)
s.pl([(430, 560), (200, 560), (200, 477)], A2)
s.t(315, 585, 'repeat the check', 17, GREY)
s.t(400, 625, 'Example: 150 A × 0.91 × 0.70 = 95.6 A, too small for a 110 A load', 17, A2, 'bold')
fig(slug, 'cable-derating-factors-sizing-steps-flowchart',
    'flowchart for applying cable derating factors from installation method to final cable size',
    'Diagram by Instrumentation Blog of the derating procedure: fix the method, pick the worst route section, multiply factors and compare Iz with design current.',
    'How to Apply Cable Derating Factors on a Project', s.svg())

s = S(580, 'Cable derating worked example bar chart with IEC ambient and grouping factors')
s.head('Cable Derating Worked Example', A2)
s.raw(f'<rect x="30" y="52" width="740" height="44" rx="10" fill="{A}"/>')
s.t(400, 82, 'Iz = It × Ca × Cg × Cs × Cd', 22, '#ffffff', 'bold')
bars = [('Tabulated It', 150, '150 A'), ('× Ca 0.91, 40 °C', 136.5, '136.5 A'), ('× Cg 0.70, 3 circuits', 95.55, '95.6 A')]
s.ln(235 + 330, 110, 235 + 330, 330, RED, 2.5, '7 5')
for i, (lab, v, txt) in enumerate(bars):
    y = 120 + i * 66
    s.t(225, y + 30, lab, 17, '#1a2b4a', 'bold', 'end')
    s.raw(f'<rect x="235" y="{y}" width="{v*3}" height="46" rx="6" fill="{[ "#fdba74", "#f97316", A][i]}"/>')
    s.t(235 + v * 3 - 10, y + 30, txt, 18, '#ffffff' if i else '#1a2b4a', 'bold', 'end')
s.t(565, 352, 'Load 110 A: choose a bigger size', 17, RED, 'bold')
for x0, ttl, hdr, rows in [(30, 'Ambient air factor Ca', ('Air', 'XLPE', 'PVC'), [('30 °C', '1.00', '1.00'), ('40 °C', '0.91', '0.87'), ('50 °C', '0.82', '0.71')]),
                           (410, 'Grouping factor Cg', ('Bunched', 'Factor', ''), [('2 circuits', '0.80', ''), ('3 circuits', '0.70', ''), ('6 circuits', '0.57', '')])]:
    s.raw(f'<rect x="{x0}" y="375" width="360" height="170" rx="10" fill="{L}" stroke="{A}" stroke-width="2"/>')
    s.t(x0 + 180, 402, ttl, 18, A2, 'bold')
    for j, r in enumerate([hdr] + rows):
        yy = 432 + j * 32
        s.t(x0 + 80, yy, r[0], 17, A2 if j == 0 else '#1a2b4a', 'bold' if j == 0 else 'normal')
        s.t(x0 + 210, yy, r[1], 17, A2 if j == 0 else '#1a2b4a', 'bold')
        if r[2]: s.t(x0 + 300, yy, r[2], 17, A2 if j == 0 else '#1a2b4a', 'bold')
s.t(400, 570, 'Typical values from IEC 60364 5 52 tables B.52.14 and B.52.17', 17, GREY)
fig(slug, 'cable-derating-factors-worked-example-infographic',
    'cable derating factors example: 150 A XLPE cable derated to 95.6 A at 40 °C',
    'Diagram by Instrumentation Blog of the worked example: a 150 A cable falls to 136.5 A for 40 °C air and 95.6 A with three bunched circuits.',
    'Cable Derating Formula With a Worked Example', s.svg())

# ================= 3. Ferranti effect =================
slug = 'ferranti-effect-transmission-line'
A, A2, L = '#1d4ed8', '#1e3a8a', '#eff6ff'

s = S(570, 'Ferranti effect line model with series inductance, shunt capacitance and phasor diagram')
s.head('Ferranti Effect: Line Model and Phasors', A2)
s.raw('<circle cx="70" cy="200" r="26" fill="#ffffff" stroke="#1a2b4a" stroke-width="2.5"/>')
s.raw('<path d="M54 200 q8 -14 16 0 t16 0" fill="none" stroke="#1a2b4a" stroke-width="2.5"/>')
s.t(70, 252, 'Vs', 18, A2, 'bold')
s.pl([(70, 174), (70, 140), (150, 140)], arrow=False); s.pl([(70, 226), (70, 230)], arrow=False)
s.ln(70, 226, 70, 270); s.ln(70, 270, 640, 270, '#1a2b4a', 2.5)
for x in [150, 330, 510]:
    hcoil(s, x, 140, 4, 15, A2)
for a_, b_ in [(210, 330), (390, 510), (570, 670)]: s.ln(a_, 140, b_, 140)
for x in [270, 450, 630]:
    dot(s, x, 140); s.ln(x, 140, x, 199); s.ln(x - 16, 199, x + 16, 199, '#1a2b4a', 4); s.ln(x - 16, 211, x + 16, 211, '#1a2b4a', 4); s.ln(x, 211, x, 270); dot(s, x, 270)
    s.ar(x + 26, 160, x + 26, 236, RED, 2.5)
s.t(310, 202, 'Ic', 18, RED, 'bold', 'start')
s.ar(220, 122, 300, 122, RED, 2.5); s.t(260, 112, 'Ic', 18, RED, 'bold')
s.ln(670, 140, 704, 120, '#1a2b4a', 3); dot(s, 670, 140, '#1a2b4a', 4)
s.ln(712, 140, 740, 140); s.raw('<circle cx="745" cy="140" r="6" fill="#ffffff" stroke="#1a2b4a" stroke-width="2.5"/>')
s.t(745, 176, 'Vr', 18, A2, 'bold')
s.t(700, 102, 'open', 17, GREY)
s.t(400, 300, 'Series L = 1 mH per km, shunt C = 0.011 µF per km', 17, '#1a2b4a', 'bold')
s.t(400, 325, 'Leading charging current Ic flows through L even at no load', 17, GREY)
# phasors
s.ar(100, 450, 520, 450, A2, 3.5); s.t(530, 456, 'Vr', 20, A2, 'bold', 'start')
s.ar(100, 500, 470, 500, '#6b7280', 3.5); s.t(88, 507, 'Vs', 20, '#6b7280', 'bold', 'end'); s.t(100, 352, 'Phasor diagram at no load', 17, A2, 'bold', 'start')
s.ar(100, 450, 100, 372, RED, 3); s.t(114, 386, 'Ic', 18, RED, 'bold', 'start'); s.t(114, 410, '90° lead', 17, RED, 'normal', 'start')
s.ln(470, 472, 470, 540, '#9ca3af', 1.5, '4 4'); s.ln(520, 462, 520, 540, '#9ca3af', 1.5, '4 4')
s.ar(472, 535, 518, 535, RED, 2.5); s.t(370, 541, 'Ic × XL adds', 17, RED, 'bold')
s.box(590, 370, 180, 160, ['Phasors', 'Vr = Vs + Ic XL', 'so Vr above Vs', 'not to scale'], L, A, size=17)
fig(slug, 'ferranti-effect-line-model-phasor-diagram',
    'Ferranti effect diagram of a lightly loaded line with charging current and voltage phasors',
    'Diagram by Instrumentation Blog of the Ferranti effect: shunt capacitance draws leading current through series inductance, so the open end voltage Vr exceeds Vs.',
    'What Is the Ferranti Effect?', s.svg())

s = S(600, 'Flowchart of conditions that cause the Ferranti effect and how operators respond')
s.head('When the Ferranti Effect Appears', A2)
for x, ln_ in [(30, ['Light load', 'at night']), (285, ['Far end breaker', 'still open']), (540, ['Long cable', 'high C per km'])]:
    s.box(x, 65, 230, 90, ln_, L, A, size=18)
s.ar(145, 155, 250, 213); s.ar(400, 155, 400, 213); s.ar(655, 155, 550, 213)
s.box(200, 215, 400, 80, ['Charging current dominates', 'leading current exceeds load current'], A, A2, '#ffffff', size=17)
s.ar(400, 295, 400, 328)
s.box(200, 330, 400, 80, ['Receiving end voltage rises', 'Vr above Vs'], L, A, size=18)
s.ar(400, 410, 400, 433)
s.dia(400, 490, 260, 110, ['Voltage above', 'limit?'], '#ffffff', A2, size=17)
s.ar(530, 490, 573, 490); s.t(552, 476, 'Yes', 17, A2, 'bold')
s.box(575, 445, 195, 90, ['Compensate', 'shunt reactors,', 'SVC or STATCOM'], A, A2, '#ffffff', size=17)
s.ar(270, 490, 227, 490); s.t(248, 476, 'No', 17, A2, 'bold')
s.box(30, 445, 195, 90, ['Normal', 'operation'], L, A, size=18)
s.t(400, 580, 'Also: close both ends quickly when energizing, lower transformer taps', 17, GREY)
fig(slug, 'ferranti-effect-causes-flowchart',
    'flowchart of light load, open far end and long cable causing receiving end voltage rise',
    'Diagram by Instrumentation Blog of when the Ferranti effect appears and how operators respond with shunt reactors, SVCs, switching sequence and tap changes.',
    'When the Ferranti Effect Appears', s.svg())

s = S(580, 'Ferranti effect voltage rise formula worked example and Vr over Vs versus line length graph')
s.head('Ferranti Effect Voltage Rise Formula', A2)
s.raw(f'<rect x="30" y="60" width="350" height="450" rx="12" fill="{L}" stroke="{A}" stroke-width="2"/>')
s.raw(f'<rect x="30" y="60" width="350" height="94" rx="12" fill="{A}"/>')
s.t(205, 98, 'Vr ÷ Vs = 1 ÷ cos(β × ℓ)', 20, '#ffffff', 'bold'); s.t(205, 132, 'β = ω × √(L × C)', 20, '#ffffff', 'bold')
ex = ['Example, 50 Hz overhead line', 'L = 1 mH per km', 'C = 0.011 µF per km', 'ℓ = 300 km', 'β = 0.00104 rad per km',
      'β × ℓ = 0.3125 rad', 'cos(0.3125) = 0.9516']
for i, tx in enumerate(ex): s.t(205, 190 + i * 38, tx, 18, A2 if i == 0 else '#1a2b4a', 'bold' if i == 0 else 'normal')
s.t(205, 478, 'Vr ≈ 1.051 × Vs, 5 % rise', 20, RED, 'bold')
# graph
X0, X1, Y0, Y1 = 450, 760, 440, 120
fx = lambda km: X0 + km / 800 * (X1 - X0); fy = lambda r: Y0 - (r - 1) / 0.5 * (Y0 - Y1)
s.raw(f'<rect x="{fx(600):.1f}" y="{Y1}" width="{fx(700)-fx(600):.1f}" height="{Y0-Y1}" fill="#fde68a" opacity="0.7"/>')
for r in [1.0, 1.1, 1.2, 1.3, 1.4, 1.5]:
    y = fy(r); s.ln(X0, y, X1, y, '#e5e7eb', 1); s.t(X0 - 8, y + 6, f'{r:.1f}', 17, GREY, 'normal', 'end')
for km in [0, 200, 400, 600, 800]: s.t(fx(km), Y0 + 24, str(km), 17, GREY)
s.ln(X0, Y0, X1, Y0, '#1a2b4a', 2); s.ln(X0, Y0, X0, Y1, '#1a2b4a', 2)
beta = 314 * math.sqrt(1e-3 * 1.1e-8)
pts = ' '.join(f'{fx(k):.1f},{fy(1/math.cos(beta*k)):.1f}' for k in range(0, 801, 10))
s.raw(f'<polyline points="{pts}" fill="none" stroke="{A}" stroke-width="3.5"/>')
dot(s, round(fx(300), 1), round(fy(1/math.cos(beta*300)), 1), RED, 6)
s.t(fx(300) + 10, 428, '300 km: 1.051', 17, RED, 'bold', 'start')
s.t(X0, 100, 'Vr ÷ Vs', 18, A2, 'bold', 'start')
s.t(605, 492, 'Line length, km', 18, A2, 'bold')
s.t(400, 545, 'Shaded band: uncompensated line limit about 600 to 700 km at 50 Hz', 17, GREY)
s.t(400, 570, 'Rise grows roughly with the square of line length', 17, GREY)
fig(slug, 'ferranti-effect-voltage-rise-formula-infographic',
    'Ferranti effect formula card with 300 km worked example and voltage rise versus line length graph',
    'Diagram by Instrumentation Blog of the Ferranti voltage rise formula, the 300 km example giving Vr of 1.051 Vs, and how the rise grows with length.',
    'Voltage Rise Formula With Example', s.svg())

if __name__ == '__main__': main()
