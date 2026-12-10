import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'
BLUE = '#2563eb'
INK = '#1a2b4a'

def dot(s, x, y, c=INK, r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def rect(s, x, y, w, h, fill='#ffffff', stroke=INK, sw=2.5, rx=0, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def circ(s, x, y, r, fill='#ffffff', stroke=INK, sw=2.5, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def poly(s, pts, fill, stroke, sw=2.5):
    s.raw(f'<polygon points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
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
            if len(v) * 0.55 * size > w - 8: WARN.append(f'cell overflow {v!r}')
            s.t(x + w / 2, y + rh / 2 + 6, v, size, A2, 'bold' if j == 0 else 'normal'); x += w
    x = x0
    for w, _ in cols[:-1]:
        x += w; s.ln(x, y0, x, y0 + rh * (len(rows) + 1), A2, 1.5)
def lab(s, x, y, t, c=INK, anchor='middle', size=17, w='normal'): s.t(x, y, t, size, c, w, anchor)
def card(s, x, y, w, lines, A2, L, size=18, lh=32, title=None):
    h = lh * len(lines) + (44 if title else 20)
    rect(s, x, y, w, h, L, A2, 2.5, 12)
    yy = y + 30
    if title:
        lab(s, x + w / 2, yy, title, A2, 'middle', 19, 'bold'); yy += 38
    for ln in lines:
        bold = ln.startswith('*'); ln = ln.lstrip('*')
        if len(ln) * 0.55 * size > w - 16: WARN.append(f'card overflow {ln!r}')
        lab(s, x + w / 2, yy, ln, A2 if bold else INK, 'middle', size, 'bold' if bold else 'normal'); yy += lh
    return y + h


def arc(s, d, c=INK, w=2): s.raw(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"/>')

# ================= 1. ELECTRONIC VS MECHANICAL =================
slug = 'electronic-vs-mechanical-pressure-sensors'
A, A2, L = '#b45309', '#78350f', '#fffbeb'

s = S(560, 'Bourdon tube mechanical pressure gauge parts: socket, C shaped tube, free end, link, sector gear, pinion and pointer')
s.head('Mechanical Pressure Gauge: Bourdon Tube Parts', A2)
cx, cy = 250, 290
for k in range(0, 11):
    a = math.radians(135 + k * 27)
    x1, y1 = cx + 168 * math.cos(a), cy + 168 * math.sin(a)
    x2, y2 = cx + 152 * math.cos(a), cy + 152 * math.sin(a)
    s.ln(round(x1, 1), round(y1, 1), round(x2, 1), round(y2, 1), GREY, 2.5)
circ(s, cx, cy, 178, 'none', GREY, 2)
rect(s, 225, 430, 50, 70, '#e5e7eb', INK, 2.5, 4)
arc(s, 'M 237.4 418 A 130 130 0 1 1 372.6 355', A2, 16)
arc(s, 'M 237.4 418 A 130 130 0 1 1 372.6 355', '#fde68a', 8)
s.ln(237, 418, 237, 432, A2, 16)
poly(s, [(318, 322), (264, 280), (268, 308)], '#e5e7eb', INK, 2)
s.ln(318, 322, 344, 342, INK, 3)
s.ln(372.6, 355, 344, 342, INK, 3)
circ(s, 318, 322, 5, INK, INK, 1)
circ(s, cx, cy, 12, '#e5e7eb', INK, 2.5)
s.ln(cx, cy, 160, 170, RED, 4)
dot(s, cx, cy, RED, 5)
s.ar(250, 548, 250, 504, A2, 3)
lab(s, 262, 540, 'Pressure in', A2, 'start', 17, 'bold')
num(s, 196, 475, 1, A)
num(s, 120, 290, 2, A)
num(s, 400, 378, 3, A)
num(s, 352, 300, 4, A)
num(s, 214, 214, 5, A)
items = [('Socket: process pressure in', 1), ('C shaped Bourdon tube', 2), ('Free end moves as tube', 3), ('straightens', None), ('Link and sector gear', 4), ('amplify the movement', None), ('Pinion turns the pointer', 5), ('over the dial scale', None)]
y = 110
for t, n in items:
    if n: num(s, 470, y - 6, n, A); lab(s, 496, y, t, INK, 'start', 17, 'bold'); y += 28
    else: lab(s, 496, y, t, INK, 'start', 17); y += 44
    if n in (1, 2): y += 16
card(s, 456, 440, 324, ['No power, no wiring:', 'needle and scale only'], A2, L, 17, 28)
fig(slug, 'electronic-vs-mechanical-pressure-sensors-bourdon-tube-diagram',
    'Bourdon tube pressure gauge diagram with socket, C tube, link, sector gear and pointer',
    'Diagram by Instrumentation Blog of a mechanical Bourdon tube gauge, where the tube straightens under pressure and the link, sector gear and pinion turn the pointer.',
    'How Mechanical Pressure Sensors Work', s.svg())

s = S(560, 'Electronic pressure sensor signal flowchart for piezoresistive and capacitive sensing to a 4 to 20 mA output')
s.head('Electronic Pressure Sensor Signal Path', A2)
s.box(200, 56, 400, 56, ['Pressure presses on a flexible diaphragm'], L, A2, size=17, bold_first=False)
s.pl([(400, 112), (400, 132), (210, 132), (210, 150)], A2)
s.pl([(400, 132), (590, 132), (590, 150)], A2)
s.box(40, 152, 340, 52, ['Piezoresistive'], A, A2, '#ffffff', 18)
s.box(420, 152, 340, 52, ['Capacitive'], A, A2, '#ffffff', 18)
s.ar(210, 204, 210, 222)
s.ar(590, 204, 590, 222)
s.box(40, 224, 340, 76, ['Strain gauges on diaphragm', 'change resistance'], '#ffffff', A2, size=17, bold_first=False)
s.box(420, 224, 340, 76, ['Diaphragm is one capacitor', 'plate, gap to fixed plate changes'], '#ffffff', A2, size=17, bold_first=False)
s.ar(210, 300, 210, 318)
s.ar(590, 300, 590, 318)
s.box(40, 320, 340, 76, ['Wheatstone bridge unbalances,', 'small output voltage'], '#ffffff', A2, size=17, bold_first=False)
s.box(420, 320, 340, 76, ['Capacitance to voltage', 'circuit measures the shift'], '#ffffff', A2, size=17, bold_first=False)
s.pl([(210, 396), (210, 414), (400, 414), (400, 430)], A2)
s.pl([(590, 396), (590, 414), (400, 414)], A2, arrow=False)
s.box(150, 432, 500, 52, ['Filter, linearize, temperature compensate, amplify'], L, A2, size=17, bold_first=False)
s.ar(400, 484, 400, 500)
s.box(150, 502, 500, 46, ['Output: 4 to 20 mA, voltage or digital HART'], A2, A2, '#ffffff', 17)
fig(slug, 'electronic-vs-mechanical-pressure-sensors-signal-flowchart',
    'Electronic pressure sensor flowchart from diaphragm and strain gauges to 4 to 20 mA output',
    'Diagram by Instrumentation Blog of the electronic pressure sensor signal path, piezoresistive or capacitive sensing, then conditioning to a 4 to 20 mA, voltage or HART output.',
    'How Electronic Pressure Sensors Work', s.svg())

s = S(560, 'Electronic vs mechanical pressure sensors comparison chart for power, accuracy, output, logging, cost and use')
s.head('Electronic vs Mechanical Pressure Sensors Compared', A2)
table(s, 40, 58, [(200, 'Feature'), (270, 'Electronic'), (250, 'Mechanical')],
      [('Power', 'External power', 'Self powered'), ('Accuracy', 'High', 'Lower'), ('Output', '4 to 20 mA, volts, digital', 'Visual dial'),
       ('Remote monitor', 'Yes', 'No'), ('Data logging', 'Easily integrated', 'Manual only'), ('Initial cost', 'Higher', 'Lower'),
       ('Main weakness', 'Noise, temperature', 'Overpressure, wear'), ('Ideal for', 'Process control', 'Local indication')], A, A2, L, 46, 17)
lab(s, 400, 532, 'Most plants use both, often at the same location', A2, 'middle', 18, 'bold')
fig(slug, 'electronic-vs-mechanical-pressure-sensors-comparison-infographic',
    'Electronic vs mechanical pressure sensors comparison chart of power, accuracy, output and cost',
    'Diagram by Instrumentation Blog comparing electronic and mechanical pressure sensors on power, accuracy, output, remote monitoring, data logging, cost, weakness and ideal use.',
    'Electronic vs Mechanical Pressure Sensors: Head-to-Head', s.svg())

# ================= 2. E STOP VS EPO =================
slug = 'emergency-stop-and-emergency-power-off'
A, A2, L = '#dc2626', '#7f1d1d', '#fef2f2'

s = S(560, 'Emergency stop and emergency power off single line diagram on a packing line with three machines and one main panel')
s.head('What E Stop and EPO Cut on a Packing Line', A2)
s.box(300, 54, 200, 50, ['Main supply'], L, A2, size=18)
s.ln(400, 104, 400, 130, INK, 3)
rect(s, 330, 130, 140, 56, '#ffffff', A2, 2.5, 6)
lab(s, 400, 154, 'Main contactors', INK, 'middle', 17, 'bold')
lab(s, 400, 176, 'and breakers', INK, 'middle', 17)
s.ln(400, 186, 400, 240, INK, 3)
circ(s, 600, 158, 26, A, A2, 3)
lab(s, 600, 164, 'EPO', '#ffffff', 'middle', 17, 'bold')
s.ln(574, 158, 470, 158, A, 2.5, '6,4')
lab(s, 600, 210, 'Locked panel', A2, 'middle', 17)
s.ln(130, 240, 670, 240, INK, 5)
lab(s, 140, 230, 'Whole area', INK, 'start', 17, 'bold')
for i, x in enumerate((180, 400, 620)):
    s.ln(x, 240, x, 290, INK, 3)
    pressed = i == 1
    rect(s, x - 50, 290, 100, 50, '#ffffff' if not pressed else L, A2, 2.5, 6)
    lab(s, x, 321, 'E stop', A2, 'middle', 17, 'bold')
    s.ln(x, 340, x, 380, INK if not pressed else GREY, 3, None if not pressed else '6,5')
    s.box(x - 85, 382, 170, 58, [f'Machine {i + 1}', 'Stopped' if pressed else 'Running'], L if pressed else '#ecfdf5', A if pressed else GREEN, size=17)
s.box(40, 462, 350, 82, ['E stop on machine 2:', 'only machine 2 stops'], '#ffffff', A2, size=17)
s.box(410, 462, 350, 82, ['EPO pressed: main contactors', 'open, all 3 machines stop'], A, A2, '#ffffff', 17)
fig(slug, 'emergency-stop-and-emergency-power-off-packing-line-diagram',
    'Emergency stop and emergency power off diagram on a three machine packing line with main contactors',
    'Diagram by Instrumentation Blog of a packing line where the machine 2 emergency stop stops only that machine, while the EPO opens the main contactors for all three.',
    'What Each Button Actually Cuts', s.svg())

s = S(560, 'Emergency stop working flowchart from button press and normally closed contact opening to deliberate reset')
s.head('How an Emergency Stop Works: 4 Steps and Reset', A2)
steps = [('1  Operator presses the button', 'sees a danger and acts at once'), ('2  Normally closed contact opens', 'closed in normal use, lets power pass'),
         ('3  Power to that circuit stops', 'only that machine or process line'), ('4  System waits for reset', 'stays stopped until reset on purpose')]
for i, (a, b) in enumerate(steps):
    y = 58 + i * 92
    s.box(40, y, 420, 70, [a, b], L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 3: s.ar(250, y + 70, 250, y + 90)
s.box(500, 58, 260, 162, ['Broken wire?', 'NC contact sees it', 'as a stop signal,', 'so a fault cannot', 'hide'], '#ffffff', A, size=17)
s.ln(460, 160, 498, 160, A, 2, '5,4')
s.box(500, 240, 260, 104, ['PLC input', 'helper contact tells', 'the PLC, logic stops', 'the process safely'], '#ffffff', A, size=17)
s.ln(460, 286, 498, 286, A, 2, '5,4')
s.ar(250, 404, 250, 424)
s.dia(250, 470, 300, 84, ['Button released', 'and reset done?'], '#fff7e6', A2, 17)
s.pl([(100, 470), (20, 470), (20, 380), (38, 380)], A)
lab(s, 64, 460, 'No', RED, 'middle', 17, 'bold')
s.ar(400, 470, 498, 470)
lab(s, 446, 460, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(500, 440, 260, 60, ['Machine may restart'], '#ecfdf5', GREEN, size=17)
lab(s, 400, 540, 'Releasing the button alone does not restart the machine', A2, 'middle', 17, 'bold')
fig(slug, 'emergency-stop-and-emergency-power-off-e-stop-flowchart',
    'Emergency stop working flowchart: button pressed, NC contact opens, power stops, manual reset',
    'Diagram by Instrumentation Blog of the four steps inside an emergency stop, from the normally closed contact opening to the deliberate reset before the machine can restart.',
    'How Emergency Stop Works Inside: 4 Simple Steps', s.svg())

s = S(540, 'Emergency stop vs emergency power off comparison of what each stops, control power, scope, reset and location')
s.head('Emergency Stop vs Emergency Power Off', A2)
table(s, 40, 58, [(190, 'Point'), (260, 'Emergency stop'), (270, 'Emergency power off')],
      [('What it stops', 'One machine or action', 'Whole power system'), ('Control power', 'Can stay active', 'Removed completely'),
       ('Scope', 'One machine or line', 'Room or building'), ('Reset', 'Turn or pull back', 'Full restart procedure'),
       ('Placed', 'Next to each machine', 'One locked spot'), ('Example', 'Conveyor, pump', 'Server room')], A, A2, L, 50, 17)
s.box(40, 424, 350, 96, ['E stop is like pausing', 'one video on your phone'], '#ffffff', A2, size=17, bold_first=False)
s.box(410, 424, 350, 96, ['EPO is like switching off the', 'whole electric board at home'], A, A2, '#ffffff', 17, bold_first=False)
fig(slug, 'emergency-stop-and-emergency-power-off-comparison-infographic',
    'E stop vs EPO comparison chart of scope, control power, reset method and button location',
    'Diagram by Instrumentation Blog comparing emergency stop and emergency power off by what each stops, control power, scope, reset method, location and typical example.',
    'Emergency-Stop vs Emergency Power Off: Full Comparison', s.svg())

def zz(s, x, y1, y2, c=INK, n=6, w=12):
    pts = [(x, y1), (x, y1 + 10)]
    step = (y2 - y1 - 20) / n
    for i in range(n): pts.append((x + (w if i % 2 == 0 else -w), round(y1 + 10 + step * (i + 0.5), 1)))
    pts += [(x, y2 - 10), (x, y2)]
    s.pl(pts, c, 2.5, arrow=False)
def gnd(s, x, y, c=INK):
    s.ln(x, y, x, y + 12, c, 2.5); s.ln(x - 18, y + 12, x + 18, y + 12, c, 2.5); s.ln(x - 11, y + 19, x + 11, y + 19, c, 2.5); s.ln(x - 4, y + 26, x + 4, y + 26, c, 2.5)

# ================= 3. NTC BETA =================
slug = 'ntc-thermistor-beta-equation'
A, A2, L = '#0e7490', '#164e63', '#ecfeff'

s = S(560, 'NTC thermistor voltage divider to 12 bit ADC with 10 kilohm fixed resistor and 3.3 V supply')
s.head('NTC Thermistor Divider to a 12 Bit ADC', A2)
s.ln(150, 80, 330, 80, RED, 3); lab(s, 150, 70, '3.3 V', RED, 'start', 18, 'bold')
s.ln(200, 80, 200, 110, INK, 2.5)
zz(s, 200, 110, 200)
lab(s, 226, 150, 'R fixed', INK, 'start', 17, 'bold'); lab(s, 226, 172, '10 kΩ', INK, 'start', 17)
s.ln(200, 200, 200, 270, INK, 2.5)
dot(s, 200, 236)
zz(s, 200, 270, 360, A2)
s.ar(170, 350, 236, 282, A, 2)
lab(s, 246, 300, 'NTC', A2, 'start', 18, 'bold'); lab(s, 246, 322, 'R0 10 kΩ, B 3950 K', A2, 'start', 17)
s.ln(200, 360, 200, 392, INK, 2.5); gnd(s, 200, 392)
s.ar(200, 236, 448, 236)
lab(s, 324, 226, 'divider voltage', INK, 'middle', 17)
rect(s, 450, 150, 300, 176, L, A2, 2.5, 10)
lab(s, 600, 182, 'Microcontroller', A2, 'middle', 19, 'bold')
lab(s, 466, 242, 'ADC pin', INK, 'start', 17, 'bold')
lab(s, 600, 280, '12 bit, 0 to 4095 counts', INK, 'middle', 17)
lab(s, 600, 306, 'ADC reference = 3.3 V', INK, 'middle', 17)
s.box(40, 440, 720, 104, ['R ntc = R fixed × counts ÷ (4095 minus counts)', '1500 counts: R = 10000 × 1500 ÷ 2595 = 5780 Ω', 'Beta equation then gives about 37.9 °C'], '#ffffff', A2, size=18)
fig(slug, 'ntc-thermistor-beta-equation-adc-divider-circuit-diagram',
    'NTC thermistor voltage divider circuit to a 12 bit ADC with resistance from counts formula',
    'Diagram by Instrumentation Blog of a 10 kilohm NTC on the low side of a 3.3 V divider, where 1500 ADC counts give 5780 ohms and about 37.9 degrees C.',
    'Thermistor Resistance to Temperature Conversion With an ADC', s.svg())

s = S(580, 'Flowchart to calculate the NTC thermistor B25/85 beta value from resistance at 25 and 85 degrees C')
s.head('How to Calculate the B25/85 Beta Value', A2)
steps = [('1  Pick two points', 'datasheet or bath'), ('2  Convert to kelvin', 'add 273.15'), ('3  Take the log ratio', 'ln(R85 ÷ R25)'),
         ('4  Find the 1/T difference', '1/T85 minus 1/T25'), ('5  Divide', 'log ratio ÷ 1/T difference'), ('6  Record the pair', 'write B25/85, not just B')]
ex = ['R25 = 10000 Ω, R85 = 1070 Ω', '298.15 K and 358.15 K', 'minus 2.2349', 'minus 0.00056189', 'B ≈ 3977 K', 'B25/85 = 3977 K']
for i, (a, b) in enumerate(steps):
    y = 62 + i * 84
    s.box(30, y, 360, 64, [a, b], L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 5: s.ar(210, y + 64, 210, y + 82)
    s.ln(390, y + 32, 428, y + 32, A, 2, '5,4')
    s.box(430, y + 8, 340, 48, [ex[i]], '#ffffff', A, size=17, bold_first=(i >= 4))
fig(slug, 'ntc-thermistor-beta-equation-b-value-calculation-flowchart',
    'Flowchart to calculate the B25/85 value of an NTC thermistor with a solved 10 kilohm example',
    'Diagram by Instrumentation Blog of the six steps to find B25/85, where R25 of 10000 ohms and R85 of 1070 ohms give a beta value of about 3977 K.',
    'How to Calculate the Beta Value of a Thermistor', s.svg())

s = S(560, 'NTC thermistor resistance vs temperature curve for a 10 kilohm B 3950 part with the beta equation formula')
s.head('NTC Thermistor Beta Equation: R vs T Curve', A2)
X = lambda T: 90 + T * 4.1
Y = lambda R: 470 - R * 10.857
for T in (0, 25, 50, 75, 100):
    s.ln(X(T), 470, X(T), 476, INK, 2); lab(s, X(T), 498, str(T), INK, 'middle', 17)
for R in (0, 10, 20, 30):
    s.ln(84, Y(R), 90, Y(R), INK, 2); lab(s, 78, Y(R) + 6, str(R), INK, 'end', 17)
    if R: s.ln(90, Y(R), 500, Y(R), '#e5e7eb', 1.5)
s.ln(90, 90, 90, 470, INK, 2.5); s.ln(90, 470, 500, 470, INK, 2.5)
lab(s, 295, 526, 'Temperature, °C', INK, 'middle', 17, 'bold')
lab(s, 30, 74, 'R, kΩ', INK, 'start', 17, 'bold')
pts = [(round(X(T), 1), round(Y(10 * math.exp(3950 * (1 / (T + 273.15) - 1 / 298.15))), 1)) for T in range(0, 101, 4)]
s.pl(pts, A, 4, arrow=False)
for T, R, t in ((0, 33.6, '33.6 kΩ at 0 °C'), (25, 10, '10 kΩ at 25 °C'), (41.46, 5, '5 kΩ at 41.46 °C'), (100, 0.7, 'about 700 Ω at 100 °C')):
    dot(s, round(X(T), 1), round(Y(R), 1), A2, 6)
lab(s, 112, 112, '33.6 kΩ at 0 °C', A2, 'start', 17, 'bold')
lab(s, 210, 352, '10 kΩ at 25 °C', A2, 'start', 17, 'bold')
lab(s, 274, 394, '5 kΩ at 41.46 °C', A2, 'start', 17, 'bold')
lab(s, 500, 432, 'about 700 Ω at 100 °C', A2, 'end', 17, 'bold')
card(s, 530, 80, 250, ['*Beta equation', '1/T = 1/T0 +', '(1/B) ln(R/R0)', '*T in kelvin', '°C + 273.15'], A2, L, 18, 34)
card(s, 530, 290, 250, ['*Example', 'R0 10 kΩ at 25 °C', 'B 3950 K', 'R = 5 kΩ gives', 'T = 314.61 K'], A2, '#ffffff', 17, 30)
fig(slug, 'ntc-thermistor-beta-equation-resistance-curve-chart',
    'NTC thermistor beta equation curve of resistance vs temperature for a 10k B3950 part',
    'Diagram by Instrumentation Blog of the falling resistance curve of a 10 kilohm NTC with B 3950 K, from 33.6 kilohm at 0 degrees C to about 700 ohm at 100.',
    'What Is the NTC Thermistor Beta Equation?', s.svg())

# ================= 4. PLC VERSION CONTROL =================
slug = 'plc-version-control-git-change-management'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'

s = S(540, 'PLC version control Git branches with main branch, feature branch, pull request and SAT accepted tag')
s.head('PLC Version Control: Main and Feature Branches', A2)
s.ln(60, 190, 740, 190, A2, 5)
lab(s, 740, 156, 'Main branch: approved or running versions', A2, 'end', 17, 'bold')
for x, t_ in ((120, 'v1'), (250, 'v2'), (600, 'v3')):
    circ(s, x, 190, 20, '#ffffff', A2, 4); lab(s, x, 196, t_, A2, 'middle', 17, 'bold')
rect(s, 170, 64, 160, 40, '#fef3c7', '#b45309', 2, 8)
lab(s, 250, 90, 'Tag: SAT accepted', '#92400e', 'middle', 17, 'bold')
s.ln(250, 104, 250, 170, '#b45309', 2)
s.pl([(262, 206), (320, 320)], A, 3.5, arrow=False)
s.ln(320, 320, 520, 320, A, 4)
for x, t_ in ((370, 'f1'), (470, 'f2')):
    circ(s, x, 320, 18, L, A, 3.5); lab(s, x, 326, t_, A, 'middle', 17, 'bold')
s.pl([(520, 320), (588, 212)], A, 3.5)
lab(s, 320, 366, 'Feature branch: new recipe logic, tested offline', A, 'start', 17, 'bold')
s.box(600, 248, 170, 62, ['Pull request', 'peer review'], '#ffffff', A, size=17)
s.box(40, 412, 350, 108, ['Each commit carries', 'author, ticket and reason', 'fixed pump P101 restart', 'delay, ticket 2318'], L, A2, size=17)
s.box(410, 412, 350, 108, ['Binary project files', 'cannot be merged line', 'by line: one editor per', 'block, check out and in'], '#ffffff', A2, size=17)
fig(slug, 'plc-version-control-git-branch-diagram',
    'PLC version control Git branch diagram with main, feature branch, pull request and tag',
    'Diagram by Instrumentation Blog of a PLC Git history where a feature branch is reviewed by pull request before merging into main, with a SAT accepted tag.',
    'Commit Messages and Branches in PLC Version Control', s.svg())

s = S(600, 'Controlled PLC program change flowchart from change request and approval to download and verify compare')
s.head('How a Controlled PLC Program Change Flows', A2)
steps = [('Request', 'change request with the reason'), ('Approve', 'process, safety, maintenance review'), ('Check out', 'latest approved version'),
         ('Edit and test', 'offline or in simulation'), ('Commit', 'author, ticket and comment'), ('Download', 'in a planned window')]
for i, (a, b) in enumerate(steps):
    col, row = i // 3, i % 3
    x = 40 + col * 380; y = 76 + row * 100
    s.box(x, y, 340, 70, [f'{i + 1}  {a}', b], L if i % 2 == 0 else '#ffffff', A2, size=17)
    if row < 2: s.ar(x + 170, y + 70, x + 170, y + 98)
s.pl([(210, 346), (210, 364), (400, 364), (400, 56), (590, 56), (590, 74)], A, 2.5)
s.ar(590, 346, 590, 390)
s.dia(590, 440, 330, 96, ['7 Verify: running', 'program = archive?'], '#fff7e6', A2, 17)
s.ar(590, 488, 590, 516); lab(s, 602, 508, 'Yes', GREEN, 'start', 17, 'bold')
s.box(450, 518, 280, 52, ['Change closed'], '#ecfdf5', GREEN, size=17)
s.ar(425, 440, 342, 440); lab(s, 384, 430, 'No', RED, 'middle', 17, 'bold')
s.box(40, 402, 300, 76, ['Change not complete:', 'find and fix the difference'], '#ffffff', RED, size=17)
fig(slug, 'plc-version-control-change-flowchart',
    'PLC change management flowchart: request, approve, check out, edit, commit, download, verify',
    'Diagram by Instrumentation Blog of a controlled PLC change, where the running program must match the committed archive version before the change is closed.',
    'How a Controlled Change Flows', s.svg())

s = S(560, 'PLC version control archive storage formula with worked examples of 281.25 GB and 14.06 GB')
s.head('PLC Version Control Archive Storage Formula', A2)
s.box(40, 56, 720, 84, ['Storage (MB) = project size × versions per month', '× months kept × number of controllers,  GB = MB ÷ 1024'], A, A2, '#ffffff', 18)
card(s, 40, 166, 350, ['*Large plant', '25 MB project', '8 versions a month', '36 months, 40 PLCs', 'Versions = 8 × 36 × 40', '= 11520', '25 × 11520 = 288000 MB', '*= 281.25 GB'], A2, L, 17, 30)
card(s, 410, 166, 350, ['*Small process plant', '5 MB project', '4 versions a month', '60 months, 12 PLCs', 'Versions = 4 × 60 × 12', '= 2880', '5 × 2880 = 14400 MB', '*= 14.06 GB'], A2, '#ffffff', 17, 30)
lab(s, 400, 492, 'Worst case ceiling with a full copy per version;', A2, 'middle', 17, 'bold')
lab(s, 400, 520, 'compression in Git usually makes real use lower', A2, 'middle', 17, 'bold')
fig(slug, 'plc-version-control-storage-formula-infographic',
    'Archive storage formula for PLC version control with 281.25 GB and 14.06 GB examples',
    'Diagram by Instrumentation Blog of the worst case archive storage formula, giving 281.25 GB for 40 controllers over 36 months and 14.06 GB for a small plant.',
    'Storage Formula for PLC Version Control Archives', s.svg())

# ================= 5. SCADA TAG DATABASE =================
slug = 'scada-tag-database-design'
A, A2, L = '#15803d', '#14532d', '#f0fdf4'

s = S(560, 'SCADA tag database design hierarchy from area to unit to equipment to instrument building a tag name')
s.head('SCADA Tag Hierarchy: Area to Instrument', A2)
lv = [('Area', 'AR1', 'AR2'), ('Unit', 'U01', 'U02'), ('Equipment', 'PMP01', 'PMP02'), ('Instrument', 'PT001', 'FT001')]
for i, (n, a, b) in enumerate(lv):
    y = 64 + i * 92
    lab(s, 40, y + 34, n, A2, 'start', 18, 'bold')
    s.box(220, y, 160, 52, [a], A if True else L, A2, '#ffffff', 18)
    s.box(470, y, 160, 52, [b], '#ffffff', GREY, GREY, 18, bold_first=False)
    if i < 3:
        s.ar(300, y + 52, 300, y + 90, A2)
        s.pl([(300, y + 70), (550, y + 70), (550, y + 90)], GREY, 2, dash='5,4')
lab(s, 680, 90, 'more', GREY, 'middle', 17); lab(s, 680, 112, 'levels', GREY, 'middle', 17)
s.box(40, 444, 720, 92, ['Tag name joins the 4 levels: AR1, U01, PMP01, PT001', 'pressure transmitter 001 on pump 01, unit 01, area 1'], L, A2, size=18)
fig(slug, 'scada-tag-database-design-naming-hierarchy-diagram',
    'SCADA tag naming hierarchy diagram from area and unit down to equipment and instrument',
    'Diagram by Instrumentation Blog of a hierarchical SCADA tag name built from area AR1, unit U01, equipment PMP01 and instrument PT001, so anyone can find the point.',
    'A Naming Structure That Actually Holds Up at Scale', s.svg())

s = S(600, 'SCADA tag database setup flowchart from naming rule to growth check against the license limit and audit')
s.head('Setting Up a SCADA Tag Database: 6 Steps', A2)
steps = ['1  Write the naming rule down first', '2  Reserve numbering gaps for growth', '3  Use templates for pumps and valves', '4  Project tag growth every year']
for i, t in enumerate(steps):
    y = 58 + i * 74
    s.box(140, y, 520, 54, [t], L if i % 2 == 0 else '#ffffff', A2, size=18, bold_first=False)
    s.ar(400, y + 54, 400, y + 72)
s.dia(400, 400, 380, 92, ['Projected tags above', 'the license limit?'], '#fff7e6', A2, 17)
s.ar(590, 400, 638, 400); lab(s, 614, 390, 'Yes', RED, 'middle', 17, 'bold')
s.box(640, 352, 140, 96, ['Plan', 'upgrade', 'early'], '#ffffff', RED, size=17)
s.ar(400, 446, 400, 466); lab(s, 412, 462, 'No', GREEN, 'start', 17, 'bold')
s.box(140, 468, 520, 50, ['5  Audit duplicate and orphaned tags'], '#ffffff', A2, size=18, bold_first=False)
s.ar(400, 518, 400, 536)
s.box(140, 538, 520, 50, ['6  One naming rule for every engineer'], L, A2, size=18, bold_first=False)
fig(slug, 'scada-tag-database-design-setup-flowchart',
    'SCADA tag database setup flowchart with naming rule, templates, growth check and audit',
    'Diagram by Instrumentation Blog of six steps to set up a SCADA tag database that still makes sense in five years, including a yearly license limit check.',
    'Setting Up a Tag Database That Will Still Make Sense in Five Years', s.svg())

s = S(560, 'SCADA tag growth chart: 5000 tags growing 8 percent a year cross a 7000 tag license limit at 4.37 years')
s.head('Tag Growth vs License Limit: 5,000 Tags at 8%', A2)
vals = [5000 * 1.08 ** k for k in range(6)]
Yt = lambda v: 470 - (v - 4000) * 0.1
s.ln(90, 90, 90, 470, INK, 2.5); s.ln(90, 470, 540, 470, INK, 2.5)
for v in (4000, 5000, 6000, 7000):
    s.ln(84, Yt(v), 90, Yt(v), INK, 2); lab(s, 80, Yt(v) + 6, f'{v:,}', INK, 'end', 17)
for k, v in enumerate(vals):
    x = 112 + k * 72
    rect(s, x, round(Yt(v), 1), 50, round(470 - Yt(v), 1), L if k < 5 else '#fecaca', A2 if k < 5 else RED, 2, 0)
    lab(s, x + 25, 498, str(k), INK, 'middle', 17)
    lab(s, x + 25, round(Yt(v), 1) + (24 if k == 4 else -8), f'{round(v):,}', A2 if k < 5 else RED, 'middle', 17, 'bold')
s.ln(90, Yt(7000), 540, Yt(7000), RED, 3, '8,5')
lab(s, 100, Yt(7000) - 10, 'License limit 7,000', RED, 'start', 17, 'bold')
lab(s, 315, 528, 'Years', INK, 'middle', 17, 'bold')
card(s, 572, 110, 208, ['*Projected', 'Tags = 5,000', '× (1.08)^5', '= 7,347', '*Limit hit at', 'about 4.37', 'years, not 5'], A2, '#ffffff', 17, 30)
fig(slug, 'scada-tag-database-design-tag-growth-chart',
    'SCADA tag database design growth chart: 5000 tags at 8 percent pass a 7000 license',
    'Diagram by Instrumentation Blog of tag count growing from 5,000 to 7,347 in five years at 8 percent, crossing the 7,000 tag license limit at about 4.37 years.',
    'Running the Numbers on a Growing Plant', s.svg())

# ================= 6. CAPSULE PRESSURE GAUGE =================
slug = 'capsule-pressure-gauge-low-pressure'
A, A2, L = '#be185d', '#831843', '#fdf2f8'

def wavy(cx, cy, half, bulge, sign, n=9):
    pts = []
    for i in range(0, 41):
        x = cx - half + i * (2 * half) / 40
        u = (x - cx) / half
        y = cy + sign * (bulge * (1 - u * u) + 7 * math.sin(i * math.pi * n / 40) * (1 - abs(u)))
        pts.append((round(x, 1), round(y, 1)))
    return pts

s = S(560, 'Capsule pressure gauge element with two welded corrugated discs, stem, link, sector, pinion and pointer')
s.head('Capsule Pressure Gauge: How the Element Works', A2)
s.pl(wavy(250, 330, 140, 34, -1), A2, 4, arrow=False, fill=L)
s.pl(wavy(250, 330, 140, 34, 1), A2, 4, arrow=False, fill=L)
dot(s, 110, 330, A2, 6); dot(s, 390, 330, A2, 6)
rect(s, 238, 364, 24, 70, '#e5e7eb', INK, 2.5, 2)
rect(s, 215, 434, 70, 60, '#e5e7eb', INK, 2.5, 4)
s.ar(250, 548, 250, 498, A2, 3)
lab(s, 262, 540, 'Dry gas in', A2, 'start', 17, 'bold')
s.ln(250, 296, 250, 214, INK, 3)
s.ln(250, 214, 292, 196, INK, 3)
poly(s, [(300, 190), (262, 146), (282, 136)], '#e5e7eb', INK, 2)
circ(s, 300, 190, 5, INK, INK, 1)
circ(s, 256, 128, 12, '#e5e7eb', INK, 2.5)
s.ln(256, 128, 120, 74, RED, 4); dot(s, 256, 128, RED, 5)
num(s, 180, 470, 1, A)
num(s, 70, 330, 2, A)
num(s, 330, 272, 3, A)
num(s, 222, 250, 4, A)
num(s, 330, 160, 5, A)
num(s, 150, 112, 6, A)
items = [(1, 'Socket and stem: gas in'), (2, 'Two corrugated discs'), (None, 'welded at the edges'), (3, 'Discs move apart'), (4, 'Link carries the lift'), (5, 'Sector and pinion'), (None, 'amplify the travel'), (6, 'Pointer reads mbar')]
y = 90
for n, t in items:
    if n: num(s, 470, y - 6, n, A); lab(s, 496, y, t, INK, 'start', 17, 'bold'); y += 28
    else: lab(s, 496, y, t, INK, 'start', 17); y += 38
    if n in (1, 3, 4): y += 12
card(s, 456, 390, 324, ['Vacuum: capsule contracts', 'Lift about double a single', 'diaphragm of the same size'], A2, L, 17, 30)
fig(slug, 'capsule-pressure-gauge-element-working-diagram',
    'Capsule pressure gauge diagram with corrugated discs, link, sector gear, pinion and pointer',
    'Diagram by Instrumentation Blog of a capsule pressure gauge, where dry gas pushes two welded corrugated discs apart and a link and gears turn the pointer.',
    'How the Capsule Element Converts Pressure to Movement', s.svg())

s = S(600, 'Flowchart of 7 steps to select a capsule pressure gauge for dry gas: range, vacuum, class, material and overload')
s.head('7 Steps to Select a Capsule Pressure Gauge', A2)
s.dia(250, 100, 340, 84, ['1  Dry, clean,', 'non aggressive gas?'], '#fff7e6', A2, 17)
s.ar(420, 100, 518, 100); lab(s, 468, 90, 'No', RED, 'middle', 17, 'bold')
s.box(520, 62, 250, 76, ['Use a diaphragm', 'gauge or transmitter'], '#ffffff', RED, size=17)
s.ar(250, 142, 250, 162); lab(s, 262, 158, 'Yes', GREEN, 'start', 17, 'bold')
steps = [('2  Set the range', 'normal pressure in middle third'), ('3  Check vacuum needs', 'compound or vacuum for draft'), ('4  Pick the class', '1.6 for most, 1 for tighter'),
         ('5  Choose materials', 'stainless for fuel gas, biogas'), ('6  Plan overload', 'relief valve or perpendicular capsule'), ('7  Size and mounting', '100 mm or larger dial')]
for i, (a, b) in enumerate(steps):
    y = 164 + i * 70
    s.box(70, y, 360, 56, [a, b], L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 5: s.ar(250, y + 56, 250, y + 68)
s.box(470, 290, 300, 160, ['Write the range in mbar', 'on the data sheet:', 'a range in bar invites', 'a Bourdon tube offer', 'by mistake'], '#ffffff', A, size=17)
fig(slug, 'capsule-pressure-gauge-selection-flowchart',
    'Capsule pressure gauge selection flowchart: medium, range, vacuum, class, material, overload',
    'Diagram by Instrumentation Blog of seven steps to select a capsule pressure gauge, starting with a dry clean gas check and keeping normal pressure in the middle third.',
    '7 Simple Steps to Select a Capsule Pressure Gauge', s.svg())

s = S(560, 'Capsule gauge range choice for a 25 mbar biogas holder: 0 to 100 mbar vs 0 to 40 mbar, class 1.6 error')
s.head('Biogas Holder at 25 mbar: Pick the Right Range', A2)
s.box(40, 54, 720, 52, ['Permissible error = Class ÷ 100 × Span  (EN 837 3)'], L, A2, size=18)
def scalebar(y, span, title, err, pos, good):
    c = GREEN if good else RED
    lab(s, 60, y - 14, title, INK, 'start', 18, 'bold')
    x0, x1 = 60, 560
    rect(s, x0, y, x1 - x0, 34, '#ffffff', INK, 2, 4)
    rect(s, round(x0 + (x1 - x0) / 3, 1), y, round((x1 - x0) / 3, 1), 34, '#dcfce7', '#dcfce7', 0, 0)
    rect(s, x0, y, x1 - x0, 34, 'none', INK, 2, 4)
    for k in range(5):
        xx = x0 + k * (x1 - x0) / 4
        s.ln(round(xx, 1), y + 34, round(xx, 1), y + 42, INK, 2)
        lab(s, round(xx, 1), y + 62, f'{span * k / 4:g}', INK, 'middle', 17)
    xr = x0 + (x1 - x0) * 25 / span
    s.ln(round(xr, 1), y - 6, round(xr, 1), y + 40, c, 5)
    s.box(590, y - 26, 180, 92, [f'{pos} of span', f'error {err} mbar', 'good' if good else 'poor'], '#ffffff', c, c, 17)
scalebar(166, 100, 'Range 0 to 100 mbar, class 1.6', '1.6', '25%', False)
scalebar(318, 40, 'Range 0 to 40 mbar, class 1.6', '0.64', '62.5%', True)
lab(s, 310, 446, 'Green band = middle third of the scale', GREEN, 'middle', 17, 'bold')
s.box(40, 470, 720, 74, ['0.64 mbar × 10.197 = 6.53 mmWC', 'Reading at 25 mbar, so keep it in the middle third'], A, A2, '#ffffff', 17)
fig(slug, 'capsule-pressure-gauge-range-error-infographic',
    'Capsule gauge class error at 25 mbar biogas, 0 to 100 vs 0 to 40 mbar',
    'Diagram by Instrumentation Blog comparing 0 to 100 and 0 to 40 mbar class 1.6 gauges at 25 mbar, where the smaller range cuts error from 1.6 to 0.64 mbar.',
    'Second Worked Example: Biogas Holder at 25 mbar', s.svg())

# ================= 7. TURBINE FLOW METER =================
slug = 'turbine-flow-meter-working-principle'
A, A2, L = '#0369a1', '#0c4a6e', '#f0f9ff'

s = S(520, 'Turbine flow meter installation with strainer, flow straightener, 10D upstream and 5D downstream straight run')
s.head('Turbine Flow Meter Installation: Straight Runs', A2)
rect(s, 30, 170, 740, 70, L, A2, 2.5, 0)
s.ar(40, 205, 110, 205, A2, 3); lab(s, 76, 160, 'Flow', A2, 'middle', 17, 'bold')
rect(s, 130, 160, 80, 90, '#ffffff', A2, 2.5, 4)
for k in range(5): s.ln(146 + k * 12, 168, 146 + k * 12, 242, GREY, 2)
lab(s, 170, 280, 'Strainer', INK, 'middle', 17, 'bold')
for k in range(4): s.ln(250, 180 + k * 18, 310, 180 + k * 18, A2, 2.5)
lab(s, 280, 280, 'Straightener', INK, 'middle', 17, 'bold')
rect(s, 460, 150, 100, 110, '#ffffff', A2, 3, 6)
for k in range(5):
    yy = 172 + k * 16
    s.ln(490, yy - 6, 530, yy + 6, A, 3)
s.ln(470, 205, 550, 205, INK, 2)
rect(s, 492, 120, 36, 30, A, A2, 2, 3)
lab(s, 510, 108, 'Pickup', A2, 'middle', 17, 'bold')
lab(s, 510, 280, 'Turbine meter', INK, 'middle', 17, 'bold')
s.ln(250, 320, 460, 320, INK, 2); s.ln(250, 310, 250, 330, INK, 2); s.ln(460, 310, 460, 330, INK, 2)
lab(s, 355, 346, '10D minimum upstream', INK, 'middle', 17, 'bold')
s.ln(560, 320, 760, 320, INK, 2); s.ln(560, 310, 560, 330, INK, 2); s.ln(760, 310, 760, 330, INK, 2)
lab(s, 660, 346, '5D downstream', INK, 'middle', 17, 'bold')
s.box(30, 380, 360, 120, ['Two elbows in different', 'planes: 20D upstream', 'and a flow straightener'], '#ffffff', A2, size=17, bold_first=False)
s.box(410, 380, 360, 120, ['Strainer mandatory for', 'liquids, back pressure at', 'least 2 × meter drop above', 'vapour pressure'], '#ffffff', A2, size=17, bold_first=False)
fig(slug, 'turbine-flow-meter-installation-straight-run-diagram',
    'Turbine flow meter installation diagram with strainer, straightener, 10D upstream and 5D downstream',
    'Diagram by Instrumentation Blog of a turbine flow meter run with an upstream strainer and straightener, 10D straight pipe before the meter and 5D after it.',
    'Installation Requirements That Affect Accuracy', s.svg())

s = S(580, 'Turbine flow meter working principle flowchart from rotor spin and magnetic pickup pulses to flow rate Q = f / K')
s.head('Turbine Flow Meter: From Rotor Spin to Flow Rate', A2)
steps = [('Fluid flows through the pipe', 'clean, single phase, Re above 4000'), ('Angled blades get a tangential force', 'rotor spins on its bearings'),
         ('Rotor speed proportional to velocity', 'velocity × pipe area = volume flow'), ('Magnetic pickup: 1 pulse per blade', 'pulse frequency f in Hz')]
for i, (a, b) in enumerate(steps):
    y = 56 + i * 90
    s.box(40, y, 440, 70, [a, b], L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 3: s.ar(260, y + 70, 260, y + 88)
s.box(40, 416, 210, 70, ['Q = f ÷ K', 'flow rate'], A, A2, '#ffffff', 18)
s.box(270, 416, 210, 70, ['V = pulses ÷ K', 'total volume'], A, A2, '#ffffff', 18)
s.pl([(260, 396), (260, 404), (145, 404), (145, 414)], A2, 2.5)
s.pl([(260, 404), (375, 404), (375, 414)], A2, 2.5)
s.pl([(145, 486), (145, 498), (375, 498), (375, 486)], A2, 2.5, arrow=False)
s.ar(260, 498, 260, 510)
s.box(40, 512, 440, 52, ['Frequency output or 4 to 20 mA'], L, A2, size=17, bold_first=False)
s.box(520, 376, 250, 150, ['K factor', 'pulses per unit volume', 'from the calibration', 'certificate, unique', 'to each meter'], '#ffffff', A, size=17)
s.ln(480, 451, 518, 451, A, 2, '5,4')
s.ln(480, 91, 518, 91, RED, 2, '5,4')
s.box(520, 56, 250, 124, ['Low flow, low Re:', 'K factor shifts, so', 'a linearisation table', 'corrects it'], '#ffffff', RED, size=17)
fig(slug, 'turbine-flow-meter-pulse-to-flow-rate-flowchart',
    'Turbine flow meter working flowchart from rotor spin and pickup pulses to flow rate',
    'Diagram by Instrumentation Blog of how a turbine flow meter works, from fluid spinning the angled rotor to pickup pulses converted to flow rate and total volume with K.',
    'How a Turbine Flow Meter Works', s.svg())

s = S(540, 'Turbine flow meter K factor worked example: 250 Hz and K of 100 pulses per litre give 2.5 L/s and 150 L/min')
s.head('Turbine Flow Meter K Factor Worked Example', A2)
s.box(40, 56, 720, 60, ['Q = f ÷ K'], A, A2, '#ffffff', 24)
card(s, 40, 140, 350, ['*Flow rate', 'K = 100 pulses per litre', 'f = 250 Hz', 'Q = 250 ÷ 100 = 2.5 L/s', '= 150 L/min', '*= 9,000 L/h'], A2, L, 17, 32)
card(s, 410, 140, 350, ['*Total volume', 'V = pulse count ÷ K', '36,000 pulses', 'K = 100 pulses per litre', '36,000 ÷ 100', '*= 360 litres'], A2, '#ffffff', 17, 32)
for i, (v, t) in enumerate((('±0.5%', 'accuracy'), ('20:1', 'turndown'), ('10D / 5D', 'straight run'), ('Re > 4000', 'turbulent'))):
    x = 40 + i * 182
    s.box(x, 380, 172, 90, [v, t], L, A2, size=18)
lab(s, 400, 506, 'K factor is pulses per unit volume, from the calibration certificate', A2, 'middle', 17, 'bold')
fig(slug, 'turbine-flow-meter-k-factor-worked-example-infographic',
    'Turbine flow meter K factor example: 250 Hz at 100 pulses per litre gives 2.5 L/s',
    'Diagram by Instrumentation Blog of the turbine meter formula Q = f / K, where 250 Hz and K of 100 pulses per litre give 2.5 L/s, and 36,000 pulses give 360 litres.',
    'The K Factor Formula and Flow Rate Calculation', s.svg())

# ================= 8. RAID PARITY =================
slug = 'raid-parity'
A, A2, L = '#4338ca', '#312e81', '#eef2ff'
PC = '#f59e0b'

s = S(560, 'RAID parity block layout for RAID 4 dedicated parity, RAID 5 distributed parity and RAID 6 double parity')
s.head('RAID Parity Layout: RAID 4, RAID 5 and RAID 6', A2)
layouts = [('RAID 4: dedicated parity', 4, [[0, 0, 0, 1], [0, 0, 0, 1], [0, 0, 0, 1], [0, 0, 0, 1]]),
           ('RAID 5: distributed parity', 4, [[0, 0, 0, 1], [0, 0, 1, 0], [0, 1, 0, 0], [1, 0, 0, 0]]),
           ('RAID 6: double parity P and Q', 4, [[0, 0, 1, 2], [0, 1, 2, 0], [1, 2, 0, 0], [2, 0, 0, 1]])]
for k, (title, n, grid) in enumerate(layouts):
    x0 = 30 + k * 256
    lab(s, x0 + 116, 76, title.split(':')[0], A2, 'middle', 19, 'bold')
    lab(s, x0 + 116, 100, title.split(': ')[1], INK, 'middle', 17)
    for c in range(n):
        lab(s, x0 + 29 + c * 58, 134, f'D{c + 1}', GREY, 'middle', 17, 'bold')
        rect(s, x0 + 4 + c * 58, 144, 50, 222, '#f9fafb', GREY, 2, 8)
        for r in range(4):
            v = grid[r][c]
            fill = L if v == 0 else (PC if v == 1 else '#fb7185')
            t = 'D' if v == 0 else ('P' if v == 1 else 'Q')
            rect(s, x0 + 10 + c * 58, 152 + r * 52, 38, 44, fill, A2, 1.5, 4)
            lab(s, x0 + 29 + c * 58, 180 + r * 52, t, A2, 'middle', 17, 'bold')
s.box(30, 392, 230, 76, ['Parity disk is a', 'write bottleneck'], '#ffffff', A2, size=17, bold_first=False)
s.box(286, 392, 230, 76, ['Survives 1 failure,', 'minimum 3 drives'], '#ffffff', A2, size=17, bold_first=False)
s.box(542, 392, 230, 76, ['Survives 2 failures,', 'minimum 4 drives'], '#ffffff', A2, size=17, bold_first=False)
rect(s, 160, 496, 30, 30, L, A2, 1.5, 4); lab(s, 198, 518, 'D data block', INK, 'start', 17)
rect(s, 340, 496, 30, 30, PC, A2, 1.5, 4); lab(s, 378, 518, 'P parity', INK, 'start', 17)
rect(s, 500, 496, 30, 30, '#fb7185', A2, 1.5, 4); lab(s, 538, 518, 'Q second parity', INK, 'start', 17)
fig(slug, 'raid-parity-raid-4-5-6-layout-diagram',
    'RAID parity diagram of RAID 4, RAID 5 and RAID 6 data and parity block layout',
    'Diagram by Instrumentation Blog of RAID 4 with one parity disk, RAID 5 with parity spread across all disks and RAID 6 with two parity blocks per stripe.',
    '3 RAID Levels That Use Parity', s.svg())

s = S(600, 'RAID parity XOR calculation and rebuild flowchart: 1 XOR 1 XOR 0 gives parity 0, failed disk 2 bit rebuilt as 1')
s.head('RAID Parity: XOR Calculation and Rebuild', A2)
for i, (d, v) in enumerate((('Disk 1', '1'), ('Disk 2', '1'), ('Disk 3', '0'))):
    s.box(40 + i * 150, 56, 130, 56, [d, v], L, A2, size=17)
s.box(500, 56, 260, 56, ['Parity = 1 XOR 1 XOR 0 = 0'], PC, A2, size=17, bold_first=False)
s.ar(440, 84, 498, 84)
s.ar(255, 112, 255, 140)
s.box(60, 142, 390, 56, ['Disk 2 fails, its bit is missing'], '#ffffff', RED, size=17, bold_first=False)
s.ar(255, 198, 255, 222)
s.box(60, 224, 390, 76, ['XOR the survivors: Disk 1, Disk 3', 'and parity: 1 XOR 0 XOR 0 = 1'], L, A2, size=17, bold_first=False)
s.ar(255, 300, 255, 322)
s.box(60, 324, 390, 76, ['Repeat for every bit in every', 'stripe: whole array is read'], '#ffffff', A2, size=17, bold_first=False)
s.ar(255, 400, 255, 422)
s.dia(255, 472, 380, 96, ['Second drive fails', 'during the rebuild?'], '#fff7e6', A2, 17)
s.ln(445, 472, 470, 472, INK, 2.5); s.ln(470, 432, 470, 514, INK, 2.5)
s.ar(470, 432, 498, 432); s.ar(470, 514, 498, 514); lab(s, 480, 479, 'Yes', RED, 'start', 17, 'bold')
s.box(500, 400, 260, 64, ['RAID 5: array lost'], '#ffffff', RED, size=17, bold_first=False)
s.box(500, 482, 260, 64, ['RAID 6: still survives'], '#ecfdf5', GREEN, size=17, bold_first=False)
s.ar(255, 520, 255, 546); lab(s, 267, 540, 'No', GREEN, 'start', 17, 'bold')
s.box(110, 548, 290, 44, ['Drive rebuilt, value 1'], '#ecfdf5', GREEN, size=17, bold_first=False)
fig(slug, 'raid-parity-xor-rebuild-flowchart',
    'RAID parity XOR flowchart showing how a failed disk bit is rebuilt from survivors',
    'Diagram by Instrumentation Blog of RAID parity math, where 1 XOR 1 XOR 0 gives parity 0 and a failed disk 2 bit is rebuilt as 1 from the surviving drives.',
    'How the Parity Value Actually Gets Calculated', s.svg())

s = S(540, 'RAID 5 vs RAID 6 usable capacity chart for 4 x 2 TB and 8 x 4 TB drives with parity overhead')
s.head('RAID Parity Cost: Usable vs Raw Capacity', A2)
rows = [('4 × 2 TB, RAID 5', 6, 8), ('4 × 2 TB, RAID 6', 4, 8), ('8 × 4 TB, RAID 5', 28, 32), ('8 × 4 TB, RAID 6', 24, 32)]
sc = 13.5
for i, (n, u, r) in enumerate(rows):
    y = 72 + i * 74
    lab(s, 210, y + 31, n, INK, 'end', 17, 'bold')
    rect(s, 226, y + 6, round(r * sc, 1), 40, PC, A2, 2, 0)
    rect(s, 226, y + 6, round(u * sc, 1), 40, A, A2, 2, 0)
    lab(s, 226 + u * sc / 2, y + 33, f'{u} TB', '#ffffff', 'middle', 17, 'bold')
    lab(s, 226 + r * sc + 10, y + 33, f'{r - u} TB parity', A2, 'start', 17, 'bold')
rect(s, 230, 372, 30, 26, A, A2, 1.5, 0); lab(s, 268, 392, 'Usable', INK, 'start', 17)
rect(s, 390, 372, 30, 26, PC, A2, 1.5, 0); lab(s, 428, 392, 'Spent on parity', INK, 'start', 17)
s.box(40, 420, 350, 100, ['RAID 5', 'usable = (N minus 1) × size', 'survives 1 failure'], L, A2, size=17)
s.box(410, 420, 350, 100, ['RAID 6', 'usable = (N minus 2) × size', 'survives 2 failures'], '#ffffff', A2, size=17)
fig(slug, 'raid-parity-usable-capacity-chart',
    'RAID 5 vs RAID 6 usable capacity chart for four and eight drive arrays',
    'Diagram by Instrumentation Blog of usable capacity after parity: four 2 TB drives give 6 TB in RAID 5 and 4 TB in RAID 6, eight 4 TB drives give 28 and 24 TB.',
    'Minimum Drives and Usable Capacity', s.svg())

# ================= 9. PLC TIMERS =================
slug = 'plc-timer-instructions-ton-tof-rto'
A, A2, L = '#c2410c', '#7c2d12', '#fff7ed'

s = S(550, 'PLC timer instructions timing diagram of TON, TOF and RTO with the same input and a 5 s and 3 s preset')
s.head('TON, TOF and RTO Timing Diagram', A2)
X = lambda t: 200 + t * 32
for t in range(0, 19, 2):
    s.ln(X(t), 80, X(t), 470, '#e5e7eb', 1.5)
    lab(s, X(t), 496, str(t), INK, 'middle', 17)
lab(s, X(9), 526, 'Time, seconds', INK, 'middle', 17, 'bold')
def wave(y, segs, c, name, note):
    lab(s, 20, y - 6, name, c, 'start', 18, 'bold'); lab(s, 20, y + 18, note, INK, 'start', 17)
    pts = [(X(0), y + 30)]
    lv = 0
    for t0, t1 in segs:
        pts += [(X(t0), y + 30), (X(t0), y), (X(t1), y)] + ([(X(t1), y + 30)] if t1 < 18 else [])
    if segs[-1][1] < 18: pts.append((X(18), y + 30))
    s.pl(pts, c, 3, arrow=False)
wave(90, [(1, 4), (6, 13)], INK, 'Input IN', 'true 1 to 4, 6 to 13')
wave(190, [(11, 13)], A, 'TON DN', 'preset 5 s')
wave(290, [(1, 16)], '#15803d', 'TOF output', 'preset 3 s')
wave(390, [(8, 18)], '#6d28d9', 'RTO DN', 'preset 5 s, no RES')
lab(s, X(2.5), 208, 'TON 3 s: resets', A, 'middle', 17)
lab(s, X(14.5), 266, 'off 3 s after', '#15803d', 'middle', 17)
lab(s, X(4), 452, '3 s kept + 2 s = 5 s', '#6d28d9', 'middle', 17)
fig(slug, 'plc-timer-instructions-ton-tof-rto-timing-diagram',
    'PLC timer instructions timing diagram comparing TON done bit, TOF output and RTO done bit',
    'Diagram by Instrumentation Blog of one input pattern driving TON, TOF and RTO, where TON resets after 3 s, TOF holds 3 s after the input, and RTO keeps its 3 s.',
    'How RTO, Retentive On Delay, Actually Works', s.svg())

s = S(560, 'Flowchart to choose a PLC timer: TON for on delay, TOF for off delay and RTO with RES for cumulative time')
s.head('Which PLC Timer: TON, TOF or RTO?', A2)
s.dia(260, 110, 360, 96, ['Delay the output', 'turning on or off?'], '#fff7e6', A2, 17)
s.ar(440, 110, 518, 110); lab(s, 478, 100, 'Off', A2, 'middle', 17, 'bold')
s.box(520, 70, 250, 80, ['TOF', 'fan overrun after stop'], '#ecfdf5', '#15803d', size=17)
s.ar(260, 158, 260, 198); lab(s, 272, 184, 'On', A2, 'start', 17, 'bold')
s.dia(260, 260, 400, 116, ['Must time survive', 'the input going', 'false?'], '#fff7e6', A2, 17)
s.ar(460, 260, 518, 260); lab(s, 488, 250, 'Yes', A2, 'middle', 17, 'bold')
s.box(520, 212, 250, 96, ['RTO plus RES', 'maintenance hours,', 'cleared only by RES'], '#f5f3ff', '#6d28d9', size=17)
s.ar(260, 318, 260, 358); lab(s, 272, 344, 'No', A2, 'start', 17, 'bold')
s.box(110, 360, 300, 96, ['TON', 'warning horn before', 'start, alarm debounce'], L, A, size=17)
s.box(40, 480, 720, 58, ['Check the time base, seconds or milliseconds, matches the preset'], '#ffffff', A2, size=17, bold_first=False)
fig(slug, 'plc-timer-instructions-selection-flowchart',
    'Flowchart to choose between TON, TOF and RTO timers with real application examples',
    'Diagram by Instrumentation Blog of choosing a PLC timer: TOF to delay turning off, RTO with RES when time must survive, and TON for horns and alarm debounce.',
    'Four Real Timer Instruction Applications', s.svg())

s = S(500, 'Three PLC timer scenarios: TON 3 of 5 s, TOF 4 s after a 3 s preset and RTO 7 of 10 s accumulated')
s.head('Three PLC Timer Scenarios Worked Through', A2)
sc_ = [('TON, preset 5 s', 3, 5, 'Elapsed 3 s, DN OFF', 'Input drops now: back to 0', A),
       ('TOF, preset 3 s', 4, 3, 'False for 4 s', 'Output OFF, went off 1 s ago', '#15803d'),
       ('RTO, preset 10 s', 7, 10, 'Accumulated 7 s, DN OFF', 'Needs 3 s more, 7 s kept', '#6d28d9')]
for i, (t, e, p, a, b, c) in enumerate(sc_):
    y = 64 + i * 152
    lab(s, 40, y + 18, t, c, 'start', 19, 'bold')
    mx = max(e, p)
    W = 460
    rect(s, 40, y + 34, W, 36, '#f3f4f6', GREY, 2, 6)
    rect(s, 40, y + 34, round(W * e / mx, 1), 36, c, c, 2, 6)
    lab(s, round(40 + W * e / mx - 12, 1), y + 58, f'{e} s', '#ffffff', 'end', 18, 'bold')
    px = 40 + W * p / mx
    s.ln(round(px, 1), y + 26, round(px, 1), y + 78, RED, 3, '6,4')
    lab(s, round(px, 1), y + 100, f'preset {p} s', RED, 'middle', 17, 'bold')
    lab(s, 650, y + 44, a, c, 'middle', 17, 'bold')
    lab(s, 650, y + 72, b, INK, 'middle', 17)
fig(slug, 'plc-timer-instructions-scenarios-infographic',
    'TON, TOF and RTO timer examples with elapsed time against the preset',
    'Diagram by Instrumentation Blog of three timer cases: a TON at 3 of 5 s, a TOF false for 4 s past a 3 s preset, and an RTO keeping 7 of 10 s.',
    'Three Timer Scenarios Worked Through', s.svg())

# ================= 10. PLUGGED IMPULSE LINE =================
slug = 'plugged-impulse-line-detection'
A, A2, L = '#0f766e', '#134e4a', '#f0fdfa'

def noisy(x0, y0, w, amp, seed, c, flat_from=None):
    import random
    r = random.Random(seed)
    pts = []
    for i in range(0, 61):
        x = x0 + i * w / 60
        a = amp if (flat_from is None or i < flat_from) else amp * 0.12
        pts.append((round(x, 1), round(y0 + r.uniform(-a, a), 1)))
    s.pl(pts, c, 2.5, arrow=False)

s = S(560, 'Plugged impulse line on a DP flow transmitter: high side leg blocked, trend goes from noisy to flat')
s.head('Plugged Impulse Line on a DP Transmitter', A2)
rect(s, 30, 80, 420, 50, L, A2, 2.5, 0)
s.ln(240, 80, 240, 130, INK, 6)
s.ar(50, 105, 120, 105, A2, 3); lab(s, 86, 70, 'Flow', A2, 'middle', 17, 'bold')
s.ln(200, 130, 200, 360, A2, 6); s.ln(280, 130, 280, 360, A2, 6)
rect(s, 186, 200, 28, 50, '#a8a29e', INK, 2, 3)
lab(s, 168, 222, 'Plug', RED, 'end', 18, 'bold'); lab(s, 168, 244, 'solids or ice', RED, 'end', 17)
lab(s, 186, 320, 'HP', A2, 'end', 17, 'bold'); lab(s, 296, 320, 'LP', A2, 'start', 17, 'bold')
s.box(150, 360, 180, 72, ['DP transmitter', 'HART or FF'], '#ffffff', A2, size=17)
s.pl([(330, 396), (450, 396), (450, 160), (478, 160)], GREY, 2, arrow=False, dash='5,4')
s.ln(450, 300, 478, 300, GREY, 2, '5,4')
lab(s, 540, 90, 'Healthy line', GREEN, 'middle', 18, 'bold')
rect(s, 480, 100, 290, 100, '#ffffff', GREY, 2, 6)
noisy(492, 150, 266, 18, 3, GREEN)
lab(s, 540, 240, 'Plugged line', RED, 'middle', 18, 'bold')
rect(s, 480, 250, 290, 100, '#ffffff', GREY, 2, 6)
noisy(492, 300, 266, 18, 3, RED, flat_from=22)
lab(s, 625, 380, 'Value freezes, stops', INK, 'middle', 17)
lab(s, 625, 404, 'following the process', INK, 'middle', 17)
s.box(30, 458, 740, 82, ['The transmitter does not fail: it keeps sending the pressure', 'trapped when the plug formed, a steady believable value'], L, A2, size=17)
fig(slug, 'plugged-impulse-line-dp-transmitter-diagram',
    'Plugged impulse line diagram: DP transmitter with blocked high side leg and flat trend',
    'Diagram by Instrumentation Blog of a DP flow transmitter with a blocked high side impulse line, where the lively process trend goes flat and stops following the process.',
    'What Is a Plugged Impulse Line?', s.svg())

s = S(600, 'Plugged impulse line detection flowchart using statistical process monitoring of noise standard deviation')
s.head('Noise Based Plugged Line Detection Steps', A2)
steps = [('1  Fast sampling', 'sensor read many times per second'), ('2  Learn baseline', 'mean and standard deviation, default 3 min'),
         ('3  Verify baseline', 'checked over a second window'), ('4  Monitor', 'current values against the baseline')]
for i, (a, b) in enumerate(steps):
    y = 56 + i * 90
    s.box(150, y, 500, 70, [a, b], L if i % 2 == 0 else '#ffffff', A2, size=17)
    s.ar(400, y + 70, 400, y + 88)
s.dia(400, 462, 380, 96, ['Change beyond', 'the threshold?'], '#fff7e6', A2, 17)
s.ar(590, 462, 638, 462); lab(s, 614, 452, 'Yes', RED, 'middle', 17, 'bold')
s.box(640, 418, 140, 88, ['Alert', 'over HART', 'or Fieldbus'], '#ffffff', RED, size=17)
s.pl([(210, 462), (100, 462), (100, 356), (148, 356)], A2)
lab(s, 150, 452, 'No', GREEN, 'middle', 17, 'bold')
lab(s, 400, 548, 'Relearn the baseline after a planned change in throughput', A2, 'middle', 17, 'bold')
lab(s, 400, 574, 'or pump configuration to avoid false alerts', A2, 'middle', 17, 'bold')
fig(slug, 'plugged-impulse-line-noise-diagnostic-flowchart',
    'Plugged impulse line detection flowchart: sample, learn baseline, verify, monitor, alert',
    'Diagram by Instrumentation Blog of noise based diagnostics that learn the mean and standard deviation of process noise and alert when the change passes a threshold.',
    'How Noise Based Diagnostics Work', s.svg())

s = S(540, 'Plugged impulse line noise ratio example: standard deviation 0.80 to 0.20 mbar gives a 75 percent drop')
s.head('Plugged Impulse Line Noise Ratio Example', A2)
s.box(40, 54, 720, 84, ['Noise ratio = current σ ÷ baseline σ', 'Noise drop = (1 minus ratio) × 100'], A, A2, '#ffffff', 18)
lab(s, 40, 176, 'Baseline σ = 0.80 mbar', GREEN, 'start', 18, 'bold')
rect(s, 40, 188, 360, 90, '#ffffff', GREY, 2, 6)
noisy(52, 233, 336, 32, 7, GREEN)
lab(s, 420, 176, 'Current σ = 0.20 mbar', RED, 'start', 18, 'bold')
rect(s, 420, 188, 340, 90, '#ffffff', GREY, 2, 6)
noisy(432, 233, 316, 8, 7, RED)
card(s, 40, 310, 340, ['Ratio = 0.20 ÷ 0.80', '= 0.25', 'Drop = (1 minus 0.25) × 100', '*= 75 percent'], A2, L, 17, 32)
s.box(410, 310, 350, 148, ['75% above the', '60% threshold', 'Plugged line', 'suspected'], '#ffffff', RED, RED, 18)
lab(s, 400, 510, 'One plugged DP leg can raise noise instead, which also deserves attention', A2, 'middle', 17, 'bold')
fig(slug, 'plugged-impulse-line-noise-ratio-infographic',
    'Plugged impulse line noise ratio example with standard deviation falling 75 percent',
    'Diagram by Instrumentation Blog of the noise ratio formula, where standard deviation falling from 0.80 to 0.20 mbar is a 75 percent drop, above a 60 percent threshold.',
    'Noise Ratio Formula', s.svg())


main()
