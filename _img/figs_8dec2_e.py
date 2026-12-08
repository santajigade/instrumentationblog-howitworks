import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'

def dot(s, x, y, c='#1a2b4a', r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def rect(s, x, y, w, h, fill='#ffffff', stroke='#1a2b4a', sw=2.5, rx=0):
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def circ(s, x, y, r, fill='#ffffff', stroke='#1a2b4a', sw=2.5):
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def ground(s, x, y, c='#1a2b4a'):
    s.ln(x - 18, y, x + 18, y, c, 3); s.ln(x - 11, y + 8, x + 11, y + 8, c, 3); s.ln(x - 4, y + 16, x + 4, y + 16, c, 3)
def card(s, x, y, w, h, big, lines, c, fill='#ffffff', bsize=26):
    rect(s, x, y, w, h, fill, c, 2.5, 10)
    s.t(x + w / 2, y + 38, big, bsize, c, 'bold')
    for i, ln in enumerate(lines): s.t(x + w / 2, y + 68 + i * 23, ln, 17, '#1a2b4a')
def poly(s, pts, fill, stroke, sw=2.5):
    s.raw(f'<polygon points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def valve_h(s, x, y, c='#1a2b4a'):
    poly(s, [(x - 15, y - 12), (x - 15, y + 12), (x, y)], '#ffffff', c)
    poly(s, [(x + 15, y - 12), (x + 15, y + 12), (x, y)], '#ffffff', c)

# ================= 1. TVS diode =================
slug = 'tvs-diode-transient-voltage-suppression-explained'
A, A2, L = '#c2410c', '#7c2d12', '#ffedd5'

s = S(470, 'TVS diode connected from the signal line to ground next to the connector, diverting surge current away from the protected IC')
s.head('How a TVS Diode Clamps a Surge', A2)
rect(s, 40, 150, 130, 80, L, A2, 2.5, 8); s.t(105, 185, 'Connector', 18, A2, 'bold'); s.t(105, 208, 'surge enters', 17, GREY)
s.ln(170, 190, 600, 190, A2, 3)
rect(s, 600, 140, 160, 140, '#ffffff', A2, 2.5, 8); s.t(680, 205, 'Protected', 18, A2, 'bold'); s.t(680, 228, 'IC', 18, A2, 'bold')
s.ln(105, 380, 680, 380, A2, 3); s.ln(105, 230, 105, 380, A2, 3); s.ln(680, 280, 680, 380, A2, 3)
ground(s, 390, 380, A2); s.t(390, 425, 'Ground', 17, GREY)
dot(s, 380, 190, A2); dot(s, 380, 380, A2)
s.ln(380, 190, 380, 262, A2, 3); s.ln(380, 302, 380, 380, A2, 3)
poly(s, [(360, 302), (400, 302), (380, 266)], L, A2)
s.pl([(354, 258), (360, 264), (360, 266), (400, 266), (400, 268), (406, 274)], A2, 3, False)
s.t(345, 285, 'TVS diode', 18, A, 'bold', 'end'); s.t(345, 308, 'reverse biased', 17, GREY, 'normal', 'end'); s.t(345, 329, 'at idle', 17, GREY, 'normal', 'end')
s.ar(200, 168, 340, 168, RED); s.t(270, 155, 'Surge current', 17, RED, 'bold')
s.ar(430, 215, 430, 355, RED); s.t(445, 285, 'Diverted', 17, RED, 'bold', 'start'); s.t(445, 307, 'to ground', 17, RED, 'bold', 'start')
s.t(505, 178, 'Clamped level', 17, A, 'bold')
s.t(400, 455, 'Mount it close to the connector with a short trace', 17, GREY)
fig(slug, 'tvs-diode-surge-clamping-circuit-diagram',
    'TVS diode circuit diagram diverting surge current to ground before the protected IC',
    'Diagram by Instrumentation Blog of a TVS diode placed between the signal line and ground at the connector, conducting surge current to ground and holding the line near its clamping level.',
    'TVS Diode Working Principle', s.svg())

s = S(540, 'Four stages of a TVS diode clamping event with line voltage against time')
s.head('TVS Diode Clamping Event in 4 Stages', A2)
stages = [['1. Idle state', 'below breakdown voltage,', 'tiny leakage current'], ['2. Transient arrives', 'surge pushes voltage above', 'breakdown in nanoseconds'],
          ['3. Avalanche clamping', 'heavy conduction holds the', 'line near the clamp level'], ['4. Recovery', 'surge passes, the diode', 'resets to idle by itself']]
for i, ln in enumerate(stages):
    y = 60 + i * 120
    s.box(30, y, 380, 92, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 3: s.ar(220, y + 92, 220, y + 118, A2)
s.ln(470, 85, 470, 450, A2, 2.5); s.ln(470, 450, 775, 450, A2, 2.5)
s.t(478, 78, 'Line voltage', 17, A2, 'bold', 'start'); s.t(775, 478, 'Time', 17, A2, 'bold', 'end')
s.ln(470, 230, 775, 230, GREY, 2, '6 5'); s.t(478, 222, 'Breakdown', 17, GREY, 'normal', 'start')
s.pl([(470, 380), (560, 380), (580, 170), (690, 170), (730, 380), (775, 380)], A, 3.5, False)
s.t(635, 158, 'Clamping level', 17, A, 'bold')
s.t(480, 405, 'Normal voltage', 17, GREY, 'normal', 'start')
num(s, 515, 350, 1, A2); num(s, 600, 300, 2, A2); num(s, 635, 120, 3, A2); num(s, 748, 330, 4, A2)
fig(slug, 'tvs-diode-clamping-event-stages-flowchart',
    'TVS diode clamping stages flowchart from idle and transient to avalanche clamping and recovery',
    'Diagram by Instrumentation Blog of the four stages of a TVS diode clamping event, with the line voltage rising past breakdown, holding at the clamping level and then recovering.',
    '4 Stages of a Clamping Event', s.svg())

s = S(515, 'TVS diode clamping ratio formula card with 6.8 V breakdown and 11.3 V clamping example and selection checks')
s.head('TVS Diode Clamping Ratio and Selection', A2)
s.box(30, 60, 360, 120, ['Clamping ratio', 'clamping voltage ÷', 'breakdown voltage'], L, A2, size=18)
s.box(30, 200, 360, 228, ['Worked example', 'Breakdown voltage = 6.8 V', 'Clamping voltage = 11.3 V', 'Ratio = 11.3 ÷ 6.8', '= 1.66'], '#ffffff', A, size=18)
cards = [('Standoff', ['above the highest normal', 'line voltage']), ('8 by 20 µs', ['peak pulse power', 'reference waveform']),
         ('25 °C', ['power rating basis,', 'derate when hotter']), ('Low C', ['low capacitance parts', 'for high speed data'])]
for i, (big, lines) in enumerate(cards):
    y = 60 + i * 94; c = A if i % 2 == 0 else A2
    rect(s, 420, y, 350, 86, L if i % 2 else '#ffffff', c, 2.5, 10)
    s.t(595, y + 29, big, 22, c, 'bold'); s.t(595, y + 54, lines[0], 17); s.t(595, y + 75, lines[1], 17)
s.box(30, 444, 740, 56, ['Repeated pulses heat the junction, so derate the', 'peak pulse power when surges arrive close together'], '#ffffff', A2, size=17, bold_first=False)
fig(slug, 'tvs-diode-clamping-ratio-infographic',
    'clamping ratio example 11.3 V divided by 6.8 V with standoff voltage and derating checks',
    'Diagram by Instrumentation Blog of the TVS diode clamping ratio, worked for a 6.8 V breakdown and 11.3 V clamping voltage giving 1.66, with the key selection checks.',
    'Clamping Ratio Check', s.svg())

# ================= 2. Hydrotest procedure =================
slug = 'hydrotest-procedure-for-piping-system'
A, A2, L = '#0369a1', '#0c4a6e', '#e0f2fe'

s = S(500, 'Hydrotest setup with blinds, vent at high point, calibrated pressure gauge, drain and test pump at the lowest point')
s.head('Hydrotest Setup for a Piping System', A2)
s.pl([(140, 200), (680, 200), (680, 360), (140, 360)], '#7dd3fc', 16, False)
s.pl([(140, 200), (680, 200), (680, 360), (140, 360)], A2, 2, False)
for y in (200, 360):
    s.ln(140, y - 16, 140, y + 16, '#111827', 8)
    s.t(126, y + 6, 'Blind', 17, '#111827', 'bold', 'end')
s.ln(400, 192, 400, 125, A2, 3); valve_v(s, 400, 160, A2)
s.t(385, 128, 'Vent at high point', 17, A2, 'bold', 'end')
s.ln(580, 192, 580, 152, A2, 3); circ(s, 580, 130, 22, '#ffffff', A2); s.ln(580, 130, 593, 118, RED, 2.5)
s.t(612, 125, 'Pressure gauge', 17, A2, 'bold', 'start'); s.t(612, 147, '1.5 to 4 × test P', 17, GREY, 'normal', 'start')
s.t(410, 268, 'Test section full of water', 18, A2, 'bold'); s.t(410, 293, 'joints exposed, not insulated', 17, GREY); s.t(410, 318, 'hold about 30 minutes', 17, GREY)
s.ln(260, 368, 260, 420, A2, 3); valve_v(s, 260, 392, A2); s.t(244, 398, 'Isolation valve', 17, A2, 'normal', 'end')
circ(s, 260, 445, 24, L, A2); poly(s, [(250, 457), (250, 433), (272, 445)], A, A2, 1.5)
s.t(295, 451, 'Test pump at lowest point', 17, A2, 'bold', 'start')
s.ln(600, 368, 600, 420, A2, 3); valve_v(s, 600, 392, A2); s.t(618, 398, 'Drain', 17, A2, 'bold', 'start')
fig(slug, 'hydrotest-procedure-piping-test-setup-diagram',
    'hydrotest setup diagram with test pump at low point, vent, gauge, drain and blinds',
    'Diagram by Instrumentation Blog of a piping hydrotest setup, with blinds isolating the section, a high point vent, a calibrated gauge, a low point drain and the test pump.',
    'Hydrotest Pressure', s.svg())

s = S(600, 'Hydrotest procedure step by step flowchart with leak decision and test pressure formula')
s.head('Hydrotest Procedure Step by Step', A2)
steps = [['1. Install test setup', 'torque flanges in sequence'], ['2. Fill with treated water', 'vents open at high points'],
         ['3. Vent all trapped air', 'overflow until air free'], ['4. Close vents gradually', 'confirm no air pockets'],
         ['5. Raise pressure slowly', 'watch the calibrated gauge'], ['6. Hold and inspect', 'about 30 min, check joints']]
for i, ln in enumerate(steps):
    y = 58 + i * 74
    s.box(60, y, 330, 56, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 5: s.ar(225, y + 56, 225, y + 72, A2)
s.box(450, 58, 310, 196, ['Test pressure, B31.3', 'Pt = 1.5 × P × (St ÷ S)', 'Example: P = 10 bar', 'St ÷ S = 1', 'Pt = 15 bar'], '#ffffff', A, size=17)
s.ar(390, 456, 473, 456, A2)
s.dia(605, 456, 260, 100, ['Leak found?'], '#fff7e6', A2, 18)
s.box(450, 280, 310, 80, ['Yes: repair the leak', 'then repeat the test'], '#fee2e2', RED, size=17)
s.ar(605, 406, 605, 362, A2); s.t(620, 392, 'Yes', 17, A2, 'bold', 'start')
s.pl([(450, 320), (420, 320), (420, 382), (392, 382)], A2)
s.ar(605, 506, 605, 526, A2); s.t(620, 522, 'No', 17, A2, 'bold', 'start')
s.box(440, 528, 330, 62, ['Release pressure slowly', 'top vent first, then drain'], L, A2, size=17)
fig(slug, 'hydrotest-procedure-piping-step-by-step-flowchart',
    'hydrotest procedure flowchart from filling and venting to holding pressure and leak check',
    'Diagram by Instrumentation Blog of the hydrotest steps from setup, filling and venting to pressurising, holding and the leak decision, with Pt worked as 15 bar for 10 bar design.',
    'Preparation Prior to Hydrotest', s.svg())

s = S(420, 'Hydrotest water quality limits: pH, hardness, calcium, magnesium, iron, turbidity, solids and temperature')
s.head('Hydrotest Water Quality Limits', A2)
cards = [('7 to 8.5', ['pH value']), ('150 to 400', ['hardness, ppm']), ('80 max', ['calcium, ppm']), ('below 40', ['magnesium, ppm']),
         ('0.3 max', ['iron, ppm']), ('10 to 20', ['turbidity, ppm']), ('nil', ['suspended solids']), ('17 °C min', ['water temperature'])]
for i, (big, lines) in enumerate(cards):
    x = 30 + (i % 4) * 190; y = 70 + (i // 4) * 120
    card(s, x, y, 170, 100, big, lines, A if (i + i // 4) % 2 == 0 else A2, L if (i + i // 4) % 2 == 0 else '#ffffff')
s.box(30, 320, 740, 70, ['Use clean water close to potable quality', 'test temperature should not exceed 48 °C'], '#ffffff', A2, size=17)
fig(slug, 'hydrotest-procedure-water-quality-infographic',
    'Hydrotest Procedure water quality limits for pH, hardness, iron and temperature',
    'Diagram by Instrumentation Blog of the recommended hydrotest water limits, including pH 7 to 8.5, calcium up to 80 ppm, iron within 0.3 ppm and water not below 17 °C.',
    'Water Selection Criteria for Hydrotest', s.svg())

# ================= 3. Steam flow measurement =================
slug = 'steam-flow-measurement-methods'
A, A2, L = '#b91c1c', '#7f1d1d', '#fee2e2'

s = S(500, 'Steam mass flow loop with vortex meter, pressure transmitter and flow computer computing density, mass and energy')
s.head('Steam Mass Flow With a Vortex Meter', A2)
rect(s, 30, 150, 740, 60, L, L, 0); s.ln(30, 150, 770, 150, A2, 4); s.ln(30, 210, 770, 210, A2, 4)
s.ar(50, 180, 150, 180, A2); s.t(100, 138, 'Steam', 17, A2, 'bold')
rect(s, 250, 140, 120, 80, '#ffffff', A2, 3, 4)
poly(s, [(280, 158), (296, 158), (292, 202), (284, 202)], A2, A2, 1.5)
for cx, cy in [(318, 168), (338, 192), (356, 168)]: circ(s, cx, cy, 7, '#ffffff', A, 2)
s.t(288, 128, 'Bluff body', 17, A2, 'bold')
s.ln(310, 220, 310, 240, A2, 3); rect(s, 280, 240, 60, 40, L, A2, 2.5, 4); s.t(310, 266, 'VT', 17, A2, 'bold')
s.t(270, 266, 'Vortex meter', 17, A2, 'bold', 'end')
s.ln(460, 210, 460, 238, A2, 3); circ(s, 460, 262, 24, L, A2); s.t(460, 268, 'PT', 17, A2, 'bold')
s.t(460, 308, 'Pressure', 17, GREY)
s.ln(484, 262, 530, 262, A, 2.5, '6 4')
s.pl([(310, 280), (310, 330), (530, 330)], A, 2.5, False, '6 4')
s.t(415, 354, 'velocity and temperature', 17, GREY)
s.box(530, 240, 250, 150, ['Flow computer', 'Density from IAPWS IF97', 'Mass = volume × density', 'Energy = mass × enthalpy'], '#ffffff', A2, size=17)
s.ar(655, 390, 655, 432, A2); s.t(655, 460, 'kg/h and GJ/h', 18, A, 'bold')
s.t(40, 400, 'Superheated steam needs both', 17, A2, 'bold', 'start'); s.t(40, 424, 'pressure and temperature inputs', 17, A2, 'bold', 'start')
fig(slug, 'steam-flow-measurement-vortex-mass-flow-diagram',
    'steam flow measurement diagram with vortex meter, pressure transmitter and flow computer',
    'Diagram by Instrumentation Blog of a vortex meter steam loop, where velocity, temperature and pressure feed a flow computer that finds density, mass flow and energy.',
    'Vortex Meters for Steam Flow Measurement', s.svg())

s = S(550, 'Steam DP flow density compensation steps with 64 percent DP and 7 bar g example giving 6864.6 kg/h')
s.head('Steam Density Compensation Step by Step', A2)
s.box(40, 55, 720, 60, ['Qm = Qmax × √(ΔP ÷ ΔPmax) × √(ρ actual ÷ ρ design)'], L, A2, size=18)
steps = [['1. Read DP as percent of span', 'DP = 64%, so √0.64 = 0.8'], ['2. Read live line pressure', '7 bar g saturated steam'],
         ['3. Density from IAPWS IF97', 'ρ actual = 4.16 kg/m³'], ['4. Density factor', '√(4.16 ÷ 5.65) = 0.8581'],
         ['5. Compensated mass flow', '10000 × 0.8 × 0.8581 = 6864.6 kg/h']]
for i, ln in enumerate(steps):
    y = 135 + i * 80
    s.box(40, y, 400, 64, ln, L if i == 4 else '#ffffff', A2, size=17)
    if i < 4: s.ar(240, y + 64, 240, y + 78, A2)
s.box(470, 135, 290, 200, ['Design basis', 'Qmax = 10000 kg/h', 'ρ design = 5.65 kg/m³', 'at 10 bar g saturated'], '#ffffff', A, size=17)
s.box(470, 355, 290, 164, ['Without compensation', '10000 × 0.8 = 8000 kg/h', 'over read 16.54%'], '#fee2e2', RED, size=17)
fig(slug, 'steam-flow-measurement-density-compensation-flowchart',
    'steam flow density compensation flowchart with orifice DP and 7 bar g worked example',
    'Diagram by Instrumentation Blog of steam DP density compensation, where 64 percent DP at 7 bar g gives 6864.6 kg/h instead of an uncompensated 8000 kg/h.',
    'Density Compensation Formula for Steam', s.svg())

s = S(560, 'Five steam flow meter types with best use and key numbers: vortex, orifice, Annubar, spring loaded variable area, insertion turbine')
s.head('5 Steam Flow Meters and Their Key Numbers', A2)
rows = [('Vortex meter', 'saturated, superheated', ['80 to 100 m/s', 'vortex top velocity']),
        ('Orifice plate + DP', 'large lines, boilers', ['4:1 to 5:1', 'turndown']),
        ('Averaging pitot', 'big headers', ['Low loss', 'small pressure drop']),
        ('Spring loaded VA', 'wide load swings', ['100:1', 'turndown']),
        ('Insertion turbine', 'large mains, low cost', ['±2%', 'of reading'])]
for i, (m, best, num_) in enumerate(rows):
    y = 60 + i * 82
    s.box(30, y, 250, 70, [m], A if i % 2 == 0 else A2, A2, '#ffffff', 18)
    s.box(290, y, 260, 70, ['Best for', best], '#ffffff', A2, size=17)
    s.box(560, y, 210, 70, num_, L, A2, size=17)
s.box(30, 478, 740, 62, ['Saturated steam at 10 bar g: 5.65 kg/m³, about 175 × lighter than water'], '#ffffff', A, size=17, bold_first=False)
fig(slug, 'steam-flow-measurement-methods-comparison-infographic',
    'steam flow meter comparison of vortex, orifice, Annubar, variable area and turbine turndown',
    'Diagram by Instrumentation Blog comparing five steam flow meters, with orifice turndown of 4:1 to 5:1, spring loaded variable area at 100:1 and turbines at 2 percent of reading.',
    '5 Proven Steam Flow Measurement Methods', s.svg())

# ================= 4. Cable tray fill calculation =================
slug = 'cable-tray-fill-calculation'
A, A2, L = '#15803d', '#14532d', '#dcfce7'

s = S(470, 'Cross section of a 300 by 100 mm cable tray holding 15 power cables of 32 mm outer diameter')
s.head('Cable Tray Fill: 300 × 100 mm Cross Section', A2)
s.t(390, 92, '15 power cables, 32 mm OD each', 18, A2, 'bold')
for k in range(9): circ(s, 178.5 + k * 51, 272, 25.5, '#86efac', A2, 2)
for k in range(6): circ(s, 204 + k * 51, 228, 25.5, '#86efac', A2, 2)
s.pl([(150, 140), (150, 300), (630, 300), (630, 140)], A2, 5, False)
s.ar(390, 330, 153, 330, A2); s.ar(390, 330, 627, 330, A2); s.t(390, 356, '300 mm wide', 17, A2, 'bold')
s.ar(660, 220, 660, 143, A2); s.ar(660, 220, 660, 297, A2)
s.t(675, 214, '100 mm', 17, A2, 'bold', 'start'); s.t(675, 237, 'usable depth', 17, GREY, 'normal', 'start')
s.box(30, 380, 360, 66, ['Permitted, 40% power', '0.40 × 30,000 = 12,000 mm²'], L, A2, size=17)
s.box(410, 380, 360, 66, ['Actual cable area', '15 × 804 = 12,060 mm²'], '#fee2e2', RED, size=17)
fig(slug, 'cable-tray-fill-calculation-cross-section-diagram',
    'cable tray fill calculation cross section with 15 cables in a 300 by 100 mm tray',
    'Diagram by Instrumentation Blog of a 300 by 100 mm solid bottom tray holding fifteen 32 mm power cables, comparing the 12,060 mm² cable area with the 12,000 mm² limit.',
    'Cable Tray Fill Calculation: Why It Matters in Every Installation', s.svg())

s = S(580, 'IEC cable tray fill calculation flowchart: tray area, fill limit by cable type, cable areas, sum and pass or fail')
s.head('IEC Cable Tray Fill Check Flow', A2)
s.box(40, 55, 320, 56, ['1. Internal tray area', 'width × usable depth'], L, A2, size=17)
s.ar(200, 111, 200, 123, A2)
s.dia(200, 170, 230, 90, ['Cable type?'], '#fff7e6', A2, 18)
s.ar(315, 170, 398, 170, A2)
for i, (txt, f) in enumerate([('Power cables: 40%', L), ('Control, instrument: 50%', '#ffffff'), ('Mixed power and control: 40%', L)]):
    s.box(400, 124 + i * 40, 370, 36, [txt], f, A2, size=17, bold_first=False)
s.ar(200, 215, 200, 228, A2)
steps = [['2. Permitted fill', 'tray area × fill limit'], ['3. Area of each cable', 'A = π ÷ 4 × D², D = overall OD'], ['4. Add all cable areas', 'actual fill in mm²']]
for i, ln in enumerate(steps):
    y = 230 + i * 72
    s.box(40, y, 320, 56, ln, '#ffffff', A2, size=17)
    s.ar(200, y + 56, 200, y + 70, A2)
s.dia(200, 495, 240, 90, ['Within', 'permitted fill?'], '#fff7e6', A2, 17)
s.pl([(320, 495), (360, 495), (360, 440), (398, 440)], A2); s.t(368, 430, 'Yes', 17, A2, 'bold', 'start')
s.pl([(360, 495), (360, 530), (398, 530)], A2); s.t(368, 552, 'No', 17, A2, 'bold', 'start')
s.box(400, 408, 370, 64, ['PASS', 'grouping derating is a separate check'], L, A, size=17)
s.box(400, 500, 370, 64, ['FAIL', 'remove cables or use a wider tray'], '#fee2e2', RED, size=17)
fig(slug, 'cable-tray-fill-calculation-iec-method-flowchart',
    'IEC cable tray fill flowchart with 40 percent power and 50 percent control cable limits',
    'Diagram by Instrumentation Blog of the IEC 60364 5 52 tray fill check, from internal tray area and fill limit by cable type to summed cable areas and the pass or fail result.',
    'IEC Method: Fill Percentage and Grouping Derating', s.svg())

s = S(520, 'Worked cable tray fill example: 300 mm tray, 15 cables of 32 mm, 12,060 against 12,000 mm squared, with two fixes')
s.head('Cable Tray Fill Worked Example, IEC', A2)
s.box(30, 60, 380, 290, ['300 mm solid bottom tray', 'Area = 300 × 100 = 30,000 mm²', 'Permitted 40% = 12,000 mm²', 'Cable A = π ÷ 4 × 32²', '= 804 mm² each', '15 × 804 = 12,060 mm²', 'Over by 60 mm², FAIL'], '#ffffff', A2, size=17)
sc = 307 / 12000
for i, (lab_, v, c) in enumerate([('80% of permitted: 9,600 mm²', 9600, A), ('Permitted: 12,000 mm²', 12000, A2), ('Actual: 12,060 mm²', 12060, RED)]):
    y = 100 + i * 85
    s.t(450, y - 10, lab_, 17, c, 'bold', 'start')
    rect(s, 450, y, v * sc, 36, c, c, 1, 3)
s.ln(757, 70, 757, 330, A2, 2, '6 4')
s.t(590, 340, 'dashed line = 40% limit', 17, GREY)
card(s, 30, 380, 360, 110, 'Remove 1 cable', ['14 × 804 = 11,256 mm², pass'], A, L, 22)
card(s, 410, 380, 360, 110, '400 mm wide tray', ['0.40 × 40,000 = 16,000 mm²'], A2, '#ffffff', 22)
fig(slug, 'cable-tray-fill-calculation-worked-example-infographic',
    'worked tray fill example 15 cables of 32 mm against 12,000 mm² permitted fill',
    'Diagram by Instrumentation Blog of the IEC worked example where fifteen 32 mm cables total 12,060 mm², just over the 12,000 mm² limit, with the two ways to fix it.',
    'Two Worked Examples for Cable Tray Fill Calculation', s.svg())

# ================= 5. Comparator circuits =================
slug = 'comparator-circuits-explained'
A, A2, L = '#7c3aed', '#4c1d95', '#ede9fe'

s = S(470, 'Comparator threshold detector with resistor divider reference, signal input and open collector output with pull up resistor')
s.head('Comparator Threshold Detector Circuit', A2)
s.t(250, 64, 'Vcc', 17, A2, 'bold'); s.ln(250, 70, 250, 80, A2, 2.5)
rect(s, 240, 80, 20, 60, L, A2, 2.5); s.t(232, 116, 'R1', 17, A2, 'bold', 'end')
s.ln(250, 140, 250, 205, A2, 2.5); dot(s, 250, 190, A2)
rect(s, 240, 205, 20, 40, L, A2, 2.5); s.t(232, 231, 'R2', 17, A2, 'bold', 'end')
s.ln(250, 245, 250, 252, A2, 2.5); ground(s, 250, 252, A2)
s.ln(250, 190, 330, 190, A2, 2.5); s.t(292, 180, 'Vref', 17, A, 'bold')
s.ln(60, 290, 330, 290, A2, 2.5); s.t(70, 280, 'Signal in, Vin', 17, A, 'bold', 'start')
poly(s, [(330, 140), (330, 340), (500, 240)], L, A2, 3)
s.ln(342, 190, 356, 190, A2, 2.5); s.t(349, 297, '+', 20, A2, 'bold')
s.t(398, 247, 'LM393', 17, A2, 'bold')
s.ln(500, 240, 700, 240, A2, 2.5); dot(s, 600, 240, A2)
s.ln(600, 240, 600, 180, A2, 2.5); rect(s, 590, 120, 20, 60, L, A2, 2.5); s.ln(600, 120, 600, 92, A2, 2.5)
s.t(600, 84, '+5 V logic', 17, A2, 'bold'); s.t(622, 148, 'Pull up', 17, A2, 'bold', 'start'); s.t(622, 170, 'resistor', 17, A2, 'bold', 'start')
s.t(710, 246, 'Vout', 17, A, 'bold', 'start')
s.t(600, 290, 'Open collector output', 17, GREY)
s.t(400, 405, 'Vin above Vref: output pulled high', 18, A2)
s.t(400, 435, 'Vin below Vref: output transistor pulls it low', 18, A2)
fig(slug, 'comparator-circuits-threshold-detector-diagram',
    'Comparator circuits threshold detector diagram with divider reference and pull up resistor',
    'Diagram by Instrumentation Blog of a comparator threshold detector, with a resistor divider setting Vref, the signal on the non inverting input and an open collector output pulled up.',
    'Comparator Circuits Explained', s.svg())

s = S(590, 'Comparator troubleshooting flowchart for stuck output, slow edges and chatter near threshold')
s.head('Comparator Troubleshooting Flowchart', A2)
s.box(90, 52, 280, 46, ['Output not switching right'], L, A2, size=18)
s.ar(230, 98, 230, 116, A2)
ds = [(170, ['Output stuck', 'high or low?'], ['Missing pull up', 'open collector or open drain', 'output needs a resistor']),
      (300, ['Slow, mushy', 'edges?'], ['Input capacitance', 'long probe lead or a stray', 'RC filter near the input']),
      (430, ['Chatter near', 'threshold?'], ['Noise beats hysteresis', 'measure noise amplitude,', 'widen the hysteresis band'])]
for cy, txt, act in ds:
    s.dia(230, cy, 250, 104, txt, '#fff7e6', A2, 17)
    s.ar(355, cy, 438, cy, A2); s.t(396, cy - 10, 'Yes', 17, A2, 'bold')
    s.box(440, cy - 50, 330, 100, act, '#ffffff', A, size=17)
    s.ar(230, cy + 52, 230, cy + 76, A2); s.t(245, cy + 70, 'No', 17, A2, 'bold', 'start')
s.box(40, 508, 730, 64, ['Run the 4 step bench check', 'rails and ground, Vref under load, pull up, scope inputs and output'], L, A2, size=17)
fig(slug, 'comparator-circuits-troubleshooting-flowchart',
    'comparator troubleshooting flowchart for stuck output, slow edges and chatter',
    'Diagram by Instrumentation Blog of a comparator fault finding path that checks a stuck output, slow edges and chatter near the threshold before the four step bench check.',
    'Testing and Troubleshooting Comparator Circuits', s.svg())

s = S(530, 'Op amp used as comparator versus dedicated comparator IC: speed, output stage, typical parts and best use')
s.head('Op Amp vs Comparator IC Compared', A2)
s.box(210, 60, 270, 50, ['Op amp as comparator'], L, A2, size=18)
s.box(490, 60, 280, 50, ['Comparator IC'], A, A2, '#ffffff', 18)
rows = [('Speed', ['slower, linear settling'], ['fast, built for switching']),
        ('Output stage', ['analog push pull'], ['push pull, open collector', 'or open drain']),
        ('Typical parts', ['LM358, TL081, NE5532'], ['LM393, LM339, LTC6752']),
        ('Best for', ['occasional, slow checks'], ['monitoring, PWM, faults'])]
for i, (lab_, a, b) in enumerate(rows):
    y = 120 + i * 90
    s.box(30, y, 170, 80, [lab_], A2, A2, '#ffffff', 17)
    s.box(210, y, 270, 80, a, '#ffffff', A2, size=17, bold_first=False)
    s.box(490, y, 280, 80, b, L, A2, size=17, bold_first=False)
s.t(400, 505, 'Add positive feedback for hysteresis: a Schmitt trigger', 18, A2, 'bold')
fig(slug, 'comparator-circuits-op-amp-vs-comparator-infographic',
    'op amp versus comparator IC comparison of speed, output stage and LM393, LM339 parts',
    'Diagram by Instrumentation Blog comparing an op amp used as a comparator with a dedicated comparator IC by speed, output stage, typical parts such as LM393 and best use.',
    'Op Amp vs Dedicated Comparator: Quick Guide', s.svg())

# ================= 6. Restriction orifice and BDV =================
slug = 'restriction-orifice-blowdown-valve-spacing'
A, A2, L = '#0e7490', '#164e63', '#cffafe'

s = S(490, 'Blowdown valve and restriction orifice separated by a 600 mm spool on the line from the vessel to the flare header')
s.head('Restriction Orifice 600 mm From the BDV', A2)
rect(s, 30, 110, 100, 160, L, A2, 3, 20); s.t(80, 200, 'Vessel', 18, A2, 'bold'); s.t(80, 222, 'high P', 17, GREY)
rect(s, 130, 190, 640, 30, '#f1f5f9', '#f1f5f9', 0)
rect(s, 524, 190, 130, 30, '#bae6fd', '#bae6fd', 0)
s.ln(130, 190, 770, 190, A2, 3); s.ln(130, 220, 770, 220, A2, 3)
valve_h(s, 220, 205, A2); s.ln(220, 205, 220, 176, A2, 2.5); rect(s, 204, 160, 32, 16, L, A2, 2)
rect(s, 516, 180, 8, 18, '#111827', '#111827', 1); rect(s, 516, 212, 8, 18, '#111827', '#111827', 1)
s.ln(236, 150, 236, 188, GREY, 1.5, '4 4'); s.ln(520, 150, 520, 178, GREY, 1.5, '4 4')
s.ar(378, 150, 238, 150, A2); s.ar(378, 150, 518, 150, A2); s.t(378, 138, '600 mm or more spool', 17, A2, 'bold')
s.t(640, 172, 'JT cooling zone', 17, A, 'bold')
s.ar(670, 205, 765, 205, A2)
s.t(220, 255, 'Blowdown valve', 17, A2, 'bold'); s.t(500, 255, 'Restriction orifice', 17, A2, 'bold')
s.t(715, 250, 'To flare', 17, A2, 'bold')
s.t(40, 305, 'Why the spool piece matters', 18, A, 'bold', 'start')
for i, tx in enumerate(['1. Thermal buffer, the BDV cannot freeze from JT cooling', '2. Less flashing, noise and vibration',
                        '3. Steadier flow, predictable pressure drop at the RO', '4. Lower erosion and cavitation risk', '5. Less stress on fittings and welds']):
    s.t(40, 335 + i * 28, tx, 17, '#1a2b4a', 'normal', 'start')
fig(slug, 'restriction-orifice-blowdown-valve-spacing-diagram',
    'restriction orifice placed 600 mm downstream of a blowdown valve on a spool to flare',
    'Diagram by Instrumentation Blog of a blowdown line where a 600 mm spool separates the blowdown valve from the restriction orifice, keeping Joule Thomson cooling away from the valve.',
    'Why Keep a Distance Between BDV and RO?', s.svg())

s = S(520, 'Blowdown sequence flowchart from trip signal through BDV, spool and restriction orifice to the flare header')
s.head('Blowdown Sequence Through the BDV and RO', A2)
steps = [['1. Trip or planned shutdown', 'signal opens the blowdown valve'], ['2. BDV opens', 'high pressure gas is released'],
         ['3. Gas flows along the spool', 'about 600 mm before the RO'], ['4. Restriction orifice', 'limits flow, main pressure drop here'],
         ['5. Gas enters the flare header', 'low pressure disposal system'], ['6. Equipment depressurized', 'at a controlled, safe rate']]
for i, ln in enumerate(steps):
    y = 55 + i * 76
    s.box(170, y, 460, 58, ln, L if i in (1, 3) else '#ffffff', A2, size=17)
    if i < 5: s.ar(400, y + 58, 400, y + 74, A2)
num(s, 120, 55 + 3 * 76 + 29, 'RO', A, 22)
num(s, 120, 55 + 1 * 76 + 29, 'BDV', A2, 24)
fig(slug, 'restriction-orifice-blowdown-sequence-flowchart',
    'blowdown sequence flowchart from BDV opening through spool and restriction orifice to flare',
    'Diagram by Instrumentation Blog of the blowdown sequence, from the trip signal and BDV opening, along the 600 mm spool, through the restriction orifice and into the flare header.',
    'What is a Blowdown Valve?', s.svg())

s = S(500, 'Four restriction orifice plate types: single stage, multi hole, multi stage and conical with best use')
s.head('Restriction Orifice Plate Types', A2)
items = [('Single stage', ['One hole,', 'simple design'], ['Best for', 'moderate', 'pressure drops']),
         ('Multi hole', ['Several small', 'holes'], ['Best for', 'less noise', 'and vibration']),
         ('Multi stage', ['Plates in', 'series'], ['Best for', 'very high', 'pressure drops']),
         ('Conical', ['Cone shaped', 'bore'], ['Best for', 'smooth flow,', 'less turbulence'])]
for i, (nm, d, b) in enumerate(items):
    x = 20 + i * 192; cx = x + 90
    rect(s, x, 55, 180, 360, '#ffffff', A2, 2, 10)
    if i == 0:
        circ(s, cx, 130, 50, L, A2); circ(s, cx, 130, 14, '#ffffff', A2)
    elif i == 1:
        circ(s, cx, 130, 50, L, A2)
        for hx, hy in [(0, 0), (22, 0), (-22, 0), (11, 19), (-11, 19), (11, -19), (-11, -19)]: circ(s, cx + hx, 130 + hy, 6, '#ffffff', A2, 1.5)
    elif i == 2:
        s.ln(x + 15, 100, x + 165, 100, A2, 3); s.ln(x + 15, 160, x + 165, 160, A2, 3)
        for px in (x + 50, x + 90, x + 130):
            rect(s, px - 4, 100, 8, 22, '#111827', '#111827', 1); rect(s, px - 4, 138, 8, 22, '#111827', '#111827', 1)
    else:
        s.ln(x + 15, 100, x + 165, 100, A2, 3); s.ln(x + 15, 160, x + 165, 160, A2, 3)
        poly(s, [(cx - 12, 100), (cx + 12, 100), (cx + 12, 122), (cx - 12, 112)], '#111827', '#111827', 1)
        poly(s, [(cx - 12, 160), (cx + 12, 160), (cx + 12, 138), (cx - 12, 148)], '#111827', '#111827', 1)
    s.t(cx, 220, nm, 18, A2, 'bold')
    s.t(cx, 250, d[0], 17, GREY); s.t(cx, 272, d[1], 17, GREY)
    s.box(x + 8, 300, 164, 100, b, L, A, size=17)
s.t(400, 455, 'Spool from BDV to RO: 600 mm minimum, more for higher pressure', 17, A2, 'bold')
fig(slug, 'restriction-orifice-plate-types-infographic',
    'Restriction Orifice plate types single stage, multi hole, multi stage and conical compared',
    'Diagram by Instrumentation Blog of the four restriction orifice designs, single stage, multi hole, multi stage and conical, with the service each one suits best.',
    'Types of Restriction Orifice Plates', s.svg())

# ================= 7. PLC output module =================
slug = 'plc-output-module-types'
A, A2, L = '#4338ca', '#312e81', '#e0e7ff'

s = S(500, 'Sourcing PNP and sinking NPN PLC transistor output wiring with 24 V supply, output terminal and load')
s.head('Sourcing vs Sinking Transistor Output Wiring', A2)
for px, kind in ((0, 'PNP'), (400, 'NPN')):
    s.t(px + 205, 78, 'Sourcing (PNP)' if kind == 'PNP' else 'Sinking (NPN)', 20, A, 'bold')
    s.ln(px + 40, 110, px + 370, 110, RED, 3); s.t(px + 40, 102, '+24 V', 17, RED, 'bold', 'start')
    s.ln(px + 40, 440, px + 370, 440, '#111827', 3); s.t(px + 40, 432, '0 V', 17, '#111827', 'bold', 'start')
mx = 60
rect(s, mx, 140, 160, 240, L, A2, 2, 8)
s.ln(140, 110, 140, 170, A2, 2.5); dot(s, 140, 110, RED)
rect(s, 115, 170, 50, 50, '#ffffff', A2, 2.5, 4); s.t(140, 201, 'PNP', 17, A2, 'bold')
s.pl([(140, 220), (140, 290), (210, 290)], A2, 2.5, False); circ(s, 220, 290, 9, '#ffffff', A2)
s.t(220, 272, 'OUT', 17, A2, 'bold'); s.t(140, 360, 'Output module', 17, A2, 'bold')
s.pl([(229, 290), (300, 290), (300, 310)], A2, 2.5, False)
rect(s, 275, 310, 50, 60, '#ffffff', A2, 2.5, 4); s.t(300, 346, 'Load', 17, A2, 'bold')
s.ln(300, 370, 300, 440, A2, 2.5); dot(s, 300, 440, '#111827')
s.ar(345, 300, 345, 385, RED)
rect(s, 440, 140, 160, 240, L, A2, 2, 8)
s.ln(690, 110, 690, 150, A2, 2.5); dot(s, 690, 110, RED)
rect(s, 665, 150, 50, 60, '#ffffff', A2, 2.5, 4); s.t(690, 186, 'Load', 17, A2, 'bold')
s.pl([(690, 210), (690, 290), (609, 290)], A2, 2.5, False); circ(s, 600, 290, 9, '#ffffff', A2)
s.t(600, 272, 'OUT', 17, A2, 'bold')
s.pl([(591, 290), (520, 290), (520, 310)], A2, 2.5, False)
rect(s, 495, 310, 50, 50, '#ffffff', A2, 2.5, 4); s.t(520, 341, 'NPN', 17, A2, 'bold')
s.ln(520, 360, 520, 440, A2, 2.5); dot(s, 520, 440, '#111827')
s.t(520, 170, 'Output module', 17, A2, 'bold')
s.ar(735, 150, 735, 235, RED)
s.t(205, 475, 'Current flows out of OUT into the load', 17, GREY)
s.t(595, 475, 'Current flows from the load into OUT', 17, GREY)
fig(slug, 'plc-output-module-sourcing-sinking-wiring-diagram',
    'PLC output module sourcing PNP and sinking NPN wiring diagram with 24 V load',
    'Diagram by Instrumentation Blog of transistor output wiring, where a sourcing PNP output feeds the load to 0 V and a sinking NPN output takes current from a load tied to 24 V.',
    'Transistor Output Module: Sourcing vs Sinking', s.svg())

s = S(560, 'Flowchart to choose a relay, transistor or triac PLC output module from load type and switching needs')
s.head('Choosing Relay, Transistor or Triac Output', A2)
s.box(270, 50, 260, 44, ['Field load to switch'], L, A2, size=18)
s.ar(400, 94, 400, 104, A2)
s.dia(400, 150, 240, 90, ['AC or DC load?'], '#fff7e6', A2, 18)
s.pl([(280, 150), (200, 150), (200, 228)], A2); s.t(240, 140, 'AC', 17, A2, 'bold')
s.pl([(520, 150), (600, 150), (600, 228)], A2); s.t(560, 140, 'DC', 17, A2, 'bold')
s.dia(200, 280, 250, 100, ['Frequent switching', 'or heating?'], '#fff7e6', A2, 17)
s.dia(600, 280, 250, 100, ['Galvanic isolation', 'needed?'], '#fff7e6', A2, 17)
for cx, (lx, rx) in ((200, (110, 300)), (600, (500, 690))):
    s.ln(cx, 330, cx, 350, A2); s.ln(lx, 350, rx, 350, A2)
    s.ar(lx, 350, lx, 378, A2); s.ar(rx, 350, rx, 378, A2)
    s.t(lx + 10, 372, 'Yes', 17, A2, 'bold', 'start'); s.t(rx + 10, 372, 'No', 17, A2, 'bold', 'start')
outs = [(20, ['Triac output', 'AC only, zero', 'crossing, no wear'], L), (210, ['Relay output', 'AC or DC,', 'isolated contact'], '#ffffff'),
        (410, ['Relay output', 'galvanic', 'isolation'], '#ffffff'), (600, ['Transistor', 'DC only, fast,', 'pulse outputs'], L)]
for x, ln, f in outs: s.box(x, 380, 180, 100, ln, f, A, size=17)
s.t(400, 525, 'Fit suppression across inductive loads on relay outputs', 18, A2, 'bold')
fig(slug, 'plc-output-module-selection-flowchart',
    'flowchart for choosing relay, transistor or triac PLC outputs by AC or DC load',
    'Diagram by Instrumentation Blog of the PLC output selection logic: AC loads go to triac or relay, DC loads to transistor, or relay when galvanic isolation is needed.',
    'How to Choose the Right PLC Output Module Type', s.svg())

s = S(560, 'Relay, transistor and triac PLC output comparison of load voltage, current, switching time, wear and leakage')
s.head('Relay vs Transistor vs Triac Output', A2)
for j, h in enumerate(['Relay', 'Transistor', 'Triac']):
    s.box(180 + j * 200, 60, 190, 50, [h], A if j != 1 else A2, A2, '#ffffff', 18)
rows = [('Load voltage', [['AC or DC'], ['DC only'], ['AC only']]),
        ('Load current', [['up to 2 A'], ['0.5 to 2 A'], ['0.5 to 2 A']]),
        ('Switching', [['10 to 20 ms'], ['under 1 ms'], ['zero crossing,', 'up to 10 ms']]),
        ('Wear', [['contact wear,', '10 million ops'], ['none, solid state'], ['none, solid state']]),
        ('Off leakage', [['none when open'], ['very low'], ['small leakage']])]
for i, (lab_, vals) in enumerate(rows):
    y = 120 + i * 72
    s.box(20, y, 150, 62, [lab_], L, A2, size=17)
    for j, v in enumerate(vals): s.box(180 + j * 200, y, 190, 62, v, '#ffffff', A2, size=17, bold_first=False)
s.box(20, 490, 760, 50, ['Relay contact rating: typically 2 A at 30 V DC or 250 V AC'], L, A2, size=17, bold_first=False)
fig(slug, 'plc-output-module-relay-transistor-triac-infographic',
    'relay vs transistor vs triac PLC output comparison of voltage, current and switching speed',
    'Diagram by Instrumentation Blog comparing relay, transistor and triac outputs by load voltage, current, switching time, wear and off state leakage, using the typical values given.',
    'Full Comparison: Relay vs Transistor vs Triac Output', s.svg())

# ================= 8. Schottky diode =================
slug = 'schottky-diode-advantages-limitations'
A, A2, L = '#b45309', '#78350f', '#fef3c7'

s = S(500, 'Schottky metal to N type junction compared with a PN junction diode structure and symbols')
s.head('Schottky Diode vs PN Junction Structure', A2)
s.t(200, 78, 'Schottky diode', 20, A, 'bold'); s.t(600, 78, 'PN junction diode', 20, A, 'bold')
rect(s, 110, 100, 180, 70, '#9ca3af', A2, 2); s.t(200, 141, 'Metal (anode)', 18, '#111827', 'bold')
rect(s, 110, 170, 180, 160, '#bfdbfe', A2, 2); s.ln(110, 170, 290, 170, A, 5)
s.t(200, 198, 'thin barrier', 17, A, 'bold'); s.t(200, 260, 'N type silicon', 18, '#1e3a8a', 'bold')
rect(s, 110, 330, 180, 18, '#374151', '#374151', 1); s.t(200, 372, 'Cathode', 17, A2, 'bold')
rect(s, 510, 88, 180, 12, '#374151', '#374151', 1)
rect(s, 510, 100, 180, 118, '#fecaca', A2, 2); s.t(600, 160, 'P type (anode)', 18, '#7f1d1d', 'bold')
rect(s, 510, 218, 180, 26, '#e5e7eb', A2, 1.5); s.t(600, 237, 'depletion region', 17, '#374151')
rect(s, 510, 244, 180, 86, '#bfdbfe', A2, 2); s.t(600, 292, 'N type', 18, '#1e3a8a', 'bold')
rect(s, 510, 330, 180, 18, '#374151', '#374151', 1); s.t(600, 372, 'Cathode', 17, A2, 'bold')
for cx, sch in ((200, True), (600, False)):
    s.ln(cx - 80, 425, cx - 18, 425, A2, 2.5); s.ln(cx + 17, 425, cx + 80, 425, A2, 2.5)
    poly(s, [(cx - 18, 407), (cx - 18, 443), (cx + 15, 425)], L, A2)
    if sch: s.pl([(cx + 23, 405), (cx + 23, 409), (cx + 15, 409), (cx + 15, 441), (cx + 7, 441), (cx + 7, 445)], A2, 3, False)
    else: s.ln(cx + 15, 407, cx + 15, 443, A2, 3)
    s.t(cx - 92, 431, 'A', 17, A2, 'bold', 'end'); s.t(cx + 92, 431, 'K', 17, A2, 'bold', 'start')
s.t(200, 478, 'Majority carriers, Vf 0.15 to 0.45 V', 17, GREY)
s.t(600, 478, 'Minority carriers too, Vf 0.6 to 0.7 V', 17, GREY)
fig(slug, 'schottky-diode-vs-pn-junction-structure-diagram',
    'Schottky diode metal semiconductor junction vs PN junction structure and symbols',
    'Diagram by Instrumentation Blog comparing the Schottky diode metal to N type barrier with the P type and N type layers and depletion region of a standard PN junction diode.',
    'Schottky Diode vs Standard PN Junction Diode', s.svg())

s = S(520, 'Cause and effect flowchart: low barrier height gives low Vf and fast switching but higher leakage and lower reverse voltage')
s.head('One Barrier, Two Sides of the Tradeoff', A2)
s.box(200, 50, 400, 56, ['Metal to N type barrier', 'low barrier height, thin junction'], L, A2, size=17)
s.ln(400, 106, 400, 120, A2); s.ln(140, 120, 660, 120, A2)
cols = [(20, ['Forward bias', 'electrons cross easily'], ['Low Vf', '0.15 to 0.45 V'], ['Advantage', 'less conduction loss'], True),
        (280, ['Reverse bias', 'more electrons leak'], ['Higher leakage', 'microamps to mA'], ['Limitation', 'worse when hot'], False),
        (540, ['Thin junction', 'majority carriers only'], ['Fast switching', 'near zero recovery'], ['Limitation', 'about 50 to 200 V max'], False)]
for x, r1, r2, r3, good in cols:
    cx = x + 120
    s.ar(cx, 120, cx, 138, A2)
    s.box(x, 140, 240, 80, r1, '#ffffff', A2, size=17)
    s.ar(cx, 220, cx, 258, A2)
    s.box(x, 260, 240, 80, r2, L, A, size=17)
    s.ar(cx, 340, cx, 378, A2)
    s.box(x, 380, 240, 80, r3, '#dcfce7' if good else '#fee2e2', GREEN if good else RED, size=17)
s.t(400, 497, 'Lower Vf always comes with higher reverse leakage', 18, A2, 'bold')
fig(slug, 'schottky-diode-barrier-tradeoff-flowchart',
    'Schottky barrier tradeoff flowchart from low barrier height to low Vf, leakage and voltage limit',
    'Diagram by Instrumentation Blog of how one low Schottky barrier gives both the low forward drop and fast switching and the higher leakage and lower reverse voltage rating.',
    'Why the Same Barrier Creates Both the Advantage and the Limitation', s.svg())

s = S(500, 'Schottky versus PN forward loss at 5 A: 2.0 W against 3.5 W, 43 percent less, with key specifications')
s.head('Schottky Diode vs PN Junction Power Loss', A2)
s.t(240, 120, 'Schottky', 18, A, 'bold', 'end'); s.t(240, 200, 'PN junction', 18, A2, 'bold', 'end')
rect(s, 250, 92, 229, 44, A, A, 1, 4); s.t(364, 121, '0.4 V × 5 A', 17, '#ffffff', 'bold'); s.t(490, 121, '2.0 W', 20, A, 'bold', 'start')
rect(s, 250, 172, 400, 44, A2, A2, 1, 4); s.t(450, 201, '0.7 V × 5 A', 17, '#ffffff', 'bold'); s.t(660, 201, '3.5 W', 20, A2, 'bold', 'start')
s.t(400, 72, 'Forward loss P = Vf × I at I = 5 A', 18, A2, 'bold')
card(s, 40, 250, 340, 120, '43% less loss', ['(3.5 minus 2.0) ÷ 3.5', 'forward conduction loss'], A, L, 24)
card(s, 420, 250, 340, 120, '50 to 200 V', ['typical max reverse', 'voltage, silicon'], A2, '#ffffff', 24)
card(s, 40, 390, 340, 90, 'Near zero', ['reverse recovery time'], A, '#ffffff', 24)
card(s, 420, 390, 340, 90, 'µA to mA', ['reverse leakage, rises with heat'], RED, '#fee2e2', 24)
fig(slug, 'schottky-diode-power-loss-infographic',
    'Schottky diode power loss at 5 A, 2.0 W versus 3.5 W for PN junction',
    'Diagram by Instrumentation Blog of forward conduction loss at 5 A, where a 0.4 V Schottky diode loses 2.0 W against 3.5 W for a 0.7 V PN junction, about 43 percent less.',
    'Conduction Mechanism and Power Loss', s.svg())

# ================= 9. Trace moisture analyzer =================
slug = 'trace-moisture-analyzer-natural-gas'
A, A2, L = '#be185d', '#831843', '#fce7f3'

s = S(480, 'Natural gas trace moisture sample system: probe at pipe centre, heated regulator, filters, fast loop bypass, flowmeter and analyzer')
s.head('Trace Moisture Analyzer Sample System', A2)
s.t(400, 76, 'Short, small bore, heated stainless tubing, no dead legs', 17, GREY)
rect(s, 30, 400, 740, 50, L, A2, 2.5)
s.t(450, 432, 'Natural gas pipeline', 17, A2, 'bold'); s.ar(620, 425, 740, 425, A2)
s.ln(130, 400, 130, 425, '#111827', 6)
s.ar(130, 398, 130, 332, A2); s.t(150, 380, 'Probe at pipe centre', 17, A2, 'bold', 'start')
s.box(60, 260, 140, 70, ['Regulator', 'heated'], '#ffffff', A2, size=17)
s.ar(200, 295, 228, 295, A2)
s.box(230, 260, 150, 70, ['Filters', 'coalescing,', 'particulate'], '#ffffff', A2, size=17)
s.ln(380, 295, 400, 295, A2); dot(s, 400, 295, A2)
s.ar(400, 295, 418, 295, A2)
s.pl([(400, 295), (400, 198), (418, 198)], A2)
s.box(420, 170, 240, 56, ['Fast loop bypass', 'faster response'], L, A, size=17)
s.ar(660, 198, 740, 198, A2); s.t(700, 188, 'vent', 17, GREY)
s.box(420, 260, 150, 70, ['Flow control', 'rotameter'], '#ffffff', A2, size=17)
s.ar(570, 295, 608, 295, A2)
s.box(610, 260, 160, 70, ['Analyzer', 'sensor or cell'], A, A2, '#ffffff', 17)
s.ar(690, 330, 690, 372, A2); s.t(705, 362, 'vent', 17, GREY, 'normal', 'start')
fig(slug, 'trace-moisture-analyzer-sample-system-diagram',
    'trace moisture analyzer sample system with probe, heated regulator, filters and bypass',
    'Diagram by Instrumentation Blog of a natural gas moisture sample system, from a probe at the pipe centre through a heated regulator, filters and fast loop bypass to the analyzer.',
    'Sample System Design Rules', s.svg())

s = S(560, 'Six step installation and commissioning flowchart for a natural gas trace moisture analyzer with checklist')
s.head('Installing a Trace Moisture Analyzer', A2)
steps = [['1. Choose the tap', 'top or side, away from low points'], ['2. Fit the probe', 'reach the middle third of the pipe'],
         ['3. Build the panel', 'regulator, filters, flowmeter, bypass'], ['4. Leak test', 'every fitting, panel pressurised'],
         ['5. Dry down', 'purge with dry gas until stable'], ['6. Verify', 'compare with a portable reference']]
for i, ln in enumerate(steps):
    y = 55 + i * 80
    s.box(40, y, 400, 62, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 5: s.ar(240, y + 62, 240, y + 78, A2)
s.box(470, 55, 300, 462, ['Commissioning checks', 'stainless tubing only', 'bypass flow confirmed', 'filters and drains OK', 'heat tracing on',
                          'probe certificate valid', 'alarm at 7 lb/MMscf', '4 to 20 mA HART to DCS'], '#ffffff', A, size=17)
fig(slug, 'trace-moisture-analyzer-installation-flowchart',
    'trace moisture analyzer installation flowchart from tap and probe to dry down and verify',
    'Diagram by Instrumentation Blog of the six installation steps for a trace moisture analyzer, from choosing the tap to drying down and verifying, with the commissioning checks.',
    'How to Install and Commission the Analyzer', s.svg())

s = S(500, 'Water content conversion lb/MMscf to ppmv and mg per standard cubic metre with 7 lb and 60 ppmv examples')
s.head('lb/MMscf to ppmv Moisture Conversion', A2)
s.box(40, 55, 720, 80, ['ppmv = W × 379.3 ÷ 18.015 = W × 21.05', 'mg/Sm³ = W × 16.02, with W in lb/MMscf'], L, A2, size=18)
card(s, 40, 155, 350, 170, '7 lb/MMscf', ['= 147.4 ppmv', '= 112.1 mg/Sm³ at 60 °F', 'common US tariff limit'], A)
card(s, 410, 155, 350, 170, '60 ppmv', ['60 ÷ 21.05 = 2.85 lb/MMscf', 'below the 7 lb limit', 'dehydration outlet check'], A2)
card(s, 40, 350, 230, 120, 'minus 8 °C', ['European dew point', 'at 70 bar(a)'], A2, L)
card(s, 285, 350, 230, 120, '0 to 525 ppmv', ['typical US range,', '0 to 25 lb/MMscf'], A, '#ffffff', 24)
card(s, 530, 350, 230, 120, '6 to 12 months', ['AlOx probe', 'recalibration'], A2, L, 24)
fig(slug, 'trace-moisture-analyzer-ppmv-conversion-infographic',
    'Trace moisture analyzer conversion of 7 lb/MMscf to 147.4 ppmv and 112.1 mg/Sm³',
    'Diagram by Instrumentation Blog of the lb/MMscf to ppmv conversion, where 7 lb/MMscf equals 147.4 ppmv and a 60 ppmv reading equals 2.85 lb/MMscf, with typical limits.',
    'Moisture Conversion Formula', s.svg())

if __name__ == '__main__': main()
