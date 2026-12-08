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
def coil(s, x, y0, n, r, c, right=True):
    sw = 1 if right else 0
    d = f'M{x} {y0} ' + ' '.join(f'a{r} {r} 0 0 {sw} 0 {2*r}' for _ in range(n))
    s.raw(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="3"/>')
def hvalve(s, x, y, c='#1a2b4a', fill='#ffffff'):
    s.raw(f'<polygon points="{x-11},{y-9} {x-11},{y+9} {x},{y}" fill="{fill}" stroke="{c}" stroke-width="2"/>')
    s.raw(f'<polygon points="{x+11},{y-9} {x+11},{y+9} {x},{y}" fill="{fill}" stroke="{c}" stroke-width="2"/>')
def vvalve(s, x, y, c='#1a2b4a', fill='#ffffff'):
    s.raw(f'<polygon points="{x-9},{y-11} {x+9},{y-11} {x},{y}" fill="{fill}" stroke="{c}" stroke-width="2"/>')
    s.raw(f'<polygon points="{x-9},{y+11} {x+9},{y+11} {x},{y}" fill="{fill}" stroke="{c}" stroke-width="2"/>')
def table(s, x0, y0, cols, rows, A, A2, L, rh=48, size=17):
    # cols: list of (width, header)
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

# ================= 1. Harmonic distortion =================
slug = 'harmonic-distortion-thd-calculation-power-systems'
A, A2, L = '#b45309', '#78350f', '#fef3c7'

s = S(500, 'Harmonic distortion diagram: VFD harmonic currents flow back through the supply transformer to the PCC and distort the 415 V bus')
s.head('How Harmonic Distortion Spreads From a VFD', A2)
circ(s, 70, 230, 34, L, A2, 3); s.t(70, 238, '~', 26, A2, 'bold'); s.t(70, 292, 'Utility', 17, A2, 'bold')
s.ln(104, 230, 168, 230, A2, 3)
circ(s, 190, 230, 22, '#ffffff', A2, 3); circ(s, 222, 230, 22, '#ffffff', A2, 3)
s.t(206, 192, 'Transformer', 17, A2, 'bold')
s.ln(244, 230, 360, 230, A2, 3)
dot(s, 300, 230, RED, 8); s.t(300, 212, 'PCC', 18, RED, 'bold'); s.t(300, 260, 'metering point', 17, GREY)
s.ln(360, 110, 360, 420, A2, 7); s.t(360, 445, '415 V bus', 17, A2, 'bold')
for y in (140, 270, 390): s.ln(360, y, 450, y, A2, 3)
s.box(450, 110, 190, 60, ['VFD', '6 pulse rectifier'], L, A2, size=17)
s.ln(640, 140, 668, 140, A2, 3); circ(s, 700, 140, 30, '#ffffff', A2, 3); s.t(700, 147, 'M', 20, A2, 'bold')
s.box(450, 240, 220, 60, ['Capacitor bank', 'resonance risk'], '#ffffff', A2, size=17)
s.box(450, 360, 220, 60, ['Motors, PLCs', 'and other loads'], '#ffffff', A2, size=17)
s.pl([(535, 108), (535, 80), (70, 80), (70, 192)], RED, 3, True, '8 6')
s.t(300, 70, '5th, 7th, 11th, 13th harmonic currents', 17, RED, 'bold')
s.t(400, 470, 'Measure THD at the PCC, not inside the switchboard', 17, GREY)
s.t(400, 494, 'Harmonic current × supply impedance = distorted bus voltage', 17, A2, 'bold')
fig(slug, 'harmonic-distortion-vfd-pcc-diagram',
    'Harmonic distortion diagram with VFD harmonic currents flowing back to the PCC and utility supply',
    'Diagram by Instrumentation Blog of a VFD on a 415 V bus injecting 5th, 7th, 11th and 13th harmonic currents back through the transformer to the point of common coupling.',
    'Why Harmonic Distortion Matters in Industrial Plants', s.svg())

s = S(560, 'THD calculation flowchart for a VFD: square each harmonic, sum to 952, root 30.85 A, divide by 100 A fundamental')
s.head('THD Calculation Steps: VFD Worked Example', A2)
steps = [['Measured currents', 'I1 = 100 A; I3, I5, I7, I11, I13 = 2, 28, 12, 4, 2 A'],
         ['Step 1: square each harmonic', '4, 784, 144, 16, 4'],
         ['Step 2: sum the squares', '4 + 784 + 144 + 16 + 4 = 952'],
         ['Step 3: take the square root', '√952 = 30.85 A'],
         ['Step 4: divide by I1, × 100', '30.85 ÷ 100 × 100 = 30.85% THD']]
for i, ln in enumerate(steps):
    y = 56 + i * 78
    s.box(40, y, 560, 60, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    s.ar(320, y + 60, 320, y + 76 if i < 4 else y + 82, A2)
s.dia(320, 490, 270, 92, ['Above IEEE 519', 'limit at PCC?'], '#fff7e6', A2, 18)
s.ar(455, 490, 573, 490, A2); s.t(512, 480, 'Yes', 17, A2, 'bold')
s.box(575, 452, 205, 76, ['Mitigate', 'passive filter or', '18 pulse rectifier'], L, A, size=17)
fig(slug, 'harmonic-distortion-thd-calculation-flowchart',
    'THD calculation flowchart squaring VFD harmonic currents to reach 30.85 percent total harmonic distortion',
    'Diagram by Instrumentation Blog of the four step THD calculation for a VFD with a 100 A fundamental, where the harmonic squares sum to 952 and THD is 30.85 percent.',
    'Worked Example: THD Calculation for a VFD Installation', s.svg())

s = S(520, 'Harmonic current spectrum bar chart of a VFD with THD formula card giving 30.85 percent')
s.head('Harmonic Spectrum and THD Formula', A2)
base, sc = 420, 3.3
for a in (0, 25, 50, 75, 100):
    y = base - a * sc
    s.ln(100, y, 560, y, '#d1d5db', 1.5); s.t(90, y + 6, str(a), 17, GREY, 'normal', 'end')
s.t(60, 72, 'A', 17, GREY, 'bold')
s.ln(100, base, 560, base, A2, 2.5); s.ln(100, base, 100, 80, A2, 2.5)
bars = [('1st', '50 Hz', 100), ('3rd', '150 Hz', 2), ('5th', '250 Hz', 28), ('7th', '350 Hz', 12), ('11th', '550 Hz', 4), ('13th', '650 Hz', 2)]
for i, (o, f, v) in enumerate(bars):
    cx = 140 + i * 82
    c = A2 if i == 0 else (RED if v == 28 else A)
    rect(s, cx - 24, base - v * sc, 48, v * sc, c, c, 1)
    s.t(cx, base - v * sc - 8, f'{v} A', 17, c, 'bold')
    s.t(cx, base + 24, o, 17, A2, 'bold'); s.t(cx, base + 45, f, 17, GREY)
rect(s, 590, 80, 190, 345, L, A2, 2.5, 10)
s.t(685, 112, 'THD formula', 18, A2, 'bold')
for i, ln in enumerate(['√(I3² + I5² + I7²', '+ I11² + I13²)', '÷ I1 × 100%']): s.t(685, 145 + i * 25, ln, 17, A2)
s.t(685, 245, '√952 ÷ 100', 17, A2)
s.t(685, 300, '30.85%', 32, RED, 'bold')
s.t(685, 330, 'current THD', 17, A2)
s.t(685, 370, 'I1 = 100 A', 17, GREY); s.t(685, 395, '50 Hz supply', 17, GREY)
s.t(400, 500, 'The 5th harmonic (250 Hz) is the largest, typical of 6 pulse rectifiers', 17, A2, 'bold')
fig(slug, 'harmonic-distortion-thd-spectrum-infographic',
    'Harmonic current spectrum bar chart of a VFD with the THD formula and 30.85 percent result',
    'Diagram by Instrumentation Blog of the VFD harmonic spectrum from the worked example, with a 28 A 5th harmonic dominating and the THD formula giving 30.85 percent.',
    'THD Formula and How to Calculate Harmonic Distortion', s.svg())

# ================= 2. Cable color codes =================
slug = 'cable-color-codes-wiring-for-field-instruments'
A, A2, L = '#7c3aed', '#4c1d95', '#ede9fe'

s = S(500, 'Shielded twisted pair instrument cable from field transmitter to control panel with shield grounded at the panel end only')
s.head('Shielded Signal Cable: Ground One End Only', A2)
s.box(40, 150, 170, 120, ['Field', 'transmitter'], L, A2, size=18)
rect(s, 590, 110, 180, 240, L, A2, 2.5, 10); s.t(680, 220, 'Control panel', 18, A2, 'bold'); s.t(680, 245, 'AI card', 17, A2)
rect(s, 232, 165, 340, 90, '#ffffff', A, 3, 14, '10 6')
s.ln(210, 190, 590, 190, RED, 3.5); s.ln(210, 230, 590, 230, '#111827', 3.5)
s.t(400, 216, 'Twisted pair, 4 to 20 mA', 17, A2, 'bold')
s.t(400, 155, 'Overall shield (drain wire)', 17, A, 'bold')
s.ln(566, 255, 566, 384, A, 3); ground(s, 566, 384, A)
s.t(566, 428, 'Shield grounded at panel end only', 17, A, 'bold')
s.t(232, 292, 'Field end: shield cut back', 17, GREY, 'bold')
s.t(232, 314, 'and taped, not grounded', 17, GREY)
s.t(400, 470, 'Keep signal and power cables out of the same conduit', 17, A2, 'bold')
fig(slug, 'cable-color-codes-shield-grounding-diagram',
    'Shielded instrument cable diagram with twisted pair and shield grounded at the panel end only',
    'Diagram by Instrumentation Blog of a 4 to 20 mA twisted pair from a field transmitter to a control panel, with the overall shield grounded at one end only to stop noise.',
    'Grounding & Shielding', s.svg())

s = S(440, 'ANSI thermocouple wire color codes for type K, J and T with red always negative')
s.head('ANSI Thermocouple Wire Color Codes', A2)
rows = [('Type K', '#facc15', 'Yellow'), ('Type J', '#ffffff', 'White'), ('Type T', '#2563eb', 'Blue')]
for i, (tp, col, nm) in enumerate(rows):
    y = 60 + i * 110
    rect(s, 30, y, 740, 96, L if i % 2 == 0 else '#ffffff', A2, 2, 10)
    s.t(110, y + 56, tp, 24, A2, 'bold')
    s.raw(f'<rect x="200" y="{y+18}" width="320" height="18" rx="9" fill="{col}" stroke="#374151" stroke-width="2"/>')
    s.raw(f'<rect x="200" y="{y+60}" width="320" height="18" rx="9" fill="{RED}" stroke="#374151" stroke-width="2"/>')
    s.t(540, y + 33, f'Positive: {nm}', 18, A2, 'bold', 'start')
    s.t(540, y + 75, 'Negative: Red', 18, RED, 'bold', 'start')
s.t(400, 410, 'Red is always the negative lead in ANSI thermocouple wire', 18, A2, 'bold')
fig(slug, 'cable-color-codes-thermocouple-ansi-chart',
    'Cable color codes chart for ANSI type K, J and T thermocouple wires',
    'Diagram by Instrumentation Blog of ANSI thermocouple wire colors, yellow, white and blue positive leads for types K, J and T, each with a red negative lead.',
    'Cable Color Codes for Thermocouple Wiring', s.svg())

s = S(560, 'Field instrument wiring check flowchart: label, drawings, photos, polarity, continuity, grounding, then energize')
s.head('Wiring Checks Before Powering Up', A2)
lc = [['1. Label both ends', 'of every cable'], ['2. Follow drawings', 'termination schedule'], ['3. Photograph', 'terminal blocks']]
rc = [['4. Check polarity', 'with a multimeter'], ['5. Check loop', 'continuity'], ['6. Check grounding', 'shield at one end']]
for i in range(3):
    y = 66 + i * 90
    s.box(40, y, 330, 64, lc[i], L if i % 2 == 0 else '#ffffff', A2, size=17)
    s.box(430, y, 330, 64, rc[i], '#ffffff' if i % 2 == 0 else L, A2, size=17)
    if i < 2: s.ar(205, y + 64, 205, y + 88, A2); s.ar(595, y + 64, 595, y + 88, A2)
s.pl([(370, 278), (400, 278), (400, 98), (428, 98)], A2, 2.5)
s.ar(595, 310, 595, 350, A2)
s.dia(595, 400, 240, 96, ['All checks', 'pass?'], '#fff7e6', A2, 18)
s.ar(475, 400, 332, 400, A2); s.t(404, 390, 'No', 17, A2, 'bold')
s.box(80, 370, 250, 60, ['Fix, then repeat', 'the checks'], '#fee2e2', RED, size=17)
s.ar(595, 448, 595, 470, A2); s.t(612, 464, 'Yes', 17, A2, 'bold', 'start')
s.box(470, 472, 250, 56, ['Energize the loop'], L, A, size=18)
fig(slug, 'cable-color-codes-wiring-check-flowchart',
    'Field instrument wiring check flowchart covering labels, polarity, continuity and shield grounding',
    'Diagram by Instrumentation Blog of the technician checks before powering up, from labelling both cable ends to verifying polarity, loop continuity and single point shield grounding.',
    'Tips for Technicians', s.svg())

# ================= 3. Thermocouple burnout =================
slug = 'thermocouple-burnout-detection'
A, A2, L = '#c2410c', '#7c2d12', '#ffedd5'

s = S(480, 'Thermocouple burnout detection circuit with open wire, megohm resistor, small voltage source and SPDT high or low switch')
s.head('Thermocouple Burnout Detection Circuit', A2)
rect(s, 320, 60, 460, 370, L, A2, 2.5, 12)
dot(s, 100, 250, A2, 7); s.t(48, 244, 'Hot', 17, A2, 'bold'); s.t(48, 266, 'junction', 17, A2, 'bold')
s.pl([(100, 250), (150, 190), (195, 190)], A2, 3, False); s.ln(235, 190, 340, 190, A2, 3)
s.pl([(100, 250), (150, 310), (340, 310)], A2, 3, False)
s.ln(205, 180, 225, 200, RED, 4); s.ln(205, 200, 225, 180, RED, 4)
s.t(215, 168, 'Open wire', 17, RED, 'bold')
s.t(220, 345, 'Thermocouple', 17, A2, 'bold')
dot(s, 340, 190, A2, 6); dot(s, 340, 310, A2, 6)
s.pl([(340, 190), (560, 190), (560, 220), (590, 220)], A2, 3, False)
s.pl([(340, 310), (560, 310), (560, 280), (590, 280)], A2, 3, False)
dot(s, 430, 190, A2, 5); s.ln(430, 190, 430, 175, A2, 3)
rect(s, 418, 125, 24, 50, '#ffffff', A2, 2.5, 3)
s.t(452, 156, 'Rb, megohms', 17, A2, 'bold', 'start')
s.pl([(430, 125), (430, 110), (520, 110)], A2, 3, False); dot(s, 520, 110, A2, 5)
s.ln(520, 110, 576, 90, A2, 3); dot(s, 580, 88, A2, 5); dot(s, 580, 132, A2, 5)
s.t(595, 94, 'High burnout', 17, A2, 'bold', 'start'); s.t(595, 138, 'Low burnout', 17, A2, 'bold', 'start')
s.raw(f'<polygon points="590,200 590,300 690,250" fill="#ffffff" stroke="{A2}" stroke-width="3"/>')
s.ar(690, 250, 765, 250, A2); s.t(728, 240, 'PV', 17, A2, 'bold')
s.t(620, 330, 'High input impedance', 17, A2)
s.t(550, 372, 'Small internal voltage sets direction', 17, GREY)
s.t(550, 410, 'Temperature instrument', 18, A2, 'bold')
s.t(400, 462, 'Open input floats, so the resistor drives the reading high or low', 17, A2, 'bold')
fig(slug, 'thermocouple-burnout-detection-circuit-diagram',
    'Thermocouple burnout detection circuit with open wire, megohm resistor and high or low switch',
    'Diagram by Instrumentation Blog of a burnout circuit where a megohm resistor and small internal voltage drive an open thermocouple input upscale or downscale through an SPDT switch.',
    'Basic Principle of Burnout Detection Circuit', s.svg())

s = S(540, 'PLC thermocouple burnout alarm flowchart from input scan to SCADA fault status and maintenance')
s.head('Thermocouple Burnout Alarm Flow in a PLC', A2)
s.box(250, 56, 300, 56, ['PLC scans TC input'], L, A2, size=18)
s.ar(400, 112, 400, 143, A2)
s.dia(400, 200, 320, 110, ['Beyond limits or', 'burnout value?'], '#fff7e6', A2, 18)
s.pl([(240, 200), (150, 200), (150, 84), (248, 84)], A2, 2.5); s.t(190, 190, 'No', 17, A2, 'bold')
s.ar(400, 255, 400, 288, A2); s.t(415, 278, 'Yes', 17, A2, 'bold', 'start')
s.box(250, 290, 300, 56, ['PLC flags TC failure'], '#ffffff', A, size=18)
s.ar(400, 346, 400, 368, A2)
s.box(250, 370, 300, 56, ['Burnout alarm raised'], '#fee2e2', RED, size=18)
s.ar(400, 426, 400, 448, A2)
s.box(250, 450, 300, 56, ['SCADA shows fault status'], '#ffffff', A, size=18)
s.ar(550, 478, 578, 478, A2)
s.box(580, 444, 200, 68, ['Maintenance', 'acts quickly'], L, A2, size=17)
fig(slug, 'thermocouple-burnout-plc-alarm-flowchart',
    'Thermocouple burnout alarm flowchart from PLC input check to SCADA fault status',
    'Diagram by Instrumentation Blog of how a PLC detects a thermocouple input beyond limits or at its burnout value, raises an alarm and shows the fault on SCADA.',
    'PLC and SCADA Integration', s.svg())

s = S(460, 'High burnout vs low burnout comparison: upscale for heaters and furnaces, downscale where a low reading is safer')
s.head('High Burnout vs Low Burnout Selection', A2)
for i, (ttl, sub, up, lines, c, f) in enumerate([
        ('High burnout', 'upscale', True, ['Open TC drives the', 'reading upscale', 'Safe state is high:', 'heaters and furnaces', 'shut down'], RED, '#fee2e2'),
        ('Low burnout', 'downscale', False, ['Open TC drives the', 'reading downscale', 'Safe state is low:', 'prevents cold start', 'damage'], '#1d4ed8', '#dbeafe')]):
    x = 30 + i * 385
    rect(s, x, 62, 355, 330, f, c, 2.5, 12)
    s.t(x + 178, 98, ttl, 24, c, 'bold'); s.t(x + 178, 122, sub, 18, A2)
    cx = x + 178
    if up: s.raw(f'<polygon points="{cx},140 {cx+34},185 {cx+13},185 {cx+13},220 {cx-13},220 {cx-13},185 {cx-34},185" fill="{c}"/>')
    else: s.raw(f'<polygon points="{cx},222 {cx+34},177 {cx+13},177 {cx+13},142 {cx-13},142 {cx-13},177 {cx-34},177" fill="{c}"/>')
    for j, ln in enumerate(lines): s.t(cx, 262 + j * 24, ln, 17, A2, 'bold' if j == 2 else 'normal')
s.t(400, 432, 'Direction is set by an SPDT switch or software configuration', 17, A2, 'bold')
fig(slug, 'thermocouple-burnout-high-vs-low-infographic',
    'Thermocouple burnout high vs low selection showing upscale and downscale safe states',
    'Diagram by Instrumentation Blog comparing high burnout, which drives an open thermocouple reading upscale for heaters, with low burnout used where a low reading is safer.',
    'High Burnout vs Low Burnout Selection', s.svg())

# ================= 4. Custody transfer =================
slug = 'what-is-custody-transfer'
A, A2, L = '#0369a1', '#0c4a6e', '#e0f2fe'

s = S(470, 'Custody transfer metering point between seller and buyer with sealed meter, PT, TT, flow computer and audit log')
s.head('Custody Transfer Metering Point', A2)
s.box(30, 170, 130, 80, ['Seller', 'supplier'], L, A2, size=18)
s.box(640, 170, 140, 80, ['Buyer', 'customer'], L, A2, size=18)
s.ln(160, 210, 300, 210, A2, 6); s.ln(410, 210, 618, 210, A2, 6); s.raw(f'<polygon points="616,198 638,210 616,222" fill="{A2}"/>')
s.t(230, 196, 'Product', 17, A2, 'bold')
s.box(300, 180, 110, 60, ['Meter'], '#ffffff', A, size=18)
s.t(355, 268, 'Sealed, tamper proof', 17, GREY, 'bold')
for x, tg in ((470, 'PT'), (540, 'TT')):
    s.ln(x, 170, x, 207, A2, 2.5); circ(s, x, 150, 20, '#ffffff', A2, 2.5); s.t(x, 156, tg, 17, A2, 'bold')
    s.ln(x, 130, x, 108, A, 2.5, '6 4')
s.ln(355, 180, 355, 108, A, 2.5, '6 4')
s.box(300, 62, 270, 46, ['Flow computer'], L, A2, size=18)
s.ar(570, 85, 618, 85, A2)
s.box(620, 56, 160, 60, ['Billing and', 'audit log'], '#ffffff', A2, size=17)
s.t(400, 312, 'Custody transfer =', 18, A2, 'bold')
for i, ln in enumerate([['Product'], ['Money'], ['Accurate', 'measurement'], ['Legally approved', 'instruments']]):
    s.box(30 + i * 190, 330, 170, 64, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 3: s.t(210 + i * 190, 370, '+', 24, A, 'bold')
s.t(400, 445, 'Even a 0.1% flow error can mean a large financial loss', 17, A2, 'bold')
fig(slug, 'custody-transfer-metering-point-diagram',
    'What is custody transfer diagram with seller, buyer, sealed meter, PT, TT and flow computer',
    'Diagram by Instrumentation Blog of a custody transfer point where a sealed meter with pressure and temperature compensation feeds a flow computer for billing and audit logs.',
    'What is Custody Transfer?', s.svg())

s = S(500, 'Custody transfer meter qualification flowchart through seven requirements from accuracy to audit data logging')
s.head('7 Checks a Custody Transfer Meter Must Pass', A2)
left = [['1. High accuracy', '0.1 to 0.5% liquids, ±1% gases'], ['2. Repeatability', 'same result, same conditions'],
        ['3. Traceable calibration', 'NIST, PTB or NPL'], ['4. Approvals', 'OIML R117, API MPMS, ISO 5167']]
right = [['5. Tamper proof design', 'meter is sealed'], ['6. P and T compensation', 'density and volume correction'], ['7. Audit data logging', 'totals, timestamps, alarms']]
for i, ln in enumerate(left):
    y = 60 + i * 84
    s.box(30, y, 360, 64, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 3: s.ar(210, y + 64, 210, y + 82, A2)
for i, ln in enumerate(right):
    y = 312 - i * 84
    s.box(420, y, 360, 64, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    s.ar(600, y, 600, y - 18, A2)
s.ar(390, 344, 418, 344, A2)
s.box(420, 60, 360, 64, ['Qualified for', 'custody transfer billing'], '#dcfce7', GREEN, size=17)
s.box(100, 410, 600, 54, ['Any check fails: monitoring use only, not billing'], '#fee2e2', RED, size=17)
fig(slug, 'custody-transfer-meter-requirements-flowchart',
    'Custody transfer meter requirements flowchart covering accuracy, traceability, approvals, sealing and data logging',
    'Diagram by Instrumentation Blog of the seven requirements a custody transfer flow meter must meet, from 0.1 to 0.5 percent liquid accuracy to tamper proof sealing and audit logs.',
    'Key Requirements for Custody-Transfer Measurement', s.svg())

s = S(500, 'Custody transfer vs normal flow measurement comparison table: purpose, accuracy, calibration, logging, standards, compliance, cost')
s.head('Custody Transfer vs Normal Flow Measurement', A2)
table(s, 30, 60, [(200, 'Feature'), (240, 'Normal flow'), (300, 'Custody transfer')],
      [('Purpose', 'Monitoring', 'Legal and commercial billing'), ('Accuracy', 'Moderate', 'Very high, 0.1 to 0.5%'),
       ('Calibration', 'Periodic', 'Mandatory and traceable'), ('Data logging', 'Basic', 'Detailed and auditable'),
       ('Standards', 'Not essential', 'API, OIML, AGA'), ('Legal compliance', 'Not required', 'Required'), ('Meter cost', 'Lower', 'Higher')],
      A, A2, L, rh=48)
s.t(400, 478, 'Billing depends on the meter, so every figure must be traceable', 17, A2, 'bold')
fig(slug, 'custody-transfer-vs-flow-measurement-infographic',
    'Custody transfer vs normal flow measurement comparison of accuracy, calibration, standards and cost',
    'Diagram by Instrumentation Blog comparing custody transfer with normal flow measurement on purpose, accuracy, calibration, data logging, standards, legal compliance and meter cost.',
    'Custody Transfer Vs Normal Flow Measurement', s.svg())

# ================= 5. Flyback converter =================
slug = 'flyback-converter-working-principle-explained'
A, A2, L = '#4338ca', '#312e81', '#e0e7ff'
FB = '#0d9488'

s = S(540, 'Flyback converter circuit with input, primary winding, MOSFET, RCD snubber, gapped core, secondary, diode, output capacitor and optocoupler feedback')
s.head('Flyback Converter Circuit and Key Components', A2)
circ(s, 60, 270, 28, L, A2, 2.5); s.t(60, 276, 'Vin', 17, A2, 'bold')
s.pl([(60, 242), (60, 120), (300, 120), (300, 150)], A2, 3, False)
coil(s, 300, 150, 4, 15, A2, True)
s.ln(300, 270, 300, 310, A2, 3)
rect(s, 270, 310, 60, 60, '#ffffff', A2, 2.5, 6); s.t(300, 347, 'Q', 20, A2, 'bold')
s.t(306, 396, 'MOSFET', 17, A2, 'bold', 'start')
s.pl([(300, 370), (300, 420), (60, 420), (60, 298)], A2, 3, False)
s.ln(360, 145, 360, 275, A2, 3); s.ln(370, 145, 370, 275, A2, 3)
s.t(365, 110, 'Gapped core', 17, A2, 'bold')
dot(s, 286, 160, A2, 4); dot(s, 446, 262, A2, 4)
s.t(308, 296, 'Primary', 17, A2, 'normal', 'start')
dot(s, 215, 120, A2, 5); s.ln(215, 120, 215, 170, A2, 2.5)
s.box(170, 170, 90, 80, ['RCD', 'snubber'], L, A, size=17)
s.pl([(215, 250), (215, 295), (300, 295)], A2, 2.5, False); dot(s, 300, 295, A2, 5)
s.box(100, 316, 140, 64, ['PWM', 'controller'], '#ffffff', A2, size=17)
s.ar(240, 340, 268, 340, A2)
coil(s, 430, 150, 4, 15, A2, False)
s.pl([(430, 150), (430, 120), (500, 120)], A2, 3, False)
s.raw(f'<polygon points="500,106 500,134 528,120" fill="{A2}"/>'); s.ln(530, 104, 530, 136, A2, 3)
s.t(515, 96, 'Diode', 17, A2, 'bold')
s.ln(530, 120, 770, 120, A2, 3); s.t(790, 106, 'Vout', 17, A2, 'bold', 'end')
s.pl([(430, 270), (430, 420), (715, 420)], A2, 3, False)
s.t(440, 300, 'Secondary', 17, A2, 'normal', 'start')
s.ln(600, 120, 600, 262, A2, 3); s.ln(578, 262, 622, 262, A2, 4); s.ln(578, 278, 622, 278, A2, 4); s.ln(600, 278, 600, 420, A2, 3)
s.t(628, 276, 'Cout', 17, A2, 'bold', 'start')
s.ln(715, 120, 715, 220, A2, 3); rect(s, 685, 220, 60, 100, L, A2, 2.5, 6); s.t(715, 276, 'Load', 17, A2, 'bold'); s.ln(715, 320, 715, 420, A2, 3)
s.ln(395, 125, 395, 500, GREY, 2, '6 6'); s.t(395, 528, 'Isolation barrier', 17, GREY, 'bold')
s.pl([(770, 120), (770, 465), (462, 465)], FB, 2.5, True, '8 5')
s.box(330, 442, 130, 46, ['Optocoupler'], '#ffffff', FB, size=17)
s.pl([(330, 465), (170, 465), (170, 382)], FB, 2.5, True, '8 5')
s.t(620, 488, 'Feedback', 17, FB, 'bold')
fig(slug, 'flyback-converter-working-principle-circuit-diagram',
    'Flyback converter circuit diagram with MOSFET, snubber, gapped transformer, diode and optocoupler feedback',
    'Diagram by Instrumentation Blog of a flyback converter with the primary switch and RCD snubber, gapped coupled inductor, secondary diode, output capacitor and optocoupler feedback across isolation.',
    'Key Components', s.svg())

s = S(450, 'Flyback converter working principle flowchart of one switching cycle: switch on, store energy, switch off, release energy')
s.head('Flyback Converter Working Principle: One Cycle', A2)
top = [['1. Switch ON', 'MOSFET conducts'], ['2. Energy stored', 'primary current', 'ramps up'], ['3. Diode blocked', 'Cout supplies', 'the load']]
bot = [['4. Switch OFF', 'controller ends', 'the on time'], ['5. Voltage reverses', 'secondary diode', 'conducts'], ['6. Energy released', 'to Cout and load']]
for i in range(3):
    s.box(30 + i * 260, 66, 220, 84, top[i], L if i % 2 == 0 else '#ffffff', A2, size=17)
    s.box(550 - i * 260, 280, 220, 84, bot[i], '#ffffff' if i % 2 == 0 else L, A2, size=17)
    if i < 2:
        s.ar(250 + i * 260, 108, 288 + i * 260, 108, A2)
        s.ar(550 - i * 260, 322, 512 - i * 260, 322, A2)
s.ar(660, 150, 660, 278, A2); s.ar(140, 280, 140, 152, A2)
s.t(400, 202, 'Repeats every 10 µs at 100 kHz', 18, A, 'bold')
s.t(400, 230, 'on 40% (4 µs), off 60% (6 µs)', 17, A2)
s.t(400, 410, 'Optocoupler feedback adjusts the on time to hold the output voltage', 17, A2, 'bold')
fig(slug, 'flyback-converter-working-principle-cycle-flowchart',
    'Flyback converter working principle flowchart showing energy storage at switch on and release at switch off',
    'Diagram by Instrumentation Blog of one flyback switching cycle, storing energy in the core while the MOSFET is on and releasing it through the diode when it turns off.',
    'The Core Flyback Converter Working Principle', s.svg())

s = S(560, 'Flyback converter waveforms at 100 kHz and 40 percent duty with gate, primary current and secondary current, plus DCM vs CCM cards')
s.head('Flyback Waveforms: 40% Duty at 100 kHz', A2)
x0, px = 150, 28
def tx(t): return x0 + t * px
rows = [('Gate', 120), ('Primary I', 230), ('Secondary I', 340)]
for nm, yb in rows:
    s.t(140, yb - 10, nm, 17, A2, 'bold', 'end'); s.ln(x0, yb, tx(20), yb, '#9ca3af', 1.5)
s.pl([(tx(0), 120), (tx(0), 78), (tx(4), 78), (tx(4), 120), (tx(10), 120), (tx(10), 78), (tx(14), 78), (tx(14), 120), (tx(20), 120)], A, 3, False)
s.pl([(tx(0), 230), (tx(4), 160), (tx(4), 230), (tx(10), 230), (tx(14), 160), (tx(14), 230), (tx(20), 230)], A2, 3, False)
s.pl([(tx(0), 340), (tx(4), 340), (tx(4), 270), (tx(8.5), 340), (tx(14), 340), (tx(14), 270), (tx(18.5), 340), (tx(20), 340)], FB, 3, False)
for t in (0, 4, 10, 14, 20):
    s.ln(tx(t), 70, tx(t), 350, '#d1d5db', 1.5, '4 4')
for t, lb in ((0, '0'), (4, '4 µs'), (10, '10 µs'), (14, '14 µs'), (20, '20 µs')): s.t(tx(t), 374, lb, 17, GREY)
s.t(tx(2), 106, 'ON', 17, A, 'bold'); s.t(tx(7), 108, 'OFF', 17, A, 'bold')
s.t(tx(9.25), 325, 'idle', 17, FB, 'bold')
rect(s, 40, 400, 350, 140, L, A2, 2.5, 10)
rect(s, 410, 400, 350, 140, '#ffffff', A2, 2.5, 10)
for x, lines in ((215, ['Discontinuous mode', 'core fully empties', 'simpler control', 'higher peak current']),
                 (585, ['Continuous mode', 'some energy remains', 'lower peak current', 'more complex control'])):
    for j, ln in enumerate(lines): s.t(x, 432 + j * 26, ln, 18 if j == 0 else 17, A2, 'bold' if j == 0 else 'normal')
fig(slug, 'flyback-converter-working-principle-waveform-infographic',
    'Flyback converter gate and current waveforms at 100 kHz with 40 percent duty in discontinuous mode',
    'Diagram by Instrumentation Blog of flyback gate, primary and secondary current waveforms with a 4 microsecond on time in each 10 microsecond period, plus DCM and CCM compared.',
    'Continuous vs Discontinuous Conduction Mode', s.svg())

# ================= 6. Single and multi stage compressor =================
slug = 'single-stage-and-multi-stage-compressor'
A, A2, L = '#15803d', '#14532d', '#dcfce7'

s = S(470, 'Two stage compressor diagram: LP cylinder, intercooler with condensate drain, smaller HP cylinder, 1 to 4 to 16 bar absolute')
s.head('Two Stage Compressor With Intercooler', A2)
s.ar(30, 180, 88, 180, A2, 4); s.t(55, 165, '1 bar a', 17, A2, 'bold')
rect(s, 90, 140, 130, 160, L, A2, 3, 6)
rect(s, 95, 230, 120, 28, '#9ca3af', A2, 2, 3); s.ln(155, 258, 155, 330, A2, 4)
s.t(155, 360, 'LP cylinder', 17, A2, 'bold')
s.ln(220, 180, 298, 180, RED, 4); s.t(260, 165, '4 bar a', 17, A2, 'bold'); s.t(260, 205, 'hot', 17, RED, 'bold')
rect(s, 300, 130, 150, 100, '#ffffff', '#2563eb', 3, 8)
s.pl([(310, 180), (325, 150), (345, 210), (365, 150), (385, 210), (405, 150), (425, 210), (440, 180)], '#2563eb', 2.5, False)
s.t(375, 120, 'Intercooler', 17, '#2563eb', 'bold')
s.ln(375, 230, 375, 274, A2, 2.5); vvalve(s, 375, 285, A2); s.t(375, 322, 'Condensate drain', 17, GREY, 'bold')
s.ln(450, 180, 538, 180, '#2563eb', 4); s.t(495, 165, '4 bar a', 17, A2, 'bold'); s.t(495, 205, 'cooled', 17, '#2563eb', 'bold')
rect(s, 540, 140, 90, 120, L, A2, 3, 6)
rect(s, 545, 200, 80, 22, '#9ca3af', A2, 2, 3); s.ln(585, 222, 585, 280, A2, 4)
s.t(585, 305, 'HP cylinder', 17, A2, 'bold')
s.ar(630, 180, 765, 180, RED, 4); s.t(700, 165, '16 bar a', 17, A2, 'bold')
s.t(700, 205, 'discharge', 17, GREY)
s.t(400, 405, 'Per stage ratio 4 × 4 = overall ratio 16', 18, A2, 'bold')
s.t(400, 438, 'HP cylinder is smaller because cooled gas is denser', 17, GREY)
fig(slug, 'single-stage-and-multi-stage-compressor-intercooler-diagram',
    'Two stage compressor diagram with LP cylinder, intercooler, condensate drain and smaller HP cylinder',
    'Diagram by Instrumentation Blog of a two stage compressor raising gas from 1 to 4 bar absolute, cooling it in an intercooler, then compressing it to 16 bar absolute.',
    'Key Components in Staged Compression', s.svg())

s = S(570, 'Compressor stage pressure ratio calculation flowchart with 1 to 16 bar absolute in 2 stages giving ratio 4')
s.head('Stage Pressure Ratio Calculation Steps', A2)
steps = [['1. Use absolute pressures', 'P suction 1 bar a, P final 16 bar a'], ['2. Overall ratio', '16 ÷ 1 = 16'], ['3. Choose stages', 'n = 2'],
         ['4. Per stage ratio', '(16 ÷ 1)^(1/2) = 4'], ['5. Interstage pressure', '√(1 × 16) = 4 bar a']]
for i, ln in enumerate(steps):
    y = 56 + i * 78
    s.box(60, y, 420, 60, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    s.ar(270, y + 60, 270, y + 76 if i < 4 else y + 86, A2)
s.dia(270, 496, 280, 96, ['Discharge temp', 'OK each stage?'], '#fff7e6', A2, 18)
s.pl([(130, 496), (30, 496), (30, 242), (58, 242)], A2, 2.5); s.t(80, 486, 'No: n + 1', 17, A2, 'bold')
s.ar(410, 496, 528, 496, A2); s.t(470, 486, 'Yes', 17, A2, 'bold')
s.box(530, 462, 240, 68, ['Size and clean', 'the intercoolers'], L, A, size=17)
rect(s, 520, 56, 250, 352, '#ffffff', A, 2.5, 10)
for i, (ln, b) in enumerate([('Formulas', 1), ('r = (Pf ÷ Ps)^(1/n)', 0), ('', 0), ('Interstage, 2 stages', 1), ('Pi = √(Ps × Pf)', 0), ('', 0), ('Equal ratios give', 1), ('minimum total work', 0)]):
    if ln: s.t(645, 96 + i * 38, ln, 18, A2 if b else A, 'bold' if b else 'normal')
fig(slug, 'single-stage-and-multi-stage-compressor-stage-ratio-flowchart',
    'Compressor stage pressure ratio flowchart for 1 to 16 bar absolute in two stages',
    'Diagram by Instrumentation Blog of the ideal stage ratio steps, where 1 to 16 bar absolute in two stages gives a per stage ratio of 4 and 4 bar absolute between stages.',
    'The Ideal Stage Pressure Ratio Formula', s.svg())

s = S(470, 'Single stage and multi stage compressor comparison: cylinders, intercooling, pressure range, volumetric efficiency, work, cost')
s.head('Single Stage vs Multi Stage Compressor', A2)
table(s, 30, 60, [(230, 'Feature'), (230, 'Single stage'), (280, 'Multi stage')],
      [('Cylinders', 'One', 'Two or more in series'), ('Intercooling', 'None, aftercooler only', 'Between every stage'),
       ('Pressure range', 'Up to about 150 psi', '175 psi to thousands'), ('Volumetric eff.', 'Lower at high ratio', 'Higher at same ratio'),
       ('Work per unit gas', 'Higher', 'Lower'), ('Upfront cost', 'Lower', 'Higher')], A, A2, L, rh=50)
s.t(400, 446, 'Intercooling moves compression closer to isothermal, so less work', 17, A2, 'bold')
fig(slug, 'single-stage-and-multi-stage-compressor-comparison-chart',
    'Single stage and multi stage compressor comparison of cylinders, intercooling, pressure and work',
    'Diagram by Instrumentation Blog comparing single stage and multi stage compressors on cylinders, intercooling, pressure range up to about 150 psi or beyond, efficiency, work and cost.',
    'Single Stage vs Multi Stage Comparison', s.svg())

# ================= 7. Generative AI =================
slug = 'generative-ai-industrial-automation'
A, A2, L = '#be185d', '#831843', '#fce7f3'

s = S(500, 'Generative AI in industrial automation: plant context feeds an LLM assistant serving IDE copilots, maintenance chat, alarm advisors and report writers')
s.head('Where Generative AI Fits in Industrial Automation', A2)
s.box(30, 200, 200, 90, ['Plant context', 'tags, manuals,', 'work orders'], '#ffffff', A2, size=17)
s.ar(230, 245, 288, 245, A2)
s.box(290, 195, 220, 100, ['Generative AI', 'assistant (LLM)'], L, A, size=18)
s.box(290, 66, 220, 64, ['Hosting', 'on premise or cloud'], '#ffffff', GREY, size=17)
s.ln(400, 130, 400, 195, GREY, 2.5, '6 4')
outs = [['Copilot in IDE', 'PLC and HMI code'], ['Maintenance chat', 'technicians on shift'], ['Alarm advisor', 'control rooms'], ['Report writer', 'supervisors']]
for i, ln in enumerate(outs):
    y = 60 + i * 110
    s.box(570, y, 210, 80, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    s.ar(510, 245, 568, y + 40, A2)
s.box(40, 392, 420, 64, ['Engineer reviews every output', 'before it reaches the plant'], '#fee2e2', RED, size=17)
fig(slug, 'generative-ai-industrial-automation-uses-diagram',
    'Generative AI in industrial automation diagram with LLM assistant, plant context and four use areas',
    'Diagram by Instrumentation Blog of a generative AI assistant using plant tags and manuals to serve IDE copilots, maintenance chat, alarm advisors and report writers.',
    'Where Generative AI Fits Best', s.svg())

s = S(590, 'Generative AI PLC code flowchart: prompt, generation, compile, verify, feedback loop, engineer review')
s.head('How Generative AI Writes PLC Code', A2)
steps = [['1. Prompt', 'engineer describes the function'], ['2. Generation', 'model drafts structured text'], ['3. Compile', 'IDE checks the syntax'], ['4. Verify', 'simulation and formal checks']]
for i, ln in enumerate(steps):
    y = 60 + i * 80
    s.box(60, y, 380, 62, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    s.ar(250, y + 62, 250, y + 78 if i < 3 else y + 82, A2)
s.dia(250, 432, 300, 96, ['Compiles and', 'passes checks?'], '#fff7e6', A2, 18)
s.pl([(400, 432), (560, 432), (560, 171), (442, 171)], A2, 2.5); s.t(480, 422, 'No', 17, A2, 'bold')
s.box(585, 226, 195, 90, ['LLM4PLC', 'errors fed back', 'to the model'], '#ffffff', A, size=17)
s.ar(250, 480, 250, 500, A2); s.t(265, 496, 'Yes', 17, A2, 'bold', 'start')
s.box(60, 502, 380, 62, ['5. Review', 'engineer approves or edits'], '#dcfce7', GREEN, size=17)
fig(slug, 'generative-ai-plc-code-verification-flowchart',
    'Generative AI PLC code flowchart with compile, simulation, feedback loop and engineer review',
    'Diagram by Instrumentation Blog of the generative AI PLC coding loop, where compile and verification errors feed back to the model before an engineer reviews and approves the code.',
    'How Generative AI Writes PLC Code', s.svg())

s = S(470, 'Generative AI engineering hours saved example: 40 tasks of 6 h, 30 percent saved, 20 h review, 52 h net saving')
s.head('Generative AI Hours Saved: Worked Example', A2)
s.t(400, 78, 'Net hours saved = Tasks × Hours per task × Percent saved ÷ 100', 17, A2, 'bold')
s.t(400, 102, 'minus Review hours', 17, A2, 'bold')
for i, (big, ln) in enumerate([('240 h', ['40 tasks × 6 h']), ('72 h', ['30% saved']), ('20 h', ['extra review']), ('52 h', ['net saving'])]):
    x = 20 + i * 205
    card(s, x, 130, 140, 100, big, ln, RED if i == 2 else (GREEN if i == 3 else A2), L if i % 2 == 0 else '#ffffff', 28)
s.ar(166, 180, 220, 180, A); s.t(397, 186, 'minus', 17, A, 'bold'); s.t(602, 188, '=', 24, A, 'bold')
sc = 2.5
s.t(110, 291, 'Work', 17, A2, 'bold', 'end'); rect(s, 120, 270, 240 * sc, 30, L, A2, 2, 4); s.t(120 + 120 * sc, 291, '240 h', 17, A2, 'bold')
s.t(110, 351, 'Saved', 17, A2, 'bold', 'end')
rect(s, 120, 330, 52 * sc, 30, GREEN, GREEN, 2, 4); rect(s, 120 + 52 * sc, 330, 20 * sc, 30, '#fecaca', RED, 2, 4)
s.t(120 + 72 * sc + 12, 351, '52 h net + 20 h review = 72 h gross', 17, A2, 'bold', 'start')
s.t(400, 420, 'If review eats most of the saving, the tool is not yet worth it', 17, A2, 'bold')
s.t(400, 446, 'Track real numbers over a few projects before scaling up', 17, GREY)
fig(slug, 'generative-ai-engineering-hours-saved-infographic',
    'Generative AI hours saved example with 72 h gross, 20 h review, 52 h net',
    'Diagram by Instrumentation Blog of the net hours saved formula worked for 40 tasks of 6 hours with 30 percent saved and 20 hours of extra review, leaving 52 hours.',
    'Hours Saved Estimate', s.svg())

# ================= 8. Spring loaded RTD =================
slug = 'spring-loaded-rtd-thermowell'
A, A2, L = '#0e7490', '#164e63', '#cffafe'

s = S(560, 'Spring loaded RTD cross section: connection head, springs under screw heads, mounting plate, Pt100 insert bottomed in thermowell bore')
s.head('Spring Loaded RTD in a Thermowell', A2)
rect(s, 150, 320, 500, 200, '#e0f2fe', '#e0f2fe', 0); s.ln(150, 320, 650, 320, A2, 3); s.t(200, 505, 'Process', 17, A2, 'bold')
rect(s, 280, 60, 240, 100, L, A2, 2.5, 8)
for x in (320, 480):
    s.ln(x, 82, x, 160, GREY, 3)
    rect(s, x - 12, 72, 24, 10, A2, A2, 1, 2)
    s.pl([(x, 84), (x - 8, 88), (x + 8, 94), (x - 8, 100), (x + 8, 106), (x, 110)], RED, 2.5, False)
rect(s, 300, 112, 200, 14, A2, A2, 1, 2)
s.raw(f'<path d="M370 160 L370 470 Q400 500 430 470 L430 160 Z" fill="#cbd5e1" stroke="{A2}" stroke-width="2.5"/>')
rect(s, 388, 160, 24, 302, '#ffffff', '#ffffff', 0)
rect(s, 392, 126, 16, 336, A, A2, 1.5, 6)
dot(s, 400, 460, RED, 6)
s.ln(492, 96, 540, 96, GREY, 1.5); s.t(545, 102, 'Spring: up to 10 mm travel', 17, A2, 'bold', 'start')
s.ln(500, 120, 540, 136, GREY, 1.5); s.t(545, 142, 'Mounting plate', 17, A2, 'bold', 'start')
s.ln(408, 215, 540, 215, GREY, 1.5); s.t(545, 221, 'Pt100 insert sheath', 17, A2, 'bold', 'start')
s.ln(412, 252, 540, 252, GREY, 1.5); s.t(545, 258, 'Bore max 1 mm oversize', 17, A2, 'bold', 'start')
s.ln(430, 296, 540, 296, GREY, 1.5); s.t(545, 302, 'Thermowell wall', 17, A2, 'bold', 'start')
s.ln(406, 460, 540, 460, GREY, 1.5); s.t(545, 466, 'Tip touches bottom', 17, RED, 'bold', 'start')
s.ln(250, 126, 250, 462, A2, 2); s.ln(240, 126, 300, 126, A2, 1.5); s.ln(240, 462, 388, 462, A2, 1.5, '4 3')
s.raw(f'<polygon points="250,126 244,140 256,140" fill="{A2}"/><polygon points="250,462 244,448 256,448" fill="{A2}"/>')
s.t(240, 254, 'D: seat to', 17, A2, 'bold', 'end'); s.t(240, 278, 'bore bottom', 17, A2, 'bold', 'end')
s.t(270, 96, 'Connection head', 17, A2, 'bold', 'end')
s.t(400, 545, 'Compression C = L minus D stays between 0 and the spring travel', 17, A2, 'bold')
fig(slug, 'spring-loaded-rtd-thermowell-cross-section-diagram',
    'Spring loaded RTD cross section with springs, mounting plate and Pt100 tip bottomed in the thermowell',
    'Diagram by Instrumentation Blog of a spring loaded RTD insert pressed onto the thermowell bore bottom by springs under the mounting plate, with depth D from seat to bottom.',
    'How the Spring Keeps the Insert Bottomed', s.svg())

s = S(570, 'Seven step spring loaded RTD installation flowchart with a final reading check')
s.head('7 Steps to Install a Spring Loaded RTD', A2)
r1 = [['1. Check well', 'bore diameter', 'and depth'], ['2. Clean bore', 'remove scale,', 'water, debris'], ['3. Measure D', 'seat to bore', 'bottom'], ['4. Choose L', 'compression', 'within travel']]
r2 = [['5. Insert, seat', 'tip touches,', 'press plate'], ['6. Fix and wire', 'tighten screws', 'evenly'], ['7. Verify', 'compare with', 'a reference']]
for i, ln in enumerate(r1):
    x = 20 + i * 195
    s.box(x, 60, 170, 90, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 3: s.ar(x + 170, 105, x + 193, 105, A2)
s.ar(690, 150, 690, 198, A2)
for i, ln in enumerate(r2):
    x = 605 - i * 195
    s.box(x, 200, 170, 90, ln, '#ffffff' if i % 2 == 0 else L, A2, size=17)
    if i < 2: s.ar(x, 245, x - 23, 245, A2)
s.ar(300, 290, 300, 340, A2)
s.dia(300, 390, 240, 96, ['Matches', 'reference?'], '#fff7e6', A2, 18)
s.ar(420, 390, 508, 390, A2); s.t(464, 380, 'Yes', 17, A2, 'bold')
s.box(510, 360, 230, 60, ['In service'], '#dcfce7', GREEN, size=18)
s.ar(300, 438, 300, 468, A2); s.t(315, 460, 'No', 17, A2, 'bold', 'start')
s.box(150, 470, 300, 70, ['Pull insert, check tip', 'contact mark and depth'], '#fee2e2', RED, size=17)
fig(slug, 'spring-loaded-rtd-installation-steps-flowchart',
    'Spring loaded RTD installation flowchart from checking the well to verifying the reading',
    'Diagram by Instrumentation Blog of the seven installation steps for a spring loaded RTD, from bore checks and depth measurement to seating, wiring and comparing with a reference.',
    '7 Proven Steps to Install a Spring Loaded RTD', s.svg())

s = S(500, 'Spring compression formula card with two worked examples: 315 mm insert in 309 mm well and in 305 mm old well')
s.head('Spring Compression Check: Two Examples', A2)
s.t(400, 78, 'Compression C = L minus D', 20, A2, 'bold')
s.t(400, 106, 'Remaining travel = T minus C   (T = 10 mm)', 18, A)
def gauge(x, y, c, col):
    rect(s, x, y, 300, 26, '#ffffff', A2, 2, 4); rect(s, x, y, c * 30, 26, col, col, 0, 4)
    for k in range(0, 11, 2): s.t(x + k * 30, y + 46, str(k), 17, GREY)
for i, (ttl, lines, c, col, verdict, extra) in enumerate([
        ('Example 1: good fit', ['L = 315 mm, D = 309 mm', 'C = 315 minus 309 = 6.0 mm', 'Travel left = 4.0 mm'], 6, GREEN, 'OK: tip seated, reserve left', '4.0 mm left for thermal growth'),
        ('Example 2: old well', ['L = 315 mm, D = 305 mm', 'C = 10 mm, travel left 0', 'Plate will not seat'], 10, RED, 'Spring solid: order 310 mm', '310 mm insert: C = 5, 5 in reserve')]):
    x = 25 + i * 385
    rect(s, x, 130, 365, 340, L if i == 0 else '#fff1f2', col, 2.5, 12)
    s.t(x + 182, 165, ttl, 20, col, 'bold')
    for j, ln in enumerate(lines): s.t(x + 182, 205 + j * 30, ln, 17, A2)
    gauge(x + 32, 310, c, col)
    s.t(x + 182, 300, 'Spring compression, mm', 17, A2, 'bold')
    s.t(x + 182, 400, extra, 17, A2)
    s.t(x + 182, 440, verdict, 17, col, 'bold')
fig(slug, 'spring-loaded-rtd-spring-compression-infographic',
    'Spring loaded RTD compression formula with 6 mm and 10 mm worked examples',
    'Diagram by Instrumentation Blog of the spring compression check C equals L minus D, worked for a 315 mm insert giving 6 mm in a good well and 10 mm in an old one.',
    'Spring Compression Formula', s.svg())

# ================= 9. DP flow transmitter =================
slug = 'dp-flow-transmitter-calibration-5-point'
A, A2, L = '#a21caf', '#701a75', '#fae8ff'

s = S(490, 'DP flow transmitter calibration setup with 3 valve manifold, DP source on HP side, LP side vented, loop calibrator and HART communicator')
s.head('DP Flow Transmitter Calibration Setup', A2)
s.box(320, 80, 160, 110, ['DP flow', 'transmitter'], L, A2, size=18)
s.ln(360, 190, 360, 345, A2, 3); s.ln(440, 190, 440, 345, A2, 3)
rect(s, 320, 230, 160, 70, '#ffffff', A2, 2, 6, '6 4')
vvalve(s, 360, 280, A2); vvalve(s, 440, 280, A2)
s.ln(360, 250, 440, 250, A2, 2.5); hvalve(s, 400, 250, A2)
vvalve(s, 360, 328, A2, A2); vvalve(s, 440, 328, A2, A2)
s.t(400, 376, 'Root valves closed', 17, A2, 'bold'); s.t(400, 400, 'to orifice taps', 17, GREY)
s.ln(360, 210, 232, 210, A, 3); s.t(290, 200, 'HP', 17, A, 'bold')
s.box(30, 180, 200, 64, ['DP source', 'reference ±0.025%'], '#ffffff', A, size=17)
s.ln(440, 210, 500, 210, A2, 3); s.ln(500, 200, 500, 220, A2, 3); s.t(510, 216, 'LP side vented', 17, A2, 'bold', 'start')
s.t(498, 262, 'Equalise: true zero DP', 17, A2, 'bold', 'start')
s.ln(480, 100, 588, 100, RED, 3); s.ln(480, 120, 588, 120, '#111827', 3)
s.box(590, 70, 190, 64, ['Loop calibrator', 'mA meter'], '#ffffff', A2, size=17)
s.pl([(530, 100), (530, 172), (588, 172)], GREY, 2, False); s.pl([(560, 120), (560, 152), (588, 152)], GREY, 2, False)
dot(s, 530, 100, GREY, 4); dot(s, 560, 120, GREY, 4)
s.box(590, 140, 190, 46, ['HART communicator'], L, A2, size=17)
s.t(400, 445, 'Apply 0, 25, 50, 75 and 100% of DP span to the HP side', 17, A2, 'bold')
s.t(400, 472, 'Check range and square root mode with HART first', 17, GREY)
fig(slug, 'dp-flow-transmitter-calibration-setup-diagram',
    'DP flow transmitter calibration setup with 3 valve manifold, DP source, loop calibrator and HART',
    'Diagram by Instrumentation Blog of a DP flow transmitter calibration rig with root valves closed, manifold equalised, a reference DP source on the HP side and a loop calibrator.',
    'Before You Start: Calibration Equipment and Checks', s.svg())

s = S(520, 'Five point DP flow transmitter calibration flowchart with as found, trim and as left steps')
s.head('5 Point DP Flow Transmitter Calibration', A2)
steps = [['1. Isolate and equalise', 'zero DP gives 4.00 mA ±0.05'], ['2. Apply DP to HP side', '0, 25, 50, 75, 100% of span'], ['3. Record as found', 'mA and flow, do not adjust']]
for i, ln in enumerate(steps):
    y = 60 + i * 80
    s.box(40, y, 440, 62, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    s.ar(260, y + 62, 260, y + 78, A2)
s.dia(260, 345, 300, 96, ['All points', 'within ±0.5%?'], '#fff7e6', A2, 18)
s.ar(410, 345, 538, 345, A2); s.t(470, 335, 'No', 17, A2, 'bold')
s.box(540, 313, 240, 64, ['4. Adjust', 'sensor and output trim'], '#fee2e2', RED, size=17)
s.ar(260, 393, 260, 428, A2); s.t(275, 418, 'Yes', 17, A2, 'bold', 'start')
s.pl([(660, 377), (660, 461), (482, 461)], A2, 2.5)
s.box(40, 430, 440, 62, ['5. Record as left', 'recheck 5 points, sign the record'], '#dcfce7', GREEN, size=17)
rect(s, 520, 60, 260, 222, '#ffffff', A, 2.5, 10)
for i, (ln, b) in enumerate([('Acceptance', 1), ('±0.5% of span', 0), ('at each point', 0), ('', 0), ('Record both', 1), ('mA and flow', 0)]):
    if ln: s.t(650, 98 + i * 30, ln, 18, A2 if b else A, 'bold' if b else 'normal')
fig(slug, 'dp-flow-transmitter-5-point-calibration-flowchart',
    'DP flow transmitter 5 point calibration flowchart with as found, trim and as left readings',
    'Diagram by Instrumentation Blog of the five point DP flow transmitter calibration, checking 4.00 mA at zero DP, recording as found values, trimming if outside 0.5 percent and recording as left.',
    '5-Point DP Flow Transmitter Calibration Procedure', s.svg())

s = S(560, 'Expected mA chart for DP flow transmitter calibration: linear vs square root mode at 0, 25, 50, 75 and 100 percent DP')
s.head('Expected mA: Linear vs Square Root Mode', A2)
gx0, gx1, gy0, k = 100, 540, 440, 21.25
def gx(p): return gx0 + p / 100 * (gx1 - gx0)
def gy(m): return gy0 - (m - 4) * k
for m in (4, 8, 12, 16, 20):
    s.ln(gx0, gy(m), gx1, gy(m), '#e5e7eb', 1.5); s.t(gx0 - 10, gy(m) + 6, str(m), 17, GREY, 'normal', 'end')
for p in (0, 25, 50, 75, 100): s.t(gx(p), 466, str(p), 17, GREY)
s.ln(gx0, gy0, gx1, gy0, A2, 2.5); s.ln(gx0, gy0, gx0, 90, A2, 2.5)
s.t(gx0, 78, 'Output, mA', 17, A2, 'bold', 'start'); s.t(320, 494, 'DP, % of span', 17, A2, 'bold')
s.pl([(gx(0), gy(4)), (gx(100), gy(20))], '#2563eb', 3, False)
pts = [(gx(p), gy(4 + 16 * math.sqrt(p / 100))) for p in range(0, 101, 2)]
s.pl(pts, A, 3.5, False)
for p in (0, 25, 50, 75, 100):
    dot(s, gx(p), gy(4 + 16 * p / 100), '#2563eb', 6); dot(s, gx(p), gy(4 + 16 * math.sqrt(p / 100)), A, 6)
s.t(135, 150, 'Square root mode', 18, A, 'bold', 'start')
s.t(530, 410, 'Linear mode', 18, '#2563eb', 'bold', 'end')
table(s, 565, 90, [(70, 'DP%'), (75, 'Linear'), (75, 'Sqrt')],
      [('0', '4.00', '4.00'), ('25', '8.00', '12.00'), ('50', '12.00', '15.31'), ('75', '16.00', '17.86'), ('100', '20.00', '20.00')], A, A2, L, rh=44)
s.t(675, 392, 'I = 4 + 16 × √(DP%/100)', 17, A2, 'bold')
s.t(400, 535, 'At 25% DP: 12.00 mA in square root mode, 8.00 mA in linear mode', 17, A2, 'bold')
fig(slug, 'dp-flow-transmitter-expected-ma-chart',
    'Expected mA chart comparing linear and square root output at five DP calibration points',
    'Diagram by Instrumentation Blog of expected DP flow transmitter outputs at 0, 25, 50, 75 and 100 percent DP, where 25 percent gives 12.00 mA with square root extraction.',
    'Expected mA at Each Calibration Point', s.svg())

main()
