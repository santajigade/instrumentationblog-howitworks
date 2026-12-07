import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'
BLUE = '#2563eb'

def dot(s, x, y, c='#1a2b4a', r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def rect(s, x, y, w, h, fill='#ffffff', stroke='#1a2b4a', sw=2.5, rx=0):
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def circ(s, x, y, r, fill='#ffffff', stroke='#1a2b4a', sw=2.5):
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def hvalve(s, x, y, c='#1a2b4a', r=12, fill='#ffffff'):
    s.raw(f'<polygon points="{x-r},{y-r} {x-r},{y+r} {x},{y}" fill="{fill}" stroke="{c}" stroke-width="2.5"/>')
    s.raw(f'<polygon points="{x+r},{y-r} {x+r},{y+r} {x},{y}" fill="{fill}" stroke="{c}" stroke-width="2.5"/>')
def ground(s, x, y, c='#1a2b4a'):
    s.ln(x - 22, y, x + 22, y, c, 3); s.ln(x - 14, y + 9, x + 14, y + 9, c, 3); s.ln(x - 6, y + 18, x + 6, y + 18, c, 3)
def dim(s, x1, y1, x2, y2, c='#1a2b4a'):
    s.raw(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="2" marker-start="url(#ah)" marker-end="url(#ah)"/>')
def bub(s, x, y, l, n, c, dcs=False, r=32):
    if dcs: rect(s, x - r - 4, y - r - 4, 2 * r + 8, 2 * r + 8, '#ffffff', c, 2.5)
    circ(s, x, y, r, '#ffffff', c, 2.5)
    if dcs: s.ln(x - r, y, x + r, y, c, 2)
    s.t(x, y - 7, l, 17, c, 'bold'); s.t(x, y + 20, n, 17, c, 'bold')

# ================= 1. Basics of level measurement =================
slug = 'basics-of-level-measurement'
A, A2, L = '#0369a1', '#0c4a6e', '#e0f2fe'

s = S(600, 'Tank showing point level sensors on the wall and ultrasonic and radar continuous sensors on top')
s.head('Point and Continuous Level Sensors on a Tank', A2)
rect(s, 250, 110, 300, 420, '#ffffff', A2, 3, 8)
rect(s, 252, 270, 296, 258, '#bae6fd', '#bae6fd', 0)
s.ln(252, 270, 548, 270, A, 3)
s.t(430, 420, 'Liquid', 18, A2, 'bold')
# ultrasonic sensor
rect(s, 295, 80, 60, 30, L, A2, 2.5, 4)
s.ar(312, 112, 312, 266, A, 2.5, '7 5'); s.ar(338, 266, 338, 114, A, 2.5, '7 5')
s.ln(240, 95, 293, 95, GREY, 2); s.t(235, 90, 'Ultrasonic', 18, A2, 'bold', 'end'); s.t(235, 112, 'sound echo', 17, GREY, 'normal', 'end')
# radar horn
s.raw(f'<polygon points="455,80 485,80 505,110 435,110" fill="{L}" stroke="{A2}" stroke-width="2.5"/>')
s.ar(460, 112, 460, 266, '#7c3aed', 2.5, '3 5'); s.ar(480, 266, 480, 114, '#7c3aed', 2.5, '3 5')
s.ln(507, 95, 562, 95, GREY, 2); s.t(567, 90, 'Radar', 18, '#7c3aed', 'bold', 'start'); s.t(567, 112, 'radio wave echo', 17, GREY, 'normal', 'start')
# tuning fork (high)
s.ln(250, 194, 292, 194, A2, 4); s.ln(250, 206, 292, 206, A2, 4)
s.t(235, 196, 'Tuning fork', 18, A2, 'bold', 'end'); s.t(235, 218, 'high level switch', 17, GREY, 'normal', 'end')
# conductivity probes
s.ln(250, 324, 305, 324, A2, 3); s.ln(250, 340, 305, 340, A2, 3)
s.t(235, 326, 'Conductivity', 18, A2, 'bold', 'end'); s.t(235, 348, 'electrodes, small AC', 17, GREY, 'normal', 'end')
# capacitance probe
rect(s, 250, 445, 75, 12, A, A2, 2, 4)
s.t(235, 446, 'Capacitance', 18, A2, 'bold', 'end'); s.t(235, 468, 'probe as capacitor', 17, GREY, 'normal', 'end')
# legend
s.box(570, 250, 210, 100, ['Point level', 'switch output at', 'a set point'], '#ffffff', A2, size=17)
s.box(570, 380, 210, 100, ['Continuous', 'level reading', 'all the time'], L, A2, size=17)
s.t(400, 570, 'Rotating paddle switch: point level for solids', 17, GREY)
fig(slug, 'level-measurement-point-and-continuous-sensors-diagram',
    'level measurement sensors on a tank: tuning fork, conductivity, capacitance, ultrasonic and radar',
    'Diagram by Instrumentation Blog of a tank with point level switches on the wall and ultrasonic and radar continuous level sensors mounted on top.',
    'Types of Level Measurement Technologies', s.svg())

s = S(560, 'Flowchart of ultrasonic and radar time of flight level calculation with a worked example')
s.head('How Ultrasonic and Radar Find the Level', A2)
steps = [['1. Sensor on tank top', 'sends a pulse down'], ['2. Pulse hits surface', 'and reflects back'], ['3. Measure echo time t', 'go and return'],
         ['4. Distance d = v × t ÷ 2'], ['5. Level = tank height − d']]
for i, ln in enumerate(steps):
    y = 62 + i * 96
    s.box(40, y, 380, 66, ln, L if i % 2 == 0 else '#ffffff', A2, size=18)
    if i < 4: s.ar(230, y + 66, 230, y + 94, A2)
s.box(460, 62, 310, 260, ['Example, ultrasonic', 'v = 343 m/s in air, 20 °C', 'echo time t = 20 ms', 'd = 343 × 0.02 ÷ 2', '= 3.43 m', '5 m tank: level 1.57 m'], '#ffffff', A, size=17)
s.box(460, 350, 310, 128, ['Radar', 'same timing idea', 'radio waves at the', 'speed of light'], '#f5f3ff', '#7c3aed', size=17)
fig(slug, 'level-measurement-ultrasonic-radar-time-of-flight-flowchart',
    'ultrasonic and radar level measurement time of flight steps with worked example',
    'Diagram by Instrumentation Blog of how ultrasonic and radar sensors time an echo, halve the path and subtract it from tank height to get level.',
    'Continuous Level Measurements', s.svg())

s = S(440, 'Comparison of four point level switches: capacitance, conductivity, rotating paddle and tuning fork')
s.head('Four Point Level Switches Compared', A2)
cards = [(['Capacitance probe', 'Rod acts as a capacitor', 'No moving parts', 'Long life, compact'], L),
         (['Conductivity sensor', 'Electrodes pass small AC', 'when liquid touches them', 'Low cost, multi point'], '#ffffff'),
         (['Rotating paddle', 'Material stalls the paddle', 'spring senses the torque', 'Used for solids'], '#ffffff'),
         (['Tuning fork', 'Forks vibrate at resonance', 'frequency shifts when covered', 'Not upset by foam, bubbles'], L)]
for i, (ln, f) in enumerate(cards):
    x = 40 + (i % 2) * 370; y = 70 + (i // 2) * 180
    s.box(x, y, 350, 160, ln, f, A, size=17)
fig(slug, 'level-measurement-point-level-switch-comparison-infographic',
    'point level switch comparison for capacitance, conductivity, rotating paddle and tuning fork sensors',
    'Diagram by Instrumentation Blog comparing how capacitance, conductivity, rotating paddle and tuning fork point level switches work and where each one fits best.',
    'Point Level Measurements', s.svg())

# ================= 2. Pressure drop in pipes =================
slug = 'calculate-pressure-drop-in-pipes'
A, A2, L = '#b45309', '#78350f', '#fef3c7'

s = S(530, 'Pipe system from tank to tank with entry, two elbows, gate valve and exit loss coefficients')
s.head('Where Pressure Is Lost in a Pipe System', A2)
rect(s, 30, 90, 100, 170, '#ffffff', A2, 3, 4); rect(s, 32, 140, 96, 118, '#bae6fd', '#bae6fd', 0)
rect(s, 690, 300, 90, 170, '#ffffff', A2, 3, 4); rect(s, 692, 380, 86, 88, '#bae6fd', '#bae6fd', 0)
pts = [(130, 230), (330, 230), (330, 400), (690, 400)]
s.pl(pts, A2, 18, False); s.pl(pts, '#bae6fd', 10, False)
s.ar(180, 230, 240, 230, A2, 2.5); s.ar(420, 400, 480, 400, A2, 2.5)
hvalve(s, 560, 400, A2, 16, L)
# labels
s.box(140, 140, 130, 56, ['Entry', 'K = 0.5'], L, A, size=17)
s.box(355, 170, 150, 56, ['Elbow', 'K = 0.9'], L, A, size=17)
s.ln(355, 214, 340, 226, GREY, 2)
s.box(170, 420, 150, 56, ['Elbow', 'K = 0.9'], L, A, size=17)
s.ln(320, 410, 300, 420, GREY, 2)
s.box(490, 300, 140, 56, ['Gate valve', 'K = 0.2'], L, A, size=17)
s.ln(560, 356, 560, 382, GREY, 2)
s.box(670, 210, 120, 56, ['Exit', 'K = 1.0'], L, A, size=17)
s.ln(730, 266, 730, 298, GREY, 2)
s.t(510, 450, 'Straight pipe: friction, major loss', 17, A2, 'bold')
s.t(510, 474, 'L = 100 m, D = 0.1 m, 50 m³/h water', 17, GREY)
s.t(400, 515, 'Fittings: minor losses, ΣK = 0.5 + 2 × 0.9 + 0.2 + 1.0 = 3.5', 17, A2, 'bold')
fig(slug, 'calculate-pressure-drop-pipe-system-losses-diagram',
    'how to calculate pressure drop in pipes: friction loss plus entry, elbow, valve and exit losses',
    'Diagram by Instrumentation Blog of a water line with 100 m of pipe, two elbows, a gate valve, entry and exit, giving a total K of 3.5.',
    'What Causes Pressure Drop in a Pipe?', s.svg())

s = S(600, 'Flowchart of pressure drop calculation from velocity and Reynolds number to friction factor and total loss')
s.head('Pipe Pressure Drop Calculation Steps', A2)
s.box(150, 56, 500, 54, ['1. Velocity V = 4Q ÷ (π D²)'], L, A, size=18)
s.ar(400, 110, 400, 136)
s.box(150, 138, 500, 54, ['2. Reynolds Re = ρ V D ÷ μ'], '#ffffff', A, size=18)
s.ar(400, 192, 400, 225)
s.dia(400, 272, 220, 90, ['Re below', '2300?'], '#fff7e6', A2, size=17)
s.box(30, 240, 220, 64, ['Laminar', 'f = 64 ÷ Re'], '#ffffff', A, size=17)
s.box(550, 240, 220, 64, ['Turbulent', 'Swamee Jain f'], '#ffffff', A, size=17)
s.ar(290, 272, 252, 272); s.ar(510, 272, 548, 272)
s.t(272, 260, 'Yes', 17, GREEN, 'bold'); s.t(528, 260, 'No', 17, RED, 'bold')
s.pl([(140, 304), (140, 397), (198, 397)]); s.pl([(660, 304), (660, 397), (602, 397)])
s.box(200, 370, 400, 54, ['3. Major ΔP = f × (L ÷ D) × ρV² ÷ 2'], L, A, size=17)
s.ar(400, 424, 400, 450)
s.box(200, 452, 400, 54, ['4. Minor ΔP = ΣK × ρV² ÷ 2'], '#ffffff', A, size=17)
s.ar(400, 506, 400, 530)
s.box(200, 532, 400, 54, ['5. Total ΔP = major + minor'], A, A2, '#ffffff', size=18)
fig(slug, 'calculate-pressure-drop-darcy-weisbach-steps-flowchart',
    'steps to calculate pressure drop with Darcy Weisbach, Reynolds number and K values',
    'Diagram by Instrumentation Blog of the pressure drop method: velocity, Reynolds number, laminar or turbulent friction factor, major loss, minor loss and total.',
    'Reynolds Number and How to Find the Friction Factor', s.svg())

s = S(560, 'Worked pressure drop example for water in a 100 mm steel pipe with major and minor losses')
s.head('Worked Example: 100 mm Pipe, 100 m, 50 m³/h', A2)
tiles = [['Velocity', '1.769 m/s'], ['Reynolds', '176,494'], ['Friction f', '0.01894'], ['½ρV²', '1563 Pa']]
for i, ln in enumerate(tiles):
    s.box(40 + i * 185, 70, 170, 80, ln, L if i % 2 == 0 else '#ffffff', A, size=18)
s.t(400, 190, 'Major 0.01894 × 1000 × 1563 = 29,604 Pa', 18, A2, 'bold')
s.t(400, 218, 'Minor 3.5 × 1563 = 5,470 Pa', 18, A2, 'bold')
rect(s, 60, 250, 574, 60, A, A2, 2); rect(s, 634, 250, 106, 60, '#fde68a', A2, 2)
s.t(347, 287, 'Major 29,604 Pa', 18, '#ffffff', 'bold'); s.t(687, 287, '5,470', 17, A2, 'bold')
s.t(687, 335, 'Minor', 17, A2, 'bold')
s.box(160, 365, 480, 70, ['Total ΔP = 35,074 Pa', '= 35.1 kPa = 0.351 bar'], A, A2, '#ffffff', size=20)
s.t(400, 475, 'Pressure drop varies with 1 ÷ D⁵:', 17, GREY)
s.t(400, 502, 'doubling the diameter cuts friction loss 32 times', 17, GREY)
fig(slug, 'calculate-pressure-drop-worked-example-infographic',
    'pressure drop worked example card showing 29,604 Pa major and 5,470 Pa minor losses',
    'Diagram by Instrumentation Blog of the worked example: 1.769 m/s, Re 176,494, f 0.01894, giving 29,604 Pa friction plus 5,470 Pa fittings, 0.351 bar.',
    'Worked Examples', s.svg())

# ================= 3. Calibrate flow meters with gases =================
slug = 'calibrate-flow-meters-with-gases'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'

s = S(490, 'Master meter gas calibration rig with gas supply, conditioning, meter under test, master meter and vent')
s.head('Master Meter Gas Calibration Rig', A2)
s.box(20, 100, 160, 80, ['Gas supply', 'dry air or N₂'], L, A, size=17)
s.box(240, 100, 170, 80, ['Filter, dryer', 'regulator'], '#ffffff', A, size=17)
s.box(470, 100, 170, 80, ['Meter under', 'test'], '#fef3c7', '#b45309', size=18)
s.ar(180, 140, 238, 140, A2, 3); s.ar(410, 140, 468, 140, A2, 3)
s.pl([(640, 140), (760, 140), (760, 330), (682, 330)], A2, 3)
circ(s, 690, 80, 22, '#ffffff', A, 2.5); s.t(690, 86, 'PI', 17, A2, 'bold'); s.ln(690, 102, 690, 140, A, 2)
circ(s, 745, 80, 22, '#ffffff', A, 2.5); s.t(745, 86, 'TI', 17, A2, 'bold'); s.ln(745, 102, 745, 140, A, 2)
s.box(510, 290, 170, 80, ['Master meter', 'traceable'], L, A, size=18)
s.ln(510, 330, 412, 330, A2, 3)
hvalve(s, 400, 330, A2, 12)
s.ln(400, 318, 400, 296, A2, 2.5); s.raw(f'<path d="M382 296 Q400 276 418 296 Z" fill="{L}" stroke="{A2}" stroke-width="2"/>')
s.ar(388, 330, 272, 330, A2, 3)
s.t(400, 375, 'Flow control', 17, GREY)
s.box(120, 290, 150, 80, ['Vent or', 'return'], '#ffffff', A, size=17)
s.t(400, 425, 'Same gas flows through both meters in series', 17, A2, 'bold')
s.t(400, 457, 'Error % = (Q meter − Q reference) ÷ Q reference × 100', 17, GREY)
fig(slug, 'calibrate-flow-meters-master-meter-gas-rig-diagram',
    'master meter rig to calibrate flow meters with gas, with pressure and temperature readings',
    'Diagram by Instrumentation Blog of a master meter rig where dry gas passes the meter under test and a traceable master meter in series.',
    '5 Methods to Calibrate Gas Flow Meters', s.svg())

s = S(590, 'Flowchart of the general gas flow meter calibration procedure with adjust and re run loop')
s.head('Gas Flow Meter Calibration Procedure', A2)
st = ['Record as found condition', 'Condition gas: dry, clean, 30 min', 'Record pressure and temperature', 'Purge for at least 5 minutes',
      'Run 5 points: 10 to 100 %', 'Error % vs corrected reference']
for i, t in enumerate(st):
    y = 55 + i * 68
    s.box(230, y, 340, 50, [t], L if i % 2 == 0 else '#ffffff', A, size=17)
    if i < 5: s.ar(400, y + 50, 400, y + 66, A2)
s.ar(400, 445, 400, 473, A2)
s.dia(400, 520, 240, 90, ['Within', 'limits?'], '#fff7e6', A2, size=17)
s.box(20, 490, 170, 60, ['Adjust K factor', 're run'], '#ffffff', RED, size=17)
s.ar(280, 520, 192, 520, RED); s.t(236, 508, 'No', 17, RED, 'bold')
s.pl([(105, 490), (105, 352), (228, 352)], RED)
s.box(580, 490, 200, 60, ['As left record', 'and certificate'], A, A2, '#ffffff', size=17)
s.ar(520, 520, 578, 520, GREEN); s.t(549, 508, 'Yes', 17, GREEN, 'bold')
fig(slug, 'calibrate-flow-meters-gas-procedure-flowchart',
    'gas flow meter calibration procedure from as found to as left certificate',
    'Diagram by Instrumentation Blog of the gas calibration sequence: as found, conditioning, purge, five flow points, error check, adjust and re run, then certificate.',
    'General Step-by-Step Gas Flow Meter Calibration Procedure', s.svg())

s = S(560, 'Chart comparing five gas flow meter calibration methods by uncertainty, flow range and in situ use')
s.head('Choosing a Gas Calibration Method', A2)
s.t(135, 82, 'Method', 18, A2, 'bold'); s.t(370, 82, 'Best uncertainty, %', 18, A2, 'bold')
s.t(615, 82, 'Flow range', 18, A2, 'bold'); s.t(745, 82, 'In situ', 18, A2, 'bold')
X0, SC = 250, 500  # 0 to 0.5 % mapped to 250..500
for i in range(0, 5, 2): rect(s, 30, 100 + i * 70, 740, 70, L, L, 0)
for k in range(6):
    x = X0 + k * 0.1 * SC; s.ln(x, 98, x, 448, '#d1d5db', 1.5, '4 4'); s.t(x, 470, f'{k/10:g}', 17, GREY)
rows = [('Bell prover', 0.1, 0.1, '0.001 to 10 m³/h', 'No'), ('Sonic nozzle', 0.1, 0.3, '0.1 to 10,000 m³/h', 'No'),
        ('Piston prover', 0.1, 0.2, '0.1 to 2,000 m³/h', 'No'), ('Master meter', 0.2, 0.5, 'Wide, per master', 'Yes'),
        ('Gravimetric', 0.05, 0.2, '0.001 to 50 kg/h', 'No')]
for i, (m, lo, hi, fr, ins) in enumerate(rows):
    y = 100 + i * 70
    s.t(135, y + 42, m, 18, A2, 'bold')
    x1 = X0 + lo * SC; w = max((hi - lo) * SC, 10)
    rect(s, x1 - (5 if hi == lo else 0), y + 24, w, 22, A, A2, 1.5, 6)
    s.t(615, y + 42, fr, 17, '#1a2b4a')
    s.t(745, y + 42, ins, 18, GREEN if ins == 'Yes' else GREY, 'bold')
s.t(400, 505, 'Correction: 100 m³/h at 5 bar abs and 20 °C', 17, A2, 'bold')
s.t(400, 532, '= 100 × 4.9348 × 0.9318 = 459.8 Nm³/h', 17, A2, 'bold')
fig(slug, 'calibrate-flow-meters-gas-method-selection-chart',
    'how to calibrate flow meters with gases: bell prover, sonic nozzle, piston prover, master meter, gravimetric',
    'Diagram by Instrumentation Blog comparing five gas calibration methods by best uncertainty, flow range and in situ use, with the standard volume correction example.',
    'Which Gas Flow Meter Calibration Method Should You Use?', s.svg())

# ================= 4. Cause and effect matrix =================
slug = 'cause-and-effect-matrix'
A, A2, L = '#be123c', '#881337', '#fff1f2'

s = S(530, 'Storage tank with LT 101, PT 101, inlet valve XV 101, pump P 101 and push button wired to an ESD logic solver')
s.head('Tank Instruments and the ESD Logic Solver', A2)
rect(s, 170, 150, 200, 280, '#ffffff', A2, 3, 10); rect(s, 172, 240, 196, 188, '#bae6fd', '#bae6fd', 0)
# inlet with XV
s.ln(20, 180, 170, 180, A2, 5); hvalve(s, 100, 180, A2, 13)
s.ln(100, 167, 100, 150, A2, 2.5); rect(s, 80, 134, 40, 16, L, A2, 2, 3)
s.t(48, 128, 'XV 101', 17, A2, 'bold'); s.t(40, 210, 'Inlet', 17, GREY)
# outlet pump
s.ln(370, 400, 414, 400, A2, 5); circ(s, 440, 400, 26, L, A2, 2.5); s.t(440, 406, 'P', 18, A2, 'bold')
s.pl([(440, 426), (440, 480), (500, 480)], A2, 4, False); s.ar(500, 480, 545, 480, A2, 2.5); s.t(478, 425, 'P 101', 17, A2, 'bold', 'start')
# transmitters
circ(s, 270, 105, 26, '#ffffff', BLUE, 2.5); s.t(270, 111, 'PT', 17, BLUE, 'bold'); s.ln(270, 131, 270, 150, BLUE, 2.5)
s.t(200, 100, 'PT 101', 17, BLUE, 'bold', 'end')
circ(s, 400, 240, 26, '#ffffff', BLUE, 2.5); s.t(400, 246, 'LT', 17, BLUE, 'bold'); s.ln(370, 240, 374, 240, BLUE, 2.5)
s.t(400, 290, 'LT 101', 17, BLUE, 'bold')
# logic solver
s.box(560, 90, 210, 200, ['ESD logic', 'solver', 'runs the C and E', 'matrix'], L, A, size=17)
s.ar(296, 110, 558, 110, BLUE, 2.5, '7 5'); s.ar(426, 240, 558, 240, BLUE, 2.5, '7 5')
s.box(600, 330, 170, 56, ['ESD push button'], '#ffffff', BLUE, size=17)
s.ar(685, 330, 685, 292, BLUE, 2.5, '7 5')
# trip commands
s.pl([(600, 90), (600, 62), (100, 62), (100, 132)], RED, 2.5)
s.pl([(580, 290), (580, 360), (440, 360), (440, 372)], RED, 2.5)
s.box(600, 420, 170, 56, ['Alarm horn'], '#ffffff', RED, size=17)
s.pl([(770, 250), (788, 250), (788, 448), (772, 448)], RED, 2.5)
s.t(30, 470, 'Dashed: transmitter signals', 17, BLUE, 'normal', 'start')
s.t(30, 500, 'Solid red: trip commands', 17, RED, 'normal', 'start')
fig(slug, 'cause-and-effect-matrix-tank-esd-logic-diagram',
    'storage tank transmitters, inlet valve and pump wired to an ESD logic solver',
    'Diagram by Instrumentation Blog of the storage tank example: LT 101, PT 101 and a push button feed the ESD logic solver that closes XV 101 and stops P 101.',
    'What is a Cause and Effect Matrix?', s.svg())

s = S(600, 'Flowchart of building a cause and effect matrix from causes and effects to tested, signed matrix')
s.head('How a Cause and Effect Matrix Gets Built', A2)
bx = [['1. Identify causes', 'alarms and trips from the P&IDs'], ['2. Identify effects', 'valve closures, pump stops, alarms'],
      ['3. Mark intersections', 'X direct, T delay, P permissive'], ['4. Review with operations', 'not only design engineers']]
for i, ln in enumerate(bx):
    y = 58 + i * 82
    s.box(220, y, 360, 62, ln, L if i % 2 == 0 else '#ffffff', A, size=17)
    if i < 3: s.ar(400, y + 62, 400, y + 80, A2)
s.ar(400, 366, 400, 383, A2)
s.dia(400, 440, 300, 110, ['Every intersection', 'passes FAT, SAT?'], '#fff7e6', A2, size=17)
s.box(20, 410, 160, 60, ['Correct the', 'matrix'], '#ffffff', RED, size=17)
s.ar(250, 440, 182, 440, RED); s.t(216, 428, 'No', 17, RED, 'bold')
s.pl([(100, 410), (100, 251), (218, 251)], RED)
s.ar(400, 495, 400, 518, GREEN); s.t(420, 512, 'Yes', 17, GREEN, 'bold', 'start')
s.box(220, 520, 360, 66, ['Issue signed matrix', 're verify every 3 years'], A, A2, '#ffffff', size=17)
fig(slug, 'cause-and-effect-matrix-build-and-test-flowchart',
    'cause and effect matrix build steps from causes and effects to review, testing and sign off',
    'Diagram by Instrumentation Blog of building a C and E matrix: list causes and effects, mark X, T or P, review with operations and test every intersection.',
    'How a Cause and Effect Matrix Gets Built', s.svg())

s = S(540, 'Cause and effect matrix grid for the storage tank example with X marks and legend')
s.head('C and E Matrix for the Storage Tank', A2)
cols = [['Close', 'XV 101'], ['Stop', 'P 101'], ['Sound', 'alarm']]
s.box(40, 64, 290, 80, ['Cause'], A2, A2, '#ffffff', size=18)
for j, c in enumerate(cols): s.box(330 + j * 140, 64, 140, 80, c, A, A2, '#ffffff', size=17)
rows = [('LT 101 high high level', 'X.X'), ('LT 101 low low level', '.XX'), ('PT 101 high high pressure', 'XXX'), ('Manual ESD push button', 'XXX')]
for i, (c, m) in enumerate(rows):
    y = 144 + i * 62; f = L if i % 2 == 0 else '#ffffff'
    rect(s, 40, y, 290, 62, f, A2, 1.5); s.t(52, y + 37, c, 17, '#1a2b4a', 'normal', 'start')
    for j in range(3):
        rect(s, 330 + j * 140, y, 140, 62, f, A2, 1.5)
        if m[j] == 'X': s.t(400 + j * 140, y + 41, 'X', 26, A, 'bold')
leg = [('X', 'direct, at once'), ('T', 'after a delay'), ('P', 'permissive only')]
for k, (a, b) in enumerate(leg):
    x = 40 + k * 245
    circ(s, x + 24, 445, 22, A, A2, 2); s.t(x + 24, 453, a, 20, '#ffffff', 'bold'); s.t(x + 56, 451, b, 17, '#1a2b4a', 'normal', 'start')
s.t(400, 510, 'High high level closes the inlet; the pump keeps draining', 17, GREY)
fig(slug, 'cause-and-effect-matrix-storage-tank-example-infographic',
    'cause and effect matrix example grid for a storage tank with X, T and P legend',
    'Diagram by Instrumentation Blog of the tank C and E matrix: high high level closes XV 101, low low level stops P 101, high pressure and ESD trip all.',
    'Worked Example: A Simple Storage Tank', s.svg())

# ================= 5. ATEX vs IECEx =================
slug = 'difference-between-atex-and-iecex'
A, A2, L = '#15803d', '#14532d', '#f0fdf4'

s = S(580, 'Chart mapping hazardous zones to ATEX equipment categories and IEC equipment protection levels for gas and dust')
s.head('Zones, ATEX Categories and EPLs', A2)
s.box(80, 56, 180, 64, ['Zone', 'area class'], A2, A2, '#ffffff', size=17)
s.box(310, 56, 180, 64, ['Category', 'ATEX only'], A, A2, '#ffffff', size=17)
s.box(540, 56, 180, 64, ['EPL', 'ATEX and IECEx'], '#0e7490', '#164e63', '#ffffff', size=17)
data = [('Gas and vapour', [('Zone 0', '1G', 'Ga very high'), ('Zone 1', '2G', 'Gb high'), ('Zone 2', '3G', 'Gc enhanced')]),
        ('Dust', [('Zone 20', '1D', 'Da very high'), ('Zone 21', '2D', 'Db high'), ('Zone 22', '3D', 'Dc enhanced')])]
y = 150
for sec, rr in data:
    s.t(40, y, sec, 18, A2, 'bold', 'start'); y += 14
    for z, c, e in rr:
        s.box(80, y, 180, 46, [z], L, A, size=17); s.box(310, y, 180, 46, [c], '#ffffff', A, size=18)
        s.box(540, y, 180, 46, [e], '#ecfeff', '#0e7490', size=17)
        s.ar(260, y + 23, 308, y + 23, GREY, 2); s.ar(490, y + 23, 538, y + 23, GREY, 2)
        y += 58
    y += 30
fig(slug, 'difference-between-atex-and-iecex-zone-category-epl-chart',
    'difference between ATEX and IECEx levels: zones mapped to categories and EPLs',
    'Diagram by Instrumentation Blog mapping gas zones 0, 1, 2 and dust zones 20, 21, 22 to ATEX categories and the shared IEC equipment protection levels.',
    'ATEX vs IECEx: Understanding Certification Levels', s.svg())

s = S(600, 'Flowchart choosing ATEX or IECEx certification route by market and ATEX equipment category')
s.head('Which Certification Route Applies?', A2)
s.box(230, 55, 340, 58, ['Equipment for explosive', 'atmospheres'], L, A, size=17)
s.ar(400, 113, 400, 133)
s.dia(400, 185, 240, 100, ['Sold in EU', 'or EFTA?'], '#fff7e6', A2, size=17)
s.box(570, 147, 210, 76, ['IECEx scheme', 'Certificate of', 'Conformity'], '#ecfeff', '#0e7490', size=17)
s.ar(520, 185, 568, 185, RED); s.t(544, 173, 'No', 17, RED, 'bold')
s.ar(400, 235, 400, 268, GREEN); s.t(420, 258, 'Yes', 17, GREEN, 'bold', 'start')
s.box(230, 270, 340, 60, ['ATEX applies', 'CE mark and Ex symbol'], '#ffffff', A, size=17)
s.ar(400, 330, 400, 358)
s.dia(400, 410, 240, 100, ['Category 3', 'equipment?'], '#fff7e6', A2, size=17)
s.box(20, 375, 220, 70, ['Manufacturer', 'self declaration'], L, A, size=17)
s.box(560, 375, 220, 70, ['Notified Body', 'assessment'], L, A, size=17)
s.ar(280, 410, 242, 410, GREEN); s.t(261, 398, 'Yes', 17, GREEN, 'bold')
s.ar(520, 410, 558, 410, RED); s.t(539, 398, 'No', 17, RED, 'bold')
s.box(60, 500, 680, 70, ['Both use the same IEC 60079 standards', 'many products carry ATEX and IECEx'], A, A2, '#ffffff', size=17)
fig(slug, 'difference-between-atex-and-iecex-certification-route-flowchart',
    'ATEX or IECEx certification route flowchart by market and equipment category',
    'Diagram by Instrumentation Blog of choosing a route: ATEX with CE marking for EU and EFTA sales, Notified Body or self declaration, and IECEx worldwide.',
    'What is the difference between ATEX and IECEx certification?', s.svg())

s = S(560, 'Side by side comparison of ATEX and IECEx legal status, region, proof, levels and assessment')
s.head('ATEX vs IECEx at a Glance', A2)
s.box(210, 60, 280, 52, ['ATEX'], A, A2, '#ffffff', size=20)
s.box(490, 60, 280, 52, ['IECEx'], '#0e7490', '#164e63', '#ffffff', size=20)
rows = [('Legal status', ['Mandatory EU law'], ['Voluntary scheme']), ('Region', ['EU and 4 EFTA', 'countries'], ['Worldwide']),
        ('Proof', ['CE mark and', 'Ex symbol'], ['Certificate of', 'Conformity']), ('Levels', ['Categories', 'plus EPL'], ['EPL only']),
        ('Assessment', ['Notified Body, or self', 'declaration for Cat 3'], ['IECEx approved', 'test labs'])]
for i, (lab, a, b) in enumerate(rows):
    y = 112 + i * 66; f = L if i % 2 == 0 else '#ffffff'
    s.box(30, y, 180, 66, [lab], f, A2, size=17, r=0)
    s.box(210, y, 280, 66, a, f, A2, size=17, bold_first=False, r=0)
    s.box(490, y, 280, 66, b, f, A2, size=17, bold_first=False, r=0)
s.box(60, 465, 680, 70, ['Shared: IEC 60079 standards, zones,', 'EPLs and Ex d, Ex e, Ex i protection'], '#fef9c3', '#a16207', size=17)
fig(slug, 'difference-between-atex-and-iecex-comparison-infographic',
    'ATEX vs IECEx comparison of legal status, region, marking, levels and assessment',
    'Diagram by Instrumentation Blog comparing ATEX and IECEx: EU law versus voluntary global scheme, CE marking versus certificate, with the same IEC 60079 technical basis.',
    'ATEX vs IECEx: Technical Similarities', s.svg())

# ================= 6. Earth conductor size =================
slug = 'earth-conductor-size-calculation'
A, A2, L = '#c2410c', '#7c2d12', '#fff7ed'

s = S(520, 'Earthing layout with supply, distribution board, CPC to equipment, main earthing terminal, bonding and earth electrode')
s.head('Protective Conductors in an Installation', A2)
circ(s, 70, 160, 34, '#ffffff', A2, 2.5); circ(s, 110, 160, 34, '#ffffff', A2, 2.5); s.t(90, 225, 'Supply', 17, A2, 'bold')
rect(s, 230, 90, 200, 170, L, A2, 2.5, 8); s.t(330, 118, 'Distribution', 17, A2, 'bold'); s.t(330, 140, 'board', 17, A2, 'bold')
s.box(275, 165, 110, 50, ['MCB'], '#ffffff', A2, size=17)
s.ln(144, 190, 275, 190, RED, 3); s.t(200, 180, 'Phase', 17, RED, 'bold')
s.ln(385, 190, 560, 190, RED, 3)
rect(s, 560, 110, 200, 130, '#ffffff', A2, 2, 10); s.t(660, 145, 'Equipment', 17, '#1a2b4a', 'bold'); s.t(660, 168, 'metal casing', 17, '#1a2b4a')
s.raw(f'<polyline points="600,228 610,204 622,222 634,198" fill="none" stroke="{RED}" stroke-width="3"/>'); s.t(645, 222, 'Fault', 17, RED, 'bold', 'start')
rect(s, 250, 320, 180, 28, A2, A2, 2, 4); s.t(340, 340, 'MET', 17, '#ffffff', 'bold')
s.pl([(700, 240), (700, 334), (432, 334)], GREEN, 4); s.t(545, 324, 'CPC', 18, GREEN, 'bold')
s.t(650, 370, 'Fault current returns', 17, RED, 'normal'); s.t(650, 394, 'on the CPC', 17, RED, 'normal')
s.pl([(90, 194), (90, 290), (300, 290), (300, 318)], A2, 2.5, False); s.t(195, 280, 'Supply earth', 17, A2, 'normal')
s.pl([(250, 340), (115, 340), (115, 398)], GREEN, 3, False); s.t(180, 365, 'MPBC', 17, GREEN, 'bold')
s.box(20, 400, 190, 60, ['Water and', 'gas pipes'], '#ffffff', A2, size=17)
s.ln(340, 348, 340, 440, GREEN, 3); ground(s, 340, 440, A2)
s.t(355, 400, 'Earthing conductor', 17, GREEN, 'bold', 'start'); s.t(370, 452, 'Earth electrode', 17, A2, 'normal', 'start')
fig(slug, 'earth-conductor-size-protective-conductor-types-diagram',
    'earth conductor size context: CPC, bonding conductor and earthing conductor from the MET',
    'Diagram by Instrumentation Blog of an installation where fault current returns on the CPC to the MET, with bonding to pipes and an earthing conductor to the electrode.',
    'Types of Earth Conductors and When Each Applies', s.svg())

s = S(610, 'Flowchart of the table method and adiabatic method for sizing an earth conductor')
s.head('Two Ways to Size the Earth Conductor', A2)
s.box(190, 55, 420, 56, ['Phase size S, fault level, device'], L, A, size=17)
s.pl([(400, 111), (400, 130), (205, 130), (205, 148)]); s.pl([(400, 130), (595, 130), (595, 148)])
s.box(40, 150, 330, 54, ['Method 1: table'], A, A2, '#ffffff', size=18)
s.box(430, 150, 330, 54, ['Method 2: adiabatic'], A, A2, '#ffffff', size=18)
s.ar(205, 204, 205, 223); s.ar(595, 204, 595, 223)
s.box(40, 225, 330, 206, ['Table 54.2 bands', 'S up to 16 mm²: CPC = S', 'S above 16 up to 35: 16 mm²', 'S above 35: CPC = S ÷ 2', 'same material as phase'], '#ffffff', A, size=17)
rb = [['Fault current I', 'at the end of the circuit'], ['Clearance time t', 'from the device curve'], ['Choose k', 'material and insulation'], ['S = √(I² × t) ÷ k', 'round up to standard size']]
for i, ln in enumerate(rb):
    y = 225 + i * 75
    s.box(430, y, 330, 56, ln, '#ffffff' if i % 2 == 0 else L, A, size=17)
    if i < 3: s.ar(595, y + 56, 595, y + 73)
s.pl([(205, 431), (205, 558), (248, 558)]); s.pl([(595, 506), (595, 558), (552, 558)])
s.box(250, 530, 300, 56, ['Record both results'], A2, A2, '#ffffff', size=18)
fig(slug, 'earth-conductor-size-table-and-adiabatic-method-flowchart',
    'earth conductor size flowchart comparing IEC 60364 table method and adiabatic equation method',
    'Diagram by Instrumentation Blog of the two sizing routes: the IEC 60364 table bands from phase size, and the adiabatic equation from fault current, time and k.',
    'Two Methods to Calculate Earth Conductor Size', s.svg())

s = S(520, 'Adiabatic equation card with two worked examples giving 4 mm² and 35 mm² earth conductors')
s.head('Adiabatic Equation: Two Worked Examples', A2)
s.box(150, 55, 500, 74, ['S = √(I² × t) ÷ k', 'S in mm², I in A, t in s'], A, A2, '#ffffff', size=19)
s.box(40, 155, 345, 255, ['Example 1: 63 A MCB', 'I = 1500 A, t = 0.1 s', 'k = 143, copper, PVC', '√225,000 = 474.3', '474.3 ÷ 143 = 3.32 mm²', 'Select 4 mm²'], L, A, size=17)
s.box(415, 155, 345, 255, ['Example 2: 400 A MCCB', 'I = 10,000 A, t = 0.2 s', 'k = 143, copper, PVC', '√20,000,000 = 4472.1', '4472.1 ÷ 143 = 31.27 mm²', 'Select 35 mm²'], '#ffffff', A, size=17)
s.box(60, 435, 680, 56, ['Always round up to the next standard size'], '#fef9c3', '#a16207', size=18)
fig(slug, 'earth-conductor-size-adiabatic-equation-examples-infographic',
    'adiabatic equation worked examples for 1500 A and 10,000 A faults',
    'Diagram by Instrumentation Blog of the adiabatic equation with the 63 A MCB example giving 4 mm² and the 400 A MCCB example giving 35 mm².',
    'Two Worked Examples for Earth Conductor Size Calculation', s.svg())

# ================= 7. Floating vs grounded voltage =================
slug = 'floating-vs-grounded-voltage'
A, A2, L = '#4338ca', '#312e81', '#eef2ff'

s = S(500, 'Grounded 24 V DC supply with negative tied to earth beside a floating supply coupled to earth by stray capacitance')
s.head('Grounded vs Floating 24 V DC Supply', A2)
for px, title in ((30, 'Grounded'), (420, 'Floating')):
    rect(s, px, 60, 350, 420, L if px == 30 else '#ffffff', A2, 2, 10)
    s.t(px + 175, 92, title, 20, A2, 'bold')
    s.box(px + 90, 120, 170, 110, ['24 V DC', 'supply'], '#ffffff', A2, size=18)
    s.ln(px + 130, 230, px + 130, 290, RED, 3); s.t(px + 112, 272, '+', 20, RED, 'bold')
    s.ln(px + 220, 230, px + 220, 290, BLUE, 3); s.t(px + 240, 272, '−', 20, BLUE, 'bold')
    dot(s, px + 130, 290, RED, 6); dot(s, px + 220, 290, BLUE, 6)
# grounded earth link
s.ln(250, 290, 250, 320, BLUE, 3); ground(s, 250, 320, A2)
s.t(205, 395, '+ terminal at +24 V', 17, '#1a2b4a'); s.t(205, 420, '− terminal fixed at 0 V', 17, '#1a2b4a')
s.t(205, 450, 'Fault current trips breaker', 17, GREEN, 'bold')
# floating stray capacitance
s.ln(640, 290, 640, 310, GREY, 2, '4 4'); s.ln(625, 310, 655, 310, GREY, 3); s.ln(625, 320, 655, 320, GREY, 3)
s.ln(640, 320, 640, 336, GREY, 2, '4 4'); ground(s, 640, 336, GREY)
s.t(672, 312, 'Stray', 17, GREY, 'normal', 'start'); s.t(672, 334, 'coupling', 17, GREY, 'normal', 'start')
s.t(595, 395, 'Neither terminal tied to earth', 17, '#1a2b4a'); s.t(595, 420, '24 V between terminals fixed', 17, '#1a2b4a')
s.t(595, 450, 'Both can drift vs earth', 17, RED, 'bold')
fig(slug, 'floating-vs-grounded-voltage-24v-supply-diagram',
    'floating vs grounded voltage shown with two 24 V DC supplies and earth reference',
    'Diagram by Instrumentation Blog of a grounded 24 V supply with its negative at earth, and a floating supply whose terminals drift together through stray coupling.',
    'What Makes a Circuit "Floating"', s.svg())

s = S(550, 'Flowchart for telling a ghost voltage from a real voltage by loading the conductor')
s.head('Ghost Voltage or Real Voltage?', A2)
s.box(200, 55, 400, 60, ['Odd reading on a dead', 'or floating conductor'], L, A, size=17)
s.ar(400, 115, 400, 143)
s.box(200, 145, 400, 60, ['High impedance DMM', 'barely loads the circuit'], '#ffffff', A, size=17)
s.ar(400, 205, 400, 233)
s.box(200, 235, 400, 60, ['Load it briefly', 'solenoid tester or resistor'], L, A, size=17)
s.ar(400, 295, 400, 323)
s.dia(400, 380, 260, 110, ['Voltage holds', 'under load?'], '#fff7e6', A2, size=17)
s.pl([(270, 380), (145, 380), (145, 448)], RED); s.t(205, 368, 'Yes', 17, RED, 'bold')
s.pl([(530, 380), (655, 380), (655, 448)], GREEN); s.t(595, 368, 'No', 17, GREEN, 'bold')
s.box(20, 450, 250, 70, ['Real source', 'treat as live'], '#fee2e2', RED, size=17)
s.box(530, 450, 250, 70, ['Ghost voltage', 'from coupling, collapses'], '#dcfce7', GREEN, size=17)
fig(slug, 'floating-vs-grounded-voltage-ghost-voltage-check-flowchart',
    'ghost voltage check flowchart for a floating conductor using a load tester',
    'Diagram by Instrumentation Blog of checking a suspicious reading: load the conductor briefly; a real source holds its voltage while a ghost voltage collapses.',
    'Measuring a Floating Circuit Without Being Fooled by It', s.svg())

s = S(440, 'Comparison card of grounded and floating power supplies by reference, fault path, ground loops and uses')
s.head('Choosing a Grounded or Floating Supply', A2)
s.box(40, 65, 345, 230, ['Grounded supply', 'Reference fixed at earth', 'Low impedance fault path', 'Breaker or fuse clears faults', 'Ground loops can form', 'Use: automation, robotics,', 'compact panels'], L, A, size=17)
s.box(415, 65, 345, 230, ['Floating supply', 'Not tied to earth, can drift', 'No defined fault path', 'Immune to ground loop noise', 'Needs its own protection', 'Use: test equipment, audio,', 'isolated medical circuits'], '#ffffff', A, size=17)
s.box(60, 325, 680, 80, ['Pick by the bigger risk:', 'a fault with no path, or ground loop noise'], '#fef9c3', '#a16207', size=18)
fig(slug, 'floating-vs-grounded-voltage-supply-comparison-infographic',
    'grounded and floating power supply comparison of fault path, ground loops and uses',
    'Diagram by Instrumentation Blog comparing grounded and floating supplies: fixed earth reference and fault clearing versus ground loop immunity that needs its own protection.',
    'Choosing Between a Grounded and a Floating Power Supply', s.svg())

# ================= 8. Flow nozzle =================
slug = 'flow-nozzle-working-principle'
A, A2, L = '#0e7490', '#164e63', '#ecfeff'

s = S(480, 'Flow nozzle in a pipe with ISO 5167 pressure taps at 1D upstream and 0.5D downstream to a DP transmitter')
s.head('Flow Nozzle Tapping Points, ISO 5167', A2)
rect(s, 40, 150, 720, 140, L, L, 0)
s.ln(40, 150, 760, 150, A2, 5); s.ln(40, 290, 760, 290, A2, 5)
s.raw(f'<path d="M380 150 Q395 200 460 200 L520 200 L520 190 L470 190 Q420 188 395 150 Z" fill="{A}" stroke="{A2}" stroke-width="2"/>')
s.raw(f'<path d="M380 290 Q395 240 460 240 L520 240 L520 250 L470 250 Q420 252 395 290 Z" fill="{A}" stroke="{A2}" stroke-width="2"/>')
s.ar(60, 220, 140, 220, A2, 4); s.t(100, 205, 'Flow', 18, A2, 'bold')
s.ar(530, 220, 620, 220, RED, 4)
dim(s, 175, 156, 175, 284, GREY); s.t(195, 226, 'D', 18, GREY, 'bold')
dim(s, 240, 115, 380, 115, GREY); s.t(310, 105, '1D', 18, A2, 'bold')
dim(s, 380, 115, 450, 115, GREY); s.t(415, 105, '0.5D', 18, A2, 'bold')
s.ln(240, 122, 240, 148, GREY, 1.5, '4 3'); s.ln(380, 122, 380, 148, GREY, 1.5, '4 3'); s.ln(450, 122, 450, 148, GREY, 1.5, '4 3')
s.t(620, 330, 'Throat: high velocity', 17, A2, 'bold'); s.t(620, 354, 'and low pressure', 17, A2, 'bold')
s.t(380, 320, 'Inlet face', 17, GREY)
s.pl([(240, 292), (240, 415), (278, 415)], A2, 2.5)
s.pl([(450, 292), (450, 378)], A2, 2.5)
s.box(280, 380, 240, 70, ['DP transmitter', 'measures ΔP'], '#ffffff', A2, size=17)
s.t(255, 405, 'H', 18, RED, 'bold'); s.t(468, 372, 'L', 18, BLUE, 'bold')
fig(slug, 'flow-nozzle-iso-5167-tapping-points-diagram',
    'flow nozzle cross section with 1D upstream and 0.5D downstream taps to a DP transmitter',
    'Diagram by Instrumentation Blog of a flow nozzle with its rounded inlet, the upstream tap 1D before the inlet face and the downstream tap at 0.5D.',
    'ISO 5167 Tapping Locations for Flow Nozzle', s.svg())

s = S(540, 'Flowchart of flow nozzle working principle from area reduction to differential pressure and flow rate')
s.head('How a Flow Nozzle Measures Flow', A2)
st = ['Fluid enters the nozzle', 'Flow area decreases', 'Velocity increases', 'Pressure drops', 'DP transmitter reads ΔP', 'Flow rate from ΔP']
for i, t in enumerate(st):
    y = 58 + i * 78
    s.box(60, y, 340, 56, [t], L if i % 2 == 0 else '#ffffff', A, size=18)
    if i < 5: s.ar(230, y + 56, 230, y + 76, A2)
s.box(450, 150, 320, 220, ['Bernoulli', 'Q is proportional', 'to √ΔP', '4 × ΔP gives 2 × flow', 'Taps: 1D upstream', 'and 0.5D downstream'], '#ffffff', A2, size=18)
fig(slug, 'flow-nozzle-working-principle-flowchart',
    'flow nozzle working principle steps from area reduction to differential pressure and flow',
    'Diagram by Instrumentation Blog of the flow nozzle principle: smaller area, higher velocity, lower pressure, measured ΔP, and flow proportional to the square root of ΔP.',
    'Working Principle of Flow Nozzle', s.svg())

s = S(540, 'Comparison of flow nozzle and orifice plate by inlet, turbulence, pressure loss and wear')
s.head('Flow Nozzle vs Orifice Plate', A2)
s.box(250, 60, 260, 52, ['Flow nozzle'], A, A2, '#ffffff', size=19)
s.box(510, 60, 260, 52, ['Orifice plate'], '#64748b', '#334155', '#ffffff', size=19)
rows = [('Inlet', 'Rounded, smooth', 'Sharp edge'), ('Turbulence', 'Lower', 'Higher'), ('Pressure loss', 'Lower, saves energy', 'Higher'),
        ('Wear', 'Resists erosion', 'More wear'), ('Service life', 'Longer at high velocity', 'Shorter')]
for i, (a, b, c) in enumerate(rows):
    y = 112 + i * 58; f = L if i % 2 == 0 else '#ffffff'
    s.box(30, y, 220, 58, [a], f, A2, size=17, r=0)
    s.box(250, y, 260, 58, [b], f, A2, size=17, bold_first=False, r=0)
    s.box(510, y, 260, 58, [c], f, A2, size=17, bold_first=False, r=0)
s.box(60, 425, 680, 80, ['Used for steam in power plants, boiler', 'feedwater and high pressure gas lines'], '#fef9c3', '#a16207', size=18)
fig(slug, 'flow-nozzle-vs-orifice-plate-comparison-infographic',
    'flow nozzle vs orifice plate comparison of inlet shape, pressure loss and wear',
    'Diagram by Instrumentation Blog comparing a flow nozzle and an orifice plate: rounded inlet, lower turbulence, lower pressure loss and longer life at high velocity.',
    'Key Advantage of Flow Nozzle Over Orifice Plate', s.svg())

# ================= 9. Flow totalizer =================
slug = 'flow-totalizer-working-principle'
A, A2, L = '#059669', '#064e3b', '#ecfdf5'

s = S(520, 'Block diagram of a flow totalizer from primary element and signal to scaling, accumulation and display')
s.head('Inside a Flow Totalizer', A2)
r1 = [['Primary element', 'senses flow'], ['Signal output', 'pulse or 4 to 20 mA'], ['Input stage', 'counts or samples']]
r2 = [['Display, outputs', 'rate, total, relays'], ['Accumulation', 'adds each increment'], ['Scaling', 'K factor or range']]
for i, ln in enumerate(r1):
    s.box(40 + i * 255, 80, 210, 90, ln, L, A, size=17)
    if i < 2: s.ar(250 + i * 255, 125, 293 + i * 255, 125, A2, 3)
for i, ln in enumerate(r2):
    s.box(40 + i * 255, 260, 210, 90, ln, '#ffffff' if i else A, A, '#ffffff' if i == 0 else '#1a2b4a', size=17)
    if i < 2: s.ar(293 + i * 255, 305, 252 + i * 255, 305, A2, 3)
s.ar(655, 170, 655, 258, A2, 3)
regs = ['Resettable total', 'Grand total', 'Batch total']
for i, t in enumerate(regs): s.box(40 + i * 255, 395, 210, 52, [t], '#fef9c3', '#a16207', size=17)
s.t(145, 380, 'Registers', 17, GREY)
s.t(400, 490, 'DP input: apply square root once before integrating', 17, A2, 'bold')
fig(slug, 'flow-totalizer-signal-chain-block-diagram',
    'flow totalizer block diagram from meter signal to K factor scaling, accumulation and display',
    'Diagram by Instrumentation Blog of how a flow totalizer turns meter pulses or 4 to 20 mA into a scaled, accumulated total with resettable and grand totals.',
    'How a Flow Totalizer Works', s.svg())

s = S(610, 'Batch control flowchart with preset, prewarn slow fill relay, valve close and overrun correction')
s.head('Batch Control With a Flow Totalizer', A2)
s.box(220, 55, 360, 54, ['Load preset volume'], L, A, size=18)
s.ar(400, 109, 400, 133)
s.box(220, 135, 360, 60, ['Start: batch total resets', 'valve opens'], '#ffffff', A, size=17)
s.ar(400, 195, 400, 223)
s.dia(400, 270, 260, 90, ['Prewarn', 'reached?'], '#fff7e6', A2, size=17)
s.pl([(530, 270), (610, 270), (610, 209), (404, 209)], GREY); s.t(620, 225, 'No: keep', 17, GREY, 'normal', 'start'); s.t(620, 247, 'counting', 17, GREY, 'normal', 'start')
s.ar(400, 315, 400, 338, GREEN); s.t(415, 333, 'Yes', 17, GREEN, 'bold', 'start')
s.box(220, 340, 360, 54, ['Relay 1: slow fill'], L, A, size=18)
s.ar(400, 394, 400, 418)
s.dia(400, 465, 260, 90, ['Preset', 'reached?'], '#fff7e6', A2, size=17)
s.pl([(530, 465), (610, 465), (610, 367), (582, 367)], GREY); s.t(620, 420, 'No', 17, GREY, 'normal', 'start')
s.ar(400, 510, 400, 533, GREEN); s.t(415, 528, 'Yes', 17, GREEN, 'bold', 'start')
s.box(220, 535, 300, 56, ['Relay 2 closes valve'], A, A2, '#ffffff', size=18)
s.ar(520, 563, 568, 563, A2)
s.box(570, 535, 210, 56, ['Learn overrun'], '#ffffff', A, size=17)
fig(slug, 'flow-totalizer-batch-control-flowchart',
    'flow totalizer batch control flowchart with preset, prewarn and overrun correction',
    'Diagram by Instrumentation Blog of a totalizer batch: load preset, reset and open, slow fill at prewarn, close at preset, then learn the valve overrun.',
    'Batch Control With a Flow Totalizer', s.svg())

s = S(530, 'K factor formula card with pulse input and 4 to 20 mA totalizer worked examples and rollover time')
s.head('Flow Totalizer Scaling: Worked Examples', A2)
s.box(40, 60, 345, 64, ['Total = pulse count ÷ K'], A, A2, '#ffffff', size=19)
s.box(415, 60, 345, 64, ['Rate = frequency ÷ K'], A, A2, '#ffffff', size=19)
s.box(40, 150, 345, 250, ['Pulse input', 'K = 50 pulses per litre', '1,250,000 pulses', '= 25,000 L = 25 m³', '400 Hz ÷ 50 = 8 L/s', '= 28.8 m³/h'], L, A, size=17)
s.box(415, 150, 345, 250, ['4 to 20 mA input', 'Range 0 to 50 m³/h', '12 mA: (12 − 4) ÷ 16 × 50', '= 25 m³/h', '2 hours adds 50 m³', '0.1 mA drift: 7.5 m³ a day'], '#ffffff', A, size=17)
s.box(40, 425, 720, 76, ['Rollover: a 6 digit display in litres at 28.8 m³/h', 'reaches 999,999 L in about 34.7 hours'], '#fef9c3', '#a16207', size=17)
fig(slug, 'flow-totalizer-k-factor-scaling-infographic',
    'flow totalizer K factor scaling examples for pulse input and 4 to 20 mA input',
    'Diagram by Instrumentation Blog of totalizer scaling: 1,250,000 pulses at K 50 gives 25 m³, 12 mA on a 50 m³/h range gives 25 m³/h.',
    'K Factor and Scaling Formula', s.svg())

# ================= 10. Instrument tag numbering =================
slug = 'instrument-tag-numbering-isa-5-1'
A, A2, L = '#a21caf', '#701a75', '#fdf4ff'

s = S(470, 'Flow loop 205 with FE, FT, FIC, FY and FV instruments sharing one loop number')
s.head('One Loop, One Number: Flow Loop 205', A2)
rect(s, 40, 320, 720, 24, '#bae6fd', A2, 2)
s.ar(60, 332, 120, 332, A2, 3)
s.ln(180, 310, 180, 354, A2, 6)
bub(s, 180, 230, 'FT', '205', A)
s.ln(165, 262, 165, 320, A2, 2); s.ln(195, 262, 195, 320, A2, 2)
s.t(180, 185, 'FT: flow transmitter', 17, A2, 'bold')
bub(s, 400, 110, 'FIC', '205', A, True)
s.t(400, 62, 'FIC: DCS PID controller', 17, A2, 'bold')
s.pl([(212, 230), (300, 230), (300, 110), (362, 110)], A, 2.5, True, '7 5')
bub(s, 680, 230, 'FY', '205', A)
s.pl([(438, 110), (680, 110), (680, 196)], A, 2.5, True, '7 5')
s.t(680, 290, 'FY: I/P converter', 17, A2, 'bold')
hvalve(s, 560, 332, A2, 14)
s.ln(560, 318, 560, 300, A2, 2.5); s.raw(f'<path d="M538 300 Q560 274 582 300 Z" fill="{L}" stroke="{A2}" stroke-width="2"/>')
s.pl([(648, 230), (560, 230), (560, 272)], A, 2.5, True)
s.t(180, 380, 'FE: orifice plate', 17, A2, 'bold'); s.t(560, 380, 'FV: control valve', 17, A2, 'bold')
s.t(400, 440, 'All five devices share loop number 205', 18, A, 'bold')
fig(slug, 'instrument-tag-numbering-flow-loop-205-diagram',
    'instrument tag numbering example: flow loop 205 with FE, FT, FIC, FY and FV',
    'Diagram by Instrumentation Blog of flow loop 205 where the orifice FE, transmitter FT, DCS controller FIC, converter FY and valve FV all share one loop number.',
    'Instrument Tag Number Meaning: Worked Examples', s.svg())

s = S(540, 'Flowchart of six steps for instrument tag numbering on a project from standard to frozen index')
s.head('Tag Numbering Procedure for a Project', A2)
st = [['1. Agree the standard', 'project philosophy based on ISA 5.1'], ['2. Define area codes', 'numeric prefix for each unit'],
      ['3. Choose the loop series', 'serial or parallel, digits per area'], ['4. Reserve spares', 'spare loop numbers in every area'],
      ['5. Tag on the P&ID', 'loop by loop, never by device type'], ['6. Freeze in the index', 'before datasheets and loop drawings']]
for i, ln in enumerate(st):
    y = 56 + i * 78
    s.box(120, y, 560, 58, ln, L if i % 2 == 0 else '#ffffff', A, size=17)
    if i < 5: s.ar(400, y + 58, 400, y + 76, A2)
fig(slug, 'instrument-tag-numbering-project-procedure-flowchart',
    'instrument tag numbering procedure for a project from ISA 5.1 philosophy to frozen index',
    'Diagram by Instrumentation Blog of the six project steps: agree the standard, area codes, loop series, spares, tag on the P&ID and freeze the index.',
    'Instrument Tag Numbering Procedure for a Project', s.svg())

s = S(540, 'Anatomy of the instrument tag 12 FIC 205A with area prefix, letters, loop number and suffix')
s.head('Reading a Tag: 12 FIC 205A', A2)
parts = [('12', 90, ['Area', 'prefix'], '#64748b'), ('F', 80, ['Flow', 'variable'], A), ('I', 80, ['Indicate', 'readout'], A),
         ('C', 80, ['Control', 'output'], A), ('205', 120, ['Loop', 'number'], '#0e7490'), ('A', 80, ['Suffix', 'twin unit'], '#64748b')]
x = 85
for txt, w, lab, c in parts:
    s.box(x, 70, w, 90, [txt], c, A2, '#ffffff', size=34)
    s.t(x + w / 2, 195, lab[0], 18, c, 'bold'); s.t(x + w / 2, 219, lab[1], 17, GREY)
    x += w + 20
s.box(40, 260, 720, 80, ['Loop planner: 240 loops + 25 % spare = 300', '3 digits hold 999, so 30 % used: 12 PT 001 to 12 PT 300'], L, A, size=17)
chips = [['PDT, not DPT'], ['DP cell on a tank is LT'], ['LSHH: level switch', 'high high']]
for i, ln in enumerate(chips): s.box(40 + i * 245, 380, 230, 90, ln, '#ffffff', A2, size=17)
s.t(400, 510, 'First letter follows the measured variable, not the hardware', 17, GREY)
fig(slug, 'instrument-tag-numbering-tag-anatomy-infographic',
    'instrument tag numbering anatomy of 12 FIC 205A with prefix, letters, loop and suffix',
    'Diagram by Instrumentation Blog breaking down tag 12 FIC 205A into area prefix, flow variable, indicate, control, loop number and suffix, with a loop planner example.',
    'How Does Instrument Tag Numbering Work?', s.svg())

if __name__ == '__main__': main()
