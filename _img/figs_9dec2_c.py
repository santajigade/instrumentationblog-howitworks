import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'
BLUE = '#2563eb'
DK = '#1a2b4a'

def dot(s, x, y, c=DK, r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def rect(s, x, y, w, h, fill='#ffffff', stroke=DK, sw=2.5, rx=0, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def circ(s, x, y, r, fill='#ffffff', stroke=DK, sw=2.5):
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def poly(s, pts, fill, stroke, sw=2.5):
    s.raw(f'<polygon points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def path(s, d, stroke, sw=2.5, fill='none', extra=''):
    s.raw(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round"{extra}/>')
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
def lab(s, x, y, t, c, anchor='middle', size=17, w='normal'): s.t(x, y, t, size, c, w, anchor)

# ================= 1. IEC 61131-3 =================
slug = 'iec-61131-3-programming-languages'
A, A2, L = '#0f766e', '#134e4a', '#f0fdfa'

s = S(570, 'IEC 61131 3 programming languages with ladder, structured text, function block and SFC examples')
s.head('IEC 61131 3 Programming Languages: Four Examples', A2)
P = [(20, 55), (410, 55), (20, 310), (410, 310)]
for (x0, y0), t in zip(P, ['Ladder Diagram (LD)', 'Structured Text (ST)', 'Function Block Diagram (FBD)', 'Sequential Function Chart (SFC)']):
    rect(s, x0, y0, 370, 245, '#ffffff', A, 2, 10)
    lab(s, x0 + 185, y0 + 30, t, A2, 'middle', 19, 'bold')
# LD
x0, y0 = P[0]
s.ln(45, y0 + 55, 45, y0 + 165, A2, 4); s.ln(365, y0 + 55, 365, y0 + 165, A2, 4)
ry = y0 + 125
s.ln(45, ry, 95, ry, DK); s.ln(95, ry - 16, 95, ry + 16, DK, 3); s.ln(110, ry - 16, 110, ry + 16, DK, 3)
s.ln(110, ry, 175, ry, DK); s.ln(175, ry - 16, 175, ry + 16, DK, 3); s.ln(190, ry - 16, 190, ry + 16, DK, 3)
s.ln(190, ry, 280, ry, DK)
s.raw(f'<path d="M 292 {ry-16} A 22 22 0 0 0 292 {ry+16}" fill="none" stroke="{DK}" stroke-width="3"/>')
s.raw(f'<path d="M 308 {ry-16} A 22 22 0 0 1 308 {ry+16}" fill="none" stroke="{DK}" stroke-width="3"/>')
s.ln(280, ry, 288, ry, DK); s.ln(312, ry, 365, ry, DK)
lab(s, 102, ry - 26, 'SW1', A2, 'middle', 17, 'bold'); lab(s, 182, ry - 26, 'LS1', A2, 'middle', 17, 'bold'); lab(s, 300, ry - 26, 'Valve', A2, 'middle', 17, 'bold')
lab(s, 205, y0 + 198, 'Contacts and a coil between rails', DK)
lab(s, 205, y0 + 226, 'Best for: discrete logic, interlocks', A, 'middle', 17, 'bold')
# ST
x0, y0 = P[1]
rect(s, 430, y0 + 50, 330, 120, L, A, 1.5, 6)
for i, ln_ in enumerate(['IF Level > 80.0 THEN', '    PumpOut := TRUE;', 'END_IF;']):
    lab(s, 448, y0 + 85 + i * 32, ln_, A2, 'start', 19, 'bold' if i != 1 else 'normal')
lab(s, 595, y0 + 198, 'Text like Pascal or C', DK)
lab(s, 595, y0 + 226, 'Best for: math, loops, data', A, 'middle', 17, 'bold')
# FBD
x0, y0 = P[2]
s.box(35, y0 + 75, 95, 54, ['PT101'], L, A2, size=18)
s.box(160, y0 + 62, 90, 80, ['PID'], A, A2, '#ffffff', 20)
s.box(280, y0 + 75, 100, 54, ['AO_Valve'], L, A2, size=17)
s.ar(130, y0 + 102, 158, y0 + 102, A2); s.ar(250, y0 + 102, 278, y0 + 102, A2)
lab(s, 205, y0 + 198, 'Signal flows through blocks', DK)
lab(s, 205, y0 + 226, 'Best for: PID and analog loops', A, 'middle', 17, 'bold')
# SFC
x0, y0 = P[3]
s.box(440, y0 + 50, 120, 44, ['Step1'], L, A2, size=18)
s.ln(500, y0 + 94, 500, y0 + 124, A2); s.ln(480, y0 + 110, 520, y0 + 110, A2, 5)
lab(s, 530, y0 + 116, 'Transition1', A2, 'start', 17)
s.box(440, y0 + 124, 120, 44, ['Step2'], L, A2, size=18)
s.ln(560, y0 + 72, 600, y0 + 72, A2)
s.box(600, y0 + 50, 150, 44, ['Action A'], '#ffffff', A2, size=18)
lab(s, 595, y0 + 198, 'Steps, transitions, actions', DK)
lab(s, 595, y0 + 226, 'Best for: batch sequences', A, 'middle', 17, 'bold')
fig(slug, 'iec-61131-3-programming-languages-examples-diagram',
    'IEC 61131-3 programming languages examples: ladder rung, structured text, function block and SFC',
    'Diagram by Instrumentation Blog showing one small example in each of the four official PLC languages: Ladder Diagram, Structured Text, Function Block Diagram and Sequential Function Chart.',
    'The Four IEC 61131-3 Languages', s.svg())

s = S(600, 'Flowchart to choose a PLC programming language under IEC 61131 3 by task type')
s.head('Which IEC 61131 3 Language Should You Use?', A2)
s.box(80, 50, 280, 44, ['Look at the task'], A, A2, '#ffffff', 18)
D = [(150, ['Discrete on off logic', 'or interlocks?'], ['Ladder Diagram', 'Motor start stop, E stops']),
     (255, ['Complex math, strings', 'or recipes?'], ['Structured Text', 'Recipe and formula math']),
     (360, ['PID loop or analog', 'signal scaling?'], ['Function Block Diagram', 'PID and cascade loops']),
     (465, ['Batch fill sequence', 'or state machine?'], ['Sequential Function Chart', 'Auto and manual modes'])]
s.ar(220, 94, 220, 106, A2)
for i, (cy, q, r) in enumerate(D):
    s.dia(220, cy, 320, 84, q, '#ffffff', A2, 17)
    s.ar(380, cy, 468, cy, A2); lab(s, 424, cy - 9, 'Yes', A, 'middle', 17, 'bold')
    s.box(470, cy - 34, 300, 68, r, L, A2, size=17)
    s.ar(220, cy + 42, 220, cy + 61 if i < 3 else cy + 66, A2); lab(s, 232, cy + 58, 'No', GREY, 'start', 17, 'bold')
s.box(40, 533, 720, 48, ['Most real projects mix all four languages, each for its best job'], '#ffffff', A, A2, 18)
fig(slug, 'iec-61131-3-language-selection-flowchart',
    'Flowchart to choose ladder, structured text, FBD or SFC for each PLC task',
    'Diagram by Instrumentation Blog: a decision flow that picks Ladder for interlocks, Structured Text for math, FBD for PID loops and SFC for batch sequences.',
    'Which Language Should You Use?', s.svg())

s = S(540, 'IEC 61131 3 languages comparison chart with type, best use, weakness and readability')
s.head('IEC 61131 3 Languages Comparison Chart', A2)
R = [('Ladder (LD)', 'Graphical', 'Discrete logic, interlocks', 'Clumsy for math and loops', 'Excellent for electricians'),
     ('Structured Text (ST)', 'Textual', 'Calculations, data handling', 'Harder for electricians to trace', 'Good for programmers'),
     ('Function Block (FBD)', 'Graphical', 'PID, signal flow', 'Wide diagrams hard to navigate', 'Good for process engineers'),
     ('Sequential (SFC)', 'Graphical', 'Sequencing, state machines', 'Not suited to continuous control', 'Good for batch operators')]
for i, (n, ty, b, w, rd) in enumerate(R):
    y = 58 + i * 118
    s.box(30, y, 230, 106, [n, ty], A if i % 2 == 0 else A2, A2, '#ffffff', 17)
    rect(s, 270, y, 500, 106, L, A, 1.5, 10)
    lab(s, 290, y + 30, 'Best for: ' + b, A2, 'start', 17, 'bold')
    lab(s, 290, y + 60, 'Weakness: ' + w, RED, 'start', 17)
    lab(s, 290, y + 90, 'Readability: ' + rd, DK, 'start', 17)
fig(slug, 'iec-61131-3-languages-comparison-infographic',
    'PLC programming languages comparison chart: ladder vs structured text vs function block vs SFC',
    'Diagram by Instrumentation Blog comparing the four PLC languages by type, best use, main weakness and who reads each one most easily.',
    'Comparison Table', s.svg())

# ================= 2. Gauge pressure transmitter =================
slug = 'gauge-pressure-transmitter-working'
A, A2, L = '#1d4ed8', '#1e3a8a', '#eff6ff'

s = S(530, 'Gauge pressure transmitter working diagram with diaphragm, atmospheric vent and 4 to 20 mA electronics')
s.head('Gauge Pressure Transmitter Working Diagram', A2)
rect(s, 60, 150, 150, 180, L, A2, 3, 6)
rect(s, 210, 150, 130, 180, '#f8fafc', A2, 3, 6)
rect(s, 20, 215, 40, 50, L, A2, 3)
rect(s, 265, 100, 20, 50, '#f8fafc', A2, 3)
pts = [(210, 152)] + [(210 + (8 if i % 2 == 0 else -8), 152 + 176 * (i + 0.5) / 10) for i in range(10)] + [(210, 328)]
s.pl(pts, RED, 4, False)
s.ar(80, 240, 195, 240, A, 4); s.ar(320, 240, 226, 240, GREY, 4)
s.ar(275, 70, 275, 98, GREY, 3)
lab(s, 210, 140, 'Diaphragm', RED, 'middle', 17, 'bold')
lab(s, 275, 60, 'Vent to atmosphere', GREY, 'middle', 17, 'bold')
lab(s, 130, 360, 'Process side', A2, 'middle', 17, 'bold')
lab(s, 285, 360, 'Atmosphere', GREY, 'middle', 17, 'bold')
s.pl([(340, 200), (390, 200), (390, 125), (428, 125)], A2, 2.5, True, '6 4')
s.box(430, 90, 340, 70, ['Sensor element', 'capacitance or piezoresistive'], L, A2, size=17)
s.box(430, 200, 340, 70, ['Amplifier', 'amplify and linearise'], L, A2, size=17)
s.box(430, 310, 340, 70, ['4 to 20 mA output', 'to DCS or PLC'], A, A2, '#ffffff', 17)
s.ar(600, 160, 600, 198, A2); s.ar(600, 270, 600, 308, A2)
s.box(30, 410, 740, 90, ['Gauge pressure = process minus local atmosphere', '4 mA at zero gauge, 20 mA at the URV'], '#ffffff', A, A2, 18)
fig(slug, 'gauge-pressure-transmitter-working-principle-diagram',
    'Gauge pressure transmitter working principle diagram with diaphragm, vent and 4 to 20 mA output',
    'Diagram by Instrumentation Blog of a gauge pressure transmitter: the diaphragm sees process pressure on one side and atmosphere through a vent on the other.',
    'How a Gauge Pressure Transmitter Works', s.svg())

s = S(560, 'Gauge pressure transmitter calibration check flowchart for zero shift and span drift')
s.head('Pressure Transmitter Zero and Span Check', A2)
s.box(60, 52, 400, 60, ['Vent to atmosphere', 'isolation closed, equalise open'], L, A2, size=17)
s.ar(260, 112, 260, 128, A2)
s.dia(260, 175, 320, 90, ['Output exactly', '4.000 mA?'], '#ffffff', A2, 17)
s.ar(420, 175, 518, 175, A2); lab(s, 468, 166, 'No', RED, 'middle', 17, 'bold')
s.box(520, 135, 250, 90, ['Zero shift', 're zero with HART', 'or local zero button'], '#fef2f2', RED, size=17)
s.ar(260, 220, 260, 248, A2); lab(s, 272, 240, 'Yes', GREEN, 'start', 17, 'bold')
s.box(60, 250, 400, 60, ['Apply 50 or 100% of span', 'deadweight tester or calibrator'], L, A2, size=17)
s.pl([(645, 225), (645, 280), (462, 280)], RED)
s.ar(260, 310, 260, 338, A2)
s.dia(260, 385, 320, 90, ['Output matches', 'calculated mA?'], '#ffffff', A2, 17)
s.ar(420, 385, 518, 385, A2); lab(s, 468, 376, 'No', RED, 'middle', 17, 'bold')
s.box(520, 345, 250, 90, ['Span drift', 'proportional error,', 'recalibrate span'], '#fef2f2', RED, size=17)
s.ar(260, 430, 260, 468, A2); lab(s, 272, 455, 'Yes', GREEN, 'start', 17, 'bold')
s.box(60, 470, 400, 60, ['Record as found and as left', 'two point check complete'], A, A2, '#ffffff', 17)
s.pl([(645, 435), (645, 500), (462, 500)], RED)
fig(slug, 'gauge-pressure-transmitter-calibration-check-flowchart',
    'Pressure transmitter calibration flowchart: zero shift check at 4 mA and span drift check',
    'Diagram by Instrumentation Blog of the two point check: vent to atmosphere for exactly 4.000 mA, then apply a known pressure to detect span drift.',
    'Common Calibration Errors and How to Detect Them', s.svg())

s = S(560, 'Gauge pressure transmitter 4 to 20 mA to pressure graph for a 0 to 600 kPa range with formula')
s.head('Gauge Pressure Transmitter 4 to 20 mA Range', A2)
s.ln(90, 420, 430, 420, GREY); s.ln(90, 420, 90, 110, GREY)
s.ln(90, 420, 410, 140, A, 4)
for p_, ma in [(0, 4), (300, 12), (600, 20)]:
    x = 90 + p_ / 600 * 320; y = 420 - (ma - 4) / 16 * 280
    dot(s, x, y, A2, 6)
    lab(s, x, 444, str(p_), GREY, 'middle', 17)
    lab(s, 80, y + 6, str(ma), GREY, 'end', 17)
    s.ln(x, y, x, 420, GREY, 1, '4 4'); s.ln(90, y, x, y, GREY, 1, '4 4')
lab(s, 260, 474, 'Pressure, kPa gauge', DK, 'middle', 17, 'bold')
lab(s, 60, 96, 'mA', DK, 'middle', 17, 'bold')
lab(s, 240, 268, '12 mA = 300 kPa', A2, 'end', 17, 'bold')
lab(s, 400, 128, '20 mA = 600 kPa', A2, 'end', 17, 'bold')
s.box(460, 70, 320, 120, ['mA to pressure', 'P = LRV + (mA minus 4)', '÷ 16 × Span'], L, A2, size=18)
s.box(460, 205, 320, 110, ['Example, 0 to 600 kPa', '12 mA: (8 ÷ 16) × 600', '= 300 kPa'], '#ffffff', A2, size=18)
s.box(460, 330, 320, 110, ['Turndown = URL ÷ Span', 'URL 600, span 100 kPa', 'turndown 6:1'], L, A2, size=18)
s.box(40, 490, 740, 52, ['Span = URV minus LRV, accuracy is a % of the configured span'], A, A2, '#ffffff', 18)
fig(slug, 'gauge-pressure-transmitter-4-to-20-ma-range-infographic',
    'Gauge pressure formula graph: 4 to 20 mA vs 0 to 600 kPa and turndown',
    'Diagram by Instrumentation Blog of the 4 to 20 mA to pressure line for a 0 to 600 kPa range, where 12 mA gives 300 kPa and turndown is 6:1.',
    'LRV, URV, Span and Turndown: Setting the Transmitter Range', s.svg())

# ================= 4. Thermocouple calibration =================
slug = 'thermocouple-calibration-procedure'
A, A2, L = '#c2410c', '#7c2d12', '#fff7ed'

s = S(540, 'Thermocouple calibration setup with dry block, reference PRT, reference junction and readout')
s.head('Thermocouple Calibration Setup in a Dry Block', A2)
rect(s, 60, 180, 260, 290, '#fed7aa', A2, 3, 8)
rect(s, 122, 180, 30, 250, '#ffffff', A2, 1.5); rect(s, 222, 180, 30, 250, '#ffffff', A2, 1.5)
rect(s, 130, 110, 14, 310, '#e5e7eb', DK, 2); rect(s, 230, 110, 14, 310, '#e5e7eb', DK, 2)
rect(s, 130, 395, 14, 25, RED, RED, 1); rect(s, 230, 395, 14, 25, BLUE, BLUE, 1)
lab(s, 120, 160, 'Thermocouple', RED, 'end', 17, 'bold')
lab(s, 256, 160, 'Reference PRT', BLUE, 'start', 17, 'bold')
lab(s, 190, 455, 'Isothermal zone', A2, 'middle', 17, 'bold')
lab(s, 190, 500, 'Dry block calibrator', A2, 'middle', 18, 'bold')
s.ar(340, 300, 340, 184, A2); s.ar(340, 300, 340, 416, A2)
s.pl([(137, 110), (137, 70), (455, 70), (455, 135), (468, 135)], RED, 2.5)
s.pl([(237, 110), (237, 100), (420, 100), (420, 300), (468, 300)], BLUE, 2.5)
lab(s, 352, 305, 'Depth', A2, 'start', 17, 'bold')
s.box(470, 90, 300, 90, ['Reference junction', 'ice point at 0 °C or CJC'], '#ffffff', A2, size=17)
s.ar(620, 180, 620, 228, A2)
s.box(470, 230, 300, 130, ['Readout or calibrator', 'thermocouple mV', 'and PRT resistance'], L, A2, size=17)
s.box(470, 395, 300, 105, ['Immersion at least', '15 × d plus element', '6 mm probe: about 100 mm'], L, A, size=17)
fig(slug, 'thermocouple-calibration-dry-block-setup-diagram',
    'Thermocouple calibration setup diagram with dry block, reference PRT, ice point and readout',
    'Diagram by Instrumentation Blog of a comparison setup: thermocouple and reference PRT in the same dry block zone, with a known reference junction and a readout.',
    'Methods of Thermocouple Calibration', s.svg())

s = S(560, 'Thermocouple calibration procedure flowchart in 7 steps with pass or fail decision')
s.head('Thermocouple Calibration Procedure in 7 Steps', A2)
B = [(25, 60, ['1. Inspect, record', 'tag, type, insulation']), (285, 60, ['2. Test points', 'at least 3 across range']),
     (545, 60, ['3. Immersion', '15 × d plus element']), (545, 185, ['4. Stabilise', '10 to 20 min per point']),
     (285, 185, ['5. Read 5 times', 'paired, then average']), (25, 185, ['6. Calculate error', 'E = TC minus reference'])]
for x, y, ls in B: s.box(x, y, 230, 80, ls, L, A2, size=17)
s.ar(255, 100, 283, 100, A2); s.ar(515, 100, 543, 100, A2); s.ar(660, 140, 660, 183, A2)
s.ar(545, 225, 517, 225, A2); s.ar(285, 225, 257, 225, A2); s.ar(140, 265, 140, 298, A2)
s.dia(140, 355, 230, 110, ['|E| within', 'class limit?'], '#ffffff', A2, 17)
s.ar(255, 355, 288, 355, A2); lab(s, 271, 345, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(290, 315, 230, 80, ['7. Pass, tag sensor', 'as found and as left'], '#dcfce7', GREEN, size=17)
s.ar(140, 410, 140, 453, A2); lab(s, 152, 437, 'No', RED, 'start', 17, 'bold')
s.box(25, 455, 230, 85, ['Fail: find cause', 'CJC, cable, immersion', 'replace if drifted'], '#fef2f2', RED, size=17)
s.box(545, 315, 230, 130, ['Example, Type K', 'Class 2 at 400 °C', 'E = 1.80 °C', 'limit 3.00 °C: pass'], '#ffffff', A, size=17)
fig(slug, 'thermocouple-calibration-7-steps-flowchart',
    'Thermocouple calibration procedure flowchart: inspect, test points, immersion, stabilise, read, error, pass',
    'Diagram by Instrumentation Blog of the seven step thermocouple check, from inspection and immersion to the error calculation and the pass or fail decision.',
    'Thermocouple Calibration Procedure in 7 Steps', s.svg())

s = S(545, 'Thermocouple calibration error formula and IEC 60584 tolerance example for Type K at 400 °C')
s.head('Thermocouple Calibration Error and Pass or Fail', A2)
s.box(30, 58, 360, 190, ['Error and limit', 'E = T tc minus T ref', 'L = larger of a and b × |t|', 'Pass when |E| ≤ L'], L, A2, size=18)
s.box(410, 58, 360, 190, ['Type K, Class 2', 'T ref 400.0, T tc 401.8 °C', 'E = 1.80 °C', '0.0075 × 400 = 3.00 °C', 'L = 3.00 °C: PASS'], '#ffffff', A2, size=18)
lab(s, 100, 288, 'Allowed band at 400 °C, Class 2', A2, 'start', 17, 'bold')
rect(s, 100, 310, 600, 40, '#dcfce7', GREEN, 2, 4)
s.ln(400, 305, 400, 355, GREY, 2, '4 4')
poly(s, [(580, 330), (570, 300), (590, 300)], RED, RED, 1); s.ln(580, 312, 580, 350, RED, 3)
lab(s, 600, 296, 'E = 1.80 °C', RED, 'start', 17, 'bold')
lab(s, 100, 375, 'minus 3.00', GREY, 'middle', 17); lab(s, 400, 375, '0', GREY, 'middle', 17); lab(s, 700, 375, 'plus 3.00 °C', GREY, 'middle', 17)
table(s, 60, 395, [(220, 'Class'), (260, 'Type K, N or J'), (200, 'Note')],
      [['IEC 60584 Class 1', '±1.5 °C or 0.004 × |t|', 'larger applies'], ['IEC 60584 Class 2', '±2.5 °C or 0.0075 × |t|', 'most common']], A, A2, L, 42)
fig(slug, 'thermocouple-calibration-error-tolerance-infographic',
    'Thermocouple calibration error formula with Type K Class 2 tolerance example at 400 °C',
    'Diagram by Instrumentation Blog of the pass or fail check: a 1.80 °C error at 400 °C sits inside the 3.00 °C Class 2 limit, so the sensor passes.',
    'Error Formula and Pass or Fail Logic', s.svg())

# ================= 5. Siphon =================
slug = 'siphon-sizing-and-selecting-a-siphon-for-pressure-gauge-protection'
A, A2, L = '#15803d', '#14532d', '#f0fdf4'

s = S(540, 'Pressure gauge siphon on a steam line with condensate seal protecting the gauge')
s.head('Pressure Gauge Siphon on a Steam Line', A2)
rect(s, 40, 440, 720, 52, '#fee2e2', RED, 2.5, 4)
lab(s, 400, 472, 'Steam main, hot process steam', '#991b1b', 'middle', 18, 'bold')
tube = 'M200 440 L200 260 Q200 200 260 200 Q320 200 320 260 L320 330 Q320 380 370 380 Q420 380 420 330 L420 168'
path(s, tube, GREY, 18)
path(s, 'M200 440 L200 260 Q200 200 260 200 Q320 200 320 260 L320 300', '#fca5a5', 11)
path(s, 'M320 300 L320 330 Q320 380 370 380 Q420 380 420 330 L420 168', '#60a5fa', 11)
valve_v(s, 200, 410, A2)
circ(s, 420, 118, 48, '#ffffff', A2, 3)
for k in range(7):
    an = math.radians(225 - k * 45)
    s.ln(420 + 40 * math.cos(an), 118 - 40 * math.sin(an), 420 + 32 * math.cos(an), 118 - 32 * math.sin(an), DK, 2)
s.ln(420, 118, 420 + 30 * math.cos(math.radians(60)), 118 - 30 * math.sin(math.radians(60)), RED, 3); dot(s, 420, 118, DK, 4)
lab(s, 215, 416, 'Isolation valve', A2, 'start', 17)
for n, (x, y) in enumerate([(70, 466), (260, 172), (290, 300), (370, 416), (486, 118)], 1): num(s, x, y, n, A, 13)
items = ['Steam main', 'Loop loses heat to air', 'Steam meets condensate', 'Condensate seal', 'Gauge stays cool']
for i, t in enumerate(items):
    y = 95 + i * 48
    num(s, 540, y, i + 1, A, 13); lab(s, 562, y + 6, t, DK, 'start')
s.box(525, 335, 250, 90, ['Fill the loop with water', 'before first start up'], L, A2, size=17)
fig(slug, 'siphon-pressure-gauge-steam-line-diagram',
    'Pressure gauge siphon diagram on a steam line with condensate seal and isolation valve',
    'Diagram by Instrumentation Blog of a gauge siphon: steam condenses in the loop and the trapped condensate seal keeps hot steam away from the gauge.',
    'Why Use a Siphon in Pressure Measurement?', s.svg())

s = S(590, 'Flowchart of the steps to size and select a siphon for a pressure gauge')
s.head('How to Select a Siphon in 6 Steps', A2)
s.box(220, 52, 360, 60, ['1. Operating conditions', 'P_op, T_op and fluid type'], L, A2, size=17)
s.ar(400, 112, 400, 128, A2)
s.dia(400, 170, 260, 80, ['2. Steam, compact', 'or high pressure?'], '#ffffff', A2, 17)
s.pl([(270, 170), (165, 170), (165, 218)], A2); lab(s, 218, 160, 'Steam', A, 'middle', 17, 'bold')
s.pl([(530, 170), (635, 170), (635, 218)], A2); lab(s, 582, 160, 'High P', A, 'middle', 17, 'bold')
s.box(40, 220, 250, 64, ['Pigtail siphon', 'steam, compact'], '#ffffff', A, size=17)
s.box(510, 220, 250, 64, ['Coil siphon', 'high pressure, hotter'], '#ffffff', A, size=17)
s.pl([(165, 284), (165, 350), (218, 350)], A2); s.pl([(635, 284), (635, 350), (582, 350)], A2)
s.box(220, 320, 360, 60, ['3. Material and rating', 'at or above MAWP and T_op'], L, A2, size=17)
s.ar(400, 380, 400, 403, A2)
s.box(220, 405, 360, 60, ['4. Pressure drop', 'Darcy Weisbach, keep it small'], L, A2, size=17)
s.pl([(400, 465), (400, 482), (210, 482), (210, 500)], A2)
s.box(60, 502, 300, 64, ['5. Heat dissipation', 'Fourier law check'], L, A2, size=17)
s.ar(360, 534, 438, 534, A2)
s.box(440, 502, 320, 64, ['6. Connections', 'NPT, BSP or flanged'], A, A2, '#ffffff', 17)
fig(slug, 'siphon-selection-steps-flowchart',
    'Siphon selection flowchart: pigtail or coil type, material rating, pressure drop and connections',
    'Diagram by Instrumentation Blog of the six siphon selection steps, from operating conditions and pigtail or coil choice to pressure drop, heat and connections.',
    'Steps to Select a Siphon', s.svg())

s = S(560, 'Siphon sizing example with Darcy Weisbach pressure drop and Fourier heat dissipation results')
s.head('Siphon Sizing Example: Pressure Drop and Heat', A2)
s.box(30, 58, 740, 110, ['Given: steam at 10 bar and 250 °C, stainless steel siphon', 'k = 16 W/m K, D = 0.01 m, L = 0.5 m, v = 2 m/s', 'rho = 2 kg/m³, friction factor f = 0.02, ΔT = 100 °C'], L, A2, size=18)
s.box(30, 190, 360, 270, ['Pressure drop', 'ΔP = f (L/D) (rho v² / 2)', 'L/D = 0.5 ÷ 0.01 = 50', 'rho v² / 2 = 4', '= 0.02 × 50 × 4', 'ΔP = 4 Pa'], '#ffffff', A, size=18)
s.box(410, 190, 360, 270, ['Heat dissipation', 'A = pi (D/2)²', '= 0.0000785 m²', 'Q = k A (ΔT / L)', '= 16 × 0.0000785 × 200', 'Q = 0.251 W'], '#ffffff', A, size=18)
s.box(30, 480, 740, 56, ['Very small ΔP, so the gauge reading stays accurate'], A, A2, '#ffffff', 18)
fig(slug, 'siphon-sizing-pressure-drop-heat-example-infographic',
    'Siphon sizing calculation example: 4 Pa pressure drop and 0.251 W heat dissipation',
    'Diagram by Instrumentation Blog of the worked siphon example for 10 bar steam: Darcy Weisbach gives 4 Pa and Fourier law gives 0.251 W.',
    'Example Calculation', s.svg())

# ================= 6. PLC retentive memory =================
slug = 'plc-retentive-memory-data-retention'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'

s = S(560, 'PLC retentive memory map showing retained and reset data with battery, capacitor and flash backup')
s.head('PLC Retentive Memory: What Survives Power Loss', A2)
rect(s, 30, 58, 450, 422, '#ffffff', A2, 3, 10)
lab(s, 255, 84, 'CPU data memory', A2, 'middle', 18, 'bold')
rect(s, 40, 100, 430, 190, L, A, 2, 8)
lab(s, 60, 128, 'Retentive, kept', A, 'start', 18, 'bold')
for i, t in enumerate(['Production counters, running hours', 'HMI recipe setpoints', 'Sequence step, resume with care', 'Totalisers for billing']):
    lab(s, 60, 162 + i * 32, t, DK, 'start', 17)
rect(s, 40, 300, 430, 170, '#fef2f2', RED, 2, 8)
lab(s, 60, 328, 'Non retentive, reset', RED, 'start', 18, 'bold')
for i, t in enumerate(['Motor and valve commands', 'Alarm latches and one shots', 'Temporary math results']):
    lab(s, 60, 362 + i * 32, t, DK, 'start', 17)
s.box(530, 80, 240, 80, ['Battery', 'lithium cell keeps RAM'], '#ffffff', A2, size=17)
s.box(530, 180, 240, 80, ['Super capacitor', 'hours to days'], '#ffffff', A2, size=17)
s.box(530, 280, 240, 80, ['Flash at power down', 'S7 1200 and S7 1500'], '#ffffff', A2, size=17)
s.ln(500, 120, 500, 320, A2)
for y in (120, 220, 320): s.ln(528, y, 500, y, A2)
s.ar(500, 195, 472, 195, A2)
s.box(530, 385, 240, 90, ['Safe restart', 'commands come back OFF'], '#fef2f2', RED, size=17)
s.ar(528, 430, 472, 430, RED)
s.box(30, 495, 740, 50, ['Retain totals and setpoints, never retain start or open commands'], A, A2, '#ffffff', 18)
fig(slug, 'plc-retentive-memory-retain-map-diagram',
    'PLC retentive memory diagram: retained counters and setpoints vs reset commands, with backup',
    'Diagram by Instrumentation Blog showing which PLC data is kept through a power cut, which is reset, and how battery, capacitor or flash backup keeps it.',
    'Retentive vs Non Retentive Data', s.svg())

s = S(580, 'PLC restart sequence flowchart with retain restore, non retentive reset and first scan check')
s.head('PLC Restart Sequence and Retained Data', A2)
F = [(55, ['Power returns', 'CPU runs self tests']), (135, ['Startup mode', 'warm, cold or hot']),
     (215, ['Retain restored', 'retentive values loaded']), (295, ['Non retentive reset', 'tags to start values'])]
for i, (y, ls) in enumerate(F):
    s.box(40, y, 380, 56, ls, L, A2, size=17)
    s.ar(230, y + 56, 230, y + 78 if i < 3 else y + 88, A2)
s.dia(230, 430, 340, 90, ['First scan logic:', 'retained step safe?'], '#ffffff', A2, 17)
s.ar(230, 475, 230, 503, A2); lab(s, 242, 494, 'Yes', GREEN, 'start', 17, 'bold')
s.box(40, 505, 380, 56, ['RUN', 'normal cyclic scan'], A, A2, '#ffffff', 17)
s.ar(400, 430, 478, 430, A2); lab(s, 440, 420, 'No', RED, 'middle', 17, 'bold')
s.box(480, 395, 290, 70, ['Hold sequence', 'until operator confirms'], '#fef2f2', RED, size=17)
s.pl([(625, 465), (625, 533), (422, 533)], RED)
lab(s, 638, 505, 'Confirmed', RED, 'start', 17)
s.box(480, 55, 290, 300, ['Restart types', 'Warm: keeps retain data', 'Cold: resets retain too', '(S7 300 and S7 400)', 'Hot: resumes at the break', '(S7 400 only)', 'S7 1200, 1500: warm only'], '#ffffff', A, size=17)
fig(slug, 'plc-retentive-memory-restart-sequence-flowchart',
    'PLC warm restart flowchart: self test, retain restored, non retentive reset, first scan, RUN',
    'Diagram by Instrumentation Blog of what a PLC does when power returns, from restoring retentive values to first scan checks before the normal scan.',
    'Warm, Cold and Hot Restart', s.svg())

s = S(560, 'PLC retentive memory byte budget example with REAL, DINT, INT and BOOL tags')
s.head('PLC Retentive Memory Byte Budget Example', A2)
s.box(30, 55, 740, 56, ['Retain bytes = 4 × REAL + 4 × DINT + 2 × INT + roundup(BOOL ÷ 8)'], L, A2, size=18)
rows = [('150 REAL × 4', 600), ('100 DINT × 4', 400), ('200 INT × 2', 400), ('160 BOOL ÷ 8', 20)]
for i, (t, v) in enumerate(rows):
    y = 135 + i * 52
    lab(s, 200, y + 26, t, DK, 'end', 17, 'bold')
    rect(s, 215, y + 6, max(v / 600 * 420, 4), 32, A if i % 2 == 0 else '#a78bfa', A2, 1.5, 3)
    lab(s, 225 + max(v / 600 * 420, 4), y + 28, f'{v} bytes', A2, 'start', 17, 'bold')
lab(s, 400, 368, 'Total = 600 + 400 + 400 + 20 = 1420 bytes', A2, 'middle', 18, 'bold')
rect(s, 60, 385, 680, 36, '#ffffff', A2, 2, 4)
rect(s, 60, 385, 680 * 1420 / 10240, 36, A, A2, 2, 4)
lab(s, 168, 410, '13.9%', A2, 'start', 17, 'bold')
lab(s, 400, 450, '1420 ÷ 10240 × 100 = 13.9 percent, keep 30% spare', DK, 'middle', 17)
s.box(30, 475, 740, 60, ['Packaging line: 160 + 96 + 120 + 12 = 388 bytes, 19% of 2048'], '#ffffff', A, size=18)
fig(slug, 'plc-retentive-memory-byte-budget-infographic',
    'PLC retain byte budget calculation: 1420 bytes, 13.9 percent of 10240 available',
    'Diagram by Instrumentation Blog of the retain byte budget: 150 REAL, 100 DINT, 200 INT and 160 BOOL tags need 1420 bytes, 13.9 percent of the CPU.',
    'Retain Byte Budget Formula', s.svg())

# ================= 7. Spurious trip rate =================
slug = 'spurious-trip-rate-sis-mttfs'
A, A2, L = '#b91c1c', '#7f1d1d', '#fef2f2'

def vote(s, x0, y0, n, logic, title, formula, note):
    rect(s, x0, y0, 370, 245, '#ffffff', A, 2, 10)
    lab(s, x0 + 185, y0 + 28, title, A2, 'middle', 20, 'bold')
    ys = {1: [110], 2: [82, 138], 3: [62, 110, 158]}[n]
    for k, yy in enumerate(ys):
        circ(s, x0 + 55, y0 + yy, 18, L, A2, 2); lab(s, x0 + 55, y0 + yy + 6, f'S{k+1}', A2, 'middle', 17, 'bold')
        s.ar(x0 + 73, y0 + yy, x0 + 148, y0 + 110, A2, 2)
    s.box(x0 + 150, y0 + 80, 100, 60, [logic], A, A2, '#ffffff', 18)
    s.ar(x0 + 250, y0 + 110, x0 + 278, y0 + 110, A2)
    s.box(x0 + 280, y0 + 90, 75, 40, ['Trip'], '#ffffff', A2, size=17)
    lab(s, x0 + 185, y0 + 203, formula, A2, 'middle', 19, 'bold')
    lab(s, x0 + 185, y0 + 232, note, DK, 'middle', 17)

s = S(575, 'Spurious trip rate formulas for 1oo1, 1oo2, 2oo2 and 2oo3 voting architectures')
s.head('Spurious Trip Rate by Voting Architecture', A2)
vote(s, 20, 55, 1, '1oo1', '1oo1', 'STR ≈ λS', 'Baseline, single channel')
vote(s, 410, 55, 2, 'OR', '1oo2', 'STR ≈ 2λS', 'Either trips, double false trips')
vote(s, 20, 315, 2, 'AND', '2oo2', 'STR ≈ 2λS² × MTTR', 'Fewest false trips, weaker safety')
vote(s, 410, 315, 3, '2 of 3', '2oo3', 'STR ≈ 6λS² × MTTR', 'Good safety and availability')
fig(slug, 'spurious-trip-rate-voting-architectures-diagram',
    'Spurious trip rate diagram for 1oo1, 1oo2, 2oo2 and 2oo3 voting with STR formulas',
    'Diagram by Instrumentation Blog of four voting schemes and their false trip formulas, from 1oo1 at lambda S to 2oo3 at 6 lambda S squared times MTTR.',
    '4 Smart Voting Choices', s.svg())

s = S(580, 'Flowchart to calculate MTTFS and reduce nuisance trips in a safety instrumented function')
s.head('MTTFS Check and Nuisance Trip Reduction', A2)
F = [(55, ['λS per channel', 'safe failure rate per hour']), (135, ['Pick voting', '1oo1, 1oo2, 2oo2 or 2oo3']),
     (215, ['Calculate STR', 'with the voting formula']), (295, ['MTTFS in years', '= 1 ÷ (STR × 8760)'])]
for i, (y, ls) in enumerate(F):
    s.box(60, y, 400, 56, ls, L, A2, size=17)
    s.ar(260, y + 56, 260, y + 78 if i < 3 else y + 68, A2)
s.dia(260, 415, 340, 100, ['MTTFS meets the', 'SRS false trip target?'], '#ffffff', A2, 17)
s.ar(260, 465, 260, 503, A2); lab(s, 272, 492, 'Yes', GREEN, 'start', 17, 'bold')
s.box(60, 505, 400, 56, ['Accept design', 'also check PFDavg in SIL'], A, A2, '#ffffff', 17)
s.ar(430, 415, 508, 415, A2); lab(s, 470, 405, 'No', RED, 'middle', 17, 'bold')
s.box(510, 360, 260, 115, ['Lower false trips', 'reliable devices,', 'diagnostics, 2oo3,', 'final element care'], '#fef2f2', RED, size=17)
s.pl([(640, 360), (640, 163), (462, 163)], RED)
lab(s, 652, 270, 'Redesign', RED, 'start', 17, 'bold')
s.box(490, 55, 280, 95, ['Example', 'λS = 0.000002 per h', '1oo1: 57.1 years'], '#ffffff', A, size=17)
fig(slug, 'spurious-trip-rate-mttfs-calculation-flowchart',
    'MTTFS calculation flowchart from safe failure rate and voting to false trip target check',
    'Diagram by Instrumentation Blog of the false trip check: pick voting, calculate STR and MTTFS, compare with the SRS target, then improve devices or voting.',
    'Ways to Lower Nuisance Shutdowns', s.svg())

s = S(560, 'Spurious trip rate example: MTTFS in years for each voting architecture on a log scale')
s.head('Spurious Trip Rate Example: MTTFS by Voting', A2)
lab(s, 400, 70, 'λS = 0.000002 per hour, MTTR = 8 h, MTTFS = 1 ÷ (STR × 8760)', DK, 'middle', 17)
X0, K = 230, 70
data = [('1oo1', 'STR ≈ λS', 57.1, '57.1 years'), ('1oo2', 'STR ≈ 2λS', 28.5, '28.5 years'),
        ('2oo2', 'STR ≈ 2λS² × MTTR', 1783676, '1783676 years'), ('2oo3', 'STR ≈ 6λS² × MTTR', 594559, '594559 years')]
for i, (n, f, v, t) in enumerate(data):
    y = 95 + i * 75
    lab(s, 212, y + 20, n, A2, 'end', 19, 'bold'); lab(s, 212, y + 44, f, GREY, 'end', 17)
    w = math.log10(v) * K
    rect(s, X0, y + 6, w, 46, A if i < 2 else A2, A2, 1.5, 4)
    if w > 300: lab(s, X0 + w - 10, y + 36, t, '#ffffff', 'end', 17, 'bold')
    else: lab(s, X0 + w + 10, y + 36, t, A2, 'start', 17, 'bold')
s.ln(X0, 405, X0 + 7 * K, 405, GREY, 2)
for k, tl in enumerate(['1', '10', '100', '1k', '10k', '100k', '1M', '10M']):
    s.ln(X0 + k * K, 400, X0 + k * K, 410, GREY, 2); lab(s, X0 + k * K, 432, tl, GREY, 'middle', 17)
lab(s, 475, 460, 'Years between false trips, log scale', DK, 'middle', 17, 'bold')
s.box(30, 478, 740, 66, ['Redundant figures are upper limits', 'common cause safe failures set a floor'], L, A2, size=17)
fig(slug, 'spurious-trip-rate-mttfs-voting-chart-infographic',
    'MTTFS chart by voting: 1oo1 57.1 years, 1oo2 28.5 years, 2oo3 594559 years',
    'Diagram by Instrumentation Blog of the worked example with a safe failure rate of 0.000002 per hour and 8 hour MTTR, showing MTTFS for each voting scheme.',
    'False Trip Formulas and MTTFS', s.svg())

# ================= 8. Integrated circuits =================
slug = 'types-of-integrated-circuits-explained'
A, A2, L = '#4338ca', '#312e81', '#eef2ff'

s = S(545, 'Monolithic vs hybrid integrated circuit construction cross section diagram')
s.head('Integrated Circuits: Monolithic vs Hybrid Build', A2)
rect(s, 20, 58, 370, 405, '#ffffff', A, 2, 10); rect(s, 410, 58, 370, 405, '#ffffff', A, 2, 10)
lab(s, 205, 90, 'Monolithic IC', A2, 'middle', 20, 'bold'); lab(s, 595, 90, 'Hybrid IC', A2, 'middle', 20, 'bold')
rect(s, 40, 190, 330, 130, '#c7d2fe', A2, 2.5, 4)
s.box(50, 225, 108, 50, ['Transistor'], '#ffffff', A2, size=17)
s.box(162, 225, 98, 50, ['Resistor'], '#ffffff', A2, size=17)
s.box(264, 225, 100, 50, ['Capacitor'], '#ffffff', A2, size=17)
s.pl([(104, 225), (104, 205), (211, 205), (211, 225)], '#d97706', 3, False)
s.pl([(211, 205), (314, 205), (314, 225)], '#d97706', 3, False)
lab(s, 205, 165, 'Metal traces on top', '#b45309', 'middle', 17, 'bold')
lab(s, 205, 345, 'One continuous silicon die', A2, 'middle', 17, 'bold')
lab(s, 205, 395, 'Cheap at volume, very reliable', DK, 'middle', 17)
lab(s, 205, 425, 'Most ICs made today', DK, 'middle', 17)
rect(s, 430, 280, 330, 40, '#e7e5e4', GREY, 2.5, 3)
s.box(440, 222, 90, 58, ['Chip 1'], '#c7d2fe', A2, size=17)
s.box(540, 222, 90, 58, ['Chip 2'], '#c7d2fe', A2, size=17)
rect(s, 648, 260, 40, 20, '#fde68a', DK, 2)
s.ln(718, 250, 718, 280, DK, 3); s.ln(730, 250, 730, 280, DK, 3)
lab(s, 690, 238, 'R and C', DK, 'middle', 17, 'bold')
s.ln(530, 276, 540, 276, '#d97706', 3); s.ln(630, 276, 648, 276, '#d97706', 3); s.ln(688, 276, 718, 276, '#d97706', 3)
lab(s, 595, 165, 'Separate chips plus discrete parts', A2, 'middle', 17, 'bold')
lab(s, 595, 345, 'Ceramic substrate', GREY, 'middle', 17, 'bold')
lab(s, 595, 380, 'Thick or thin film links', DK, 'middle', 17)
lab(s, 595, 410, 'Tighter tolerance, more power', DK, 'middle', 17)
lab(s, 595, 440, 'Larger, costlier, lower volume', DK, 'middle', 17)
s.box(20, 480, 760, 48, ['Both can be digital, analog or mixed signal: build is not function'], A, A2, '#ffffff', 18)
fig(slug, 'integrated-circuits-monolithic-vs-hybrid-diagram',
    'Monolithic vs hybrid integrated circuits construction diagram with silicon die and ceramic substrate',
    'Diagram by Instrumentation Blog comparing a monolithic IC built on one silicon die with a hybrid IC that mounts separate chips and parts on a ceramic substrate.',
    'Monolithic vs Hybrid Construction, in More Depth', s.svg())

s = S(600, 'Flowchart to classify an IC by integration level from SSI to ULSI using device count')
s.head('Integrated Circuits Integration Level Classifier', A2)
s.box(110, 52, 300, 50, ['Count devices on the die'], A, A2, '#ffffff', 18)
s.ar(260, 102, 260, 113, A2)
Q = [(150, 'Up to 100?', ['SSI', '1 to 100 devices']), (250, 'Up to 1,000?', ['MSI', '100 to 1,000 devices']),
     (350, 'Up to 10,000?', ['LSI', '1,000 to 10,000 devices']), (450, 'Up to 1,000,000?', ['VLSI', '10,000 to 1,000,000'])]
for i, (cy, q, r) in enumerate(Q):
    s.dia(260, cy, 270, 70, [q], '#ffffff', A2, 18)
    s.ar(395, cy, 478, cy, A2); lab(s, 436, cy - 9, 'Yes', GREEN, 'middle', 17, 'bold')
    s.box(480, cy - 28, 290, 56, r, L, A2, size=17)
    s.ar(260, cy + 35, 260, cy + 63 if i < 3 else cy + 68, A2); lab(s, 272, cy + 56, 'No', RED, 'start', 17, 'bold')
s.box(130, 520, 260, 56, ['ULSI', '1 million to 10 million+'], A, A2, '#ffffff', 17)
s.box(480, 505, 290, 72, ['Example: 50,000 devices', 'falls in VLSI'], '#ffffff', A, size=17)
fig(slug, 'integrated-circuits-integration-level-flowchart',
    'IC integration level flowchart: SSI, MSI, LSI, VLSI and ULSI by transistor count',
    'Diagram by Instrumentation Blog of how device count on one die sorts a chip into SSI, MSI, LSI, VLSI or ULSI, with 50,000 devices falling in VLSI.',
    'Integration Level: What SSI Through ULSI Really Measures', s.svg())

s = S(525, 'Digital vs analog vs mixed signal integrated circuits compared with waveforms and examples')
s.head('Integrated Circuits by Signal Type Compared', A2)
cards = [('Digital IC', ['Two discrete states', 'Logic gate', '7400 series NAND', 'Noise margin, speed']),
         ('Analog IC', ['Continuous range', 'Amplifier', 'LM741 op amp', 'Linearity, gain accuracy']),
         ('Mixed signal IC', ['Both, on one die', 'Converter circuit', 'ADC, DAC', 'Isolation of domains'])]
for i, (n, vals) in enumerate(cards):
    x = 20 + i * 260
    rect(s, x, 58, 240, 450, '#ffffff', A, 2, 10)
    s.box(x, 58, 240, 46, [n], A if i != 1 else A2, A2, '#ffffff', 19)
    if i == 0:
        s.pl([(x + 30, 190), (x + 30, 135), (x + 80, 135), (x + 80, 190), (x + 130, 190), (x + 130, 135), (x + 180, 135), (x + 180, 190), (x + 210, 190)], A2, 3, False)
    elif i == 1:
        pts = [(x + 25 + k * 4, 162 - 28 * math.sin(k * 4 / 190 * 4 * math.pi)) for k in range(48)]
        s.pl(pts, A2, 3, False)
    else:
        pts = [(x + 20 + k * 3, 162 - 25 * math.sin(k * 3 / 90 * 2 * math.pi)) for k in range(31)]
        s.pl(pts, A2, 3, False)
        s.ar(x + 112, 162, x + 132, 162, A2, 2)
        st = [(x + 138, 190)]
        for k in range(5): st += [(x + 138 + k * 16, 190 - k * 12), (x + 138 + (k + 1) * 16, 190 - k * 12)]
        s.pl(st, A2, 3, False)
    for j, (h, v) in enumerate(zip(['Signal states', 'Building block', 'Example', 'Design focus'], vals)):
        y = 245 + j * 70
        lab(s, x + 120, y, h, A, 'middle', 17, 'bold'); lab(s, x + 120, y + 26, v, DK, 'middle', 17)
fig(slug, 'integrated-circuits-signal-types-comparison-infographic',
    'Types of integrated circuits by signal: digital vs analog vs mixed signal ICs with examples',
    'Diagram by Instrumentation Blog comparing digital, analog and mixed signal ICs by signal states, building block, typical example and design focus.',
    'IC Signal Types Compared', s.svg())

# ================= 9. How to select the right PLC =================
slug = 'how-to-select-right-plc'
A, A2, L = '#0e7490', '#164e63', '#ecfeff'

s = S(560, 'PLC hardware selection block diagram with power supply, CPU, communication ports and I/O modules')
s.head('PLC Selection: Hardware and System Capacity', A2)
s.box(250, 60, 300, 80, ['Communication', 'Ethernet, serial, USB'], L, A2, size=17)
s.box(590, 60, 190, 80, ['Networked to', 'HMI, SCADA, VFD'], '#ffffff', A2, size=17)
s.ar(550, 100, 588, 100, A2)
s.box(30, 200, 200, 100, ['Power supply', '24 V DC or', '120 V AC'], '#ffffff', A2, size=17)
s.box(290, 190, 220, 120, ['CPU', 'performance and', 'memory capacity'], A, A2, '#ffffff', 18)
s.ar(230, 250, 288, 250, A2); s.ln(400, 188, 400, 142, A2, 3)
s.box(570, 190, 210, 120, ['Expansion', 'modular: add', 'modules later'], L, A2, size=17)
s.ln(510, 250, 570, 250, A2, 3, '6 4')
s.ln(400, 310, 400, 350, A2, 3); s.ln(107, 350, 692, 350, A2, 3)
IO = [('Digital I/O', 'ON or OFF devices'), ('Analog I/O', 'continuous values'), ('High speed in', 'encoder signals'), ('Pulse or PWM out', 'motion control')]
for i, (a, b) in enumerate(IO):
    x = 20 + i * 195
    s.ar(x + 87, 350, x + 87, 378, A2)
    s.box(x, 380, 175, 80, [a, b], '#ffffff', A, size=17)
s.box(20, 485, 760, 56, ['Match I/O count and type, then allow spare for future expansion'], A, A2, '#ffffff', 18)
fig(slug, 'how-to-select-the-right-plc-hardware-block-diagram',
    'How to select the right PLC: hardware block diagram with CPU, power supply, ports and I/O',
    'Diagram by Instrumentation Blog of the PLC hardware to check during selection: power supply, CPU and memory, communication ports, expansion and the I/O mix.',
    '2. Hardware Features and System Capacity', s.svg())

s = S(560, 'PLC selection flowchart in 10 steps from compatibility to long term support')
s.head('PLC Selection Process in 10 Steps', A2)
St = [['1. Compatibility', 'hardware, software, protocols'], ['2. Hardware capacity', 'CPU, memory, I/O mix'],
      ['3. Languages', 'LD, FBD, ST or SFC'], ['4. Software features', 'online edit, simulation'],
      ['5. Power supply', '24 V DC or 120 V AC'], ['6. Scan time', 'inputs, program, outputs'],
      ['7. Environment', 'heat, vibration, dust, EMI'], ['8. Certifications', 'UL, CE, ATEX, IP, RoHS'],
      ['9. Size and panel space', 'room for expansion'], ['10. Support', 'manuals, training, help']]
for i, ls in enumerate(St):
    col, row = divmod(i, 5)
    x = 40 + col * 390; y = 60 + row * 100
    s.box(x, y, 330, 74, ls, L if (i % 2 == 0) else '#ffffff', A2, size=17)
    if row < 4: s.ar(x + 165, y + 74, x + 165, y + 98, A2)
s.pl([(370, 497), (400, 497), (400, 97), (428, 97)], A2)
fig(slug, 'how-to-select-the-right-plc-10-step-flowchart',
    'PLC selection flowchart: compatibility, hardware, languages, software, power, scan time and support',
    'Diagram by Instrumentation Blog of the ten checks for choosing a PLC, from compatibility and hardware capacity to certifications, panel size and support.',
    'How to Select Right PLC for Your Application', s.svg())

s = S(560, 'PLC scan cycle and the factors that increase scan time')
s.head('PLC Scan Time: Cycle and What Slows It', A2)
s.box(315, 150, 170, 50, ['Read inputs'], A, A2, '#ffffff', 18)
s.box(430, 330, 190, 50, ['Execute program'], A, A2, '#ffffff', 18)
s.box(180, 330, 190, 50, ['Update outputs'], A, A2, '#ffffff', 18)
s.ar(470, 200, 510, 328, A2); s.ar(430, 355, 372, 355, A2); s.ar(290, 328, 330, 202, A2)
circ(s, 400, 268, 48, L, A, 2)
lab(s, 400, 264, 'One scan', A2, 'middle', 17, 'bold'); lab(s, 400, 288, 'in ms', A2, 'middle', 17)
s.box(20, 60, 250, 80, ['Program complexity', 'nested logic, math'], '#ffffff', RED, size=17)
s.box(530, 60, 250, 80, ['I/O processing', 'analog takes longer'], '#ffffff', RED, size=17)
s.box(20, 420, 250, 80, ['Data logging, comms', 'reports, many devices'], '#ffffff', RED, size=17)
s.box(530, 420, 250, 80, ['Special functions', 'PID, motion, counters'], '#ffffff', RED, size=17)
s.box(20, 515, 760, 40, ['Red boxes lengthen the scan, a faster processor shortens it'], L, A2, size=17)
fig(slug, 'how-to-select-the-right-plc-scan-time-infographic',
    'PLC scan time cycle infographic with read inputs, execute program, update outputs and slowdowns',
    'Diagram by Instrumentation Blog of the PLC scan cycle and the program, I/O, logging and special function loads that make each scan take longer.',
    '6. PLC Scan Time and Processing Speed', s.svg())

# ================= 10. SCADA reporting =================
slug = 'scada-reporting-historian-reports'
A, A2, L = '#b45309', '#78350f', '#fffbeb'

s = S(545, 'SCADA reporting architecture from field data and historian through SQL views to the report engine')
s.head('SCADA Reporting Architecture: Historian to Reports', A2)
C = [['Field data', 'PLC and RTU'], ['Historian', 'time stamped,', 'compressed'], ['SQL views', 'aggregates,', 'joins'],
     ['Report', 'engine,', 'templates'], ['Readers', 'PDF, email', 'dashboards', 'ERP']]
for i, ls in enumerate(C):
    x = 20 + i * 155
    s.box(x, 110, 140, 120, ls, A if i == 3 else L, A2, '#ffffff' if i == 3 else A2, 17)
    if i < 4: s.ar(x + 140, 170, x + 153, 170, A2)
T = [(285, ['Scheduled', 'shift, daily']), (455, ['On demand', 'chosen dates']), (625, ['Event driven', 'batch end, trip'])]
for x, ls in T:
    s.box(x, 300, 162, 74, ls, '#ffffff', A, size=17)
s.ar(366, 298, 520, 232, A); s.ar(536, 298, 545, 232, A); s.ar(706, 298, 570, 232, A)
lab(s, 540, 405, 'Report triggers', A2, 'middle', 18, 'bold')
s.box(20, 290, 250, 150, ['Report families', 'Production', 'Quality', 'Energy', 'Maintenance'], L, A2, size=17)
s.box(20, 470, 760, 50, ['Give business tools read only SQL views, not write access'], A2, A2, '#ffffff', 18)
fig(slug, 'scada-reporting-historian-sql-architecture-diagram',
    'SCADA reporting architecture diagram: field data, historian, SQL views, report engine and readers',
    'Diagram by Instrumentation Blog of how plant data flows from PLCs into the historian, through SQL views and a report engine run by schedule, demand or event.',
    'SQL Integration and Plant Reports', s.svg())

s = S(580, 'SCADA reporting setup flowchart in 6 steps with totals validation loop')
s.head('SCADA Reporting: 6 Practical Steps', A2)
F = [(55, ['1. Define readers', 'who reads it and why']), (135, ['2. Clean tag names', 'consistent convention']),
     (215, ['3. Pick aggregates', 'average, total, min, max']), (295, ['4. Set triggers', 'scheduled, demand, event'])]
for i, (y, ls) in enumerate(F):
    s.box(40, y, 380, 58, ls, L, A2, size=17)
    s.ar(230, y + 58, 230, y + 76 if i < 3 else y + 65, A2)
s.dia(230, 410, 320, 96, ['5. Totals match', 'meters and lab?'], '#ffffff', A2, 17)
s.ar(230, 458, 230, 498, A2); lab(s, 242, 486, 'Yes', GREEN, 'start', 17, 'bold')
s.box(40, 500, 380, 58, ['6. Archive outputs', 'signed reports for audits'], A, A2, '#ffffff', 17)
s.ar(390, 410, 488, 410, A2); lab(s, 440, 400, 'No', RED, 'middle', 17, 'bold')
s.box(490, 370, 280, 80, ['Check tags, time zones,', 'compression, rollover'], '#fef2f2', RED, size=17)
s.pl([(630, 370), (630, 244), (422, 244)], RED); lab(s, 642, 310, 'Rework', RED, 'start', 17, 'bold')
s.box(490, 55, 280, 150, ['Tip', 'use hourly aggregates', 'for monthly reports,', 'not raw 1 s data'], '#ffffff', A, size=17)
fig(slug, 'scada-reporting-6-steps-flowchart',
    'SCADA reporting flowchart: define readers, clean tags, aggregates, triggers, validate totals, archive',
    'Diagram by Instrumentation Blog of six steps for reliable plant reports, with a loop back when report totals do not match meters and lab data.',
    '6 Practical Steps for Better SCADA Reporting', s.svg())

s = S(520, 'SCADA reporting energy per tonne example with meter readings, specific energy and cost')
s.head('SCADA Reporting Example: Energy per Tonne', A2)
K3 = [('Energy used', ['138600 minus 125400', '= 13200 kWh']), ('Specific energy', ['13200 ÷ 480 t', '= 27.50 kWh/t']), ('Cost per tonne', ['27.50 × 8 INR', '= 220.00 INR/t'])]
for i, (h, ls) in enumerate(K3):
    x = 20 + i * 265
    rect(s, x, 65, 230, 230, L, A, 2, 10)
    s.box(x, 65, 230, 50, [h], A, A2, '#ffffff', 19)
    lab(s, x + 115, 175, ls[0], A2, 'middle', 18)
    lab(s, x + 115, 225, ls[1], A2, 'middle', 22, 'bold')
    if i < 2: s.ar(x + 232, 180, x + 263, 180, A2)
s.box(20, 320, 760, 120, ['Formulas', 'Energy used = end reading minus start reading', 'Specific energy = energy used ÷ production', 'Cost per tonne = specific energy × tariff'], '#ffffff', A2, size=18)
s.box(20, 458, 760, 46, ['Handle meter rollover and trend specific energy per shift'], A2, A2, '#ffffff', 18)
fig(slug, 'scada-reporting-energy-per-tonne-infographic',
    'Daily energy report example: 13200 kWh, 27.50 kWh per tonne and 220 INR per tonne',
    'Diagram by Instrumentation Blog of the daily energy KPI: meter readings give 13200 kWh, 480 tonnes give 27.50 kWh per tonne, and 8 INR per kWh gives 220 INR.',
    'Specific Energy Formula', s.svg())

main()
