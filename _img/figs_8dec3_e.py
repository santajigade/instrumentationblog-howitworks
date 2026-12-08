import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'
DARK = '#1a2b4a'

def dot(s, x, y, c=DARK, r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def rect(s, x, y, w, h, fill='#ffffff', stroke=DARK, sw=2.5, rx=0, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def circ(s, x, y, r, fill='#ffffff', stroke=DARK, sw=2.5):
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def ground(s, x, y, c=DARK):
    s.ln(x - 18, y, x + 18, y, c, 3); s.ln(x - 11, y + 8, x + 11, y + 8, c, 3); s.ln(x - 4, y + 16, x + 4, y + 16, c, 3)
def zig(s, x1, x2, y, c, n=6, a=10):
    pts = [(x1, y)] + [(x1 + (i + 0.5) * (x2 - x1) / n, y + (-a if i % 2 == 0 else a)) for i in range(n)] + [(x2, y)]
    s.pl(pts, c, 2.5, False)
def zigv(s, x, y1, y2, c, n=6, a=10):
    pts = [(x, y1)] + [(x + (-a if i % 2 == 0 else a), y1 + (i + 0.5) * (y2 - y1) / n) for i in range(n)] + [(x, y2)]
    s.pl(pts, c, 2.5, False)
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

# ================= 1. Pt100 vs Pt1000 =================
slug = 'rtd-pt100-vs-pt1000-differences'
A, A2, L = '#0f766e', '#134e4a', '#ccfbf1'

s = S(520, 'Pt100 vs Pt1000 2 wire lead wire error circuit: 10 m of 0.5 mm2 copper adds 0.68 ohm, giving 1.77 C error on Pt100 and 0.18 C on Pt1000')
s.head('Pt100 vs Pt1000: 2 Wire Lead Wire Error Circuit', A2)
s.box(40, 150, 170, 170, ['Transmitter', 'measures RTD', 'plus both leads'], L, A2, size=17)
s.ln(210, 190, 330, 190, A2, 3); zig(s, 330, 430, 190, RED); s.ln(430, 190, 600, 190, A2, 3)
s.ln(210, 290, 330, 290, A2, 3); zig(s, 330, 430, 290, RED); s.ln(430, 290, 600, 290, A2, 3)
s.t(380, 166, 'R lead 0.34 Ω', 17, RED, 'bold')
s.t(380, 326, 'R lead 0.34 Ω', 17, RED, 'bold')
s.t(470, 100, '10 m cable, 0.5 mm² copper', 17, A2, 'bold')
s.t(470, 124, '0.017 Ω per m per mm²', 17, GREY)
s.ln(600, 190, 640, 190, A2, 3); s.ln(600, 290, 640, 290, A2, 3)
rect(s, 620, 175, 40, 130, '#ffffff', A2, 2.5, 6)
zigv(s, 640, 190, 290, A, 6, 9)
s.t(680, 230, 'RTD', 18, A2, 'bold', 'start'); s.t(680, 256, 'element', 17, A2, 'normal', 'start')
s.box(30, 380, 230, 100, ['Total lead R', '0.34 + 0.34', '= 0.68 Ω'], '#ffffff', RED, size=17)
s.box(285, 380, 230, 100, ['Pt100 error', '0.68 ÷ 0.385', '= 1.77 °C'], L, A2, size=17)
s.box(540, 380, 230, 100, ['Pt1000 error', '0.68 ÷ 3.85', '= 0.18 °C'], L, A2, size=17)
s.t(400, 508, 'Error = R lead ÷ sensitivity', 17, A2, 'bold')
fig(slug, 'pt100-vs-pt1000-2-wire-lead-wire-error-diagram',
    'Pt100 vs Pt1000 2 wire lead wire error circuit with 0.68 ohm lead resistance',
    'Diagram by Instrumentation Blog of a 2 wire RTD circuit where 10 m of 0.5 mm² cable adds 0.68 ohm, causing 1.77 °C error on a Pt100 but only 0.18 °C on a Pt1000.',
    'Lead Wire Error: The Most Critical Pt100 vs Pt1000 Difference', s.svg())

s = S(610, 'Pt100 vs Pt1000 selection flowchart based on temperature, transmitter support, 2 wire cable length and accuracy')
s.head('How to Choose Pt100 vs Pt1000 RTD', A2)
s.box(140, 50, 240, 44, ['Start: choose RTD type'], L, A2, size=17)
qs = [(155, ['Measuring above', '400 °C?'], ['Pt100', 'usable to 600 °C']),
      (265, ['Transmitter takes', 'Pt100 only?'], ['Pt100', 'universal support']),
      (375, ['2 wire run longer', 'than 5 m?'], ['Pt1000', '2 wire acceptable']),
      (485, ['Highest accuracy', 'needed?'], ['Pt100', '4 wire connection'])]
s.ar(260, 94, 260, 113, A2)
for i, (cy, q, ans) in enumerate(qs):
    s.dia(260, cy, 280, 84, q, '#fff7e6', A2, 17)
    s.ar(400, cy, 488, cy, A2); s.t(444, cy - 10, 'Yes', 17, A2, 'bold')
    s.box(490, cy - 30, 270, 60, ans, L if i % 2 == 0 else '#ffffff', A, size=17)
    if i < 3:
        s.ar(260, cy + 42, 260, cy + 68, A2); s.t(272, cy + 62, 'No', 17, A2, 'bold', 'start')
s.ar(260, 527, 260, 548, A2); s.t(272, 543, 'No', 17, A2, 'bold', 'start')
s.box(90, 550, 340, 50, ['Pt100, 3 wire: standard industrial'], '#ffffff', A2, size=17)
fig(slug, 'pt100-vs-pt1000-rtd-selection-flowchart',
    'Flowchart for choosing a Pt100 or Pt1000 RTD by temperature, wiring and transmitter',
    'Diagram by Instrumentation Blog of the RTD selection logic: Pt100 above 400 °C or for highest accuracy, Pt1000 for 2 wire runs longer than 5 m.',
    'When to Choose Pt100 vs Pt1000', s.svg())

s = S(590, 'Pt100 vs Pt1000 resistance versus temperature table from minus 200 C to 600 C with the linear RTD formula')
s.head('Pt100 vs Pt1000 Resistance vs Temperature Table', A2)
rect(s, 40, 56, 720, 96, L, A2, 2.5, 10)
s.t(400, 90, 'R(T) = R0 × (1 + 0.00385 × T)', 22, A2, 'bold')
s.t(400, 124, 'At 100 °C: Pt100 = 138.5 Ω and Pt1000 = 1385 Ω', 18, A2)
rows = [('minus 200 °C', '18.52', '185.2'), ('minus 50 °C', '80.31', '803.1'), ('0 °C ice point', '100.00', '1000.0'),
        ('25 °C', '109.73', '1097.3'), ('100 °C', '138.51', '1385.1'), ('200 °C', '175.86', '1758.6'),
        ('400 °C', '247.09', '2470.9'), ('600 °C', '313.71', '3137.1')]
table(s, 40, 166, [(240, 'Temperature'), (240, 'Pt100, Ω'), (240, 'Pt1000, Ω')], rows, A, A2, L, rh=40)
s.t(400, 562, 'Sensitivity: 0.385 Ω/°C vs 3.85 Ω/°C, so Pt1000 is always 10 × higher', 17, A2, 'bold')
fig(slug, 'pt100-vs-pt1000-resistance-temperature-table-infographic',
    'Pt100 and Pt1000 RTD resistance to temperature table from minus 200 to 600 °C',
    'Diagram by Instrumentation Blog of Pt100 and Pt1000 resistance values at key temperatures, using R(T) = R0 × (1 + 0.00385 × T) and showing the fixed 10 to 1 ratio.',
    'Pt100 vs Pt1000 Resistance at Key Temperatures', s.svg())

# ================= 2. Override control =================
slug = 'override-control-selector-dcs'
A, A2, L = '#4338ca', '#312e81', '#e0e7ff'

s = S(530, 'Override control diagram: flow controller and pressure limit controller feed a low select to the pump VFD, with external reset feedback to both PIDs')
s.head('Override Control With Low Select and External Reset', A2)
s.box(330, 80, 140, 60, ['LS', 'low select'], L, A2, size=17)
s.box(110, 220, 160, 60, ['FIC', 'flow, normal'], '#ffffff', A2, size=17)
s.box(530, 220, 160, 60, ['PIC', 'pressure limit'], '#ffffff', A2, size=17)
s.pl([(110, 250), (70, 250), (70, 110), (328, 110)], A2, 2.5)
s.pl([(690, 250), (730, 250), (730, 110), (472, 110)], A2, 2.5)
s.t(200, 100, 'A = 72.0%', 17, A2, 'bold'); s.t(600, 100, 'B = 58.0%', 17, A2, 'bold')
s.ar(400, 140, 400, 298, A, 3)
dot(s, 400, 180, A, 6)
s.pl([(400, 180), (150, 180), (150, 218)], A, 2.5, True, '8 6')
s.pl([(400, 180), (650, 180), (650, 218)], A, 2.5, True, '8 6')
s.t(275, 205, 'external reset', 17, A, 'bold')
s.t(412, 262, '58.0% to VFD', 17, A, 'bold', 'start')
s.box(340, 300, 120, 50, ['VFD'], L, A2, size=18)
s.ln(400, 350, 400, 412, A2, 3)
s.ln(30, 440, 372, 440, A2, 5); s.ar(428, 440, 770, 440, A2, 5)
circ(s, 400, 440, 28, '#ffffff', A2, 3); s.t(400, 447, 'P', 18, A2, 'bold')
s.t(400, 498, 'Pump', 17, A2, 'bold')
circ(s, 190, 385, 26, '#ffffff', A2, 2.5); s.t(190, 391, 'FT', 17, A2, 'bold'); s.ln(190, 411, 190, 440, A2, 2)
circ(s, 610, 385, 26, '#ffffff', A2, 2.5); s.t(610, 391, 'PT', 17, A2, 'bold'); s.ln(610, 411, 610, 440, A2, 2)
s.ar(190, 359, 190, 282, A2, 2, '4 4'); s.ar(610, 359, 610, 282, A2, 2, '4 4')
s.t(680, 470, 'Discharge', 17, GREY)
fig(slug, 'override-control-low-select-external-reset-diagram',
    'Override control diagram with flow and pressure controllers feeding a low select to a pump VFD',
    'Diagram by Instrumentation Blog of a pump override scheme where a low select passes the smaller of the flow and pressure controller outputs, with external reset feedback to both PIDs.',
    'What Is Override Control?', s.svg())

s = S(570, 'Override control design flowchart: list constraints, pick selector, match actions, add external reset, test takeover')
s.head('5 Override Control Design Steps Flowchart', A2)
steps = [('List constraints', 'identify every limit that can bind the process'),
         ('Pick the selector', 'low or high, based on the safe direction'),
         ('Match actions', 'align ranges and control actions of all PIDs'),
         ('Add external reset', 'feed the selected output back to each PID'),
         ('Test takeover', 'simulate each limit and check for bumps')]
for i, (t1, t2) in enumerate(steps):
    y = 58 + i * 100
    s.box(130, y, 590, 70, [t1, t2], L if i % 2 == 0 else '#ffffff', A2, size=17)
    num(s, 90, y + 35, i + 1, A, 20)
    if i < 4: s.ar(425, y + 70, 425, y + 98, A2)
fig(slug, 'override-control-design-steps-flowchart',
    'Override control design flowchart from listing constraints to testing a bumpless takeover',
    'Diagram by Instrumentation Blog of the five override control design steps: list constraints, pick the selector, match actions, add external reset and test the takeover.',
    '5 Essential Override Control Design Steps', s.svg())

s = S(500, 'Override control selector logic example: low select of 72.0 and 58.0 percent passes 58.0 percent, high select passes 72.0 percent')
s.head('Override Control Selector Logic Example', A2)
s.t(210, 78, 'Low select = minimum (A, B)', 18, A, 'bold'); s.t(590, 78, 'High select = maximum (A, B)', 18, '#0f766e', 'bold')
def bars(y0, title, win, col):
    s.t(40, y0, title, 19, col, 'bold', 'start')
    for j, (lab, v) in enumerate((('A flow', 72.0), ('B pressure', 58.0))):
        y = y0 + 18 + j * 52
        s.t(150, y + 26, lab, 17, A2, 'bold', 'end')
        c = col if j == win else '#c7d2fe'
        rect(s, 165, y, v * 4.6, 38, c, c, 1, 4)
        s.t(165 + v * 4.6 + 10, y + 26, f'{v:.1f}%', 17, A2, 'bold', 'start')
bars(120, 'Low select passes 58.0%: controller B in control', 1, A)
bars(310, 'High select passes 72.0%: controller A in control', 0, '#0f766e')
s.t(400, 485, 'Both outputs must use the same range and direction', 17, GREY, 'bold')
fig(slug, 'override-control-selector-logic-example-infographic',
    'Low select and high select example with controller outputs of 72.0 and 58.0 percent',
    'Diagram by Instrumentation Blog of the selector logic example where a low select passes 58.0 percent from the pressure controller and a high select would pass 72.0 percent.',
    'Selector Logic Formula', s.svg())

# ================= 3. PLC bit shift =================
slug = 'plc-bit-shift-rotate-instructions'
A, A2, L = '#7e22ce', '#581c87', '#f3e8ff'

s = S(490, 'PLC bit shift left BSL example: bits move one place toward bit 3, Source 0 enters bit 0 and the old bit 3 drops into the UL overflow bit')
s.head('PLC Bit Shift Left (BSL) Example With UL Bit', A2)
cols = [('UL', 190), ('Bit 3', 330), ('Bit 2', 410), ('Bit 1', 490), ('Bit 0', 570), ('Source', 690)]
before = ['0', '1', '1', '0', '1', '0']
after = ['1', '1', '0', '1', '0', '']
for (lab, x), b, a in zip(cols, before, after):
    s.t(x + 35, 102, lab, 17, A2, 'bold')
    hl = lab in ('UL', 'Source')
    rect(s, x, 112, 70, 60, L if not hl else '#fde68a', A2, 2.5, 6); s.t(x + 35, 150, b, 22, A2, 'bold')
    if lab != 'Source':
        rect(s, x, 300, 70, 60, L if not hl else '#fde68a', A2, 2.5, 6); s.t(x + 35, 338, a, 22, A2, 'bold')
s.t(95, 148, 'Before', 18, A2, 'bold'); s.t(95, 326, 'After', 18, A2, 'bold'); s.t(95, 350, 'BSL', 18, A2, 'bold')
for i in range(1, 6):
    x1 = cols[i][1] + 35; x0 = cols[i - 1][1] + 35
    s.ar(x1, 176, x0 + 4, 296, RED if i in (1, 5) else A, 2.5)
s.t(400, 410, 'Old bit 3 (1) drops into UL; Source value 0 enters bit 0', 17, A2, 'bold')
s.t(400, 438, 'Every other bit moves one place toward the high end', 17, GREY)
s.t(400, 466, 'One shift per false to true rung transition', 17, GREY)
fig(slug, 'plc-bit-shift-left-bsl-example-diagram',
    'PLC bit shift left BSL example showing bits before and after one shift with UL overflow',
    'Diagram by Instrumentation Blog of a BSL instruction on four bits, where the Source bit 0 enters bit 0 and the old bit 3 value 1 moves into the UL overflow bit.',
    'BSL: Bit Shift Left Instruction', s.svg())

s = S(530, 'Conveyor tracking flowchart using PLC BSL bit shift: sensor sets Source, conveyor index shifts bits, stations read their bit, UL shows the part leaving')
s.head('Conveyor Tracking With BSL Bit Shift', A2)
s.box(240, 56, 320, 54, ['Part sensor sets Source bit = 1'], L, A2, size=17)
s.ar(400, 110, 400, 133, A2)
s.dia(400, 175, 300, 84, ['Conveyor indexed?', 'rising edge'], '#fff7e6', A2, 17)
s.pl([(250, 175), (90, 175), (90, 83), (238, 83)], A2, 2.5); s.t(170, 165, 'No: wait', 17, A2, 'bold')
s.ar(400, 217, 400, 243, A2); s.t(412, 238, 'Yes', 17, A2, 'bold', 'start')
s.box(220, 245, 360, 54, ['BSL shifts every bit one position'], '#ffffff', A2, size=17)
s.ar(400, 299, 400, 323, A2)
s.dia(400, 365, 300, 84, ['Station bit = 1?', 'part present'], '#fff7e6', A2, 17)
s.ar(550, 365, 598, 365, A2); s.t(574, 355, 'Yes', 17, A2, 'bold')
s.box(600, 335, 180, 60, ['Station output', 'acts on part'], L, A, size=17)
s.ar(400, 407, 400, 433, A2); s.t(412, 428, 'No', 17, A2, 'bold', 'start')
s.pl([(690, 395), (690, 462), (582, 462)], A2, 2.5)
s.box(180, 435, 400, 60, ['UL bit = 1 when the part', 'leaves the end of the array'], '#ffffff', A2, size=17)
fig(slug, 'plc-bit-shift-conveyor-tracking-flowchart',
    'Conveyor tracking flowchart using a PLC BSL bit shift with station bits and UL bit',
    'Diagram by Instrumentation Blog of conveyor part tracking, where a sensor sets the Source bit, each conveyor index shifts the bits and each station reads its own bit position.',
    'Real Applications of Bit Shift and Rotate in PLC Programs', s.svg())

s = S(520, 'PLC bit shift and rotate comparison chart for BSL, BSR, ROL and ROR: direction, operand, new bit, exiting bit and typical use')
s.head('PLC Bit Shift vs Rotate: BSL, BSR, ROL, ROR', A2)
rows = [('Direction', 'Left', 'Right', 'Left, wraps', 'Right, wraps'),
        ('Works on', 'Bit array', 'Bit array', '1 register', '1 register'),
        ('New bit', 'Source', 'Source', 'Exiting bit', 'Exiting bit'),
        ('Exiting bit', 'To UL', 'To UL', 'Into bit 0', 'Into top bit'),
        ('Bits lost?', 'Yes', 'Yes', 'No', 'No'),
        ('Executes', 'Rising edge', 'Rising edge', 'Rising edge', 'Rising edge'),
        ('Typical use', 'Conveyor, FIFO', 'Reverse, LIFO', 'Step sequencer', 'Reverse pattern')]
table(s, 20, 58, [(160, 'Feature'), (150, 'BSL'), (150, 'BSR'), (150, 'ROL'), (150, 'ROR')], rows, A, A2, L, rh=46)
s.t(400, 464, 'ROL: 1000 becomes 0001, the top bit wraps to bit 0', 17, A2, 'bold')
s.t(400, 494, 'ROR: 1000 becomes 0100, bit 0 wraps to the top bit', 17, A2, 'bold')
fig(slug, 'plc-bit-shift-bsl-bsr-rol-ror-comparison-chart',
    'PLC bit shift comparison chart of BSL, BSR, ROL and ROR instructions',
    'Diagram by Instrumentation Blog comparing BSL, BSR, ROL and ROR by direction, operand, new bit source, exiting bit, lost bits and typical PLC uses.',
    'BSL vs BSR vs ROL vs ROR: Full Comparison', s.svg())

# ================= 4. Pressure gauge over range protection =================
slug = 'pressure-gauge-over-range-protection'
A, A2, L = '#c2410c', '#7c2d12', '#ffedd5'

def gauge(s, x, y, r, c):
    circ(s, x, y, r, '#ffffff', c, 3)
    for k in range(7):
        a = math.radians(225 - k * 45)
        s.ln(x + (r - 10) * math.cos(a), y - (r - 10) * math.sin(a), x + (r - 3) * math.cos(a), y - (r - 3) * math.sin(a), c, 2)
    a = math.radians(70); s.ln(x, y, x + (r - 14) * math.cos(a), y - (r - 14) * math.sin(a), RED, 3); dot(s, x, y, c, 4)

s = S(540, 'Pressure gauge over range protection diagram: steam gauge with siphon then snubber, corrosive pump gauge with diaphragm seal then snubber')
s.head('Pressure Gauge Protection: Mounting Order', A2)
s.t(200, 72, 'Steam: siphon then snubber', 18, A2, 'bold')
s.t(590, 72, 'Corrosive: seal then snubber', 18, A2, 'bold')
# left
rect(s, 40, 465, 320, 40, '#e5e7eb', A2, 2.5); s.t(200, 492, 'Steam line, 180 °C', 17, A2, 'bold')
s.ln(200, 465, 200, 440, A2, 3); valve_v(s, 200, 428, A2); s.ln(200, 417, 200, 385, A2, 3)
circ(s, 200, 355, 30, 'none', A, 4); s.ln(200, 385, 200, 325, A, 0)
s.ln(200, 325, 200, 300, A2, 3)
rect(s, 186, 270, 28, 30, '#fde68a', A2, 2.5, 3)
s.ln(200, 270, 200, 218, A2, 3); gauge(s, 200, 172, 46, A2)
s.t(250, 433, 'Isolation valve', 17, A2, 'normal', 'start')
s.t(250, 362, 'Siphon pigtail', 17, A, 'bold', 'start')
s.t(250, 291, 'Snubber', 17, A2, 'bold', 'start')
s.t(258, 177, 'Gauge', 17, A2, 'bold', 'start')
# right
rect(s, 430, 465, 330, 40, '#e5e7eb', A2, 2.5); s.t(595, 492, 'Corrosive pump discharge', 17, A2, 'bold')
s.ln(590, 465, 590, 440, A2, 3)
rect(s, 540, 410, 100, 30, '#ffffff', A2, 2.5, 4); s.ln(545, 425, 635, 425, A, 4)
rect(s, 575, 330, 30, 80, '#fef3c7', A2, 2)
rect(s, 576, 270, 28, 30, '#fde68a', A2, 2.5, 3); s.ln(590, 300, 590, 330, A2, 3)
s.ln(590, 270, 590, 218, A2, 3); gauge(s, 590, 172, 46, A2)
s.t(650, 430, 'Diaphragm seal', 17, A, 'bold', 'start')
s.t(620, 375, 'Fill fluid', 17, A2, 'normal', 'start')
s.t(620, 291, 'Snubber', 17, A2, 'bold', 'start')
s.t(648, 177, 'Gauge', 17, A2, 'bold', 'start')
s.t(400, 532, 'Snubber always sits on the instrument side, next to the gauge', 17, A2, 'bold')
fig(slug, 'pressure-gauge-over-range-protection-mounting-order-diagram',
    'Pressure gauge over range protection diagram with siphon, snubber and diaphragm seal mounting order',
    'Diagram by Instrumentation Blog of two gauge hookups: a steam gauge with a siphon then a snubber, and a corrosive pump gauge with a diaphragm seal then a snubber.',
    'Combining Protection Methods', s.svg())

s = S(620, 'Flowchart for selecting pressure gauge protection: siphon for steam above 60 C, diaphragm seal for corrosive media, snubber for pulsation, overpressure protector above 130 percent')
s.head('How to Select Pressure Gauge Protection', A2)
s.box(120, 50, 280, 44, ['Check each process hazard'], L, A2, size=17)
qs = [(150, ['Steam or hot fluid', 'above 60 °C?'], ['Add siphon tube', 'pre filled with water']),
      (262, ['Corrosive, viscous', 'or fouling media?'], ['Add diaphragm seal', 'compatible material']),
      (374, ['Pulsation, hammer', 'or pressure spikes?'], ['Add snubber', 'piston or orifice type']),
      (486, ['Sustained pressure', 'above 130% of range?'], ['Add overpressure', 'protector (gauge saver)'])]
s.ar(260, 94, 260, 106, A2)
for i, (cy, q, ans) in enumerate(qs):
    s.dia(260, cy, 300, 88, q, '#fff7e6', A2, 17)
    s.ar(410, cy, 478, cy, A2); s.t(444, cy - 10, 'Yes', 17, A2, 'bold')
    s.box(480, cy - 32, 290, 64, ans, L if i % 2 == 0 else '#ffffff', A, size=17)
    s.ar(260, cy + 44, 260, cy + 66, A2); s.t(272, cy + 62, 'Next', 17, A2, 'bold', 'start')
s.box(60, 554, 400, 56, ['Mount the gauge with every', 'device added above'], '#ffffff', A2, size=17)
fig(slug, 'pressure-gauge-over-range-protection-selection-flowchart',
    'Selection flowchart for siphon, diaphragm seal, snubber or overpressure protector on a gauge',
    'Diagram by Instrumentation Blog of gauge protection selection: siphon above 60 °C, diaphragm seal for corrosive or fouling media, snubber for spikes and a protector above 130 percent.',
    'How to Select the Right Protection for Your Application', s.svg())

s = S(460, 'Siphon vs snubber vs diaphragm seal infographic: what each pressure gauge protection device protects against and what it does not')
s.head('Siphon vs Snubber vs Diaphragm Seal at a Glance', A2)
cards = [('Siphon tube', ['thermal damage', 'steam, hot vapour'], ['overpressure', 'pulsation, chemicals']),
         ('Snubber', ['pulsation', 'water hammer, spikes'], ['chemical attack', 'sustained overpressure']),
         ('Diaphragm seal', ['chemical attack', 'fouling, plugging', 'high temperature'], ['pulsation, unless a', 'snubber is added'])]
for i, (name, pro, con) in enumerate(cards):
    x = 30 + i * 252
    rect(s, x, 60, 236, 310, '#ffffff', A2, 2.5, 10)
    rect(s, x, 60, 236, 50, A2, A2, 2.5, 10)
    s.t(x + 118, 93, name, 20, '#ffffff', 'bold')
    s.t(x + 118, 140, 'Protects against', 17, GREEN, 'bold')
    for k, ln in enumerate(pro): s.t(x + 118, 168 + k * 25, ln, 17, A2)
    s.ln(x + 20, 255, x + 216, 255, '#e5e7eb', 2)
    s.t(x + 118, 290, 'Does not protect', 17, RED, 'bold')
    for k, ln in enumerate(con): s.t(x + 118, 318 + k * 25, ln, 17, A2)
rect(s, 30, 390, 740, 52, L, A, 2, 8)
s.t(400, 423, 'Most gauges withstand 130% of full scale before permanent damage', 17, A2, 'bold')
fig(slug, 'pressure-gauge-over-range-protection-devices-infographic',
    'Comparison infographic of siphon, snubber and diaphragm seal pressure gauge protection devices',
    'Diagram by Instrumentation Blog comparing what a siphon, a snubber and a diaphragm seal protect a pressure gauge against, and the hazards each one does not cover.',
    'The Three Main Protection Devices at a Glance', s.svg())

# ================= 5. Voltage sag =================
slug = 'voltage-sag-swell-and-flicker-explained'
A, A2, L = '#b91c1c', '#7f1d1d', '#fee2e2'

s = S(540, 'Voltage sag, swell and flicker sources on a plant feeder one line diagram with power quality analyzers at the main incomer and near the arc welder')
s.head('Voltage Sag, Swell and Flicker Sources on a Plant Bus', A2)
circ(s, 80, 140, 30, L, A2, 3); s.t(80, 148, '~', 26, A2, 'bold'); s.t(80, 196, 'Utility', 17, A2, 'bold')
s.ln(110, 140, 175, 140, A2, 3); circ(s, 195, 140, 20, '#ffffff', A2, 3); circ(s, 225, 140, 20, '#ffffff', A2, 3)
s.t(210, 106, 'Transformer', 17, A2, 'bold')
s.ln(245, 140, 460, 140, A2, 3); s.ln(460, 140, 460, 250, A2, 3)
s.ln(350, 140, 350, 104, A2, 2); dot(s, 350, 140, A2)
s.box(280, 56, 170, 48, ['PQ analyzer 1'], '#ffffff', A, size=17)
s.t(560, 128, 'Main incoming feed', 17, GREY, 'normal')
s.ln(80, 250, 760, 250, A2, 7); s.t(640, 238, 'Plant bus', 17, A2, 'bold')
loads = [(160, ['Large motor', 'starting'], 'Causes sag'), (330, ['Capacitor', 'bank switching'], 'Causes swell'),
         (500, ['Arc welder', 'bay'], 'Causes flicker'), (670, ['VFD and PLC', 'sensitive load'], 'Trips on sag')]
for x, nm, ev in loads:
    s.ln(x, 250, x, 320, A2, 3)
    s.box(x - 75, 320, 150, 64, nm, L, A2, size=17)
    s.t(x, 418, ev, 18, A if ev != 'Trips on sag' else GREY, 'bold')
s.ln(500, 384, 500, 400, A2, 0)
s.box(420, 446, 160, 46, ['PQ analyzer 2'], '#ffffff', A, size=17)
s.ln(500, 446, 500, 428, A, 2, '4 4')
s.t(400, 522, 'Timestamped events from both analyzers point to the real source', 17, A2, 'bold')
fig(slug, 'voltage-sag-swell-flicker-sources-one-line-diagram',
    'Voltage sag, swell and flicker sources on a plant bus with power quality analyzers',
    'Diagram by Instrumentation Blog of a plant feeder where motor starting causes sags, capacitor switching causes swells and an arc welder bay causes flicker, logged by two analyzers.',
    'Setting Up Effective Monitoring', s.svg())

s = S(620, 'Voltage sag, swell and flicker mitigation flowchart: classify the logged event by magnitude and duration, then pick UPS, voltage regulator or static var compensator')
s.head('Voltage Sag, Swell and Flicker Mitigation Flowchart', A2)
s.box(90, 50, 340, 48, ['Log event with a PQ recorder'], L, A2, size=17)
qs = [(158, ['Below 90% for half', 'cycle to 1 minute?'], ['Sag: UPS or dynamic', 'voltage restorer']),
      (270, ['Above 110% for half', 'cycle to 1 minute?'], ['Swell: regulating', 'transformer or conditioner']),
      (382, ['Rapid repeated swings,', 'Pst above 1.0?'], ['Flicker: static var', 'compensator or cap bank'])]
s.ar(260, 98, 260, 112, A2)
for i, (cy, q, ans) in enumerate(qs):
    s.dia(260, cy, 330, 90, q, '#fff7e6', A2, 17)
    s.ar(425, cy, 478, cy, A2); s.t(452, cy - 10, 'Yes', 17, A2, 'bold')
    s.box(480, cy - 34, 295, 68, ans, L if i % 2 == 0 else '#ffffff', A, size=17)
    s.ar(260, cy + 45, 260, cy + 66, A2); s.t(272, cy + 62, 'No', 17, A2, 'bold', 'start')
s.box(80, 448, 360, 68, ['Longer than 1 minute:', 'outage, plan backup power'], '#ffffff', A2, size=17)
s.t(400, 560, 'Surge protection alone does not fix a sustained rise', 17, A, 'bold')
s.t(400, 590, 'Review the logged data monthly, not only after complaints', 17, GREY)
fig(slug, 'voltage-sag-swell-flicker-mitigation-flowchart',
    'Voltage sag mitigation flowchart choosing UPS, voltage regulator or static var compensator',
    'Diagram by Instrumentation Blog of classifying a logged power quality event as a sag, swell or flicker by magnitude and duration, then choosing the matching mitigation equipment.',
    'Mitigation Approaches', s.svg())

s = S(520, 'Voltage sag, swell and flicker RMS magnitude chart with the IEEE 1159 bands: sag 10 to 90 percent, swell 110 to 180 percent, flicker under 5 percent')
s.head('Voltage Sag, Swell and Flicker on an RMS Trend', A2)
def gy(p): return 470 - p * 1.9
s.raw(f'<rect x="100" y="{gy(90)}" width="460" height="{gy(10) - gy(90)}" fill="#fee2e2"/>')
s.raw(f'<rect x="100" y="{gy(180)}" width="460" height="{gy(110) - gy(180)}" fill="#dbeafe"/>')
s.raw(f'<rect x="100" y="{gy(110)}" width="460" height="{gy(90) - gy(110)}" fill="#dcfce7"/>')
for p in (0, 50, 90, 110, 150, 180):
    s.t(90, gy(p) + 6, f'{p}%', 17, GREY, 'normal', 'end')
s.ln(100, gy(0), 560, gy(0), A2, 2.5); s.ln(100, gy(0), 100, gy(200), A2, 2.5)
s.t(330, 498, 'Time', 17, A2, 'bold')
pts = [(100, gy(100)), (165, gy(100)), (170, gy(70)), (230, gy(70)), (235, gy(100)), (295, gy(100)), (300, gy(125)),
       (360, gy(125)), (365, gy(100)), (420, gy(100))]
pts += [(420 + k * 2, gy(100 + 4 * math.sin(k * 0.6))) for k in range(66)]
s.pl(pts, DARK, 3, False)
s.ln(100, gy(70), 560, gy(70), GREY, 1.5, '6 5')
s.t(200, gy(70) + 26, 'Sag', 18, A, 'bold')
s.t(330, gy(125) - 12, 'Swell', 18, '#1d4ed8', 'bold')
s.t(490, gy(100) - 22, 'Flicker', 18, '#7c3aed', 'bold')
s.t(330, gy(150) + 6, 'Swell band', 17, '#1d4ed8')
s.t(330, gy(40) + 6, 'Sag band', 17, A)
s.t(555, gy(70) - 8, 'SMPS ride through near 70%', 17, GREY, 'normal', 'end')
cards = [('Sag', '10 to 90%', A), ('Swell', '110 to 180%', '#1d4ed8'), ('Flicker', 'often under 5%', '#7c3aed')]
for i, (n, m, c) in enumerate(cards):
    y = 70 + i * 120
    rect(s, 590, y, 190, 104, '#ffffff', c, 2.5, 10)
    s.t(685, y + 32, n, 20, c, 'bold'); s.t(685, y + 60, m, 17, A2)
    s.t(685, y + 86, 'half cycle to 1 min' if i < 2 else 'while load runs', 17, GREY)
s.t(685, 450, 'IEEE 1159 short', 17, A2, 'bold'); s.t(685, 474, 'duration events', 17, A2, 'bold')
fig(slug, 'voltage-sag-swell-flicker-rms-magnitude-chart',
    'RMS voltage trend chart marking sag, swell and flicker bands from IEEE 1159',
    'Diagram by Instrumentation Blog of an RMS voltage trend with a sag below 90 percent, a swell above 110 percent and small repeated flicker swings, with the IEEE 1159 magnitude bands.',
    'Defining the Three Events', s.svg())

# ================= 6. Smart transmitter =================
slug = 'what-is-smart-transmitter'
A, A2, L = '#1d4ed8', '#1e3a8a', '#dbeafe'

s = S(470, 'Smart transmitter block diagram with sensor, ADC, microprocessor, DAC and HART output, compared with a conventional analog transmitter')
s.head('Smart Transmitter Block Diagram vs Conventional', A2)
s.t(21, 84, 'Smart transmitter', 18, A, 'bold', 'start')
bl = [(21, 115, ['Sensor', 'transducer']), (158, 125, ['ADC', 'counts']), (305, 165, ['Microprocessor', 'with memory']),
      (492, 115, ['DAC', 'mA signal']), (629, 150, ['4 to 20 mA', 'plus HART'])]
for i, (x, w, ln) in enumerate(bl):
    s.box(x, 100, w, 76, ln, L if i != 2 else '#bfdbfe', A2, size=17)
    if i < 4: s.ar(x + w, 138, bl[i + 1][0] - 2, 138, A2)
s.raw('<line x1="387" y1="190" x2="387" y2="226" stroke="#1d4ed8" stroke-width="2.5" marker-end="url(#ah)" marker-start="url(#ah)"/>')
s.box(290, 230, 195, 52, ['HART communicator'], '#ffffff', A, size=17)
s.t(502, 262, 'two way digital data', 17, GREY, 'normal', 'start')
s.ln(21, 316, 779, 316, '#e5e7eb', 2)
s.t(21, 348, 'Conventional analog transmitter', 18, GREY, 'bold', 'start')
s.box(21, 365, 160, 70, ['Sensor', 'transducer'], '#f3f4f6', GREY, GREY, 17)
s.box(260, 365, 260, 70, ['Analog electronics', 'converts the signal'], '#f3f4f6', GREY, GREY, 17)
s.box(600, 365, 179, 70, ['4 to 20 mA', 'no digital data'], '#f3f4f6', GREY, GREY, 17)
s.ar(181, 400, 258, 400, GREY); s.ar(520, 400, 598, 400, GREY)
fig(slug, 'smart-transmitter-block-diagram',
    'Smart transmitter block diagram with sensor, ADC, microprocessor, DAC and HART output',
    'Diagram by Instrumentation Blog of a smart transmitter signal path through ADC, microprocessor and DAC to a 4 to 20 mA plus HART output, compared with a conventional transmitter.',
    'Block Diagram:', s.svg())

s = S(590, 'Smart transmitter signal processing flowchart from sensor measurement to ADC count, microprocessor, DAC 4 to 20 mA output and HART')
s.head('How a Smart Transmitter Processes the Signal', A2)
steps = ['Sensor measures temperature, pressure or level',
         'Electrical signal goes to the ADC',
         'ADC turns it into a digital count for the PV',
         'Microprocessor converts the count to an mA value',
         'DAC drives the 4 to 20 mA loop output',
         'HART digital signal rides on the same loop']
for i, t in enumerate(steps):
    y = 58 + i * 88
    s.box(130, y, 620, 62, [t], L if i % 2 == 0 else '#ffffff', A2, size=18)
    num(s, 90, y + 31, i + 1, A, 20)
    if i < 5: s.ar(440, y + 62, 440, y + 86, A2)
fig(slug, 'smart-transmitter-signal-processing-flowchart',
    'Smart transmitter signal flowchart from sensor to ADC, microprocessor, DAC and HART',
    'Diagram by Instrumentation Blog of the six steps inside a smart transmitter, from the sensor signal and ADC count to the microprocessor, the DAC 4 to 20 mA output and HART.',
    'Few integral parts of the smart transmitter', s.svg())

s = S(510, 'Smart transmitter vs conventional transmitter comparison table and rangeability bars: up to 100 to 1 versus 15 to 1 or 20 to 1')
s.head('Smart Transmitter vs Conventional Transmitter', A2)
rows = [('Communication', 'HART plus 4 to 20 mA', '4 to 20 mA only'),
        ('Zero and span', 'Full digital display', 'Limited to 2 to 3%'),
        ('Rangeability', 'Up to 100:1', '15:1 or 20:1'),
        ('Calibration', 'Remote, stored in memory', 'Manual on site'),
        ('Digital reading', 'Yes, via HART', 'No')]
table(s, 20, 58, [(200, 'Feature'), (290, 'Smart'), (270, 'Conventional')], rows, A, A2, L, rh=46)
s.t(20, 368, 'Turndown (rangeability)', 18, A2, 'bold', 'start')
rect(s, 160, 384, 500, 34, A, A, 1, 4); s.t(150, 407, 'Smart', 17, A2, 'bold', 'end'); s.t(670, 407, '100:1', 18, A, 'bold', 'start')
rect(s, 160, 432, 100, 34, '#9ca3af', '#9ca3af', 1, 4); s.t(150, 455, 'Analog', 17, A2, 'bold', 'end'); s.t(270, 455, '20:1', 18, GREY, 'bold', 'start')
s.t(400, 496, 'A wider turndown lets one transmitter cover a wider span', 17, GREY)
fig(slug, 'smart-transmitter-vs-conventional-transmitter-infographic',
    'Smart transmitter vs conventional transmitter comparison with 100 to 1 rangeability bars',
    'Diagram by Instrumentation Blog comparing smart and conventional transmitters on communication, zero and span, calibration, diagnostics and rangeability of 100 to 1 versus 20 to 1.',
    'What is differences between smart transmitter and conventional transmitter?', s.svg())

# ================= 7. HART protocol =================
slug = 'hart-protocol-how-it-works'
A, A2, L = '#15803d', '#14532d', '#dcfce7'

s = S(520, 'HART protocol loop wiring diagram: 24 V DC supply, 250 ohm loop resistor, HART transmitter and a HART communicator clipped across the loop in parallel')
s.head('HART Protocol Loop Wiring With 250 Ω Resistor', A2)
rect(s, 25, 70, 380, 395, 'none', GREY, 2, 10, '8 6'); s.t(215, 95, 'DCS analog input card', 17, GREY, 'bold')
s.box(50, 180, 120, 120, ['24 V DC', 'supply'], L, A2, size=17)
s.pl([(110, 180), (110, 130), (690, 130), (690, 178)], A2, 3, False)
s.box(610, 180, 160, 140, ['HART', 'transmitter'], L, A2, size=18)
s.pl([(690, 320), (690, 410), (360, 410)], A2, 3, False); zig(s, 260, 360, 410, RED); s.pl([(260, 410), (110, 410), (110, 300)], A2, 3, False)
s.t(310, 444, '250 Ω loop resistor', 17, RED, 'bold')
s.t(585, 118, '4 to 20 mA plus FSK', 17, A2, 'bold')
s.box(450, 210, 140, 80, ['HART', 'communicator'], '#ffffff', A, size=17)
s.ln(480, 210, 480, 130, A, 2.5); dot(s, 480, 130, A, 6)
s.ln(560, 290, 560, 410, A, 2.5); dot(s, 560, 410, A, 6)
s.t(520, 494, 'Clip on in parallel: no loop break, any polarity', 17, A2, 'bold')
fig(slug, 'hart-protocol-loop-wiring-250-ohm-resistor-diagram',
    'HART protocol loop wiring diagram with 24 V supply, 250 ohm resistor and communicator',
    'Diagram by Instrumentation Blog of a HART loop where the 24 V DC supply and 250 ohm resistor sit in the DCS card and the communicator clips across the loop in parallel.',
    'How to Connect a HART Communicator', s.svg())

s = S(620, 'HART communicator step by step flowchart: connect, power on, read online menu, read PV SV TV QV, check configuration, trim, diagnostics, send, verify')
s.head('How to Use a HART Communicator: 9 Steps', A2)
steps = [['Connect leads in parallel', '24 V DC, 250 Ω or more'], ['Power on, select HART', 'search takes 5 to 15 s'],
         ['Read the online menu', 'tag, PV, AO, status'], ['Read PV, SV, TV, QV', 'and active alarm flags'],
         ['Check configuration', 'LRV, URV, units, damping'], ['Sensor trim or calibrate', 'loop to manual first'],
         ['Read diagnostics', 'fault flags and status'], ['SEND changes to device', 'or they are lost'],
         ['Verify and disconnect', 'PV, mA and tag correct']]
pos = [(40, 75 + i * 98) for i in range(5)] + [(430, 75 + i * 98) for i in range(4)]
for i, (ln, (x, y)) in enumerate(zip(steps, pos)):
    s.box(x, y, 330, 72, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    num(s, x + 24, y + 36, i + 1, A, 16)
    if i not in (4, 8): s.ar(x + 165, y + 72, x + 165, y + 96, A2)
s.pl([(205, 539), (205, 568), (400, 568), (400, 55), (595, 55), (595, 73)], A2, 2.5)
fig(slug, 'hart-protocol-communicator-steps-flowchart',
    'HART communicator step by step flowchart from connecting leads to sending changes',
    'Diagram by Instrumentation Blog of the nine steps for using a HART field communicator: connect, read the online menu and variables, check configuration, trim, send and verify.',
    'How to Use a HART Communicator: Step-by-Step', s.svg())

s = S(500, 'HART protocol FSK signal infographic: 1200 Hz for binary 1 and 2200 Hz for binary 0 superimposed on the 4 to 20 mA DC current at 1200 baud')
s.head('HART Protocol FSK Signal on the 4 to 20 mA Loop', A2)
x0, bw, yc, amp = 90, 130, 240, 55
bits = [1, 0, 1, 1, 0]
pts = []; ph = 0.0
for b_i, b in enumerate(bits):
    cyc = 1.0 if b == 1 else 2200 / 1200
    for k in range(60):
        x = x0 + b_i * bw + k * bw / 60
        pts.append((round(x, 1), round(yc - amp * math.sin(ph), 1)))
        ph += 2 * math.pi * cyc / 60
pts.append((x0 + 5 * bw, round(yc - amp * math.sin(ph), 1)))
s.ln(x0, yc, x0 + 5 * bw, yc, GREY, 2, '8 6')
for b_i in range(6): s.ln(x0 + b_i * bw, 110, x0 + b_i * bw, 320, '#d1d5db', 1.5)
s.pl(pts, A, 3, False)
for b_i, b in enumerate(bits):
    s.t(x0 + b_i * bw + bw / 2, 100, str(b), 22, A2, 'bold')
    s.t(x0 + b_i * bw + bw / 2, 345, '1,200 Hz' if b else '2,200 Hz', 17, A2)
s.t(x0 + 5 * bw + 8, yc + 6, 'DC', 17, GREY, 'bold', 'start')
s.t(400, 75, 'Bits', 17, GREY, 'bold')
cards = [('Binary 1', '1,200 Hz'), ('Binary 0', '2,200 Hz'), ('Speed', '1,200 baud'), ('AC average', 'zero')]
for i, (a, b) in enumerate(cards):
    x = 30 + i * 188
    rect(s, x, 375, 176, 90, L, A2, 2, 10)
    s.t(x + 88, 408, a, 18, A2, 'bold'); s.t(x + 88, 440, b, 20, A, 'bold')
s.t(400, 490, 'The sine averages to zero, so the 4 to 20 mA reading is unchanged', 17, A2, 'bold')
fig(slug, 'hart-protocol-fsk-signal-infographic',
    'HART protocol FSK signal with 1200 Hz and 2200 Hz tones on the loop',
    'Diagram by Instrumentation Blog of HART frequency shift keying, where 1,200 Hz means binary 1 and 2,200 Hz means binary 0, riding on the DC loop current at 1,200 baud.',
    'How HART Works: Frequency Shift Keying (FSK) Explained', s.svg())

# ================= 8. Silica analyzer =================
slug = 'silica-analyzer-power-plant-water'
A, A2, L = '#0e7490', '#164e63', '#cffafe'

s = S(520, 'Silica analyzer diagram: molybdate, citric acid and reducer reagent bottles feed a cuvette, an LED light beam passes through it to a photometer and controller')
s.head('Silica Analyzer Working Principle Diagram', A2)
for x, lab in ((110, 'Molybdate'), (260, 'Citric acid'), (410, 'Reducer')):
    s.t(x, 70, lab, 17, A2, 'bold'); rect(s, x - 40, 80, 80, 70, L, A2, 2.5, 8)
s.pl([(110, 150), (110, 230), (410, 230)], A2, 2.5, False); s.ln(260, 150, 260, 230, A2, 2.5)
s.ar(410, 150, 410, 278, A2); dot(s, 410, 230, A2)
rect(s, 370, 280, 80, 120, '#93c5fd', A2, 2.5, 4)
s.t(360, 300, 'Cuvette', 17, A2, 'bold', 'end')
circ(s, 230, 340, 24, '#fef08a', A2, 2.5); s.t(230, 388, 'LED source', 17, A2, 'bold')
s.ar(256, 340, 368, 340, '#ca8a04', 3); s.ar(452, 340, 558, 340, '#ca8a04', 3)
s.box(560, 310, 130, 64, ['Photometer', 'detector'], L, A2, size=17)
s.ar(625, 310, 625, 244, A2)
s.box(540, 170, 230, 72, ['Controller', 'absorbance to ppb'], '#ffffff', A, size=17)
s.ar(655, 170, 655, 118, A)
s.t(655, 104, '4 to 20 mA and alarms to DCS', 17, A, 'bold')
s.pl([(40, 465), (410, 465), (410, 402)], A2, 2.5); s.t(200, 492, 'Conditioned sample in', 17, A2, 'bold')
s.pl([(450, 385), (510, 385), (510, 470)], A2, 2.5); s.t(522, 476, 'Drain', 17, GREY, 'bold', 'start')
fig(slug, 'silica-analyzer-working-principle-diagram',
    'Silica analyzer diagram with reagent bottles, cuvette, LED source and photometer',
    'Diagram by Instrumentation Blog of an online silica analyzer where molybdate, citric acid and reducer reagents turn the sample blue in a cuvette read by an LED and photometer.',
    'What Is a Silica Analyzer?', s.svg())

s = S(500, 'Molybdenum blue method flowchart in a silica analyzer: sample intake, acid molybdate, phosphate removal, reduction to blue, absorbance, result')
s.head('Silica Analyzer: 6 Steps of the Molybdenum Blue Method', A2)
steps = [['Sample Intake', 'measured volume', 'enters cuvette'], ['Acid Molybdate', 'forms yellow', 'silicomolybdic acid'],
         ['Remove Phosphate', 'citric or oxalic', 'acid destroys it'], ['Reduce to Blue', 'yellow complex', 'turns intense blue'],
         ['Measure Absorbance', 'photometer reads', 'blue wavelength'], ['Compute Result', 'calibration curve', 'gives ppb']]
xs = [40, 295, 550, 550, 295, 40]
for i, (ln, x) in enumerate(zip(steps, xs)):
    y = 80 if i < 3 else 290
    s.box(x, y, 210, 110, ln, L if i in (1, 3, 5) else '#ffffff', A2, size=17)
    num(s, x + 18, y + 2, i + 1, A, 16)
s.ar(250, 135, 293, 135, A2); s.ar(505, 135, 548, 135, A2)
s.ar(655, 190, 655, 288, A2); s.ar(550, 345, 507, 345, A2); s.ar(295, 345, 252, 345, A2)
s.t(400, 450, 'Blank read before colour develops cancels natural colour and turbidity', 17, A2, 'bold')
fig(slug, 'silica-analyzer-molybdenum-blue-method-flowchart',
    'Silica analyzer flowchart of the six molybdenum blue method steps from sample to ppb',
    'Diagram by Instrumentation Blog of the molybdenum blue method: sample intake, acid molybdate, phosphate removal, reduction to blue, absorbance measurement and ppb calculation.',
    '6 Essential Steps of the Molybdenum Blue Method', s.svg())

s = S(520, 'Silica analyzer Beer Lambert calibration chart: blank 0.010 and 50 ppb standard 0.260 absorbance, sample 0.052 gives 8.40 ppb below the 20 ppb limit')
s.head('Silica Analyzer Beer Lambert Calculation', A2)
rect(s, 30, 64, 360, 400, L, A2, 2.5, 10)
lines = [('Blank A = 0.010', 'normal'), ('Standard A = 0.260', 'normal'), ('at 50 ppb', 'normal'), ('Sample A = 0.052', 'normal'),
         ('c = 0.042 ÷ 0.250 × 50', 'bold')]
s.t(210, 100, 'c = (As minus Ab) ÷', 18, A2, 'bold'); s.t(210, 126, '(Astd minus Ab) × cstd', 18, A2, 'bold')
for i, (ln, w) in enumerate(lines): s.t(210, 172 + i * 32, ln, 18, A2, w)
s.t(210, 370, '8.40 ppb', 36, A, 'bold')
s.t(210, 410, 'below the 20 ppb', 17, A2); s.t(210, 434, 'steam limit', 17, A2)
def cx(c): return 460 + c * 6
def ay(a): return 430 - a * 1100
for a in (0, 0.1, 0.2, 0.3):
    s.ln(cx(0), ay(a), cx(50), ay(a), '#e5e7eb', 1.5); s.t(cx(0) - 8, ay(a) + 6, f'{a:.1f}', 17, GREY, 'normal', 'end')
for c in (0, 10, 20, 30, 40, 50): s.t(cx(c), 456, str(c), 17, GREY)
s.ln(cx(0), ay(0), cx(50), ay(0), A2, 2.5); s.ln(cx(0), ay(0), cx(0), ay(0.32), A2, 2.5)
s.t(cx(0) + 8, 70, 'Absorbance', 17, A2, 'bold', 'start'); s.t(cx(25), 486, 'Silica, ppb', 17, A2, 'bold')
s.ln(cx(0), ay(0.010), cx(50), ay(0.260), A, 3)
s.ln(cx(20), ay(0), cx(20), ay(0.3), RED, 2, '6 5'); s.t(cx(20) + 6, ay(0.29), '20 ppb limit', 17, RED, 'bold', 'start')
s.ln(cx(0), ay(0.052), cx(8.4), ay(0.052), GREY, 1.5, '4 4'); s.ln(cx(8.4), ay(0.052), cx(8.4), ay(0), GREY, 1.5, '4 4')
dot(s, cx(8.4), ay(0.052), A, 7); dot(s, cx(50), ay(0.260), A2, 7); dot(s, cx(0), ay(0.010), A2, 7)
s.t(cx(50), ay(0.260) - 16, '50 ppb std', 17, A2, 'bold', 'end'); s.t(cx(8.4) + 12, ay(0.052) + 28, 'Sample', 17, A, 'bold', 'start')
fig(slug, 'silica-analyzer-beer-lambert-calibration-chart',
    'Silica analyzer Beer Lambert calibration chart giving 8.40 ppb from a sample absorbance',
    'Diagram by Instrumentation Blog of the silica calculation where blank 0.010 and a 50 ppb standard at 0.260 turn a sample absorbance of 0.052 into 8.40 ppb.',
    'Beer Lambert Law in a Silica Analyzer', s.svg())

# ================= 9. Structured text =================
slug = 'plc-structured-text-programming'
A, A2, L = '#a16207', '#713f12', '#fef9c3'

s = S(500, 'Structured text PLC programming scan cycle diagram: read inputs, execute ST code top to bottom, update outputs, with example code')
s.head('Structured Text PLC Programming in the Scan Cycle', A2)
s.box(50, 80, 250, 60, ['Read inputs'], L, A2, size=18)
s.box(50, 200, 250, 70, ['Execute ST code', 'top to bottom'], '#ffffff', A, size=18)
s.box(50, 330, 250, 60, ['Update outputs'], L, A2, size=18)
s.ar(175, 140, 175, 198, A2); s.ar(175, 270, 175, 328, A2)
s.pl([(50, 360), (25, 360), (25, 110), (48, 110)], A2, 2.5)
s.t(175, 420, 'Repeats every scan', 17, GREY, 'bold')
rect(s, 350, 70, 420, 330, '#1f2937', '#1f2937', 2, 10)
s.t(370, 104, 'Example ST code', 18, '#fde68a', 'bold', 'start')
code = ['Motor := Start AND NOT Stop;', 'IF Level > 80.0 THEN', '    Pump := TRUE;', 'END_IF;', 'CASE Step OF 1: Fill := TRUE;', 'END_CASE;', 'TON_1(IN := Start, PT := T#5S);']
for i, c in enumerate(code): s.t(370 + 30 * (len(c) - len(c.lstrip())) // 4, 146 + i * 36, c.strip(), 17, '#f9fafb', 'normal', 'start')
s.ar(302, 235, 348, 235, A, 2.5, '6 4')
s.t(400, 455, 'IEC 61131 3 language, Pascal like syntax', 17, A2, 'bold')
s.t(400, 482, 'Every statement ends with a semicolon; := assigns a value', 17, GREY)
fig(slug, 'structured-text-plc-programming-scan-cycle-diagram',
    'Structured text PLC programming scan cycle diagram with example IF, CASE and timer code',
    'Diagram by Instrumentation Blog of structured text running top to bottom inside the PLC scan cycle, with example assignment, IF, CASE and TON timer statements.',
    'What Is Structured Text?', s.svg())

s = S(580, 'Structured text analog scaling flowchart: check RawMax not equal RawMin, subtract RawMin, multiply by EU span, divide by raw span, add EUMin to get 5.0 bar')
s.head('Structured Text Analog Scaling Steps', A2)
s.box(100, 56, 360, 58, ['Read raw count', 'Raw = 18725'], L, A2, size=17)
s.ar(280, 114, 280, 136, A2)
s.dia(280, 180, 320, 84, ['RawMax = RawMin?'], '#fff7e6', A2, 18)
s.ar(440, 180, 538, 180, A2); s.t(490, 170, 'Yes', 17, A2, 'bold')
s.box(540, 145, 230, 70, ['Skip division', 'avoid a CPU fault'], '#ffffff', RED, size=17)
s.ar(280, 222, 280, 248, A2); s.t(292, 243, 'No', 17, A2, 'bold', 'start')
steps = [['Raw minus RawMin', '18725 minus 6242 = 12483'], ['Multiply by EU span', '12483 × 10 = 124830'],
         ['Divide by raw span', '124830 ÷ 24966 = 5.0'], ['Add EUMin', '5.0 + 0 = 5.0 bar']]
for i, ln in enumerate(steps):
    y = 250 + i * 80
    s.box(100, y, 360, 58, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 3: s.ar(280, y + 58, 280, y + 78, A2)
s.t(620, 330, 'RawMin = 6242', 17, A2, 'bold'); s.t(620, 358, 'RawMax = 31208', 17, A2, 'bold')
s.t(620, 386, 'EU span = 10 bar', 17, A2, 'bold'); s.t(620, 414, 'Raw span = 24966', 17, A2, 'bold')
fig(slug, 'structured-text-analog-scaling-flowchart',
    'Structured text analog scaling flowchart from raw count 18725 to 5.0 bar',
    'Diagram by Instrumentation Blog of the structured text analog scaling steps for a 16 bit card, with a RawMax equal to RawMin check before dividing to reach 5.0 bar.',
    'Worked Example: Analog Scaling', s.svg())

s = S(500, 'Structured text analog scaling chart: raw count 6242 to 31208 maps to 0 to 10 bar, and 18725 gives 5.0 bar')
s.head('Structured Text Scaling: Raw Count to Bar', A2)
def rx(r): return 100 + (r - 6242) / 24966 * 400
def by(b): return 400 - b * 30
for b in (0, 5, 10):
    s.ln(rx(6242), by(b), rx(31208), by(b), '#e5e7eb', 1.5); s.t(90, by(b) + 6, str(b), 17, GREY, 'normal', 'end')
s.ln(100, 400, 500, 400, A2, 2.5); s.ln(100, 400, 100, 80, A2, 2.5)
s.t(100, 72, 'EU, bar', 17, A2, 'bold', 'start')
s.ln(rx(6242), by(0), rx(31208), by(10), A, 3.5)
s.ln(rx(18725), by(0), rx(18725), by(5), GREY, 1.5, '4 4'); s.ln(100, by(5), rx(18725), by(5), GREY, 1.5, '4 4')
for r in (6242, 18725, 31208): dot(s, rx(r), by((r - 6242) / 24966 * 10), A2 if r != 18725 else RED, 7)
for r, m in ((6242, '4 mA'), (18725, '12 mA'), (31208, '20 mA')):
    s.t(rx(r), 424, str(r), 17, A2, 'bold'); s.t(rx(r), 448, m, 17, GREY)
s.t(300, 482, 'Raw count', 17, A2, 'bold')
s.t(rx(18725) - 14, by(5) - 14, '5.0 bar', 18, RED, 'bold', 'end')
rect(s, 560, 80, 220, 320, L, A2, 2.5, 10)
for i, ln in enumerate(['RawMin 6242', 'RawMax 31208', 'Raw 18725', 'EUMin 0 bar', 'EUMax 10 bar']):
    s.t(670, 115 + i * 30, ln, 17, A2)
s.t(670, 290, 'EU = 12483 × 10', 17, A2, 'bold'); s.t(670, 318, '÷ 24966', 17, A2, 'bold'); s.t(670, 360, '= 5.0 bar', 24, RED, 'bold')
fig(slug, 'structured-text-analog-scaling-chart',
    'Structured text PLC programming scaling chart mapping raw counts to 0 to 10 bar',
    'Diagram by Instrumentation Blog of linear analog scaling in structured text, where raw counts 6242 to 31208 map to 0 to 10 bar and 18725 gives 5.0 bar.',
    'Scaling Calculator', s.svg())

# ================= 10. Phototransistor =================
slug = 'phototransistor-working-principle-applications'
A, A2, L = '#be185d', '#831843', '#fce7f3'

s = S(500, 'Phototransistor structure diagram: light falls on the base collector junction of an NPN device with no base wire, plus a basic circuit with Vcc, resistor and Vout')
s.head('Phototransistor Structure and Basic Circuit', A2)
rect(s, 60, 300, 340, 100, '#e0f2fe', A2, 2.5)
rect(s, 110, 220, 240, 80, L, A2, 2.5)
rect(s, 260, 220, 70, 40, '#e0f2fe', A2, 2.5)
s.t(295, 247, 'N', 18, A2, 'bold'); s.t(180, 285, 'P base', 18, A, 'bold')
s.t(230, 340, 'Base collector junction', 17, A2, 'bold'); s.t(230, 378, 'N collector', 18, A2, 'bold')
s.ln(110, 300, 350, 300, '#ca8a04', 4)
for x in (140, 180, 220):
    s.ar(x - 30, 110, x, 214, '#ca8a04', 2.5)
s.t(150, 96, 'Light (photons)', 17, '#a16207', 'bold')
s.ln(295, 220, 295, 160, A2, 2.5); s.t(305, 165, 'Emitter', 17, A2, 'bold', 'start')
s.ln(230, 400, 230, 440, A2, 2.5); s.t(245, 444, 'Collector', 17, A2, 'bold', 'start')
s.t(230, 484, 'No base wire: a window lets light in', 17, GREY)
s.ln(440, 80, 440, 470, '#e5e7eb', 2)
s.t(624, 84, '+Vcc', 18, A2, 'bold')
s.ln(624, 92, 624, 110, A2, 2.5); zigv(s, 624, 110, 180, A2); s.ln(624, 180, 624, 220, A2, 2.5)
s.t(650, 150, 'R', 18, A2, 'bold', 'start')
dot(s, 624, 220, A2); s.ln(624, 220, 720, 220, A2, 2.5); dot(s, 720, 220, A2); s.t(730, 226, 'Vout', 17, A2, 'bold', 'start')
circ(s, 612, 290, 36, '#ffffff', A2, 2.5)
s.ln(596, 268, 596, 312, A2, 4)
s.pl([(596, 280), (624, 262), (624, 220)], A2, 2.5, False)
s.ln(596, 300, 622, 318, A2, 2.5); s.raw('<polygon points="624,320 610,318 617,308" fill="#831843"/>')
s.ln(624, 318, 624, 400, A2, 2.5); ground(s, 624, 400, A2)
s.ar(520, 240, 568, 272, '#ca8a04', 2.5); s.ar(510, 270, 562, 296, '#ca8a04', 2.5)
s.t(650, 360, 'Ic = β × Iphoto', 17, A, 'bold', 'start')
fig(slug, 'phototransistor-structure-and-circuit-diagram',
    'Phototransistor structure diagram with light on the base collector junction and a basic circuit',
    'Diagram by Instrumentation Blog of an NPN phototransistor where light on the base collector junction replaces the base current, shown with a simple Vcc, resistor and Vout circuit.',
    'Inside the Light-Sensitive Junction', s.svg())

s = S(560, 'How a phototransistor works flowchart: light enters, electron hole pairs form a photocurrent, it acts as base current and gain beta amplifies it')
s.head('How a Phototransistor Works Step by Step', A2)
steps = ['Light enters through the window', 'Photons hit the base collector junction', 'Electron hole pairs form a photocurrent',
         'Photocurrent acts like a base current', 'Gain β amplifies it: Ic = β × Iphoto', 'Milliamp output drives an LED, logic input or relay']
for i, t in enumerate(steps):
    y = 58 + i * 82
    s.box(130, y, 600, 56, [t], L if i % 2 == 0 else '#ffffff', A2, size=18)
    num(s, 92, y + 28, i + 1, A, 18)
    if i < 5: s.ar(430, y + 56, 430, y + 80, A2)
fig(slug, 'phototransistor-working-principle-flowchart',
    'Phototransistor working principle flowchart from light on the junction to amplified current',
    'Diagram by Instrumentation Blog of how a phototransistor works: photons create electron hole pairs, the photocurrent acts as base current and the gain β amplifies it.',
    '5 Essential Facts About How a Phototransistor Works', s.svg())

s = S(500, 'Phototransistor collector current formula infographic: 10 microamp photocurrent times beta 100 gives 1 mA, with photodiode and photo Darlington comparison')
s.head('Phototransistor Collector Current: Ic = β × Iphoto', A2)
rect(s, 40, 64, 180, 110, L, A2, 2.5, 10); s.t(130, 100, 'Iphoto', 18, A2, 'bold'); s.t(130, 140, '10 µA', 26, A, 'bold')
s.ar(222, 119, 300, 119, A2, 3); s.t(261, 106, '× β', 18, A2, 'bold')
rect(s, 302, 64, 180, 110, '#ffffff', A2, 2.5, 10); s.t(392, 100, 'Gain β', 18, A2, 'bold'); s.t(392, 140, '100', 26, A, 'bold')
s.ar(484, 119, 562, 119, A2, 3); s.t(523, 106, '=', 18, A2, 'bold')
rect(s, 564, 64, 200, 110, A, A, 2.5, 10); s.t(664, 100, 'Ic', 18, '#ffffff', 'bold'); s.t(664, 140, '1 mA', 28, '#ffffff', 'bold')
rows = [('Output', 'Microamps', 'Milliamps', 'Several mA'), ('Response', 'Nanoseconds', 'Microseconds', 'Tens to hundreds µs'),
        ('Gain', 'None', '100 to 1,000', 'Product of 2 gains')]
table(s, 20, 210, [(160, ''), (180, 'Photodiode'), (190, 'Phototransistor'), (230, 'Photo Darlington')], rows, A, A2, L, rh=50)
s.t(400, 450, 'Peak response 850 to 940 nm, matching infrared LEDs', 17, A2, 'bold')
s.t(400, 478, 'More gain means slower response and more dark current', 17, GREY)
fig(slug, 'phototransistor-collector-current-formula-infographic',
    'Phototransistor collector current formula with 10 microamp times 100 equals 1 mA example',
    'Diagram by Instrumentation Blog of the phototransistor formula Ic = β × Iphoto, where 10 µA of photocurrent and a gain of 100 give 1 mA, compared with a photodiode.',
    'Interactive Collector Current Formula', s.svg())

main()
