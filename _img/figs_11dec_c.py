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

def earth(s, x, y, c=INK):
    s.ln(x - 16, y, x + 16, y, c, 2.5); s.ln(x - 10, y + 6, x + 10, y + 6, c, 2.5); s.ln(x - 4, y + 12, x + 4, y + 12, c, 2.5)
def dar(s, x1, y1, x2, y2, c=INK, w=2):
    s.raw(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" marker-start="url(#ah)" marker-end="url(#ah)"/>')

# ================= 1. Python in industrial automation =================
slug = 'python-in-industrial-automation'
A, A2, L = '#2563eb', '#1e3a8a', '#eff6ff'

s = S(560, 'Architecture of an industrial automation system with Python above the PLC layer')
s.head('Python in the Industrial Automation Architecture', A2)
layers = [('Python supervisory layer', ['pandas analysis, plotly dashboards,', 'shift reports, maintenance alerts'], A, '#ffffff'),
          ('Protocol layer', ['pymodbus (Modbus TCP or RTU),', 'asyncua (OPC UA), snap7 (Siemens S7)'], L, A2),
          ('PLC control layer', ['Deterministic logic, millisecond scan,', 'safety logic on a certified safety PLC'], '#fef3c7', '#78350f'),
          ('Field devices', ['Sensors, drives, valves', 'and machines on the line'], '#f3f4f6', INK)]
for i, (t, sub, f, tc) in enumerate(layers):
    y = 60 + i * 120
    s.box(60, y, 470, 96, [t] + sub, f, A2, tc, 18)
for i in range(3):
    y = 156 + i * 120
    s.ln(295, y, 295, y + 24, A2, 2.5)
s.ar(600, 455, 600, 75, GREEN, 3)
lab(s, 655, 260, 'Data', GREEN, 'middle', 18, 'bold')
lab(s, 655, 284, 'flows up', GREEN, 'middle', 18, 'bold')
s.box(560, 470, 220, 70, ['Control stays', 'in the PLC'], '#fef3c7', '#78350f', '#78350f', 18)
fig(slug, 'python-in-industrial-automation-architecture-diagram',
    'Python in industrial automation architecture diagram with PLC, Modbus and OPC UA layers',
    'Diagram by Instrumentation Blog of where Python sits in the automation stack: reading PLC data through Modbus or OPC UA while control stays inside the PLC.',
    'Where Python Sits in the Automation Stack', s.svg())

s = S(600, 'pymodbus polling loop flowchart for reading PLC holding registers over Modbus TCP')
s.head('Reading PLC Data With pymodbus: Polling Loop', A2)
s.box(170, 54, 460, 62, ['Create ModbusTcpClient', 'IP 192.168.1.10, port 502'], L, A2, size=18)
s.ar(400, 116, 400, 140, A2)
s.box(170, 142, 460, 50, ['client.connect()'], L, A2, size=18)
s.ar(400, 192, 400, 216, A2)
s.box(170, 218, 460, 62, ['read_holding_registers', 'address 0, count 10, slave 1'], L, A2, size=18)
s.ar(400, 280, 400, 300, A2)
s.dia(400, 352, 280, 100, ['result.isError()?'], '#fff7e6', A2, 18)
s.pl([(540, 352), (600, 352), (600, 392)], RED)
lab(s, 572, 342, 'Yes', RED, 'middle', 17, 'bold')
s.box(500, 394, 260, 62, ['Log the error,', 'skip this read'], '#fef2f2', RED, RED, 18)
s.pl([(260, 352), (180, 352), (180, 392)], GREEN)
lab(s, 220, 342, 'No', GREEN, 'middle', 17, 'bold')
s.box(40, 394, 280, 62, ['Use registers', '0 to 9'], '#ecfdf5', GREEN, GREEN, 18)
s.pl([(180, 456), (180, 486)], GREEN); s.pl([(630, 456), (630, 486)], RED)
s.box(170, 488, 460, 62, ['Wait about 1 s', '(supervisory polling rate)'], L, A2, size=18)
s.pl([(170, 519), (20, 519), (20, 249), (165, 249)], A2)
lab(s, 400, 582, 'Loop repeats far slower than the PLC scan', A2, 'middle', 18, 'bold')
fig(slug, 'python-in-industrial-automation-pymodbus-flowchart',
    'pymodbus flowchart for reading PLC holding registers over Modbus TCP with error check',
    'Diagram by Instrumentation Blog of the pymodbus pattern: connect to the PLC on port 502, read ten holding registers, check for errors and poll about once per second.',
    'Reading PLC Data With pymodbus', s.svg())

s = S(560, 'Two OEE calculations worked through: 69.27 percent and 81.25 percent')
s.head('OEE Calculation: Two Python Shift Report Examples', A2)
s.box(110, 52, 580, 48, ['OEE = Availability x Performance x Quality'], A, A, '#ffffff', 19)
cols = [('Shift 1', ['480 min planned, 60 down', '30 s cycle, 700 made, 665 good',
                     'Availability 420/480 = 87.50%', 'Performance 21000/25200 = 83.33%',
                     'Quality 665/700 = 95.00%', '*OEE = 69.27%']),
        ('Shift 2', ['480 min planned, 30 down', '45 s cycle, 550 made, 520 good',
                     'Availability 450/480 = 93.75%', 'Performance 24750/27000 = 91.67%',
                     'Quality 520/550 = 94.55%', '*OEE = 81.25%'])]
for k, (t, lines) in enumerate(cols):
    card(s, 20 + k * 390, 120, 370, lines, A2, L if k == 0 else '#ecfdf5', 17, 50, t)
lab(s, 400, 500, 'Performance = ideal cycle x total count / run time', A2, 'middle', 18, 'bold')
lab(s, 400, 532, 'Run time = planned time minus downtime', INK, 'middle', 18)
fig(slug, 'python-in-industrial-automation-oee-calculation-infographic',
    'OEE calculation examples for a Python shift report: 69.27% and 81.25%',
    'Diagram by Instrumentation Blog of the two worked OEE examples, with availability, performance and quality multiplied to 69.27 percent and 81.25 percent.',
    'Two OEE Calculations Worked Through', s.svg())

# ================= 2. Magnetrol Genesis =================
slug = 'magnetrol-genesis-multiphase-level-detector'
A, A2, L = '#0f766e', '#134e4a', '#f0fdfa'

s = S(560, 'Separator vessel layers vapour, hydrocarbon, emulsion, water and sediment with one probe')
s.head('Multiphase Layers in a Separator Vessel', A2)
VX, VY, VW = 120, 120, 330
bands = [('Vapour', 70, '#f8fafc', INK), ('Hydrocarbon liquid', 90, '#fde68a', '#78350f'),
         ('Emulsion (oil and water)', 80, '#fcd9a8', '#7c2d12'), ('Water', 90, '#bfdbfe', '#1e3a8a'),
         ('Sediment', 60, '#d6d3d1', '#44403c')]
y = VY
ys = []
for nm, h, f, tc in bands:
    rect(s, VX, y, VW, h, f, f, 0)
    lab(s, VX + 120, y + h / 2 + 6, nm, tc, 'middle', 17, 'bold')
    ys.append(y); y += h
rect(s, VX, VY, VW, y - VY, 'none', A2, 3, 14)
PX = VX + 280
rect(s, PX - 5, VY - 30, 10, y - VY + 30, A2, A2, 1)
rect(s, PX - 30, VY - 66, 60, 36, '#ffffff', A2, 2.5, 6)
lab(s, PX, VY - 42, 'Head', A2, 'middle', 17, 'bold')
for k in range(1, 5):
    s.ln(VX, ys[k], VX + VW, ys[k], A2, 1.5, '6,4')
    s.ln(470, ys[k], 500, ys[k], A2, 1.5)
labs = ['Total level', 'Oil to emulsion', 'Emulsion to water', 'Water to sediment']
for k, t in enumerate(labs):
    lab(s, 510, ys[k + 1] + 6, t, A2, 'start', 17, 'bold')
lab(s, 290, y + 34, 'One probe reads every interface', A2, 'middle', 18, 'bold')
fig(slug, 'magnetrol-genesis-separator-layers-diagram',
    'Magnetrol Genesis probe in a separator with vapour, oil, emulsion, water and sediment layers',
    'Diagram by Instrumentation Blog of the five layers inside a separator and the four interfaces that one Magnetrol Genesis probe reads continuously.',
    'The Problem: Multiphase Interfaces Are Complicated', s.svg())

s = S(540, 'How Magnetrol Genesis works: dual ended TDR signals combined into layer outputs')
s.head('How Magnetrol Genesis Works: Dual Ended TDR', A2)
s.box(40, 60, 330, 72, ['Top down signal', 'TDR pulse from the head'], L, A2, size=18)
s.box(430, 60, 330, 72, ['Bottom up signal', 'TDR pulse from the probe end'], L, A2, size=18)
s.ar(205, 132, 205, 170, A2); s.ar(595, 132, 595, 170, A2)
s.box(40, 172, 330, 72, ['Reflections at each', 'layer interface'], '#ffffff', A2, size=18, bold_first=False)
s.box(430, 172, 330, 72, ['Reads layers from below,', 'even in thick emulsion'], '#ffffff', A2, size=18, bold_first=False)
s.pl([(205, 244), (205, 270), (400, 270), (400, 290)], A2)
s.pl([(595, 244), (595, 270), (400, 270)], A2, 2.5, False)
s.box(170, 292, 460, 72, ['Advanced algorithms', 'combine both signals'], A, A, '#ffffff', 18)
s.ar(400, 364, 400, 394, A2)
outs = ['Total level', 'Oil phase', 'Emulsion', 'Water', 'Sediment']
for i, o in enumerate(outs):
    s.box(20 + i * 154, 396, 144, 56, [o], L, A2, size=17)
lab(s, 400, 494, 'Remote electronics up to 30 m from the vessel', A2, 'middle', 18, 'bold')
fig(slug, 'magnetrol-genesis-dual-signal-flowchart',
    'Flowchart of Magnetrol Genesis top down and bottom up TDR signals giving five layer outputs',
    'Diagram by Instrumentation Blog of how Genesis combines top down and bottom up time domain reflectometry signals to output total level, oil, emulsion, water and sediment.',
    'How Magnetrol Genesis Works', s.svg())

s = S(530, 'Magnetrol Genesis compared with radiometric and multiple probe interface measurement')
s.head('Magnetrol Genesis vs Traditional Multiphase Methods', A2)
cols = [(210, 'Feature'), (190, 'Genesis'), (190, 'Radiometric'), (190, 'Multiple probes')]
rows = [['Devices', 'One probe', 'Source system', 'Several probes'],
        ['Radioactive source', 'No', 'Yes', 'No'],
        ['Radiation training', 'Not needed', 'Needed', 'Not needed'],
        ['Approvals', 'Not needed', 'Needed', 'Not needed'],
        ['Upfront cost', 'Lower', 'High', 'Higher'],
        ['Readings', 'One picture', 'One system', 'Can conflict']]
table(s, 10, 70, cols, rows, A, A2, L, 58, 17)
lab(s, 400, 500, 'Genesis: one probe, no radioactive source', A2, 'middle', 18, 'bold')
fig(slug, 'magnetrol-genesis-vs-radiometric-comparison-infographic',
    'Magnetrol Genesis vs radiometric and multiple probe interface level measurement comparison',
    'Diagram by Instrumentation Blog comparing Magnetrol Genesis with radiometric systems and multiple probe arrays on devices, radiation, approvals, cost and readings.',
    'Advantages Over Traditional Methods', s.svg())

# ================= 3. Servo drive problem =================
slug = 'how-to-fix-a-servo-drive-problem'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'

s = S(560, 'Servo drive troubleshooting test points: where each tool is used')
s.head('Servo Drive Problem: Where Each Tool Tests', A2)
s.box(20, 160, 130, 80, ['PLC or', 'CNC'], L, A2, size=18)
s.box(200, 130, 220, 140, ['Servo drive', 'Rectifier', 'DC bus', 'Inverter (PWM)'], A, A, '#ffffff', 18)
s.box(480, 160, 120, 80, ['Motor'], L, A2, size=18)
s.box(660, 160, 120, 80, ['Load'], '#f3f4f6', INK, size=18)
s.ar(150, 200, 196, 200, A2); s.ar(420, 200, 476, 200, A2); s.ln(600, 200, 660, 200, INK, 5)
s.ar(310, 90, 310, 126, A2); lab(s, 310, 80, 'AC supply', A2, 'middle', 17, 'bold')
s.pl([(540, 240), (540, 300), (310, 300), (310, 274)], GREEN)
lab(s, 425, 324, 'Encoder or resolver feedback', GREEN, 'middle', 17, 'bold')
tools = [(5, 'True RMS multimeter', 'Input and DC bus'), (205, 'Clamp meter', 'Motor current'),
         (405, 'Oscilloscope', 'Encoder and PWM'), (605, 'Insulation tester', 'Motor only')]
for x, t, u in tools:
    s.box(x, 360, 190, 76, [t, u], L, A2, size=17)
s.box(20, 456, 370, 64, ['Laptop: parameters and', 'fault history via drive port'], '#ffffff', A2, size=17, bold_first=False)
s.box(410, 456, 370, 64, ['Never megger the drive:', 'disconnect motor cables first'], '#fef2f2', RED, RED, 17)
fig(slug, 'servo-drive-problem-test-points-diagram',
    'Servo drive troubleshooting diagram showing where to use multimeter, clamp meter and oscilloscope',
    'Diagram by Instrumentation Blog of a servo system from PLC to load, showing which troubleshooting tool checks the supply, DC bus, motor current and encoder feedback.',
    'Tools You Need for Servo Drive Troubleshooting', s.svg())

s = S(610, 'Ten step flowchart to fix a servo drive problem')
s.head('10 Step Process to Fix a Servo Drive Problem', A2)
steps = ['Determine the symptom', 'Visual inspection', 'Check power supply', 'Isolate drive from load',
         'Test motor and cable', 'Test feedback system', 'Check I/O and comms', 'Recheck parameters',
         'Controlled tests', 'Document and prevent']
notes = ['Exact code, when it occurs', 'Burns, loose terminals, vents', 'DC bus about 1.414 x AC RMS',
         'Does fault follow drive?', 'Phase resistance, megger motor', 'Encoder counts, shielding',
         'Enable, E stop, fieldbus', 'Match motor nameplate', 'Unloaded, low speed first', 'Back up parameters']
for i, (a, b) in enumerate(zip(steps, notes)):
    col, row = i // 5, i % 5
    x = 20 + col * 395; y = 78 + row * 100
    s.box(x + 40, y, 325, 74, [a, b], A if i in (2, 3) else L, A2, '#ffffff' if i in (2, 3) else A2, 17)
    num(s, x + 20, y + 37, i + 1, A2)
    if row < 4: s.ar(x + 202, y + 74, x + 202, y + 98, A2)
s.pl([(222, 552), (222, 580), (400, 580), (400, 54), (617, 54), (617, 74)], A2)
fig(slug, 'servo-drive-problem-10-step-troubleshooting-flowchart',
    'Servo drive problem troubleshooting flowchart with 10 steps from symptom to documentation',
    'Diagram by Instrumentation Blog of the ten step servo drive troubleshooting order: symptom, inspection, power, isolation, motor, feedback, I/O, parameters, testing and documentation.',
    'The 10 Step Process to Fix a Servo Drive Problem', s.svg())

s = S(540, 'Five safety precautions before working on a servo drive')
s.head('5 Safety Precautions Before a Servo Drive Repair', A2)
items = [('Power isolation', 'Switch off at the mains, confirm it'), ('Discharge time', 'DC bus capacitors hold energy'),
         ('Grounding', 'ESD wrist strap on internal parts'), ('Lockout and tagout', 'Locks and tags at the breaker'),
         ('No megger on the drive', 'Test the motor windings alone')]
for i, (a, b) in enumerate(items):
    y = 60 + i * 88
    rect(s, 40, y, 720, 74, L if i < 4 else '#fef2f2', A2 if i < 4 else RED, 2.5, 12)
    num(s, 80, y + 37, i + 1, A2 if i < 4 else RED, 20)
    lab(s, 120, y + 30, a, A2 if i < 4 else RED, 'start', 19, 'bold')
    lab(s, 120, y + 58, b, INK, 'start', 17)
lab(s, 400, 515, 'Wait until the bus is safe before opening the unit', A2, 'middle', 18, 'bold')
fig(slug, 'servo-drive-problem-safety-precautions-infographic',
    'Servo drive problem safety checklist: isolation, discharge, ESD grounding, lockout, no megger',
    'Diagram by Instrumentation Blog of the five precautions to take before touching a servo drive, from power isolation and DC bus discharge to no megger testing.',
    'Safety First: 5 Precautions Before Touching a Servo Drive', s.svg())

# ================= 4. Vacuum effect =================
slug = 'vacuum-effect-on-field-instruments'
A, A2, L = '#dc2626', '#7f1d1d', '#fef2f2'

s = S(580, 'Vacuum effect on field instruments along a steam cleaned line that cools while sealed')
s.head('6 Places Vacuum Hits Field Instruments', A2)
s.box(150, 52, 500, 62, ['Sealed steam line cools: steam condenses,', 'pressure falls below atmospheric'], L, A2, size=18, bold_first=False)
PY = 230
rect(s, 40, PY - 22, 720, 44, '#e0f2fe', '#0c4a6e', 2.5, 4)
lab(s, 400, PY + 6, 'Pipe under vacuum', '#0c4a6e', 'middle', 17, 'bold')
pts = [(90, 'Valve torque', 'More force to open'), (210, 'Seal fill fluid', 'Boils near 0 C'),
       (330, 'Transmitter', 'Mount 1 m below tap'), (450, 'Magmeter liner', 'PTFE over 4 in'),
       (570, 'Gauge valve', 'No ball check'), (690, 'Packing', 'Vacuum rated only')]
for i, (x, a, b) in enumerate(pts):
    up = i % 2 == 0
    if up:
        s.ln(x, PY - 22, x, 150, A2, 2); num(s, x, 140, i + 1, A)
    else:
        s.ln(x, PY + 22, x, 290, A2, 2); num(s, x, 300, i + 1, A)
for i, (x, a, b) in enumerate(pts):
    col = i % 3; row = i // 3
    s.box(20 + col * 260, 350 + row * 84, 240, 70, [f'{i + 1}. {a}', b], L, A2, size=17)
s.box(150, 524, 500, 46, ['Fix: open a vent or fit a vacuum breaker'], '#ecfdf5', GREEN, GREEN, 18)
fig(slug, 'vacuum-effect-on-field-instruments-diagram',
    'Vacuum effect on field instruments diagram showing six problem points on a steam cleaned line',
    'Diagram by Instrumentation Blog of six instrument problems on a cooling steam line: valve torque, seal fluid, transmitter mounting, magmeter liner, gauge valve and packing.',
    '6 Areas Where the Vacuum Effect on Field Instruments Shows Up', s.svg())

s = S(580, 'Gauge valve selection flowchart for vacuum or steam service')
s.head('Gauge Valve Selection for Vacuum or Steam Service', A2)
s.dia(400, 120, 420, 110, ['Can the line ever see', 'vacuum or steam?'], '#fff7e6', A2, 18)
s.pl([(190, 120), (110, 120), (110, 196)], GREEN)
lab(s, 150, 110, 'No', GREEN, 'middle', 17, 'bold')
s.box(20, 198, 180, 88, ['Ball check', 'gauge valve', 'is suitable'], '#ecfdf5', GREEN, GREEN, 17)
s.ar(400, 175, 400, 210, A2); lab(s, 425, 198, 'Yes', A2, 'start', 17, 'bold')
s.box(230, 212, 340, 64, ['Avoid ball check', 'gauge valves'], A, A, '#ffffff', 18)
s.ar(400, 276, 400, 304, A2)
s.box(230, 306, 340, 64, ['Ask the maker for the', 'vacuum rating of the model'], L, A2, size=17, bold_first=False)
s.ar(400, 370, 400, 398, A2)
s.box(230, 400, 340, 64, ['Record the vacuum rating', 'on the datasheet'], L, A2, size=17, bold_first=False)
s.ar(400, 464, 400, 492, A2)
s.box(230, 494, 340, 56, ['Recheck at every service'], '#ffffff', A2, size=17, bold_first=False)
s.pl([(610, 120), (690, 120), (690, 210)], A2, 2, False, '6,4')
s.box(600, 212, 180, 120, ['Check startup,', 'shutdown and', 'cleaning steps,', 'not only normal'], '#ffffff', A2, size=17, bold_first=False)
fig(slug, 'vacuum-effect-on-field-instruments-gauge-valve-flowchart',
    'Flowchart for choosing a gauge valve when a line can see vacuum or steam',
    'Diagram by Instrumentation Blog of the gauge valve check: confirm vacuum exposure, avoid ball check valves, get the maker vacuum rating and record it on the datasheet.',
    'Gauge Valves Are Not Built for Vacuum or Steam Service', s.svg())

s = S(560, 'Boiling point of water against absolute pressure showing why seal fill fluids boil in vacuum')
s.head('Boiling Point of Water Falls Under Vacuum', A2)
data = [(101.3, 100), (47.4, 80), (19.9, 60), (7.4, 40), (2.3, 20), (0.6, 0)]
X0, Y0, XW, YH = 120, 470, 620, 380
X = lambda p: X0 + p / 105 * XW
Y = lambda t: Y0 - t / 105 * YH
s.ln(X0, Y0, X0 + XW, Y0, INK, 2); s.ln(X0, Y0, X0, Y0 - YH, INK, 2)
for t in (0, 20, 40, 60, 80, 100):
    s.ln(X0 - 6, Y(t), X0, Y(t), INK, 2); lab(s, X0 - 12, Y(t) + 6, str(t), INK, 'end', 17)
for p in (0, 20, 40, 60, 80, 100):
    s.ln(X(p), Y0, X(p), Y0 + 6, INK, 2); lab(s, X(p), Y0 + 26, str(p), INK, 'middle', 17)
lab(s, X0 + XW / 2, 540, 'Absolute pressure, kPa', INK, 'middle', 18, 'bold')
lab(s, 40, 70, 'Degrees C', INK, 'start', 18, 'bold')
pts = sorted(data)
s.pl([(X(p), Y(t)) for p, t in pts], A, 3, False)
for p, t in data:
    dot(s, X(p), Y(t), A2, 6)
lab(s, X(101.3) - 10, Y(100) - 14, 'Atmosphere: 100 C', A2, 'end', 17, 'bold')
lab(s, X(47.4) + 14, Y(80) + 26, '47.4 kPa: 80 C', A2, 'start', 17)
lab(s, X(19.9) + 14, Y(60) + 26, '19.9 kPa: 60 C', A2, 'start', 17)
lab(s, X(7.4) + 16, Y(40) + 12, '7.4 kPa: 40 C', A2, 'start', 17)
lab(s, X(2.3) + 18, Y(20) + 6, '2.3 kPa: 20 C', A2, 'start', 17)
lab(s, X(0.6) + 18, Y(0) - 12, '0.6 kPa, near full vacuum: 0 C', A2, 'start', 17, 'bold')
fig(slug, 'vacuum-effect-on-field-instruments-boiling-point-chart',
    'Boiling point of water vs absolute pressure chart for diaphragm seal fill fluid in vacuum',
    'Diagram by Instrumentation Blog of water boiling at 100 C at atmosphere but near 0 C at full vacuum, the reason seal fill fluid must be checked at lowest pressure.',
    'Selecting Diaphragm Seal Fill Fluid for Vacuum Service', s.svg())

main()
