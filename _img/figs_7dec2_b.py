import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'
BLUE = '#2563eb'

def dot(s, x, y, c='#1a2b4a', r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def rect(s, x, y, w, h, fill='#ffffff', stroke='#1a2b4a', sw=2.5, rx=0, op=1):
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-width="{sw}"/>')
def circ(s, x, y, r, fill='#ffffff', stroke='#1a2b4a', sw=2.5):
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def earth(s, x, y, c='#1a2b4a'):
    s.ln(x - 18, y, x + 18, y, c, 3); s.ln(x - 11, y + 7, x + 11, y + 7, c, 3); s.ln(x - 4, y + 14, x + 4, y + 14, c, 3)
def diode_r(s, x, y, c='#1a2b4a'):
    """diode pointing right, anode at x, cathode at x+30"""
    s.raw(f'<polygon points="{x},{y-12} {x},{y+12} {x+24},{y}" fill="{c}" stroke="{c}" stroke-width="2"/>')
    s.ln(x + 26, y - 13, x + 26, y + 13, c, 3)
def resistor(s, x, y, w, c='#1a2b4a'):
    rect(s, x, y - 11, w, 22, '#ffffff', c, 2.5)

# ================= 1. Insulating gloves =================
slug = 'insulating-gloves-6-essential-classes-and-safe-testing-tips'
A, A2, L = '#c2410c', '#7c2d12', '#fff7ed'

def glove(s, cx, top, bot, fill, stroke):
    for i in range(4):
        rect(s, cx - 56 + i * 29, top + (0 if i in (1, 2) else 14), 25, 90, fill, stroke, 2, 11)
    rect(s, cx - 92, top + 120, 34, 80, fill, stroke, 2, 14)
    rect(s, cx - 62, top + 76, 124, 140, fill, stroke, 2, 18)
    if bot > top + 200: rect(s, cx - 70, top + 200, 140, bot - top - 200, fill, stroke, 2, 4)

s = S(560, 'Insulating gloves worn with leather protectors leaving a clear rubber gap at the cuff')
s.head('Rubber Glove, Leather Protector and the Cuff Gap', A2)
glove(s, 150, 80, 420, '#fde68a', A2)
s.t(150, 450, 'Rubber glove', 18, A2, 'bold'); s.t(150, 474, 'insulates', 17, GREY)
glove(s, 400, 80, 320, '#d6a77a', '#78350f')
s.t(400, 450, 'Leather protector', 18, '#78350f', 'bold'); s.t(400, 474, 'takes cuts and wear', 17, GREY)
glove(s, 650, 80, 420, '#fde68a', A2)
glove(s, 650, 80, 320, '#d6a77a', '#78350f')
s.ln(735, 320, 735, 420, A, 3); s.ln(727, 320, 743, 320, A, 3); s.ln(727, 420, 743, 420, A, 3)
s.t(650, 375, 'gap', 18, A2, 'bold')
s.t(650, 450, 'Worn together', 18, A2, 'bold'); s.t(650, 474, 'rubber shows at cuff', 17, GREY)
s.box(40, 495, 720, 50, ['Leather never reaches the cuff end, so it cannot bridge the rubber'], L, A, size=17, bold_first=False)
fig(slug, 'insulating-gloves-leather-protector-cuff-gap-diagram',
    'rubber insulating gloves with shorter leather protectors and clear cuff gap',
    'Diagram by Instrumentation Blog of a rubber insulating glove, its leather protector and how the protector stays shorter so rubber shows at the cuff.',
    'Leather Protectors and Correct Wearing', s.svg())

s = S(560, 'Air inflation test flowchart for insulating gloves before every use')
s.head('Air Inflation Test Before Every Use', A2)
row1 = [['1 Inspect outside', 'cuts, cracks, swelling'], ['2 Trap air', 'roll cuff to palm'], ['3 Squeeze, listen', 'leaks near your ear']]
for i, ln in enumerate(row1):
    s.box(30 + i * 260, 70, 220, 90, ln, L, A, size=17)
for i in range(2): s.ar(250 + i * 260, 115, 290 + i * 260, 115)
s.box(550, 210, 220, 90, ['4 Check fingers', 'and crotch bulges'], L, A, size=17)
s.box(290, 210, 220, 90, ['5 Turn inside out', 'check inner surface'], L, A, size=17)
s.ar(660, 160, 660, 210); s.ar(550, 255, 510, 255)
s.dia(400, 395, 300, 120, ['Any leak', 'or defect?'], '#ffedd5', A2, 18)
s.pl([(400, 300), (400, 335)])
s.pl([(250, 395), (150, 395), (150, 450)]); s.t(205, 385, 'Yes', 17, RED, 'bold')
s.pl([(550, 395), (650, 395), (650, 450)]); s.t(595, 385, 'No', 17, GREEN, 'bold')
s.box(40, 450, 220, 80, ['Remove from', 'service'], '#fee2e2', RED, size=18)
s.box(540, 450, 220, 80, ['Wear with', 'protectors, start'], '#dcfce7', GREEN, size=18)
fig(slug, 'insulating-gloves-air-inflation-test-flowchart',
    'insulating gloves air inflation test flowchart with inspect, trap air, squeeze and decide steps',
    'Diagram by Instrumentation Blog of the daily air inflation test: inspect, trap air, squeeze and listen, check fingers, turn inside out, then remove or use.',
    'Air Inflation Test Before Every Use', s.svg())

s = S(520, 'Six insulating glove classes with label colour, maximum AC and DC use voltage and proof test voltage')
s.head('6 Glove Classes and Voltage Ratings', A2)
cols = [(40, 'Class'), (170, 'Colour'), (330, 'Max AC'), (490, 'Max DC'), (650, 'Proof AC')]
rect(s, 30, 56, 740, 44, A2, A2, 2, 6)
for x, h in cols: s.t(x, 85, h, 18, '#ffffff', 'bold', 'start')
rows = [('00', 'Beige', '#e7d3b0', '500 V', '750 V', '2.5 kV'), ('0', 'Red', '#dc2626', '1000 V', '1500 V', '5 kV'),
        ('1', 'White', '#ffffff', '7500 V', '11250 V', '10 kV'), ('2', 'Yellow', '#facc15', '17000 V', '25500 V', '20 kV'),
        ('3', 'Green', '#16a34a', '26500 V', '39750 V', '30 kV'), ('4', 'Orange', '#f97316', '36000 V', '54000 V', '40 kV')]
for i, (c, n, col, ac, dc, pt) in enumerate(rows):
    y = 100 + i * 50
    rect(s, 30, y, 740, 50, L if i % 2 == 0 else '#ffffff', '#fed7aa', 1, 0)
    s.t(60, y + 32, c, 20, A2, 'bold', 'middle')
    rect(s, 170, y + 13, 26, 24, col, '#1a2b4a', 1.5, 4); s.t(206, y + 32, n, 18, '#1a2b4a', 'normal', 'start')
    s.t(330, y + 32, ac, 18, '#1a2b4a', 'bold', 'start'); s.t(490, y + 32, dc, 18, '#1a2b4a', 'normal', 'start'); s.t(650, y + 32, pt, 18, '#1a2b4a', 'normal', 'start')
s.box(30, 420, 740, 80, ['Pick the lowest class with max use voltage ≥ system voltage', 'Example: 11 kV AC feeder needs Class 2 (17000 V AC)'], '#ffffff', A, size=17)
fig(slug, 'insulating-gloves-classes-voltage-ratings-infographic',
    'insulating gloves classes 00 to 4 with colour, AC, DC and proof test voltages',
    'Diagram by Instrumentation Blog of the six glove classes from 00 to 4 with label colour, maximum AC and DC use voltage and proof test voltage.',
    'The 6 Insulating Gloves Classes and Voltage Ratings', s.svg())

# ================= 2. Insulation resistance test =================
slug = 'insulation-resistance-test-megger'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'

s = S(540, 'Insulation resistance test connection of a megger between motor winding and frame earth')
s.head('Megger Connected Between Winding and Earth', A2)
rect(s, 50, 90, 230, 190, L, A, 2.5, 12)
s.t(165, 130, 'Megger', 22, A2, 'bold'); s.t(165, 160, '500 to 5000 V DC', 17, GREY)
rect(s, 85, 180, 160, 50, '#ffffff', A2, 2, 6); s.t(165, 213, '800 MΩ', 20, A2, 'bold')
circ(s, 220, 258, 9, RED, RED, 1); circ(s, 110, 258, 9, '#1a2b4a', '#1a2b4a', 1)
s.t(232, 302, 'LINE', 17, RED, 'bold', 'start'); s.t(122, 302, 'EARTH', 17, '#1a2b4a', 'bold', 'start')
circ(s, 590, 185, 105, '#e5e7eb', '#374151', 3)
circ(s, 590, 185, 62, '#ffffff', A2, 2.5)
for k in range(6):
    a = k * math.pi / 3
    s.raw(f'<circle cx="{590 + 80*math.cos(a):.1f}" cy="{185 + 80*math.sin(a):.1f}" r="11" fill="#f59e0b" stroke="#92400e" stroke-width="2"/>')
s.t(590, 192, 'Winding', 18, A2, 'bold')
s.pl([(220, 258), (220, 318), (420, 318), (420, 140), (530, 140)], RED, 3, False); dot(s, 530, 140, RED)
s.pl([(110, 258), (110, 340), (590, 340), (590, 290)], '#1a2b4a', 3, False); dot(s, 590, 290)
s.t(605, 318, 'frame', 17, '#374151', 'bold', 'start')
earth(s, 590, 360)
s.ln(590, 340, 590, 360, '#1a2b4a', 3)
s.box(40, 400, 230, 110, ['Capacitive', 'charging current', 'fades in seconds'], '#ffffff', A, size=17)
s.box(285, 400, 230, 110, ['Absorption', 'current', 'fades over minutes'], '#ffffff', A, size=17)
s.box(530, 400, 230, 110, ['Leakage', 'current', 'stays, sets IR'], L, A2, size=17)
fig(slug, 'insulation-resistance-test-megger-connection-diagram',
    'insulation resistance test megger connection between motor winding and frame earth',
    'Diagram by Instrumentation Blog of a megger applying DC between a motor winding and its earthed frame, with the three parts of the test current.',
    'What Is an Insulation Resistance Test?', s.svg())

s = S(580, 'Insulation resistance test procedure flowchart with PI based decision')
s.head('Insulation Resistance Test Steps and Decision', A2)
steps = [['1 Isolate', 'lockout, discharge'], ['2 Select voltage', 'connect the leads'], ['3 Apply, record', '30 s, 1 and 10 min'], ['4 Correct to 40 °C', 'discharge again']]
for i, ln in enumerate(steps):
    s.box(15 + i * 195, 70, 185, 90, ln, L, A, size=17)
    if i < 3: s.ar(200 + i * 195, 115, 210 + i * 195, 115)
s.pl([(692, 160), (692, 190), (400, 190), (400, 215)])
s.dia(400, 275, 300, 110, ['PI = R10 min', '÷ R1 min'], '#ede9fe', A2, 18)
s.pl([(250, 275), (135, 275), (135, 380)]); s.pl([(400, 330), (400, 380)]); s.pl([(550, 275), (665, 275), (665, 380)])
s.t(190, 265, '2 or more', 17, GREEN, 'bold'); s.t(470, 362, '1 to 2', 17, '#b45309', 'bold'); s.t(608, 265, 'below 1', 17, RED, 'bold')
s.box(30, 380, 210, 110, ['Good', 'return to service', 'record the trend'], '#dcfce7', GREEN, size=17)
s.box(295, 380, 210, 110, ['Questionable', 'clean and dry', 'then retest'], '#fef3c7', '#b45309', size=17)
s.box(560, 380, 210, 110, ['Poor', 'do not energize', 'repair or rewind'], '#fee2e2', RED, size=17)
s.t(400, 535, 'Never compare readings taken at different test voltages', 17, GREY)
fig(slug, 'insulation-resistance-test-procedure-pi-flowchart',
    'insulation resistance test procedure flowchart from isolation to PI decision',
    'Diagram by Instrumentation Blog of the four test steps, then the PI decision: 2 or more is good, 1 to 2 needs drying, below 1 means repair.',
    '4 Foolproof Steps to Perform the Test', s.svg())

s = S(540, 'Insulation resistance readings at 30 s, 1 min and 10 min with DAR, PI and 40 degree correction')
s.head('PI, DAR and 40 °C Correction Example', A2)
s.ln(70, 450, 370, 450, '#1a2b4a', 2.5); s.ln(70, 450, 70, 90, '#1a2b4a', 2.5)
bars = [(110, 600, '30 s'), (200, 800, '1 min'), (290, 2000, '10 min')]
for x, v, lab in bars:
    h = v / 2000 * 320
    rect(s, x - 32, 450 - h, 64, h, A if lab != '10 min' else A2, A2, 1.5, 3)
    s.t(x, 440 - h, f'{v}', 18, A2, 'bold'); s.t(x, 478, lab, 17)
s.t(220, 510, 'Readings in MΩ at 30 °C', 17, GREY)
s.box(420, 70, 350, 100, ['DAR = R60 s ÷ R30 s', '800 ÷ 600 = 1.33'], L, A, size=18)
s.box(420, 190, 350, 100, ['PI = R10 min ÷ R1 min', '2000 ÷ 800 = 2.5, good'], L, A, size=18)
s.box(420, 310, 350, 130, ['R40 = Rt × 0.5^((40 − t) ÷ 10)', '800 × 0.5 = 400 MΩ', 'at 40 °C'], '#ffffff', A2, size=17)
s.t(595, 480, 'Resistance halves per 10 °C rise', 17, GREY)
fig(slug, 'insulation-resistance-test-pi-dar-example-infographic',
    'insulation resistance test PI and DAR worked example with temperature correction',
    'Diagram by Instrumentation Blog of readings of 600, 800 and 2000 MΩ giving DAR 1.33, PI 2.5 and a 400 MΩ one minute value at 40 °C.',
    'PI, DAR and Temperature Correction Formula', s.svg())

# ================= 3. Magnetic flow meter troubleshooting =================
slug = 'magnetic-flow-meter-troubleshooting'
A, A2, L = '#0369a1', '#0c4a6e', '#f0f9ff'

s = S(560, 'Magnetic flow meter installation with earth rings, grounding and straight pipe runs')
s.head('Mag Meter Grounding and Straight Runs', A2)
rect(s, 40, 300, 720, 60, '#e0f2fe', '#64748b', 2)
s.ar(70, 330, 150, 330, A2, 3); s.t(110, 320, 'Flow', 17, A2, 'bold')
rect(s, 290, 255, 12, 150, '#94a3b8', '#334155', 2); rect(s, 498, 255, 12, 150, '#94a3b8', '#334155', 2)
rect(s, 279, 265, 9, 130, '#f59e0b', '#92400e', 2); rect(s, 512, 265, 9, 130, '#f59e0b', '#92400e', 2)
rect(s, 302, 270, 196, 120, '#ffffff', A, 2.5, 8)
s.t(400, 318, 'Flowtube', 18, A2, 'bold'); s.t(400, 344, 'electrodes 3 and 9', 17, GREY)
rect(s, 340, 120, 120, 70, L, A, 2.5, 8); s.t(400, 152, 'Transmitter', 17, A2, 'bold'); s.t(400, 176, 'mV signal', 17, GREY)
s.ln(400, 190, 400, 270, A, 4)
s.ln(60, 230, 270, 230, A, 2); s.ln(60, 220, 60, 240, A, 2); s.ln(270, 220, 270, 240, A, 2)
s.t(165, 220, '5D upstream', 18, A2, 'bold')
s.ln(530, 230, 740, 230, A, 2); s.ln(530, 220, 530, 240, A, 2); s.ln(740, 220, 740, 240, A, 2)
s.t(635, 220, '2D downstream', 18, A2, 'bold')
s.pl([(283, 395), (283, 430), (517, 430), (517, 395)], GREEN, 3, False)
s.ln(400, 430, 400, 455, GREEN, 3); earth(s, 400, 455, GREEN)
s.t(250, 470, 'Earth ring', 17, '#92400e', 'bold', 'end'); s.t(550, 470, 'Earth ring', 17, '#92400e', 'bold', 'start')
s.box(40, 495, 720, 50, ['Earth rings to pipe earth under 1 Ω, mandatory on plastic or lined pipe'], L, A, size=17, bold_first=False)
fig(slug, 'magnetic-flow-meter-troubleshooting-grounding-diagram',
    'magnetic flow meter earth rings, grounding and 5D 2D straight pipe installation',
    'Diagram by Instrumentation Blog of a mag flowtube with earth rings bonded to earth, the transmitter and 5D upstream and 2D downstream straight pipe.',
    'Grounding: The Most Critical Installation Requirement', s.svg())

s = S(575, 'Magnetic flow meter troubleshooting decision flowchart by symptom')
s.head('Mag Flow Fault Finding by Symptom', A2)
s.box(170, 56, 300, 64, ['Pipe full, conductivity', '≥ 5 µS/cm?'], L, A, size=17, bold_first=False)
s.pl([(470, 88), (560, 88)]); s.t(515, 80, 'No', 17, RED, 'bold')
s.box(560, 56, 220, 64, ['Vent, prime pipe,', 'check fluid'], '#fee2e2', RED, size=17, bold_first=False)
qs = [(['Drifts at', 'zero flow?'], ['Grounding, zero trim,', '0.5% low flow cutoff']),
      (['Noisy or', 'erratic?'], ['Earth rings, cable', 'away from VFD']),
      (['Reads high', 'or low?'], ['Bore setting,', 'straight run, K factor']),
      (['DCS shows', 'bad quality?'], ['Loop: 12 V min at', 'transmitter, 20 mA'])]
s.ar(320, 120, 320, 150); s.t(335, 142, 'Yes', 17, GREEN, 'bold', 'start')
for i, (q, fx) in enumerate(qs):
    cy = 195 + i * 105
    s.dia(320, cy, 220, 90, q, '#fff7e6', A2, 17)
    s.ar(430, cy, 520, cy); s.t(475, cy - 8, 'Yes', 17, GREEN, 'bold')
    s.box(520, cy - 38, 260, 76, fx, '#ffffff', A, size=17, bold_first=False)
    if i < 3: s.ar(320, cy + 45, 320, cy + 60); s.t(300, cy + 58, 'No', 17, RED, 'bold', 'end')
fig(slug, 'magnetic-flow-meter-troubleshooting-fault-flowchart',
    'magnetic flow meter troubleshooting flowchart for drift, noise, span error and loop faults',
    'Diagram by Instrumentation Blog of a symptom based fault path for a mag meter: full pipe and conductivity first, then drift, noise, span and loop faults.',
    '8 Common Faults: Symptoms, Causes and Fixes', s.svg())

s = S(520, 'Key numbers for magnetic flow meter troubleshooting')
s.head('Mag Meter Requirements in Numbers', A2)
cards = [(['5 µS/cm', 'minimum fluid', 'conductivity'], L), (['20 µS/cm', 'recommended', 'conductivity'], '#ffffff'),
         (['5D and 2D', 'upstream and', 'downstream run'], L), (['3 and 9', "o'clock electrodes", 'horizontal pipe'], '#ffffff')]
for i, (ln, f) in enumerate(cards):
    x = 30 + (i % 2) * 375; y = 60 + (i // 2) * 130
    s.box(x, y, 365, 115, ln, f, A, size=18)
s.box(30, 330, 740, 160, ['Maximum loop resistance = (V supply − 12) ÷ 0.020', 'Example: 24 V supply gives (24 − 12) ÷ 0.020 = 600 Ω',
                         'Low flow cutoff about 0.5% of range', 'Electrode impedances within 10% of each other'], '#ffffff', A2, size=17)
fig(slug, 'magnetic-flow-meter-troubleshooting-key-numbers-infographic',
    'mag flow meter requirements infographic with conductivity, straight run and loop resistance',
    'Diagram by Instrumentation Blog of mag meter checks: 5 µS/cm conductivity, 5D and 2D straight run, 3 and 9 o clock electrodes and loop resistance.',
    'Magnetic Flow Meter Troubleshooting: What a Mag Flow Meter Requires', s.svg())

# ================= 4. Maximum demand =================
slug = 'maximum-demand-calculation-diversity'
A, A2, L = '#047857', '#064e3b', '#ecfdf5'

s = S(540, 'Transformer feeding three load groups with connected load and demand factor')
s.head('Load Groups Feeding One Transformer', A2)
circ(s, 385, 100, 34, '#ffffff', A2, 3); circ(s, 415, 100, 34, '#ffffff', A2, 3)
s.t(560, 96, 'Transformer', 18, A2, 'bold', 'start'); s.t(560, 120, '230.4 kVA demand', 17, GREY, 'normal', 'start')
s.ln(400, 134, 400, 190, A2, 3)
rect(s, 380, 166, 40, 24, '#ffffff', A2, 2.5); s.t(240, 185, 'Main incomer', 17, A2, 'bold', 'end')
s.ln(100, 210, 700, 210, A2, 7); s.ln(400, 190, 400, 210, A2, 3)
s.t(730, 216, 'Bus', 17, A2, 'bold')
grp = [('Motors', '200 kW', '× 0.8', '160 kW'), ('Lighting', '50 kW', '× 0.9', '45 kW'), ('Sockets', '60 kW', '× 0.5', '30 kW')]
for i, (n, c, d, r) in enumerate(grp):
    x = 150 + i * 250
    s.ln(x, 210, x, 260, A2, 3)
    s.box(x - 110, 260, 220, 130, [n, 'connected ' + c, 'demand factor ' + d[2:], '= ' + r], L, A, size=17)
s.box(60, 420, 680, 90, ['Sum 235 kW ÷ diversity 1.2 = 195.8 kW', '195.8 kW ÷ 0.85 power factor = 230.4 kVA'], '#ffffff', A2, size=18)
fig(slug, 'maximum-demand-calculation-load-groups-diagram',
    'maximum demand calculation diagram of transformer, bus and three load groups',
    'Diagram by Instrumentation Blog of a transformer bus feeding motors, lighting and sockets, each reduced by its demand factor before diversity is applied.',
    'What Is Maximum Demand Calculation?', s.svg())

s = S(530, 'Maximum demand calculation steps from load list to transformer size')
s.head('From Load List to Transformer Size', A2)
st = [['Load list', 'all ratings, 310 kW'], ['Utilization', 'actual running kW'], ['Demand factor', 'per group, 235 kW'],
      ['Diversity 1.2', 'system 195.8 kW'], ['Power factor 0.85', '230.4 kVA'], ['Add growth 20%', 'pick 315 kVA']]
for i, ln in enumerate(st):
    col, row = i % 3, i // 3
    x = 30 + col * 260 if row == 0 else 30 + (2 - col) * 260
    y = 75 if row == 0 else 260
    s.box(x, y, 220, 100, ln, L if i % 2 == 0 else '#ffffff', A, size=17)
s.ar(250, 125, 290, 125); s.ar(510, 125, 550, 125); s.ar(660, 175, 660, 260); s.ar(550, 310, 510, 310); s.ar(290, 310, 250, 310)
s.box(30, 400, 740, 100, ['Before step 1', 'Leave out standby motors that never run together with duty units', 'Round up to the next standard rating'], '#fff7e6', '#b45309', size=17)
fig(slug, 'maximum-demand-calculation-steps-flowchart',
    'maximum demand calculation steps flowchart from load list to 315 kVA transformer',
    'Diagram by Instrumentation Blog of the steps: load list, utilization, demand factor, diversity, power factor and growth, ending at a 315 kVA transformer.',
    'How the Factors Fit Together', s.svg())

s = S(520, 'Bar chart from connected load to maximum demand in kW and kVA')
s.head('Connected Load vs Maximum Demand', A2)
items = [('Connected load', 310, 'kW', '#94a3b8'), ('After demand factors', 235, 'kW', A), ('Maximum demand', 195.8, 'kW', A2), ('Demand in kVA', 230.4, 'kVA', '#b45309')]
for i, (n, v, u, c) in enumerate(items):
    y = 80 + i * 80
    s.t(250, y + 33, n, 18, '#1a2b4a', 'bold', 'end')
    w = v / 310 * 400
    rect(s, 270, y + 8, w, 40, c, c, 1, 4)
    s.t(280 + w, y + 35, f'{v:g} {u}', 18, '#1a2b4a', 'bold', 'start')
s.box(40, 410, 720, 90, ['Maximum demand = Σ (load × demand factor) ÷ diversity', 'kVA = kW ÷ power factor'], L, A, size=18)
fig(slug, 'maximum-demand-calculation-worked-example-chart',
    'maximum demand calculation chart comparing 310 kW connected load with 195.8 kW demand',
    'Diagram by Instrumentation Blog of the worked example: 310 kW connected, 235 kW after demand factors, 195.8 kW maximum demand and 230.4 kVA.',
    'Maximum Demand Calculation Formula With Example', s.svg())

# ================= 5. PLC data move =================
slug = 'plc-data-move-instructions'
A, A2, L = '#be185d', '#831843', '#fdf2f8'

def cell(s, x, y, txt, f='#ffffff', w=110, c=A2):
    rect(s, x, y, w, 40, f, c, 2, 4); s.t(x + w / 2, y + 27, txt, 17, '#1a2b4a', 'bold')

s = S(580, 'Memory view of MOV, FILL and COP data move instructions')
s.head('What MOV, FILL and COP Do in Memory', A2)
s.t(40, 92, 'MOV', 22, A, 'bold', 'start')
cell(s, 140, 66, '75.0', L); s.t(195, 128, 'HMI_Setpoint', 17, GREY)
s.ar(260, 86, 420, 86, A, 3); s.t(340, 76, 'one value', 17, A2, 'bold')
cell(s, 430, 66, '75.0'); s.t(485, 128, 'PID_SP', 17, GREY)
s.t(560, 92, 'source unchanged', 17, GREY, 'normal', 'start')
s.ln(30, 150, 770, 150, '#e5e7eb', 2)
s.t(40, 216, 'FILL', 22, A, 'bold', 'start')
cell(s, 140, 190, '0', L, 70); s.t(175, 252, 'Source', 17, GREY)
s.ar(220, 210, 290, 210, A, 3)
for i, lab in enumerate(['0', '0', '0', '...', '0']):
    cell(s, 300 + i * 90, 190, lab, '#ffffff', 80)
s.t(340, 252, '[0]', 17, GREY); s.t(700, 252, '[49]', 17, GREY)
s.t(520, 280, 'Alarm_Array, Length 50', 17, A2, 'bold')
s.ln(30, 300, 770, 300, '#e5e7eb', 2)
s.t(40, 370, 'COP', 22, A, 'bold', 'start')
vals = ['[0]', '[1]', '[2]', '...', '[9]']
for i, v in enumerate(vals):
    cell(s, 140 + i * 66, 345, v, L, 60)
s.t(285, 412, 'Recipe_A[0..9]', 17, GREY)
s.ar(470, 365, 520, 365, A, 3)
for i, v in enumerate(vals):
    cell(s, 530 + i * 48, 345, v, '#ffffff', 44)
s.t(650, 412, 'Active_Recipe', 17, GREY)
s.box(40, 450, 720, 100, ['All three run every scan while the rung is true', 'Add a one shot (OSR) to copy only once per rising edge'], '#ffffff', A, size=17)
fig(slug, 'plc-data-move-instructions-memory-diagram',
    'PLC data move instructions MOV, FILL and COP shown as memory cells',
    'Diagram by Instrumentation Blog of MOV copying 75.0 to PID_SP, FILL writing 0 into 50 alarm elements and COP copying a 10 element recipe.',
    'PLC Data Move Instructions MOV FILL COP: What Each One Does', s.svg())

s = S(560, 'Flowchart for choosing MOV, FILL or COP in a PLC program')
s.head('Which Data Move Instruction to Use?', A2)
s.dia(250, 120, 300, 100, ['Write how many', 'values?'], '#fff7e6', A2, 17)
s.pl([(400, 120), (530, 120)]); s.t(465, 110, 'One', 17, A2, 'bold')
s.box(530, 85, 240, 70, ['MOV', 'setpoint to PID'], L, A, size=17)
s.ar(250, 170, 250, 215); s.t(265, 200, 'Many', 17, A2, 'bold', 'start')
s.dia(250, 275, 300, 110, ['Same value', 'in every element?'], '#fff7e6', A2, 17)
s.pl([(400, 275), (530, 275)]); s.t(465, 265, 'Yes', 17, GREEN, 'bold')
s.box(530, 240, 240, 70, ['FILL', 'clear 50 alarms'], L, A, size=17)
s.ar(250, 330, 250, 380); s.t(265, 365, 'No, a block', 17, A2, 'bold', 'start')
s.box(130, 380, 240, 70, ['COP', 'load 10 recipe values'], L, A, size=17)
s.box(420, 380, 350, 70, ['Need the copy once only?', 'add a one shot (OSR) first'], '#fff7e6', '#b45309', size=17)
s.box(30, 480, 740, 50, ['MOV and COP never clear the source tag or array'], '#ffffff', A, size=17, bold_first=False)
fig(slug, 'plc-data-move-instructions-selection-flowchart',
    'flowchart to choose PLC MOV, FILL or COP instruction',
    'Diagram by Instrumentation Blog of choosing a data move instruction: MOV for one value, FILL for one value in many elements, COP for a block.',
    'Real Applications of MOV FILL COP in PLC Programs', s.svg())

s = S(480, 'MOV vs FILL vs COP comparison table')
s.head('MOV vs FILL vs COP', A2)
hdr = ['', 'MOV', 'FILL', 'COP']
xs = [40, 250, 430, 610]
rect(s, 30, 56, 740, 44, A2, A2, 2, 6)
for x, h in zip(xs, hdr): s.t(x, 85, h, 19, '#ffffff', 'bold', 'start')
rws = [('Copies', 'one value', 'one value to all', 'array block'),
       ('Length', 'not used', 'required', 'required'), ('Source cleared', 'no', 'n/a', 'no'),
       ('Example', '75.0 to PID', '0 into 50 alarms', '10 recipe values'),
       ('Runs', 'every true scan', 'every true scan', 'every true scan')]
for i, r in enumerate(rws):
    y = 100 + i * 56
    rect(s, 30, y, 740, 56, L if i % 2 == 0 else '#ffffff', L, 0, 0)
    for j, (x, v) in enumerate(zip(xs, r)):
        s.t(x, y + 35, v, 18, A2 if j == 0 else '#1a2b4a', 'bold' if j == 0 else 'normal', 'start')
s.t(400, 420, 'Source and destination data types must be compatible', 17, GREY)
s.t(400, 450, 'FILL with 0 clears an array in one rung', 17, GREY)
fig(slug, 'plc-data-move-instructions-comparison-infographic',
    'MOV vs FILL vs COP comparison of length, source and typical use',
    'Diagram by Instrumentation Blog comparing MOV, FILL and COP by what they copy, the Length parameter, source clearing and a typical example.',
    'MOV vs FILL vs COP: Side by Side', s.svg())

# ================= 6. High speed counter =================
slug = 'plc-high-speed-counter-encoder'
A, A2, L = '#4338ca', '#312e81', '#eef2ff'

def sq(s, y0, hi, start_hi, edges, x0, x1, c):
    pts = []; lvl = start_hi; x = x0
    pts.append((x0, y0 - (hi if lvl else 0)))
    for e in edges:
        pts.append((e, y0 - (hi if lvl else 0))); lvl = not lvl; pts.append((e, y0 - (hi if lvl else 0)))
    pts.append((x1, y0 - (hi if lvl else 0)))
    s.pl(pts, c, 3, False)

s = S(540, 'Quadrature encoder A and B signals 90 degrees apart with x4 count edges and Z index pulse')
s.head('Quadrature Signals and x4 Counting', A2)
x0 = 120
s.t(80, 140, 'A', 22, A, 'bold'); s.t(80, 250, 'B', 22, '#b45309', 'bold'); s.t(80, 360, 'Z', 22, GREEN, 'bold')
sq(s, 150, 50, False, [160, 280, 400, 520, 640], x0, 740, A)
sq(s, 260, 50, False, [220, 340, 460, 580, 700], x0, 740, '#b45309')
sq(s, 370, 50, False, [400, 430], x0, 740, GREEN)
for i, e in enumerate([400, 460, 520, 580]):
    s.ln(e, 90, e, 395, '#9ca3af', 1.5, '4 4')
    circ(s, e, 420, 15, A, A, 1); s.t(e, 426, str(i + 1), 17, '#ffffff', 'bold')
s.t(250, 426, 'x4 counts', 18, A2, 'bold')
s.ln(160, 175, 220, 175, A2, 2); s.t(190, 198, '90°', 17, A2, 'bold')
s.box(40, 455, 720, 70, ['A leads B: count up.  B leads A: count down.', 'Z gives one pulse per revolution for homing'], L, A, size=17)
fig(slug, 'high-speed-counter-quadrature-x4-signals-diagram',
    'high speed counter quadrature encoder A B signals with x4 edges and Z pulse',
    'Diagram by Instrumentation Blog of encoder channels A and B 90 degrees apart, the four counted edges per cycle in x4 mode and the Z index pulse.',
    'Counting Modes', s.svg())

s = S(590, 'High speed counter encoder setup flowchart')
s.head('High Speed Counter Setup Steps', A2)
s.box(250, 56, 300, 64, ['1 Frequency at max speed', 'PPR × RPM ÷ 60'], L, A, size=17)
s.ar(400, 120, 400, 140)
s.dia(400, 195, 300, 110, ['Below input limit', 'with 20% margin?'], '#fff7e6', A2, 17)
s.ar(250, 195, 212, 195); s.t(232, 182, 'No', 17, RED, 'bold')
s.box(20, 158, 190, 74, ['Lower PPR encoder', 'or motion module'], '#fee2e2', RED, size=17, bold_first=False)
s.pl([(400, 250), (400, 266), (150, 266), (150, 285)]); s.t(415, 264, 'Yes', 17, GREEN, 'bold', 'start')
s.box(40, 285, 220, 76, ['2 Match signal', '24 V HTL or 5 V'], L, A, size=17)
s.box(290, 285, 220, 76, ['3 Shielded', 'twisted pair'], L, A, size=17)
s.box(540, 285, 220, 76, ['4 Configure mode', 'x1, x2 or x4, presets'], L, A, size=17)
s.ar(260, 323, 290, 323); s.ar(510, 323, 540, 323)
s.pl([(650, 361), (650, 395), (400, 395), (400, 420)])
s.dia(400, 470, 340, 100, ['5 Turn by hand:', 'direction correct?'], '#fff7e6', A2, 17)
s.ar(570, 470, 620, 470); s.t(595, 458, 'Yes', 17, GREEN, 'bold')
s.box(620, 440, 150, 60, ['Run'], '#dcfce7', GREEN, size=18)
s.pl([(230, 470), (130, 470), (130, 500)]); s.t(180, 460, 'No', 17, RED, 'bold')
s.box(20, 500, 220, 70, ['Swap A and B or', 'invert direction'], '#fee2e2', RED, size=17, bold_first=False)
fig(slug, 'high-speed-counter-encoder-setup-flowchart',
    'high speed counter encoder setup flowchart from frequency check to direction test',
    'Diagram by Instrumentation Blog of setting up an encoder on a PLC high speed counter: frequency check, signal match, shielded cable, mode and direction test.',
    '5 Practical High Speed Counter Setup Steps', s.svg())

s = S(520, 'Encoder frequency formula with 1024 PPR at 3000 RPM example against a 100 kHz input')
s.head('Encoder Frequency Check Example', A2)
s.box(40, 60, 720, 60, ['Input frequency = PPR × RPM ÷ 60'], A, A2, '#ffffff', size=20)
s.box(40, 140, 350, 110, ['1024 × 3000 ÷ 60', '= 51.2 kHz', 'per channel'], L, A, size=18)
s.box(410, 140, 350, 110, ['x4 decoding', '51.2 × 4', '= 204.8 k counts/s'], L, A, size=18)
s.t(60, 300, '0', 17, GREY, 'normal', 'start'); s.t(740, 300, '100 kHz', 17, GREY, 'normal', 'end')
rect(s, 60, 310, 680, 40, '#e5e7eb', '#9ca3af', 1.5, 6)
rect(s, 60, 310, 680 * 0.512, 40, A, A, 1, 6)
s.ln(60 + 680 * 0.8, 300, 60 + 680 * 0.8, 360, RED, 3, '6 4')
s.t(60 + 680 * 0.256, 337, '51.2 kHz', 18, '#ffffff', 'bold')
s.t(60 + 680 * 0.8, 385, '80 kHz, 20% margin', 17, RED, 'bold')
s.box(40, 410, 720, 90, ['Normal input on a 10 ms scan sees only about 50 Hz', 'Limit applies per channel, not to the x4 count rate'], '#ffffff', A2, size=17)
fig(slug, 'high-speed-counter-encoder-frequency-infographic',
    'high speed counter encoder frequency example 1024 PPR at 3000 RPM gives 51.2 kHz',
    'Diagram by Instrumentation Blog of the encoder check: 1024 PPR at 3000 RPM gives 51.2 kHz, 204.8 k counts per second in x4, inside 100 kHz.',
    'Encoder Frequency Formula', s.svg())

# ================= 7. PLC memory addressing =================
slug = 'plc-memory-addressing'
A, A2, L = '#0e7490', '#164e63', '#ecfeff'

s = S(540, 'Nested PLC memory: double word MD0 holding words MW0 and MW2 and bytes MB0 to MB3')
s.head('Bits, Bytes, Words and a Double Word', A2)
rect(s, 40, 60, 720, 60, A2, A2, 2, 8); s.t(400, 98, 'MD0, double word, 32 bits', 20, '#ffffff', 'bold')
rect(s, 40, 135, 355, 55, A, A, 2, 8); s.t(217, 170, 'MW0, word, 16 bits', 18, '#ffffff', 'bold')
rect(s, 405, 135, 355, 55, A, A, 2, 8); s.t(582, 170, 'MW2, word, 16 bits', 18, '#ffffff', 'bold')
for i in range(4):
    x = 40 + i * 182.5
    rect(s, x, 205, 172, 50, L, A, 2, 8); s.t(x + 86, 237, f'MB{i}, byte', 18, A2, 'bold')
s.t(400, 300, 'Byte MB0 holds 8 bits', 18, A2, 'bold')
for b in range(8):
    x = 60 + b * 87
    rect(s, x, 320, 78, 56, '#ffffff', A, 2, 6)
    s.t(x + 39, 355, f'M0.{7 - b}', 17, A2, 'bold')
s.t(99, 400, 'most significant', 17, GREY); s.t(708, 400, 'least', 17, GREY)
s.box(40, 430, 720, 90, ['Same 32 bits seen four ways: MD0 = MW0 + MW2 = MB0 to MB3', 'Writing MB1 also changes MW0 and MD0'], '#ffffff', A2, size=17)
fig(slug, 'plc-memory-addressing-bit-byte-word-diagram',
    'PLC memory addressing nesting of bits, bytes MB0 to MB3, words and MD0',
    'Diagram by Instrumentation Blog of Siemens style nesting: MD0 holds MW0 and MW2, which hold bytes MB0 to MB3, each made of eight bits.',
    'Visualizing the Nested Structure', s.svg())

s = S(585, 'Flowchart for reliable PLC memory addressing')
s.head('Reliable Addressing Step by Step', A2)
s.box(250, 56, 300, 64, ['1 Learn the addressing', 'style of the platform'], L, A, size=17)
s.ar(400, 120, 400, 140)
s.dia(400, 195, 320, 110, ['Byte addressable,', 'like Siemens?'], '#fff7e6', A2, 17)
s.pl([(560, 195), (650, 195), (650, 240)]); s.t(600, 185, 'Yes', 17, GREEN, 'bold')
s.box(530, 240, 250, 76, ['Never mix byte and', 'word writes in one area'], '#fef3c7', '#b45309', size=17, bold_first=False)
s.pl([(240, 195), (150, 195), (150, 240)]); s.t(195, 185, 'No', 17, RED, 'bold')
s.box(30, 240, 250, 76, ['File based N7:0 or', 'tag based names'], '#ffffff', A, size=17, bold_first=False)
s.pl([(150, 316), (150, 350), (400, 350)], A2, 2.5, False); s.pl([(650, 316), (650, 350), (400, 350), (400, 370)])
s.box(250, 370, 300, 60, ['2 Plan the memory map'], L, A, size=17)
s.ar(400, 430, 400, 450)
s.dia(400, 495, 320, 90, ['Data shared with', 'another platform?'], '#fff7e6', A2, 17)
s.pl([(560, 495), (620, 495)]); s.t(590, 485, 'Yes', 17, GREEN, 'bold')
s.box(620, 460, 160, 70, ['Check', 'byte order'], '#fef3c7', '#b45309', size=17)
s.pl([(240, 495), (180, 495)]); s.t(210, 485, 'No', 17, RED, 'bold')
s.box(20, 460, 160, 70, ['Document,', 'test value'], '#dcfce7', GREEN, size=17)
s.pl([(700, 530), (700, 560), (100, 560), (100, 532)])
fig(slug, 'plc-memory-addressing-steps-flowchart',
    'PLC memory addressing flowchart for overlap and byte order checks',
    'Diagram by Instrumentation Blog of reliable addressing: learn the style, avoid byte and word overlap, plan the map, check byte order, document and test.',
    'A Step-by-Step Approach to Reliable Addressing', s.svg())

s = S(490, 'Address conversion worked example for word 3 bit 5')
s.head('Example: Where Is Word 3, Bit 5?', A2)
st = [('Absolute bit', '3 × 16 + 5', '= 53'), ('Byte', 'floor(53 ÷ 8)', '= 6'), ('Bit in byte', '53 mod 8', '= 5'), ('Double word', 'floor(3 ÷ 2)', '= 1')]
for i, (a, b, c) in enumerate(st):
    x = 20 + i * 195
    s.box(x, 80, 175, 150, [a, b, c], L if i % 2 == 0 else '#ffffff', A, size=18)
    if i < 3: s.ar(x + 175, 155, x + 195, 155)
s.box(60, 270, 680, 70, ['Word 3, Bit 5 = Byte 6, Bit 5, inside Double Word 1'], A, A2, '#ffffff', size=19)
s.t(400, 390, 'Sizes: bit 1, byte 8, word 16, double word 32 bits', 18, A2, 'bold')
s.t(400, 430, 'Big endian stores the most significant byte first', 17, GREY)
s.t(400, 460, 'Little endian stores the least significant byte first', 17, GREY)
fig(slug, 'plc-memory-addressing-conversion-example-infographic',
    'PLC memory addressing worked example converting word 3 bit 5 to byte 6 bit 5',
    'Diagram by Instrumentation Blog of converting Word 3, Bit 5 to absolute bit 53, byte 6, bit 5 in that byte and double word 1.',
    'Let Us Take an Example', s.svg())

# ================= 8. Power distribution =================
slug = 'power-distribution-system-radial-ring'
A, A2, L = '#b91c1c', '#7f1d1d', '#fef2f2'

def sub(s, x, y, lab):
    rect(s, x - 34, y - 22, 68, 44, L, A, 2.5, 6); s.t(x, y + 6, lab, 17, A2, 'bold')

s = S(540, 'Radial and ring main power distribution system layouts compared')
s.head('Radial vs Ring Main Layout', A2)
s.t(200, 80, 'Radial', 22, A2, 'bold'); s.t(600, 80, 'Ring main', 22, A2, 'bold')
rect(s, 140, 100, 120, 50, A2, A2, 2, 6); s.t(200, 132, 'Source', 18, '#ffffff', 'bold')
s.ln(200, 150, 200, 420, A, 4)
for i, y in enumerate([210, 290, 370]):
    s.ln(200, y, 290, y, A, 3); sub(s, 324, y, f'S{i + 1}')
s.ln(380, 60, 380, 470, '#e5e7eb', 2)
rect(s, 540, 100, 120, 50, A2, A2, 2, 6); s.t(600, 132, 'Source', 18, '#ffffff', 'bold')
s.pl([(560, 150), (470, 150), (470, 400), (600, 400)], A, 4, False)
s.pl([(640, 150), (730, 150), (730, 400), (640, 400)], A, 4, False)
for i, (x, y) in enumerate([(470, 230), (730, 230), (470, 330)]):
    sub(s, x, y, f'S{i + 1}')
rect(s, 610, 388, 24, 24, '#ffffff', A2, 2.5); s.ln(612, 410, 632, 390, A2, 2.5)
s.t(622, 440, 'normally open point', 17, A2, 'bold')
s.box(30, 465, 340, 60, ['Fault cuts all loads below it'], '#ffffff', A, size=17, bold_first=False)
s.box(430, 465, 340, 60, ['Each substation fed two ways'], '#ffffff', A, size=17, bold_first=False)
fig(slug, 'power-distribution-system-radial-vs-ring-diagram',
    'power distribution system radial and ring main layout diagram',
    'Diagram by Instrumentation Blog of a radial feeder serving three substations in one direction and a ring main feeding them from two sides with an open point.',
    '4 Reliable Distribution Layouts', s.svg())

s = S(560, 'Fault response flowchart for radial and ring distribution layouts')
s.head('What Happens After a Feeder Fault', A2)
s.box(80, 60, 240, 70, ['Fault occurs', 'cable or transformer'], L, A, size=17)
s.ar(320, 95, 480, 95)
s.box(480, 60, 240, 70, ['Protection trips', 'nearest breakers'], L, A, size=17)
s.pl([(600, 130), (600, 150), (400, 150), (400, 165)])
s.dia(400, 220, 280, 100, ['Which', 'layout?'], '#fff7e6', A2, 18)
s.pl([(260, 220), (150, 220), (150, 300)]); s.t(205, 210, 'Radial', 17, A2, 'bold')
s.pl([(540, 220), (650, 220), (650, 300)]); s.t(600, 210, 'Ring', 17, A2, 'bold')
s.box(40, 300, 220, 90, ['Downstream', 'loads lose supply'], '#fee2e2', RED, size=17)
s.box(540, 300, 220, 90, ['Isolate section,', 'close open point'], '#ffffff', A, size=17)
s.ar(150, 390, 150, 430); s.ar(650, 390, 650, 430)
s.box(40, 430, 220, 90, ['Wait for repair', 'then restore'], '#ffffff', A, size=17)
s.box(540, 430, 220, 90, ['Fed from other side,', 'repair while running'], '#dcfce7', GREEN, size=17)
fig(slug, 'power-distribution-system-fault-response-flowchart',
    'power distribution system fault flowchart comparing radial and ring main restoration',
    'Diagram by Instrumentation Blog of a feeder fault: protection trips, a radial layout loses downstream loads while a ring is restored from the other side.',
    'How Faults Affect Each Layout', s.svg())

s = S(520, 'Voltage drop by layout for 200 A, 0.2 ohm per km and 1 km feeder')
s.head('Voltage Drop by Layout, Worked Example', A2)
s.box(40, 56, 720, 50, ['I = 200 A, R = 0.2 Ω per km, L = 1 km, per conductor'], L, A, size=18, bold_first=False)
data = [('End load', 'I × R × L', 40), ('Uniform radial', 'I × R × L ÷ 2', 20), ('Fed both ends', 'I × R × L ÷ 8', 5)]
base = 420
s.ln(80, base, 740, base, '#1a2b4a', 2.5)
for i, (n, f, v) in enumerate(data):
    x = 170 + i * 230
    h = v / 40 * 220
    rect(s, x - 55, base - h, 110, h, [A2, A, '#f87171'][i], A2, 1.5, 4)
    s.t(x, base - h - 12, f'{v} V', 20, A2, 'bold')
    s.t(x, base + 28, n, 18, '#1a2b4a', 'bold'); s.t(x, base + 54, f, 17, GREY)
s.t(400, 505, 'Feeding a spread load from both ends cuts the drop to one eighth', 17, A2, 'bold')
fig(slug, 'power-distribution-system-voltage-drop-chart',
    'power distribution system voltage drop chart for end load, radial and both ends feeding',
    'Diagram by Instrumentation Blog of the feeder example: 40 V for an end load, 20 V for a uniform radial load and 5 V when fed from both ends.',
    'Voltage Drop by Layout Formula', s.svg())

# ================= 9. Precision rectifier =================
slug = 'precision-rectifier-op-amp-circuit'
A, A2, L = '#65a30d', '#365314', '#f7fee7'

s = S(560, 'Improved half wave precision rectifier circuit with op amp, two diodes, Rin and Rf')
s.head('Improved Half Wave Precision Rectifier', A2)
W = '#1a2b4a'
s.t(50, 296, 'Vin', 18, A2, 'bold', 'middle'); dot(s, 80, 290, W)
s.ln(80, 290, 120, 290, W); resistor(s, 120, 290, 70); s.t(155, 270, 'Rin', 17, A2, 'bold'); s.ln(190, 290, 330, 290, W)
dot(s, 260, 290, W)
s.raw('<polygon points="330,250 330,390 450,320" fill="#ffffff" stroke="#1a2b4a" stroke-width="2.5"/>')
s.t(345, 296, '−', 20, W, 'bold'); s.t(345, 362, '+', 20, W, 'bold')
s.pl([(330, 356), (300, 356), (300, 420)], W, 2.5, False); earth(s, 300, 420)
s.ln(450, 320, 530, 320, W); dot(s, 520, 320, W)
diode_r(s, 530, 320, A2); s.t(545, 352, 'D1', 17, A2, 'bold')
s.ln(556, 320, 740, 320, W); dot(s, 650, 320, W); s.t(745, 296, 'Vout', 18, A2, 'bold', 'end'); dot(s, 740, 320, W)
s.pl([(650, 320), (650, 150), (500, 150)], W, 2.5, False); resistor(s, 420, 150, 80); s.t(460, 130, 'Rf', 17, A2, 'bold')
s.pl([(420, 150), (260, 150), (260, 290)], W, 2.5, False); dot(s, 260, 210, W)
s.ln(260, 210, 380, 210, W); diode_r(s, 380, 210, A2); s.t(395, 192, 'D2', 17, A2, 'bold')
s.pl([(406, 210), (520, 210), (520, 320)], W, 2.5, False)
s.box(40, 440, 350, 100, ['Vin below 0', 'D1 conducts', 'Vout = −(Rf ÷ Rin) × Vin'], L, A, size=17)
s.box(410, 440, 350, 100, ['Vin above 0', 'D2 conducts, clamps', 'Vout held near 0'], '#ffffff', A, size=17)
fig(slug, 'precision-rectifier-improved-half-wave-circuit-diagram',
    'precision rectifier improved half wave op amp circuit with D1, D2, Rin and Rf',
    'Diagram by Instrumentation Blog of the improved half wave circuit: an inverting op amp with D1 to the output and D2 clamping the other half cycle.',
    'How the Improved Half Wave Circuit Works', s.svg())

s = S(580, 'Precision rectifier speed check flowchart using slew rate and crossover time')
s.head('Is the Op Amp Fast Enough?', A2)
s.box(40, 60, 220, 90, ['Crossover time', 'swing ÷ slew rate'], L, A, size=17)
s.box(290, 60, 220, 90, ['Example', '1.2 V ÷ 0.5 V/µs'], '#ffffff', A, size=17)
s.box(540, 60, 220, 90, ['= 2.4 µs', 'at each crossing'], L, A, size=17)
s.ar(260, 105, 290, 105); s.ar(510, 105, 540, 105)
s.box(250, 180, 300, 70, ['Share of half cycle', '10 kHz: 2.4 ÷ 50 µs = 4.8%'], '#ffffff', A2, size=17)
s.pl([(650, 150), (650, 165), (400, 165), (400, 180)])
s.dia(400, 320, 300, 110, ['Share below', 'about 1%?'], '#fff7e6', A2, 18)
s.ar(400, 250, 400, 265)
s.pl([(250, 320), (140, 320), (140, 390)]); s.t(195, 310, 'No', 17, RED, 'bold')
s.box(30, 390, 220, 90, ['Faster op amp', 'or lower frequency'], '#fee2e2', RED, size=17)
s.pl([(550, 320), (660, 320), (660, 390)]); s.t(605, 310, 'Yes', 17, GREEN, 'bold')
s.box(550, 390, 220, 90, ['Check offset,', 'match R to 0.1%'], '#dcfce7', GREEN, size=17)
s.t(400, 530, 'At millivolt levels, offset is often the biggest error', 17, GREY)
fig(slug, 'precision-rectifier-speed-check-flowchart',
    'precision rectifier speed check flowchart using slew rate and crossover time',
    'Diagram by Instrumentation Blog of checking a precision rectifier: 1.2 V at 0.5 V per µs gives 2.4 µs, which is 4.8 percent of a 10 kHz half cycle.',
    'Speed and Accuracy Limits', s.svg())

s = S(560, 'Full wave absolute value output of a 100 mV peak sine with average and RMS values')
s.head('Full Wave Output of a 100 mV Sine', A2)
def wave(s, y0, amp, fn, c):
    pts = [(round(80 + k * 2, 1), round(y0 - amp * fn(k / 150 * 2 * math.pi * 2), 1)) for k in range(151)]
    s.pl(pts, c, 3, False)
s.ln(80, 150, 380, 150, '#9ca3af', 1.5); s.ln(80, 360, 380, 360, '#9ca3af', 1.5)
s.t(70, 156, '0', 17, GREY, 'normal', 'end'); s.t(70, 366, '0', 17, GREY, 'normal', 'end')
wave(s, 150, 65, math.sin, '#6b7280'); s.t(230, 250, 'Vin, 100 mV peak', 17, GREY, 'bold')
wave(s, 360, 65, lambda a: abs(math.sin(a)), A2)
s.ln(80, 360 - 65 * 0.637, 380, 360 - 65 * 0.637, RED, 2.5, '6 4')
s.t(230, 395, 'Vout = |Vin|, same scale', 18, A2, 'bold')
s.box(420, 70, 350, 90, ['Average', '0.637 × 100 = 63.7 mV'], L, A, size=18)
s.box(420, 180, 350, 90, ['RMS of the sine', '0.707 × 100 = 70.7 mV'], '#ffffff', A, size=18)
s.box(420, 290, 350, 90, ['Form factor 1.11', 'meter reads RMS'], L, A, size=18)
s.t(595, 418, 'red dashed line = average', 17, RED, 'bold')
s.box(40, 450, 720, 90, ['Effective threshold = diode drop ÷ open loop gain', '0.6 V ÷ 100000 = 6 µV'], '#ffffff', A2, size=18)
fig(slug, 'precision-rectifier-full-wave-output-infographic',
    'precision rectifier full wave output of 100 mV sine with 63.7 mV average',
    'Diagram by Instrumentation Blog of a 100 mV peak sine rectified to its absolute value, with 63.7 mV average, 70.7 mV RMS and form factor 1.11.',
    'Full Wave Absolute Value Circuit', s.svg())

# ================= 10. Pressure transmitter loop check =================
slug = 'pressure-transmitter-loop-check-procedure'
A, A2, L = '#9a3412', '#7c2d12', '#fff7ed'

s = S(560, 'Pressure transmitter loop with 24 V DC supply, 250 ohm HART resistor, DCS card and HART communicator')
s.head('Pressure Transmitter Loop Check Setup', A2)
rect(s, 30, 70, 300, 340, '#f8fafc', '#64748b', 2, 10); s.t(180, 100, 'Marshalling and DCS', 18, '#334155', 'bold')
s.box(60, 125, 240, 64, ['24 V DC', 'loop supply'], L, A, size=17)
s.box(60, 215, 240, 64, ['250 Ω', 'HART resistor'], '#ffffff', A, size=17)
s.box(60, 305, 240, 80, ['DCS AI card', 'scaled 0 to 10 bar'], L, A, size=17)
s.ar(180, 279, 180, 305, A2)
s.pl([(60, 345), (44, 345), (44, 157), (60, 157)], A2, 2.5, True)
rect(s, 520, 140, 220, 130, '#ffffff', A2, 2.5, 10)
s.t(630, 180, 'Pressure', 18, A2, 'bold'); s.t(630, 206, 'transmitter', 18, A2, 'bold'); s.t(630, 238, '12 to 30 V DC', 17, GREY)
s.pl([(300, 157), (520, 157)], RED, 3, False); s.t(410, 147, 'field cable +', 17, RED, 'bold')
s.ar(520, 247, 302, 247, W, 3); s.t(410, 280, 'return', 17, W, 'bold')
s.box(520, 330, 220, 76, ['HART', 'communicator'], '#fef3c7', '#b45309', size=17)
s.ln(580, 330, 580, 270, '#b45309', 2.5, '6 4'); s.ln(680, 330, 680, 270, '#b45309', 2.5, '6 4')
s.box(30, 440, 730, 100, ['Cold check: force 4 mA, DCS shows 0 bar; force 20 mA, 10 bar', 'Then alarms, failsafe 3.6 or 21 mA, release the output'], '#ffffff', A2, size=17)
fig(slug, 'pressure-transmitter-loop-check-wiring-diagram',
    'pressure transmitter loop check setup with 24 V supply, 250 ohm resistor and HART communicator',
    'Diagram by Instrumentation Blog of a transmitter loop with 24 V DC supply, 250 Ω HART resistor, DCS input card and a HART communicator.',
    'Pressure Transmitter Loop Check: What Must Be Ready Before Starting', s.svg())

s = S(600, 'Cold loop check flowchart for a pressure transmitter')
s.head('Cold Loop Check Decision Flow', A2)
qs = [(['Terminal voltage', '≥ 12 V DC?'], ['Check supply and', 'loop resistance']),
      (['HART tag, LRV,', 'URV match sheet?'], ['Correct the HART', 'configuration']),
      (['Force 4 and 20 mA:', 'DCS 0 and 10 bar?'], ['Fix DCS tag', 'scaling'])]
for i, (q, fx) in enumerate(qs):
    cy = 110 + i * 125
    s.dia(280, cy, 320, 105, q, '#fff7e6', A2, 17)
    s.pl([(440, cy), (520, cy)]); s.t(480, cy - 10, 'No', 17, RED, 'bold')
    s.box(520, cy - 36, 240, 72, fx, '#fee2e2', RED, size=17, bold_first=False)
    s.ar(280, cy + 52, 280, cy + 72); s.t(295, cy + 68, 'Yes', 17, GREEN, 'bold', 'start')
s.box(60, 470, 200, 76, ['Test alarms', 'and failsafe'], L, A, size=17)
s.box(300, 470, 200, 76, ['Release forced', 'output'], L, A, size=17)
s.box(540, 470, 220, 76, ['Go to hot', 'loop check'], '#dcfce7', GREEN, size=17)
s.pl([(280, 445), (280, 455), (160, 455), (160, 470)]); s.ar(260, 508, 300, 508); s.ar(500, 508, 540, 508)
fig(slug, 'pressure-transmitter-loop-check-cold-flowchart',
    'pressure transmitter loop check cold flowchart for voltage, HART and DCS scaling',
    'Diagram by Instrumentation Blog of the cold loop check: terminal voltage, HART configuration, forced 4 and 20 mA at the DCS, alarms, failsafe and release.',
    'Cold Loop Check: Step by Step Procedure', s.svg())

s = S(560, 'Five point verification chart of mA against pressure for a 0 to 10 bar transmitter')
s.head('5 Point Check, 0 to 10 bar Range', A2)
ox, oy, gw, gh = 110, 440, 360, 340
s.ln(ox, oy, ox + gw, oy, W, 2.5); s.ln(ox, oy, ox, oy - gh, W, 2.5)
pts = []
for k, p in enumerate([0, 2.5, 5, 7.5, 10]):
    ma = 4 + p / 10 * 16
    x = ox + p / 10 * gw; y = oy - (ma - 4) / 16 * (gh - 40) - 20
    pts.append((x, y))
    s.t(x, oy + 26, f'{p:g}', 17, GREY)
    s.t(ox - 12, y + 6, f'{ma:g}', 17, GREY, 'normal', 'end')
s.pl(pts, A, 3, False)
for x, y in pts: circ(s, x, y, 8, A2, A2, 1)
s.t(ox + gw / 2, oy + 56, 'Applied pressure, bar', 17, A2, 'bold')
s.t(ox - 10, oy - gh - 10, 'mA', 17, A2, 'bold', 'start')
s.box(500, 70, 270, 120, ['mA = 4 + (P − LRV)', '÷ (URV − LRV) × 16', '5 bar gives 12 mA'], L, A, size=17)
s.box(500, 210, 270, 110, ['Tolerance', '±0.1 mA', '= ±0.625% of span'], '#ffffff', A, size=17)
s.box(500, 340, 270, 110, ['Repeat downward', '100% to 0%', 'to see hysteresis'], L, A, size=17)
fig(slug, 'pressure-transmitter-loop-check-5-point-chart',
    'pressure transmitter loop check 5 point chart, 4 to 20 mA over 0 to 10 bar',
    'Diagram by Instrumentation Blog of the five check points on a 0 to 10 bar transmitter: 4, 8, 12, 16 and 20 mA with a ±0.1 mA tolerance.',
    '5-Point Verification Table', s.svg())

if __name__ == '__main__': main()
