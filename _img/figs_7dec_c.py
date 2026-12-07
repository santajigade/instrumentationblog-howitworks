import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'
BLUE = '#2563eb'

def dot(s, x, y, c='#1a2b4a', r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def rect(s, x, y, w, h, fill='#ffffff', stroke='#1a2b4a', sw=2.5, rx=0, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def circ(s, x, y, r, fill='#ffffff', stroke='#1a2b4a', sw=2.5):
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def gnd(s, x, y, c='#1a2b4a'):
    s.ln(x - 16, y, x + 16, y, c, 2.5); s.ln(x - 10, y + 7, x + 10, y + 7, c, 2.5); s.ln(x - 4, y + 14, x + 4, y + 14, c, 2.5)
def valve_h(s, x, y, c='#1a2b4a', fill='#ffffff'):
    s.raw(f'<polygon points="{x-12},{y-10} {x-12},{y+10} {x},{y}" fill="{fill}" stroke="{c}" stroke-width="2"/>')
    s.raw(f'<polygon points="{x+12},{y-10} {x+12},{y+10} {x},{y}" fill="{fill}" stroke="{c}" stroke-width="2"/>')
def valve_vf(s, x, y, c='#1a2b4a', fill='#ffffff'):
    s.raw(f'<polygon points="{x-10},{y-12} {x+10},{y-12} {x},{y}" fill="{fill}" stroke="{c}" stroke-width="2"/>')
    s.raw(f'<polygon points="{x-10},{y+12} {x+10},{y+12} {x},{y}" fill="{fill}" stroke="{c}" stroke-width="2"/>')

# ================= 1. Instrument cable schedule =================
slug = 'instrument-cable-schedule'
A, A2, L = '#0f766e', '#134e4a', '#f0fdfa'

s = S(580, 'Instrument cable schedule numbering from field transmitter FT1001 through JB101 and marshalling to the system cabinet')
s.head('Cable Numbering Along One Loop', A2)
eq = [('Field transmitter FT1001', 'terminals 1 and 2'), ('Junction box JB101', 'terminal strip'),
      ('Marshalling cabinet MC01', 'terminals'), ('System cabinet', 'AI card channel')]
cab = [('IC FT1001', 'branch cable, 1 pair'), ('MC JB101 01', 'multipair cable, 12 pairs'), ('System cable', 'inside the control room')]
for i, (a, b) in enumerate(eq):
    y = 62 + i * 128
    s.box(40, y, 290, 68, [a, b], L, A, size=17)
    if i < 3:
        s.ln(185, y + 68, 185, y + 128, A, 7)
        s.t(215, y + 92, cab[i][0], 18, A2, 'bold', 'start')
        s.t(215, y + 116, cab[i][1], 17, GREY, 'normal', 'start')
s.box(520, 150, 250, 230, ['Prefix groups', 'A  analog', 'D  digital', 'IS  intrinsically safe', 'T  thermocouple', 'IS cables: blue sheath'], '#ffffff', A, size=17)
s.box(520, 410, 250, 120, ['Same tag on', 'markers at both', 'ends speeds up', 'loop checks'], L, A, size=17)
fig(slug, 'instrument-cable-schedule-numbering-route-diagram',
    'instrument cable schedule numbering diagram from field transmitter to junction box, marshalling and system cabinet',
    'Diagram by Instrumentation Blog of cable numbering along one loop: branch cable IC FT1001 to JB101, multipair MC JB101 01 to marshalling, then the system cabinet.',
    'Cable Numbering Philosophy', s.svg())

s = S(580, 'Flowchart of the 8 steps to prepare an instrument cable schedule')
s.head('Preparing a Cable Schedule in 8 Steps', A2)
steps = ['Collect inputs: instrument index, I/O list, plot plan', 'Set rules: numbering, spares, cable types, margins',
         'Group signals into junction boxes by area and type', 'List branch cables, one row per field instrument',
         'List multipair main cables from JB to marshalling', 'Route and measure tray segments, add length margin',
         'Cross check with JB schedule, loop drawings, I/O list', 'Issue for construction, revise every change']
for i, tx in enumerate(steps):
    y = 56 + i * 64
    s.box(120, y, 600, 48, [tx], L if i % 2 == 0 else '#ffffff', A, size=17)
    num(s, 82, y + 24, i + 1, A)
    if i < 7: s.ar(420, y + 48, 420, y + 62, A2)
fig(slug, 'instrument-cable-schedule-8-step-preparation-flowchart',
    'flowchart of 8 steps to prepare an instrument cable schedule from inputs to issue',
    'Diagram by Instrumentation Blog of the 8 steps to prepare a cable schedule, from collecting the index and I/O list to issuing and revising it.',
    'How to Prepare an Instrument Cable Schedule in 8 Steps', s.svg())

s = S(560, 'Cable length formula with contingency and the worked example of 145 m order length')
s.head('Cable Length With Contingency', A2)
s.box(30, 56, 740, 58, ['L schedule = (L route + L vertical + 2 × L term) × (1 + C ÷ 100)'], L, A, size=18)
ins = [('Route', '120 m'), ('Vertical', '8 m'), ('Terminations', '2 × 1.5 = 3 m')]
for i, (a, b) in enumerate(ins):
    s.box(30 + i * 270, 140, 200, 70, [a, b], '#ffffff', A, size=18)
for x in (265, 535): s.t(x, 184, '+', 28, A2, 'bold')
s.pl([(130, 210), (130, 236), (670, 236), (670, 210)], A, 2.5, False)
s.ar(400, 236, 400, 256, A2)
s.box(250, 258, 300, 54, ['Base = 131 m'], L, A, size=18)
s.ar(400, 312, 400, 336, A2)
row = [('C = 10 percent', '× 1.10'), ('Schedule length', '144.1 m'), ('Round up to next 5 m', 'Order 145 m')]
for i, (a, b) in enumerate(row):
    s.box(30 + i * 260, 338, 220, 70, [a, b], '#ffffff' if i < 2 else L, A, size=17)
    if i < 2: s.ar(250 + i * 260, 373, 288 + i * 260, 373, A2)
tiles = [('5 to 15 %', 'contingency'), ('20 %', 'spare pairs'), ('0.5 sq mm', 'up to 500 m'), ('1.5 sq mm', 'above 500 m')]
for i, (a, b) in enumerate(tiles):
    x = 30 + i * 190
    rect(s, x, 440, 170, 90, A, A, 0, 10)
    s.t(x + 85, 478, a, 22, '#ffffff', 'bold'); s.t(x + 85, 510, b, 17, '#ffffff')
fig(slug, 'instrument-cable-schedule-length-formula-infographic',
    'cable length formula infographic with route, vertical, termination and 10 percent contingency giving 145 m',
    'Diagram by Instrumentation Blog of the cable length formula: 120 m route, 8 m vertical and 3 m terminations give 131 m, times 1.10 is 144.1 m, ordered as 145 m.',
    'Cable Length Formula', s.svg())

# ================= 2. Magnetic level gauge troubleshooting =================
slug = 'magnetic-level-gauge-troubleshooting'
A, A2, L = '#b45309', '#78350f', '#fffbeb'

s = S(560, 'Magnetic level gauge parts with vessel, flanged nozzles, chamber, magnetic float and indicator flags and their fault points')
s.head('Magnetic Level Gauge: Parts and Fault Points', A2)
lvl = 300
rect(s, 40, 80, 200, 440, '#ffffff', '#1a2b4a', 3, 14)
rect(s, 42, lvl, 196, 218, '#bfdbfe', 'none', 0, 0)
s.ln(42, lvl, 238, lvl, BLUE, 2)
for ny in (130, 470):
    s.ln(240, ny, 380, ny, '#1a2b4a', 10); s.ln(240, ny, 380, ny, '#ffffff', 5)
    rect(s, 300, ny - 20, 10, 40, '#9ca3af', '#1a2b4a', 1.5)
rect(s, 380, 100, 50, 400, '#ffffff', '#1a2b4a', 3, 6)
rect(s, 383, lvl, 44, 198, '#bfdbfe', 'none', 0, 0)
rect(s, 386, lvl - 28, 38, 56, '#e5e7eb', '#1a2b4a', 2, 8)
rect(s, 392, lvl - 8, 26, 16, RED, '#1a2b4a', 1)
s.ln(405, 500, 405, 528, '#1a2b4a', 4); valve_vf(s, 405, 530, '#1a2b4a')
for k in range(24):
    fy = 104 + k * 16
    rect(s, 440, fy, 22, 14, A if fy + 7 > lvl else '#ffffff', '#1a2b4a', 1.2, 2)
num(s, 140, 66 + 10, 1, A2)
num(s, 330, 102, 2, A2)
num(s, 405, 80, 3, A2)
num(s, 350, lvl, 4, A2)
num(s, 490, 200, 5, A2)
num(s, 375, 530, 6, A2)
items = [('1 Process vessel', 'liquid level to measure'), ('2 Flanged nozzles', 'leak if gasket is worn'),
         ('3 Chamber', 'sludge and scale collect'), ('4 Float with magnet', 'dents cause sticking'),
         ('5 Indicator flags', 'worn flags misread'), ('6 Drain valve', 'used when cleaning')]
for i, (a, b) in enumerate(items):
    y = 100 + i * 72
    s.t(530, y, a, 18, A2, 'bold', 'start'); s.t(530, y + 24, b, 17, GREY, 'normal', 'start')
fig(slug, 'magnetic-level-gauge-troubleshooting-parts-fault-points-diagram',
    'magnetic level gauge troubleshooting diagram of chamber, magnetic float, indicator flags and seal fault points',
    'Diagram by Instrumentation Blog of a magnetic level gauge with its vessel, flanged nozzles, chamber, magnetic float and indicator flags, marking where faults usually start.',
    'Magnetic Level Gauge Troubleshooting: Introduction', s.svg())

s = S(590, 'Troubleshooting decision flowchart for a magnetic level gauge from symptom to fix')
s.head('From Symptom to Fix', A2)
rows = [(['Indication stuck', 'as level changes?'], ['Float sticking', 'Clean chamber and float', 'replace a dented float']),
        (['Reading jumps or', 'does not match?'], ['Erratic indication', 'Shield magnetic fields', 'check float orientation']),
        (['Slow response in', 'viscous fluid?'], ['Clogging', 'Heat trace or insulate', 'clean on a schedule']),
        (['Always high or', 'always low?'], ['Calibration drift', 'Recalibrate to a reference', 'check density, magnet']),
        (['Fluid at flanges', 'or joints?'], ['Seal failure', 'Tighten bolts evenly', 'fit a compatible gasket'])]
for i, (q, act) in enumerate(rows):
    cy = 108 + i * 104
    s.dia(220, cy, 320, 86, q, L, A, size=17)
    s.ar(380, cy, 438, cy, A2); s.t(408, cy - 10, 'Yes', 17, GREEN, 'bold')
    s.box(440, cy - 42, 330, 84, act, '#ffffff' if i % 2 else L, A, size=17)
    if i < 4:
        s.ar(220, cy + 43, 220, cy + 59, A2); s.t(240, cy + 58, 'No', 17, RED, 'bold', 'start')
fig(slug, 'magnetic-level-gauge-troubleshooting-symptom-decision-flowchart',
    'decision flowchart matching magnetic level gauge symptoms to float sticking, erratic reading, clogging, drift and leaks',
    'Diagram by Instrumentation Blog of a symptom based flowchart for magnetic level gauges covering float sticking, erratic indication, clogging, calibration drift and seal leaks.',
    'Common Problems in Magnetic Level Gauges', s.svg())

s = S(530, 'Five proactive measures that prevent magnetic level gauge problems')
s.head('5 Ways to Prevent Gauge Problems', A2)
meas = [('Routine maintenance', 'Inspect chamber and float, remove sludge', 'Small deposits restrict float movement'),
        ('Proper installation', 'Keep it vertical, fit the float correctly', 'Poor fitting weakens magnetic coupling'),
        ('Monitor conditions', 'Track temperature, pressure, density', 'Density changes alter buoyancy'),
        ('Suitable parts', 'Float to suit the fluid, corrosion proof', 'Wrong parts clog, corrode or fail'),
        ('Upgrade in time', 'Replace worn indicators and magnets', 'Add a transmitter or switch if needed')]
for i, (a, b, c) in enumerate(meas):
    y = 62 + i * 92
    rect(s, 30, y, 740, 78, L if i % 2 == 0 else '#ffffff', A, 2, 10)
    rect(s, 30, y, 230, 78, A, A, 0, 10)
    s.t(145, y + 46, a, 18, '#ffffff', 'bold')
    s.t(280, y + 32, b, 17, '#1a2b4a', 'bold', 'start'); s.t(280, y + 60, c, 17, GREY, 'normal', 'start')
fig(slug, 'magnetic-level-gauge-troubleshooting-prevention-measures-infographic',
    'infographic of five proactive measures that prevent magnetic level gauge faults',
    'Diagram by Instrumentation Blog of five proactive measures for magnetic level gauges: routine cleaning, vertical installation, monitoring conditions, suitable parts and timely upgrades.',
    'Proactive Measures to Prevent Issues', s.svg())

# ================= 3. PLC analog input problems =================
slug = 'plc-analog-input-problems-solutions'
A, A2, L = '#2563eb', '#1e3a8a', '#eff6ff'

s = S(560, 'Two wire 4 to 20 mA loop from field transmitter to PLC analog input with 24 V DC supply and shield grounded at one end')
s.head('Correct 4 to 20 mA Loop Wiring', A2)
s.box(40, 170, 180, 110, ['Field', 'transmitter', '0 to 10 bar'], L, A, size=17)
s.t(206, 206, '+', 18, A2, 'bold'); s.t(206, 246, '−', 18, A2, 'bold')
rect(s, 560, 60, 200, 70, L, A, 2, 10); s.t(660, 90, '24 V DC', 18, A2, 'bold'); s.t(660, 114, 'loop supply', 17, A2)
s.t(574, 101, '+', 18, A2, 'bold'); s.t(746, 101, '−', 18, A2, 'bold')
rect(s, 560, 200, 200, 140, L, A, 2, 10); s.t(680, 262, 'PLC analog', 17, A2, 'bold'); s.t(680, 286, 'input card', 17, A2)
s.t(570, 246, 'I+', 17, A2, 'bold', 'start'); s.t(570, 306, 'I−', 17, A2, 'bold', 'start')
rect(s, 240, 182, 180, 76, 'none', GREY, 2, 18, '6 4')
s.t(330, 170, 'Shielded twisted pair', 17, GREY, 'bold')
s.pl([(220, 200), (450, 200), (450, 95), (560, 95)], '#dc2626', 3, False)
s.pl([(220, 240), (560, 240)], '#1a2b4a', 3, False)
s.ar(470, 240, 540, 240, A2, 3); s.t(505, 228, '4 to 20 mA', 17, A2, 'bold')
s.pl([(760, 95), (785, 95), (785, 370), (530, 370), (530, 300), (560, 300)], '#1a2b4a', 3, False)
s.ln(410, 258, 410, 400, GREY, 2.5, '6 4'); gnd(s, 410, 400, GREY)
s.t(330, 446, 'Shield grounded at panel end only', 17, GREY, 'bold')
s.box(30, 470, 740, 70, ['Separate analog cables from power and VFD cables', 'Check 24 V DC loop power first'], '#ffffff', A, size=17)
fig(slug, 'plc-analog-input-problems-4-20ma-loop-wiring-diagram',
    'PLC analog input problems wiring diagram of a current loop with shield grounded at one end',
    'Diagram by Instrumentation Blog of a two wire 4 to 20 mA loop: 24 V DC supply, field transmitter, PLC I+ and I minus, and the shield grounded at one end only.',
    '3. PLC Analog Value Fluctuates Continuously', s.svg())

s = S(590, 'Six step checklist flowchart for solving PLC analog input problems')
s.head('Analog Input Checklist, In This Order', A2)
ck = ['Check transmitter output with a multimeter', 'Verify the 24 V DC loop power supply', 'Check PLC hardware configuration',
      'Inspect cable shielding and grounding', 'Confirm scaling parameters', 'Monitor the raw PLC diagnostic value']
for i, tx in enumerate(ck):
    y = 58 + i * 74
    s.box(120, y, 600, 54, [tx], L if i % 2 == 0 else '#ffffff', A, size=18)
    num(s, 82, y + 27, i + 1, A)
    s.ar(420, y + 54, 420, y + 72, A2)
s.box(120, 502, 600, 64, ['Most faults found outside the PLC', 'wiring, grounding, noise, scaling, configuration'], A, A, '#ffffff', size=17)
fig(slug, 'plc-analog-input-problems-checklist-flowchart',
    'flowchart of six checks for PLC analog input problems from transmitter to raw value',
    'Diagram by Instrumentation Blog of the six step checklist for PLC analog input faults, from checking the transmitter output to monitoring the raw diagnostic value.',
    'Quick Checklist for Solving PLC Analog Input Problems', s.svg())

s = S(540, 'Linear scaling of 4 to 20 mA to 0 to 10 bar showing 12 mA equals 5 bar')
s.head('Scaling 4 to 20 mA to 0 to 10 bar', A2)
X = lambda ma: 90 + (ma - 4) * 340 / 16
Y = lambda b: 470 - b * 30
s.ln(90, 470, 440, 470, '#1a2b4a', 2.5); s.ln(90, 470, 90, 160, '#1a2b4a', 2.5)
for ma in (4, 8, 12, 16, 20):
    s.ln(X(ma), 470, X(ma), 478, '#1a2b4a', 2); s.t(X(ma), 498, str(ma), 17)
for b in (0, 5, 10):
    s.ln(82, Y(b), 90, Y(b), '#1a2b4a', 2); s.t(74, Y(b) + 6, str(b), 17, '#1a2b4a', 'normal', 'end')
s.t(265, 526, 'Signal, mA', 17, GREY, 'bold')
s.t(40, 130, 'bar', 17, GREY, 'bold', 'start')
s.ln(X(12), 470, X(12), Y(5), RED, 2, '6 4'); s.ln(90, Y(5), X(12), Y(5), RED, 2, '6 4')
s.ln(X(4), Y(0), X(20), Y(10), A, 4)
dot(s, X(12), Y(5), RED, 7)
s.t(X(12) + 14, Y(5) + 32, '12 mA = 5 bar', 17, RED, 'bold', 'start')
s.box(470, 70, 300, 180, ['Engineering value', '(Raw − Low raw)', '× (EU span ÷ Raw span)', '+ EU low'], L, A, size=17)
s.box(470, 280, 300, 150, ['Worked example', '(12 − 4) × (10 ÷ 16)', '= 8 × 0.625', '= 5 bar'], '#ffffff', A, size=17)
s.t(620, 470, 'Scale from the raw', 17, GREY, 'normal'); s.t(620, 494, 'value, not the HMI', 17, GREY, 'normal')
fig(slug, 'plc-analog-input-problems-scaling-formula-infographic',
    'PLC scaling graph and formula where 12 mA reads 5 bar',
    'Diagram by Instrumentation Blog of linear scaling for a 0 to 10 bar transmitter: (12 minus 4) times (10 divided by 16) gives 5 bar at 12 mA.',
    '4. PLC Analog Value Does Not Match Transmitter Reading', s.svg())

# ================= 4. Pressure transmitter installation =================
slug = 'pressure-transmitter-installation-best-practices'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'

def ptx(s, x, y):
    rect(s, x - 30, y, 60, 48, A, A2, 2, 6); s.t(x, y + 31, 'PT', 18, '#ffffff', 'bold')
s = S(580, 'Pressure transmitter installation for gas, liquid and steam showing tap position, transmitter position and impulse line slope')
s.head('Transmitter Position by Service', A2)
for i, (nm, c) in enumerate([('Gas', '#0369a1'), ('Liquid', BLUE), ('Steam', '#b91c1c')]):
    x0 = 15 + i * 265
    rect(s, x0, 56, 245, 410, L if i % 2 == 0 else '#ffffff', A, 2, 12)
    s.t(x0 + 122, 86, nm, 22, c, 'bold')
# gas
circ(s, 137, 410, 45, '#ffffff', '#1a2b4a', 3)
s.ln(137, 365, 137, 345, '#1a2b4a', 4)
s.ln(137, 345, 190, 170, '#1a2b4a', 4)
ptx(s, 190, 122)
s.ar(195, 230, 180, 280, '#0369a1', 2.5)
# liquid
circ(s, 400, 170, 45, '#bfdbfe', '#1a2b4a', 3)
s.ln(445, 170, 467, 170, '#1a2b4a', 4)
s.ln(467, 170, 440, 380, '#1a2b4a', 4)
ptx(s, 440, 380)
s.ar(468, 330, 476, 262, BLUE, 2.5)
# steam
circ(s, 640, 160, 45, '#e5e7eb', '#1a2b4a', 3)
s.ln(679, 138, 730, 220, '#1a2b4a', 4)
rect(s, 712, 220, 38, 64, '#ffffff', '#1a2b4a', 2.5, 4); rect(s, 714, 252, 34, 30, '#bfdbfe', 'none', 0, 0)
s.ln(731, 284, 700, 390, '#1a2b4a', 4)
ptx(s, 700, 390)
s.t(702, 260, 'pot', 17, '#b91c1c', 'bold', 'end')
notes = [['Tap on top of pipe', 'Tx above the tap', 'Line slopes down to tap'],
         ['Tap on side of pipe', 'Tx below the tap', 'Line slopes up to tap'],
         ['Tap on upper half', 'Condensate pot above Tx', 'Never heat trace lines']]
for i, nt in enumerate(notes):
    for j, tx in enumerate(nt): s.t(137 + i * 265, 500 + j * 26, tx, 17, A2, 'bold' if j == 1 else 'normal')
fig(slug, 'pressure-transmitter-installation-gas-liquid-steam-diagram',
    'pressure transmitter installation diagram for gas, liquid and steam with tap and transmitter positions',
    'Diagram by Instrumentation Blog of transmitter position by service: above the tap for gas, below the tap for liquid, and below a condensate pot for steam.',
    'Pressure Transmitter Installation Best Practices: The Three Service Types', s.svg())

s = S(600, 'Flowchart selecting pressure transmitter installation rules for gas, liquid or steam service')
s.head('Installation Rules by Fluid', A2)
s.dia(400, 104, 260, 78, ['What is the', 'fluid?'], L, A, size=17)
s.pl([(270, 104), (140, 104), (140, 168)], A2, 2.5)
s.ar(400, 143, 400, 168, A2)
s.pl([(530, 104), (660, 104), (660, 168)], A2, 2.5)
cols = [('Gas', '#0369a1', ['Tap on top of pipe', 'Mount Tx above tap', 'Slope 1:10 down to tap', 'Drain trap if wet gas', 'Drain test water first']),
        ('Liquid', BLUE, ['Tap on side of pipe', 'Mount Tx below tap', 'Slope 1:10 up to tap', 'No high points', 'Vent air at startup']),
        ('Steam', '#b91c1c', ['Tap on upper half', 'Fit condensate pot', 'Mount Tx below pot', 'No heat tracing', 'Prefill pot with water'])]
for i, (nm, c, bx) in enumerate(cols):
    x = 20 + i * 260
    rect(s, x, 170, 240, 44, c, c, 0, 10); s.t(x + 120, 199, nm, 20, '#ffffff', 'bold')
    for j, tx in enumerate(bx):
        y = 236 + j * 72
        s.box(x, y, 240, 50, [tx], L if j % 2 == 0 else '#ffffff', c, size=17, bold_first=False)
        s.ar(x + 120, y - 22 if j == 0 else y - 22, x + 120, y - 2, A2)
fig(slug, 'pressure-transmitter-installation-service-selection-flowchart',
    'flowchart of installation rules for gas, liquid and steam pressure transmitters',
    'Diagram by Instrumentation Blog of installation rules by fluid, covering tap position, transmitter position, 1:10 impulse line slope and the commissioning step for each service.',
    'Comparison: Gas vs Liquid vs Steam Installation Rules', s.svg())

s = S(440, 'Key numbers and rules for avoiding pressure transmitter installation mistakes')
s.head('Installation Numbers to Remember', A2)
tiles = [('0.5 to 2 %', 'error from wrong', 'impulse line routing'), ('1:10', 'minimum slope, 1 m', 'fall per 10 m of line'),
         ('15 m', 'practical maximum', 'impulse line length'), ('One end', 'ground the cable', 'shield, control room'),
         ('Own stand', 'never mount on a', 'vibrating pipe or pump'), ('Freeze', 'heat trace and insulate', 'outdoor impulse lines')]
for i, (a, b, c) in enumerate(tiles):
    x = 20 + (i % 3) * 260; y = 62 + (i // 3) * 182
    rect(s, x, y, 240, 160, L if (i % 2 == 0) else '#ffffff', A, 2, 12)
    s.t(x + 120, y + 58, a, 28, A, 'bold'); s.t(x + 120, y + 100, b, 17, A2); s.t(x + 120, y + 126, c, 17, A2)
fig(slug, 'pressure-transmitter-installation-key-rules-infographic',
    'infographic of pressure transmitter installation numbers: 1:10 slope, 15 m line, 0.5 to 2 percent error',
    'Diagram by Instrumentation Blog of key installation numbers: 0.5 to 2 percent error from bad routing, 1:10 slope, 15 m maximum line and shield grounded at one end.',
    'Other Common Installation Mistakes to Avoid', s.svg())

# ================= 5. Reed switch =================
slug = 'reed-switch-working-principle'
A, A2, L = '#be123c', '#881337', '#fff1f2'

s = S(600, 'Reed switch construction with glass tube, ferromagnetic reeds, contact gap, permanent magnet, lamp and 24 V DC supply')
s.head('Reed Switch Construction and Circuit', A2)
for k in range(3):
    s.raw(f'<path d="M {255 - k*25} 290 Q 350 {150 - k*40} {445 + k*25} 290" fill="none" stroke="#fda4af" stroke-width="2" stroke-dasharray="6 5"/>')
s.raw('<rect x="150" y="150" width="400" height="80" rx="40" fill="#e0f2fe" fill-opacity="0.6" stroke="#0369a1" stroke-width="2.5"/>')
s.ln(80, 184, 372, 184, '#4b5563', 7)
s.ln(328, 198, 620, 198, '#4b5563', 7)
s.pl([(80, 184), (80, 470), (380, 470)], '#1a2b4a', 2.5, False)
s.pl([(400, 470), (700, 470), (700, 354)], '#1a2b4a', 2.5, False)
s.pl([(620, 198), (700, 198), (700, 306)], '#1a2b4a', 2.5, False)
s.ln(380, 446, 380, 494, '#1a2b4a', 3); s.ln(400, 456, 400, 484, '#1a2b4a', 3)
s.t(390, 434, '24 V DC', 17, A2, 'bold')
circ(s, 700, 330, 24, '#fef9c3', '#1a2b4a', 2.5)
s.ln(683, 313, 717, 347, '#1a2b4a', 2); s.ln(717, 313, 683, 347, '#1a2b4a', 2)
rect(s, 250, 290, 100, 40, RED, '#1a2b4a', 2); rect(s, 350, 290, 100, 40, BLUE, '#1a2b4a', 2)
s.t(300, 317, 'N', 20, '#ffffff', 'bold'); s.t(400, 317, 'S', 20, '#ffffff', 'bold')
num(s, 190, 130, 1, A); num(s, 115, 160, 2, A); num(s, 350, 254, 3, A); num(s, 480, 310, 4, A)
num(s, 745, 330, 5, A); num(s, 330, 470, 6, A)
leg = [('1 Glass tube with inert gas', '4 Permanent magnet'), ('2 Ferromagnetic reeds', '5 Lamp load'), ('3 Contact gap', '6 24 V DC supply')]
for i, (a, b) in enumerate(leg):
    s.t(60, 530 + i * 26, a, 17, A2, 'normal', 'start'); s.t(450, 530 + i * 26, b, 17, A2, 'normal', 'start')
fig(slug, 'reed-switch-construction-circuit-diagram',
    'reed switch construction diagram with glass tube, reeds, contact gap, magnet and lamp circuit',
    'Diagram by Instrumentation Blog of a reed switch: two ferromagnetic reeds in an inert gas glass tube, closed by a permanent magnet to light a lamp from 24 V DC.',
    'Design Features and Construction', s.svg())

s = S(500, 'Flowchart of the reed switch working principle in four steps from no magnet to contact close and release')
s.head('Reed Switch Working in 4 Steps', A2)
st = [(['1  No magnet', 'Reeds sit a small gap apart'], 'OFF', '#6b7280'),
      (['2  Magnet approaches', 'Reed tips get opposite poles'], 'Still OFF', '#6b7280'),
      (['3  Field above pull in value (AT)', 'Reeds attract, touch, current flows'], 'ON', GREEN),
      (['4  Magnet moves away', 'Below drop out value, reeds spring apart'], 'OFF', '#6b7280')]
for i, (tx, state, c) in enumerate(st):
    y = 62 + i * 108
    s.box(60, y, 480, 80, tx, L if i % 2 == 0 else '#ffffff', A, size=17)
    s.ar(540, y + 40, 598, y + 40, A2)
    rect(s, 600, y + 14, 170, 52, c, c, 0, 26); s.t(685, y + 47, state, 18, '#ffffff', 'bold')
    if i < 3: s.ar(300, y + 80, 300, y + 106, A2)
s.pl([(60, 426), (30, 426), (30, 102), (58, 102)], A, 2.5)
s.t(400, 485, 'Normally open reed switch, Form A', 17, GREY, 'bold')
fig(slug, 'reed-switch-working-4-steps-flowchart',
    'reed switch working principle flowchart in four steps from open to closed and back',
    'Diagram by Instrumentation Blog of a normally open reed switch in four steps: no magnet, magnet approaching, contact closing above pull in and opening below drop out.',
    'Reed Switch Working Principle in 4 Steps', s.svg())

s = S(450, 'Reed switch contact forms A, B and C with key ratings and features')
s.head('Reed Switch Types and Key Numbers', A2)
forms = [('Form A', 'Normally open', 'Closes with magnet', 'Door and float sensors'),
         ('Form B', 'Normally closed', 'Opens with magnet', 'Fail safe alarms'),
         ('Form C', 'Changeover', 'Common, NO and NC', 'Signal changeover')]
for i, (a, b, c, d) in enumerate(forms):
    x = 20 + i * 260
    rect(s, x, 58, 240, 160, '#ffffff', A, 2, 12); rect(s, x, 58, 240, 44, A, A, 0, 12)
    s.t(x + 120, 88, a, 20, '#ffffff', 'bold')
    s.t(x + 120, 134, b, 18, A2, 'bold'); s.t(x + 120, 162, c, 17, '#1a2b4a'); s.t(x + 120, 190, d, 17, GREY)
nums = [('Up to 200 V', 'switching, many models'), ('Up to 500 mA', 'carry, some models'), ('Millions', 'of operations'),
        ('Few mm', 'sensing distance'), ('AC and DC', 'within rated limits'), ('No polarity', 'connect either way')]
for i, (a, b) in enumerate(nums):
    x = 20 + (i % 3) * 260; y = 240 + (i // 3) * 98
    rect(s, x, y, 240, 84, L, A, 2, 12)
    s.t(x + 120, y + 36, a, 22, A, 'bold'); s.t(x + 120, y + 64, b, 17, A2)
fig(slug, 'reed-switch-types-key-numbers-infographic',
    'reed switch types infographic with Form A, B and C contacts and ratings',
    'Diagram by Instrumentation Blog of reed switch Form A, B and C contacts with key numbers: up to 200 V, up to 500 mA, millions of operations.',
    'Advantages', s.svg())

# ================= 6. SCADA RTU =================
slug = 'scada-rtu-remote-terminal-unit-architecture-communication'
A, A2, L = '#0369a1', '#0c4a6e', '#f0f9ff'

s = S(560, 'SCADA RTU architecture with master station WAN link, CPU, power supply, I/O and field side communication')
s.head('SCADA RTU Architecture', A2)
s.box(250, 52, 300, 62, ['SCADA master station', 'control room'], L, A, size=17)
s.ar(388, 116, 388, 186, A2); s.ar(412, 186, 412, 116, A2)
s.t(430, 146, 'WAN: cellular, radio, satellite, IP', 17, A2, 'normal', 'start')
s.t(430, 170, 'DNP3 or IEC 104', 17, A, 'bold', 'start')
rect(s, 50, 190, 700, 196, '#ffffff', A, 3, 14)
s.t(400, 218, 'SCADA RTU at the remote site', 18, A2, 'bold')
mods = [('PSU', 'with battery', 130), ('CPU', 'RTOS, RTC', 130), ('DI and DO', 'contacts', 130), ('AI and AO', '4 to 20 mA', 130), ('Comms', 'WAN, field', 130)]
x = 65
for a, b, w in mods:
    s.box(x, 236, w, 82, [a, b], L, A, size=17); x += w + 7
s.t(400, 360, 'Local logic, alarms and store and forward buffer', 17, GREY, 'bold')
for i, (a, b, c) in enumerate([('Meters and flow', 'computers', 'RS 485 Modbus RTU'), ('Protection relays', 'and IEDs', 'IEC 61850, Modbus TCP'), ('Transmitters and', 'breaker contacts', 'DI, DO, AI, AO wiring')]):
    bx = 40 + i * 250
    s.ar(bx + 110, 388, bx + 110, 446, A2)
    s.box(bx, 448, 220, 90, [a, b, c], '#ffffff', A, size=17)
fig(slug, 'scada-rtu-architecture-communication-diagram',
    'SCADA RTU architecture diagram with master station link, CPU, power, I/O and field devices',
    'Diagram by Instrumentation Blog of a SCADA RTU: WAN link to the master over DNP3 or IEC 104, CPU, battery backed power, I/O modules and field side ports.',
    'SCADA RTU Hardware Architecture', s.svg())

s = S(580, 'Flowchart of SCADA RTU local autonomy when the WAN link to the master station fails and is restored')
s.head('RTU Behaviour When the Link Fails', A2)
s.box(140, 55, 400, 50, ['Normal: data sent to master'], L, A, size=17)
s.ar(340, 105, 340, 113, A2)
s.dia(340, 150, 260, 70, ['WAN link', 'down?'], '#fef3c7', '#b45309', size=17)
s.pl([(470, 150), (620, 150), (620, 80), (542, 80)], A2, 2.5); s.t(545, 140, 'No', 17, RED, 'bold', 'start')
s.ar(340, 185, 340, 203, A2); s.t(352, 199, 'Yes', 17, GREEN, 'bold', 'start')
s.box(140, 205, 400, 50, ['Scan inputs, timestamp every change'], '#ffffff', A, size=17)
s.ar(340, 255, 340, 273, A2)
s.box(140, 275, 400, 50, ['Store events in the local buffer'], '#ffffff', A, size=17)
s.ar(340, 325, 340, 343, A2)
s.box(140, 345, 400, 50, ['Run local logic, hold safe outputs'], '#ffffff', A, size=17)
s.ar(340, 395, 340, 413, A2)
s.dia(340, 450, 260, 70, ['Link', 'restored?'], '#fef3c7', '#b45309', size=17)
s.pl([(470, 450), (620, 450), (620, 300), (542, 300)], A2, 2.5); s.t(545, 440, 'No', 17, RED, 'bold', 'start')
s.ar(340, 485, 340, 503, A2); s.t(352, 499, 'Yes', 17, GREEN, 'bold', 'start')
s.box(140, 505, 400, 50, ['Forward events in timestamp order'], L, A, size=17)
s.t(710, 230, 'Size buffer', 17, A2, 'bold'); s.t(710, 254, 'for at least', 17, A2); s.t(710, 278, '24 h of events', 17, A2)
fig(slug, 'scada-rtu-link-loss-autonomy-flowchart',
    'SCADA RTU flowchart of local autonomy and store and forward during a WAN link outage',
    'Diagram by Instrumentation Blog of SCADA RTU behaviour when the WAN link fails: keep scanning, store events, run local logic, then forward events in timestamp order.',
    'SCADA RTU Local Autonomy: Why It Matters', s.svg())

s = S(520, 'Typical scan cycle times of SCADA RTU, PLC and IED on a log scale with key differences')
s.head('RTU vs PLC vs IED: Scan Time (log scale)', A2)
XL = lambda ms: 230 + math.log10(ms) / 3 * 530
bars = [('SCADA RTU', 100, 1000, '100 ms to 1 s', A), ('PLC', 1, 100, '1 to 100 ms', '#7c3aed'), ('IED', 1, 20, '1 to 20 ms', '#b45309')]
for i, (nm, lo, hi, tx, c) in enumerate(bars):
    y = 70 + i * 58
    s.t(40, y + 24, nm, 18, c, 'bold', 'start')
    rect(s, XL(lo), y, XL(hi) - XL(lo), 36, c, c, 0, 6)
    s.t((XL(lo) + XL(hi)) / 2, y + 24, tx, 17, '#ffffff', 'bold')
s.ln(230, 250, 760, 250, '#1a2b4a', 2)
for ms, lab in ((1, '1 ms'), (10, '10 ms'), (100, '100 ms'), (1000, '1 s')):
    s.ln(XL(ms), 250, XL(ms), 258, '#1a2b4a', 2); s.t(min(XL(ms), 765), 278, lab, 17, '#1a2b4a', 'normal', 'end' if ms == 1000 else 'middle')
cards = [('SCADA RTU', ['Remote field site', '16 to 512 I/O', '−40 to +70 °C', 'DNP3, IEC 104'], A),
         ('PLC', ['Machine panel', '8 to thousands of I/O', 'Controlled panel', 'EtherNet/IP, PROFINET'], '#7c3aed'),
         ('IED', ['Switchgear', 'Fixed device I/O', 'Very high autonomy', 'IEC 61850 GOOSE'], '#b45309')]
for i, (nm, ls, c) in enumerate(cards):
    x = 20 + i * 260
    rect(s, x, 305, 240, 196, '#ffffff', c, 2, 12); rect(s, x, 305, 240, 42, c, c, 0, 12)
    s.t(x + 120, 333, nm, 19, '#ffffff', 'bold')
    for j, l in enumerate(ls): s.t(x + 120, 378 + j * 34, l, 17, '#1a2b4a')
fig(slug, 'scada-rtu-vs-plc-vs-ied-scan-time-chart',
    'SCADA RTU vs PLC vs IED chart comparing scan time, I/O count and location',
    'Diagram by Instrumentation Blog comparing scan times of 100 ms to 1 s for an RTU, 1 to 100 ms for a PLC and 1 to 20 ms for an IED.',
    'SCADA RTU vs PLC vs IED: Key Differences', s.svg())

# ================= 7. Switch debouncing =================
slug = 'switch-debouncing-hardware-software'
A, A2, L = '#4d7c0f', '#365314', '#f7fee7'

s = S(590, 'RC and Schmitt trigger switch debouncing circuit with pull up resistor, capacitor, series resistor and push button')
s.head('RC Plus Schmitt Trigger Debounce Circuit', A2)
s.ln(100, 80, 330, 80, RED, 3); s.t(100, 70, 'Vcc = 5 V', 17, RED, 'bold', 'start')
s.ln(250, 80, 250, 120, '#1a2b4a', 2.5); rect(s, 238, 120, 24, 80, '#ffffff', '#1a2b4a', 2.5); s.ln(250, 200, 250, 250, '#1a2b4a', 2.5)
s.t(275, 166, 'R = 10 kΩ', 17, A2, 'bold', 'start')
dot(s, 250, 250, '#1a2b4a', 6)
s.ln(250, 250, 480, 250, '#1a2b4a', 2.5)
s.ln(250, 250, 250, 328, '#1a2b4a', 2.5); s.ln(222, 328, 278, 328, '#1a2b4a', 4); s.ln(222, 342, 278, 342, '#1a2b4a', 4)
s.ln(250, 342, 250, 400, '#1a2b4a', 2.5); gnd(s, 250, 400)
s.t(290, 342, 'C = 1 µF', 17, A2, 'bold', 'start')
s.ln(250, 250, 130, 250, '#1a2b4a', 2.5); s.ln(130, 250, 130, 270, '#1a2b4a', 2.5)
rect(s, 120, 270, 20, 50, '#ffffff', '#1a2b4a', 2.5); s.t(110, 300, '100 Ω', 17, A2, 'bold', 'end')
s.ln(130, 320, 130, 345, '#1a2b4a', 2.5); dot(s, 130, 345, '#1a2b4a', 4); dot(s, 130, 380, '#1a2b4a', 4)
s.ln(118, 340, 118, 385, '#1a2b4a', 3); s.ln(100, 362, 118, 362, '#1a2b4a', 3)
s.ln(130, 380, 130, 400, '#1a2b4a', 2.5); gnd(s, 130, 400)
s.t(110, 330, 'Push', 17, A2, 'normal', 'end'); s.t(96, 368, 'button', 17, A2, 'normal', 'end')
s.raw('<polygon points="480,210 480,290 560,250" fill="#ffffff" stroke="#1a2b4a" stroke-width="2.5"/>')
s.raw('<path d="M 500 262 L 520 262 L 520 238 M 512 262 L 512 238 L 532 238" fill="none" stroke="#1a2b4a" stroke-width="2"/>')
s.t(520, 318, 'Schmitt gate', 17, A2, 'bold')
s.ln(560, 250, 720, 250, '#1a2b4a', 2.5); s.t(640, 238, 'Clean output', 17, A, 'bold')
s.t(210, 470, 'Raw contact: bounces', 17, RED, 'bold'); s.t(590, 470, 'Gate output: one clean edge', 17, A, 'bold')
s.pl([(60, 495), (140, 495), (140, 545), (150, 545), (150, 500), (158, 500), (158, 545), (166, 545), (166, 508), (172, 508), (172, 545), (360, 545)], RED, 2.5, False)
s.pl([(440, 495), (580, 495), (580, 545), (740, 545)], A, 3, False)
fig(slug, 'switch-debouncing-rc-schmitt-circuit-diagram',
    'switch debouncing circuit diagram with 10 kΩ pull up, 1 µF capacitor and Schmitt gate',
    'Diagram by Instrumentation Blog of an RC and Schmitt trigger debounce circuit with a 10 kΩ pull up, 1 µF capacitor and 100 Ω series resistor.',
    'Hardware Switch Debouncing Circuits', s.svg())

s = S(500, 'Software switch debouncing state machine with idle released, maybe pressed, confirmed pressed and maybe released states')
s.head('Software Debounce State Machine', A2)
st = [(40, 90, ['Idle Released', 'pin reads high']), (520, 90, ['Maybe Pressed', 'timer running']),
      (520, 370, ['Confirmed Pressed', 'press reported']), (40, 370, ['Maybe Released', 'timer running'])]
for x, y, tx in st: s.box(x, y, 240, 90, tx, L, A, size=17)
s.ar(282, 140, 518, 140, A2); s.t(400, 108, 'First low sample', 17, A2, 'bold'); s.t(400, 130, 'start timer', 17, A2)
s.ar(518, 165, 282, 165, RED, 2.5, '6 4'); s.t(400, 190, 'Bounce: reads high', 17, RED)
s.ar(640, 182, 640, 368, A2)
s.t(625, 250, 'Low for full', 17, A2, 'bold', 'end'); s.t(625, 274, 'debounce time,', 17, A2, 'normal', 'end'); s.t(625, 298, 'report press', 17, A2, 'normal', 'end')
s.ar(518, 425, 282, 425, A2); s.t(400, 452, 'First high sample', 17, A2, 'bold'); s.t(400, 474, 'start timer', 17, A2)
s.ar(282, 395, 518, 395, RED, 2.5, '6 4'); s.t(400, 384, 'Bounce: reads low', 17, RED)
s.ar(160, 368, 160, 182, A2)
s.t(175, 250, 'High for full', 17, A2, 'bold', 'start'); s.t(175, 274, 'time, report', 17, A2, 'normal', 'start'); s.t(175, 298, 'release', 17, A2, 'normal', 'start')
s.t(400, 330, 'Sample every 1 to 5 ms', 17, GREY, 'bold')
fig(slug, 'switch-debouncing-software-state-machine-flowchart',
    'software switch debouncing state machine flowchart with pressed and released confirm states',
    'Diagram by Instrumentation Blog of a software debounce state machine: idle, maybe pressed, confirmed pressed and maybe released, each change confirmed after the full debounce time.',
    'Software Switch Debouncing Algorithms', s.svg())

s = S(540, 'RC debounce charging curve and formula with the 9.16 ms worked example')
s.head('RC Debounce Time: Worked Example', A2)
XT = lambda t: 80 + t / 30 * 360
YV = lambda v: 420 - v / 5 * 300
s.ln(80, 420, 450, 420, '#1a2b4a', 2.5); s.ln(80, 420, 80, 110, '#1a2b4a', 2.5)
for tt in (0, 10, 20, 30): s.ln(XT(tt), 420, XT(tt), 428, '#1a2b4a', 2); s.t(XT(tt), 448, str(tt), 17)
for vv in (0, 3, 5): s.ln(72, YV(vv), 80, YV(vv), '#1a2b4a', 2); s.t(66, YV(vv) + 6, str(vv), 17, '#1a2b4a', 'normal', 'end')
s.t(265, 476, 'Time, ms', 17, GREY, 'bold'); s.t(40, 92, 'Volts', 17, GREY, 'bold', 'start')
s.ln(80, YV(5), 450, YV(5), GREY, 1.5, '3 4')
s.ln(80, YV(3), 450, YV(3), RED, 2, '6 4'); s.t(448, YV(3) - 10, 'Vth = 3 V', 17, RED, 'bold', 'end')
pts = [(round(XT(t), 1), round(YV(5 * (1 - math.exp(-t / 10))), 1)) for t in [i * 0.5 for i in range(61)]]
s.pl(pts, A, 4, False)
s.ln(XT(9.16), YV(3), XT(9.16), 420, RED, 2, '6 4'); dot(s, XT(9.16), YV(3), RED, 7)
s.t(XT(9.16) + 10, 400, '9.16 ms', 17, RED, 'bold', 'start')
s.box(480, 60, 290, 110, ['Release delay', 't = R × C ×', 'ln(Vcc ÷ (Vcc − Vth))'], L, A, size=17)
s.box(480, 190, 290, 190, ['R = 10 kΩ, C = 1 µF', 'Vcc = 5 V, Vth = 3 V', 'RC = 10 ms', 'ln(2.5) = 0.916', 't = 9.16 ms'], '#ffffff', A, size=17)
s.box(30, 492, 740, 40, ['For 20 ms: C = 2.18 µF, use 2.2 µF, t = 20.16 ms'], L, A, size=17)
fig(slug, 'switch-debouncing-rc-time-formula-infographic',
    'switch debouncing RC time formula with charging curve reaching 3 V at 9.16 ms',
    'Diagram by Instrumentation Blog of the RC debounce formula: 10 kΩ and 1 µF charge to the 3 V Schmitt threshold of a 5 V supply in 9.16 ms.',
    'RC Debounce Time Formula', s.svg())

# ================= 8. Valve manifold =================
slug = 'what-is-a-valve-manifold'
A, A2, L = '#c2410c', '#7c2d12', '#fff7ed'
VB, VE, VV = A, GREEN, '#6b7280'

s = S(560, 'Schematic of 2 valve, 3 valve and 5 valve manifolds with block, equalizing and vent valves')
s.head('2, 3 and 5 Valve Manifold Layouts', A2)
for i, nm in enumerate(['2 valve', '3 valve', '5 valve']):
    x0 = 15 + i * 265
    rect(s, x0, 54, 245, 420, L if i % 2 == 0 else '#ffffff', A, 2, 12)
    s.t(x0 + 122, 84, nm, 22, A2, 'bold')
# 2 valve
s.ln(135, 100, 135, 330, '#1a2b4a', 3); valve_vf(s, 135, 170, VB, VB)
s.ln(135, 240, 200, 240, '#1a2b4a', 3); valve_h(s, 200, 240, VV, VV); s.ln(212, 240, 236, 240, '#1a2b4a', 3)
rect(s, 95, 330, 80, 50, A2, A2, 0, 6); s.t(135, 362, 'PT', 18, '#ffffff', 'bold')
s.t(135, 418, 'Gauge or pressure', 17, A2); s.t(135, 442, 'transmitter', 17, A2)
# 3 valve
for xx, lab in ((350, 'H'), (450, 'L')):
    s.ln(xx, 100, xx, 330, '#1a2b4a', 3); valve_vf(s, xx, 170, VB, VB); s.t(xx - 20, 118, lab, 18, A2, 'bold')
s.ln(350, 240, 450, 240, '#1a2b4a', 3); valve_h(s, 400, 240, VE, VE)
rect(s, 330, 330, 140, 50, A2, A2, 0, 6); s.t(400, 362, 'DP', 18, '#ffffff', 'bold')
s.t(400, 418, 'DP transmitter', 17, A2); s.t(400, 442, 'flow or level', 17, A2)
# 5 valve
for xx, lab, vx in ((615, 'H', 570), (715, 'L', 760)):
    s.ln(xx, 100, xx, 330, '#1a2b4a', 3); valve_vf(s, xx, 160, VB, VB); s.t(xx - 20 if lab == 'H' else xx + 20, 118, lab, 18, A2, 'bold')
    s.ln(xx, 290, vx, 290, '#1a2b4a', 3); valve_h(s, (xx + vx) / 2, 290, VV, VV)
s.ln(615, 225, 715, 225, '#1a2b4a', 3); valve_h(s, 665, 225, VE, VE)
rect(s, 595, 330, 140, 50, A2, A2, 0, 6); s.t(665, 362, 'DP', 18, '#ffffff', 'bold')
s.t(665, 418, 'DP with vent and', 17, A2); s.t(665, 442, 'test ports', 17, A2)
for i, (c, tx) in enumerate([(VB, 'Block valve'), (VE, 'Equalizing valve'), (VV, 'Bleed or vent valve')]):
    x = 60 + i * 250
    rect(s, x, 500, 26, 26, c, c, 0, 4); s.t(x + 38, 519, tx, 17, '#1a2b4a', 'normal', 'start')
fig(slug, 'valve-manifold-2-3-5-valve-configuration-diagram',
    'valve manifold diagram comparing 2, 3 and 5 valve layouts with block and equalizing valves',
    'Diagram by Instrumentation Blog of 2, 3 and 5 valve manifolds: one block and bleed for gauges, two blocks and an equalizer for DP, plus two vents.',
    'What Are the Different Configurations of Valve Manifolds?', s.svg())

s = S(580, 'Flowchart to choose between 2 valve, 3 valve and 5 valve manifolds, then body and mounting style')
s.head('Choosing a Valve Manifold Type', A2)
s.dia(400, 110, 280, 90, ['Process', 'connections?'], L, A, size=17)
s.pl([(260, 110), (130, 110), (130, 198)], A2, 2.5); s.t(195, 100, 'One', 17, A2, 'bold')
s.box(30, 200, 200, 60, ['2 valve manifold'], '#ffffff', A, size=17)
s.ar(400, 155, 400, 193); s.t(412, 180, 'Two, H and L', 17, A2, 'bold', 'start')
s.dia(400, 240, 280, 90, ['Need vent or', 'test ports?'], L, A, size=17)
s.ar(540, 240, 568, 240); s.t(554, 222, 'Yes', 17, GREEN, 'bold')
s.box(570, 210, 200, 60, ['5 valve manifold'], '#ffffff', A, size=17)
s.ar(400, 285, 400, 323); s.t(412, 310, 'No', 17, RED, 'bold', 'start')
s.box(300, 325, 200, 60, ['3 valve manifold'], '#ffffff', A, size=17)
s.pl([(130, 260), (130, 455), (148, 455)], A2, 2.5)
s.ar(400, 385, 400, 428)
s.pl([(670, 270), (670, 455), (652, 455)], A2, 2.5)
s.box(150, 430, 500, 50, ['Choose body: horizontal or vertical'], L, A, size=17)
s.ar(400, 480, 400, 508)
s.box(150, 510, 500, 50, ['Choose mounting: direct or remote'], L, A, size=17)
fig(slug, 'valve-manifold-type-selection-flowchart',
    'flowchart for choosing a 2 valve, 3 valve or 5 valve manifold and its mounting',
    'Diagram by Instrumentation Blog of how to choose a manifold: one connection needs 2 valves, DP needs 3, or 5 when vent and test ports are required.',
    'Types of Manifold Valves: Quick Selection Table', s.svg())

s = S(480, 'Valve states of a 5 valve manifold in normal operation and during a zero check')
s.head('5 Valve Manifold: Valve States', A2)
cols = [(30, 300, 'Valve'), (330, 220, 'Normal operation'), (550, 220, 'Zero check')]
for x, w, tx in cols:
    rect(s, x, 60, w, 50, A2, '#ffffff', 2); s.t(x + w / 2, 92, tx, 18, '#ffffff', 'bold')
rows = [('High side block', 'Open', 'Closed'), ('Low side block', 'Open', 'Closed'), ('Equalizing valve', 'Closed', 'Open'), ('Two vent or test valves', 'Closed', 'Only to vent or test')]
for i, (a, b, c) in enumerate(rows):
    y = 110 + i * 56
    rect(s, 30, y, 300, 56, L, '#ffffff', 2); s.t(45, y + 35, a, 17, '#1a2b4a', 'bold', 'start')
    for x, v in ((330, b), (550, c)):
        col = '#dcfce7' if v.startswith('Open') else ('#fef3c7' if v.startswith('Only') else '#fee2e2')
        tc = GREEN if v.startswith('Open') else ('#b45309' if v.startswith('Only') else RED)
        rect(s, x, y, 220, 56, col, '#ffffff', 2); s.t(x + 110, y + 35, v, 17, tc, 'bold')
s.box(30, 360, 740, 90, ['Rule', 'Never open the equalizing valve while both block', 'valves are open, or fluid passes from H to L side'], '#fef2f2', RED, size=17)
fig(slug, 'valve-manifold-5-valve-operation-infographic',
    'valve manifold infographic of 5 valve states in normal operation and zero check',
    'Diagram by Instrumentation Blog of 5 valve manifold states: blocks open and equalizer closed in service, blocks closed and equalizer open for a zero check.',
    '5-Valve Manifold', s.svg())

if __name__ == '__main__': main()
