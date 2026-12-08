import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'
BLUE = '#2563eb'

def dot(s, x, y, c='#1a2b4a', r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def rect(s, x, y, w, h, fill='#ffffff', stroke='#1a2b4a', sw=2.5, rx=0, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def circ(s, x, y, r, fill='#ffffff', stroke='#1a2b4a', sw=2.5, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def poly(s, pts, fill, stroke, sw=2):
    s.raw(f'<polygon points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def ground(s, x, y, c='#1a2b4a'):
    s.ln(x - 18, y, x + 18, y, c, 3); s.ln(x - 11, y + 8, x + 11, y + 8, c, 3); s.ln(x - 4, y + 16, x + 4, y + 16, c, 3)
def hvalve(s, x, y, c='#1a2b4a', fill='#ffffff'):
    s.raw(f'<polygon points="{x-14},{y-11} {x-14},{y+11} {x},{y}" fill="{fill}" stroke="{c}" stroke-width="2.5"/>')
    s.raw(f'<polygon points="{x+14},{y-11} {x+14},{y+11} {x},{y}" fill="{fill}" stroke="{c}" stroke-width="2.5"/>')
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

# ================= 1. Parshall flume =================
slug = 'parshall-flume-open-channel-flow'
A, A2, L = '#0f766e', '#134e4a', '#ccfbf1'

s = S(560, 'Parshall flume diagram in top and side view with converging section, throat, diverging section, Ha point at two thirds and ultrasonic head sensor')
s.head('Parshall Flume Parts and Head Measuring Point', A2)
s.t(40, 80, 'Top view', 18, A2, 'bold', 'start')
top = [(40, 110), (180, 110), (400, 145), (480, 145), (640, 120), (760, 120)]
bot = [(40, 250), (180, 250), (400, 215), (480, 215), (640, 240), (760, 240)]
poly(s, top + bot[::-1], L, 'none', 0)
s.pl(top, A2, 4, False); s.pl(bot, A2, 4, False)
for x in (180, 400, 480, 640): s.ln(x, 112 if x == 180 else (147 if x in (400, 480) else 122), x, 248 if x == 180 else (213 if x in (400, 480) else 238), A2, 1.5, '6 5')
s.ar(60, 180, 150, 180, BLUE, 3); s.t(105, 166, 'Flow', 17, BLUE, 'bold')
dot(s, 253, 180, RED, 8); s.t(253, 210, 'Ha', 18, RED, 'bold')
dot(s, 470, 180, A, 7); s.t(450, 170, 'Hb', 18, A, 'bold')
s.ln(253, 92, 400, 92, RED, 2); s.ln(253, 84, 253, 100, RED, 2); s.ln(400, 84, 400, 100, RED, 2)
s.t(326, 78, 'Ha at 2/3 of converging length', 17, RED, 'bold')
for x, lab in ((110, 'Approach'), (290, 'Converging'), (440, 'Throat'), (560, 'Diverging'), (700, 'Outlet')):
    s.t(x, 285, lab, 17, A2, 'bold')
s.t(40, 330, 'Side view', 18, A2, 'bold', 'start')
surf = [(40, 400), (253, 405), (400, 420), (440, 450), (480, 470), (560, 468), (640, 465), (760, 465)]
floor = [(40, 470), (400, 470), (480, 510), (640, 490), (760, 490)]
poly(s, surf + floor[::-1], '#bfdbfe', 'none', 0)
s.pl(surf, BLUE, 2.5, False); s.pl(floor, A2, 4, False)
rect(s, 223, 335, 60, 26, A, A2, 2, 4)
s.t(300, 354, 'Ultrasonic level sensor', 17, A, 'bold', 'start')
s.ln(253, 361, 253, 402, A, 2, '5 4')
s.ln(205, 407, 205, 468, RED, 2.5); s.ln(197, 405, 213, 405, RED, 2.5); s.ln(197, 470, 213, 470, RED, 2.5)
s.t(190, 445, 'Ha', 18, RED, 'bold', 'end')
s.t(40, 497, 'Zero at converging floor', 17, A2, 'normal', 'start')
s.ln(470, 466, 470, 506, A, 2, '4 4')
s.t(560, 540, 'Hb point for submergence check', 17, A, 'bold')
fig(slug, 'parshall-flume-parts-head-point-diagram',
    'Parshall flume diagram showing converging section, throat, Ha head point and ultrasonic level sensor',
    'Diagram by Instrumentation Blog of a Parshall flume in top and side view, with the Ha head point at two thirds of the converging length and the Hb submergence point.',
    'Parts of the Flume and Head Point', s.svg())

s = S(560, 'Parshall flume installation flowchart with six steps from throat sizing to zero and flow verification')
s.head('How to Install a Parshall Flume in 6 Steps', A2)
steps = [['Choose the throat', 'Max flow gives a useful head, min flow head above 30 mm'],
         ['Prepare a straight approach', 'Approach length 10 to 20 times the throat width'],
         ['Level the converging floor', 'Level in both directions, centred in the channel'],
         ['Avoid submergence', 'Keep Hb ÷ Ha below the limit, add a drop if needed'],
         ['Mount the head sensor', 'Directly above the Ha point, square to the water'],
         ['Verify zero and flow', 'Check zero with a staff gauge, compare a known flow']]
for i, ln in enumerate(steps):
    y = 60 + i * 82
    s.box(130, y, 600, 60, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    num(s, 85, y + 30, i + 1, A, 20)
    if i < 5: s.ar(430, y + 60, 430, y + 80, A2)
fig(slug, 'parshall-flume-installation-steps-flowchart',
    'Parshall flume installation flowchart with six steps from throat sizing to verifying zero',
    'Diagram by Instrumentation Blog of the six Parshall flume installation steps: size the throat, straight approach, level floor, avoid submergence, mount the sensor and verify zero.',
    '6 Smart Steps to Install a Parshall Flume', s.svg())

s = S(560, 'Parshall flume flow calculation infographic with Q = C Ha^n worked examples for 1 ft and 6 inch throats and submergence limits')
s.head('Parshall Flume Flow Calculation: Q = C × Ha^n', A2)
rect(s, 40, 58, 720, 54, A2, A2, 2, 10)
s.t(400, 93, 'Free flow: Q = C × Ha^n   (Q in m³/s, Ha in m)', 22, '#ffffff', 'bold')
for x, title, ln in ((40, '1 ft (305 mm) throat', ['C = 0.690, n = 1.522', 'Ha = 0.30 m', '0.30^1.522 = 0.16004', 'Q = 0.690 × 0.16004']),
                     (410, '6 inch (152 mm) throat', ['C = 0.381, n = 1.580', 'Ha = 0.10 m', '0.10^1.580 = 0.02630', 'Q = 0.381 × 0.02630'])):
    rect(s, x, 130, 350, 225, L, A2, 2.5, 10)
    s.t(x + 175, 162, title, 20, A2, 'bold')
    for i, t in enumerate(ln): s.t(x + 175, 196 + i * 27, t, 17, A2)
q = ('0.1104 m³/s = 397.5 m³/h', '0.01002 m³/s = 36.1 m³/h')
s.t(215, 322, q[0], 19, RED, 'bold'); s.t(585, 322, q[1], 19, RED, 'bold')
s.t(400, 416, '1 ft example: Hb ÷ Ha = 0.15 ÷ 0.30 = 50.0 %, below 70 %: free flow', 17, A2, 'bold')
for i, (a, b) in enumerate((('1 to 3 inch', '50 %'), ('6 to 9 inch', '60 %'), ('1 to 8 ft', '70 %'), ('8 to 50 ft', '80 %'))):
    x = 40 + i * 183
    s.box(x, 440, 171, 70, [a, 'limit ' + b], '#ffffff', A, size=17)
s.t(400, 540, 'Above the limit the free flow equation over reads', 17, GREY)
fig(slug, 'parshall-flume-flow-formula-calculator-infographic',
    'Parshall flume open channel flow calculation with Q = C Ha^n examples and submergence limits',
    'Diagram by Instrumentation Blog of the Parshall flume free flow formula, where a 1 ft throat at 0.30 m head passes 0.1104 m³/s and a 6 inch throat at 0.10 m passes 0.01002 m³/s.',
    'The Parshall Flume Discharge Equation', s.svg())

# ================= 2. Float level switch =================
slug = 'float-level-switch-working-principle-and-applications'
A, A2, L = '#2563eb', '#1e3a8a', '#dbeafe'

s = S(570, 'Float level switch diagram with float and magnet ring on a stem with high and low reed switches, fill pump and pump controller')
s.head('Float Level Switch Working Principle', A2)
poly(s, [(142, 290), (438, 290), (438, 498), (142, 498)], '#bfdbfe', 'none', 0)
rect(s, 140, 90, 300, 410, 'none', A2, 4, 6)
s.t(380, 125, 'Tank', 18, A2, 'bold')
rect(s, 270, 64, 40, 26, A2, A2, 2, 3)
rect(s, 283, 90, 14, 380, '#ffffff', A2, 2)
rect(s, 284, 172, 12, 24, RED, RED, 1); rect(s, 284, 410, 12, 24, RED, RED, 1)
rect(s, 252, 276, 76, 30, '#fbbf24', A2, 2.5, 12)
s.ln(298, 184, 455, 184, GREY, 1.5); s.t(462, 190, 'HIGH level reed switch', 17, RED, 'bold', 'start')
s.ln(328, 291, 455, 291, GREY, 1.5); s.t(462, 297, 'Float with magnet ring', 17, A2, 'bold', 'start')
s.ln(298, 422, 455, 422, GREY, 1.5); s.t(462, 428, 'LOW level reed switch', 17, RED, 'bold', 'start')
s.t(462, 320, 'rises and falls with level', 17, GREY, 'normal', 'start')
circ(s, 70, 440, 28, L, A2, 3); s.t(70, 447, 'P', 20, A2, 'bold'); s.t(70, 492, 'Fill pump', 17, A2, 'bold')
s.pl([(70, 412), (70, 120), (172, 120)], A2, 3)
s.ar(440, 470, 500, 470, A2, 3); s.t(470, 458, 'Outlet', 17, A2, 'normal')
s.box(560, 450, 200, 60, ['Pump controller', 'alarm or pump'], '#ffffff', A2, size=17)
s.pl([(310, 77), (780, 77), (780, 480), (762, 480)], A, 2.5, True, '7 5')
s.t(545, 68, 'Switch contact signal', 17, A, 'bold')
s.pl([(560, 495), (520, 495), (520, 535), (20, 535), (20, 440), (40, 440)], A, 2.5, True, '7 5')
s.t(300, 560, 'Start or stop command', 17, A, 'bold')
fig(slug, 'float-level-switch-reed-switch-tank-diagram',
    'Float level switch working principle diagram with magnet float, high and low reed switches and pump',
    'Diagram by Instrumentation Blog of a vertical stem float level switch, where the magnet float operates high and low reed switches that signal the pump controller.',
    'How Does a Float Level Switch Work?', s.svg())

s = S(580, 'Float level switch operation flowchart: level rises, float reaches set point, magnet closes reed switch, alarm or pump stop')
s.head('Float Level Switch Operation Step by Step', A2)
s.box(150, 58, 360, 58, ['Tank filling', 'float at bottom, switch OFF'], L, A2, size=17)
s.ar(330, 116, 330, 138, A2)
s.box(150, 140, 360, 58, ['Level rises', 'float rises with the liquid'], '#ffffff', A2, size=17)
s.ar(330, 198, 330, 218, A2)
s.dia(330, 265, 300, 92, ['Float at set point?'], '#fff7e6', A2, 17)
s.pl([(480, 265), (600, 265), (600, 169), (510, 169)], A2, 2.5); s.t(540, 255, 'No', 17, A2, 'bold')
s.ar(330, 311, 330, 338, A2); s.t(342, 330, 'Yes', 17, A2, 'bold', 'start')
s.box(150, 340, 360, 58, ['Magnet near reed switch', 'contact turns ON'], L, A2, size=17)
s.ar(330, 398, 330, 418, A2)
s.box(150, 420, 360, 58, ['Alarm rings or pump stops', 'signal to control system'], '#ffffff', A2, size=17)
s.ar(330, 478, 330, 498, A2)
s.box(150, 500, 360, 58, ['Level drops, float falls', 'switch turns OFF again'], L, A2, size=17)
s.pl([(150, 529), (105, 529), (105, 87), (150, 87)], A, 2.5)
s.t(97, 310, 'Repeat', 17, A, 'bold', 'end')
s.box(560, 360, 210, 90, ['Buoyancy', 'float rides on the', 'liquid surface'], '#ffffff', A, size=17)
fig(slug, 'float-level-switch-operation-flowchart',
    'Float level switch flowchart where the float reaching its set point and closing the reed switch',
    'Diagram by Instrumentation Blog of the float level switch cycle: the float rises with the level, its magnet closes the reed switch, then an alarm sounds or the pump stops.',
    'Simple Example to Understand', s.svg())

s = S(590, 'Float type level switch types chart: side mounted, top mounted stem, cable suspended tilt and ball float with linkage')
s.head('Float Type Level Switch Types and Selection', A2)
cards = [('Side mounted float', ['Flange or thread on tank wall', 'Hinged float moves a magnet', 'past a reed switch', 'Use: high or low alarm']),
         ('Top mounted stem float', ['Mounted on the tank roof', 'Magnet float slides on a stem', 'with reed switches inside', 'Use: several set points']),
         ('Cable suspended tilt float', ['Hung on its cable from the top', 'Internal switch operates', 'when the float tilts', 'Use: sumps, pump start stop']),
         ('Ball float with linkage', ['Tank wall or chamber', 'Float arm moves a', 'microswitch or valve', 'Use: simple water tanks'])]
for i, (t, ln) in enumerate(cards):
    x = 40 + (i % 2) * 370; y = 60 + (i // 2) * 215
    rect(s, x, y, 350, 195, L if i in (0, 3) else '#ffffff', A2, 2.5, 10)
    rect(s, x, y, 350, 44, A2, A2, 2, 10); rect(s, x, y + 30, 350, 14, A2, A2, 0)
    s.t(x + 175, y + 29, t, 19, '#ffffff', 'bold')
    for j, tx in enumerate(ln): s.t(x + 175, y + 76 + j * 30, tx, 17, A2 if j < 3 else A, 'bold' if j == 3 else 'normal')
rect(s, 40, 500, 720, 72, '#ffffff', A, 2.5, 10)
s.t(400, 528, 'Check: lowest liquid density, pressure, temperature,', 17, A2, 'bold')
s.t(400, 555, 'float material, contact rating NO or NC, cleanliness', 17, A2, 'bold')
fig(slug, 'float-level-switch-types-selection-chart',
    'Float level switch types chart comparing side mounted, stem, tilt and ball float switches',
    'Diagram by Instrumentation Blog comparing four float type level switches by mounting and switching method, with the selection checks for density, rating, material and contact type.',
    'Float Type Level Switch Types and Selection Guide', s.svg())

# ================= 3. Hazardous area temperature sensors =================
slug = 'temperature-measurement-hazardous-area-sensors'
A, A2, L = '#c2410c', '#7c2d12', '#ffedd5'

s = S(560, 'Hazardous area temperature sensor diagram comparing an Ex ia intrinsically safe loop with IS barrier and an Ex d flameproof assembly with gland and conduit seal')
s.head('Ex ia Loop vs Ex d Assembly in a Hazardous Area', A2)
rect(s, 20, 50, 480, 400, '#fff7ed', 'none', 0)
s.ln(500, 50, 500, 450, A2, 2.5, '10 6')
s.t(260, 76, 'Hazardous area', 19, A, 'bold'); s.t(650, 76, 'Safe area', 19, GREEN, 'bold')
s.t(40, 112, 'Ex ia loop: Zone 0, 1 and 2', 18, A2, 'bold', 'start')
s.box(40, 128, 170, 56, ['TC or RTD', 'simple apparatus'], '#ffffff', A2, size=17)
s.ln(210, 156, 540, 156, BLUE, 5); s.t(360, 146, 'Blue IS cable, segregated', 17, BLUE, 'bold')
s.box(540, 128, 120, 56, ['IS barrier'], L, A2, size=17)
s.ln(660, 156, 680, 156, A2, 3)
s.box(680, 128, 100, 56, ['DCS'], '#ffffff', A2, size=17)
s.t(600, 208, 'associated apparatus', 17, A2, 'normal')
s.box(40, 222, 740, 60, ['Entity check: Uo ≤ Ui, Io ≤ Ii, Po ≤ Pi', 'Co ≥ Ccable + Ci and Lo ≥ Lcable + Li'], '#ffffff', BLUE, size=17)
s.t(40, 322, 'Ex d assembly: Zone 1 and 2 only', 18, A2, 'bold', 'start')
s.box(40, 340, 170, 56, ['Ex d head', 'flameproof'], L, A2, size=17)
s.ln(210, 368, 225, 368, A2, 4)
s.box(225, 340, 100, 56, ['Ex d', 'gland'], '#ffffff', A2, size=17)
s.ln(325, 368, 340, 368, A2, 4)
s.box(340, 340, 140, 56, ['Conduit seal', 'within 450 mm'], '#ffffff', A2, size=17)
s.ln(480, 368, 660, 368, GREY, 5); s.t(570, 358, 'Multicore', 17, GREY, 'bold')
s.box(660, 340, 120, 56, ['Transmitter'], '#ffffff', A2, size=17)
s.t(570, 420, 'No IS barrier', 17, GREY, 'normal')
s.t(400, 488, 'Ex d: do not open when energised, wait about 10 minutes', 17, A2, 'bold')
s.t(400, 518, 'Ex ia: head can be opened live under IS documentation', 17, BLUE, 'bold')
fig(slug, 'hazardous-area-temperature-sensor-ex-ia-ex-d-diagram',
    'Hazardous area temperature sensor diagram comparing Ex ia barrier loop with Ex d flameproof head',
    'Diagram by Instrumentation Blog of an Ex ia thermocouple loop with blue IS cable and barrier beside an Ex d flameproof head with certified gland and conduit seal.',
    'Ex d vs Ex ia for Temperature Sensors: Full Comparison', s.svg())

s = S(570, 'Flowchart for selecting Ex ia or Ex d temperature sensors by zone, live maintenance need, temperature class and gas group')
s.head('Ex d or Ex ia Temperature Sensor Selection Flowchart', A2)
s.box(120, 56, 360, 46, ['Temperature point in hazardous area'], L, A2, size=17)
s.ar(300, 102, 300, 124, A2)
s.dia(300, 170, 220, 90, ['Zone 0?'], '#fff7e6', A2, 18)
s.ar(410, 170, 478, 170, A2); s.t(444, 160, 'Yes', 17, A2, 'bold')
s.box(480, 142, 290, 56, ['Use Ex ia (Category 1G)', 'Ex d is not permitted'], L, A2, size=17)
s.ar(300, 215, 300, 248, A2); s.t(312, 238, 'No', 17, A2, 'bold', 'start')
s.dia(300, 300, 280, 100, ['Live maintenance', 'needed?'], '#fff7e6', A2, 17)
s.ar(440, 300, 478, 300, A2); s.t(459, 290, 'Yes', 17, A2, 'bold')
s.box(480, 272, 290, 56, ['Use Ex ia', 'open live in the zone'], L, A2, size=17)
s.ar(300, 350, 300, 388, A2); s.t(312, 376, 'No', 17, A2, 'bold', 'start')
s.box(150, 390, 300, 56, ['Ex d or Ex ia', 'Zone 1 and Zone 2'], '#ffffff', A2, size=17)
s.ar(300, 446, 300, 472, A2)
s.ar(625, 328, 625, 472, A2)
s.pl([(770, 170), (788, 170), (788, 502), (762, 502)], A2, 2.5)
s.box(120, 474, 640, 62, ['Then check T class and gas group', 'head surface below gas AIT, group IIA, IIB or IIC'], '#ffffff', A, size=17)
fig(slug, 'hazardous-area-ex-d-ex-ia-sensor-selection-flowchart',
    'Hazardous area flowchart choosing Ex ia or Ex d temperature sensors by zone and maintenance',
    'Diagram by Instrumentation Blog of the sensor selection logic: Zone 0 needs Ex ia, live maintenance favours Ex ia, Zone 1 and 2 allow Ex d, then T class and gas group.',
    'Zone Classification and What It Means for Sensor Selection', s.svg())

s = S(580, 'ATEX marking II 2 G Ex d IIB T4 Gb decoded for a hazardous area temperature sensor with T1 to T6 temperature class limits')
s.head('Reading the ATEX Marking on a Temperature Sensor', A2)
segs = ['II', '2 G', 'Ex d', 'IIB', 'T4', 'Gb']
for i, sg in enumerate(segs):
    x = 40 + i * 122
    rect(s, x, 58, 112, 56, A2 if i % 2 == 0 else A, A2, 2, 8); s.t(x + 56, 94, sg, 24, '#ffffff', 'bold')
rows = [('II', 'Group II: surface industry, not mines'),
        ('2 G', 'Category 2 gas: Zone 1 and Zone 2'),
        ('Ex d', 'Flameproof enclosure to IEC 60079 1'),
        ('IIB', 'Gas group IIB: not for IIC hydrogen or acetylene'),
        ('T4', 'Head surface never above 135 °C'),
        ('Gb', 'Protection level Gb: Zone 1 and Zone 2')]
for i, (c, t) in enumerate(rows):
    y = 134 + i * 48
    rect(s, 40, y, 720, 44, L if i % 2 == 0 else '#ffffff', A2, 1.5, 6)
    s.t(95, y + 29, c, 19, A, 'bold'); s.ln(150, y, 150, y + 44, A2, 1.5)
    s.t(165, y + 29, t, 17, A2, 'normal', 'start')
s.t(400, 450, 'Temperature class: maximum surface temperature', 18, A2, 'bold')
for i, (tc, v) in enumerate((('T1', '450 °C'), ('T2', '300 °C'), ('T3', '200 °C'), ('T4', '135 °C'), ('T5', '100 °C'), ('T6', '85 °C'))):
    x = 40 + i * 122
    s.box(x, 468, 112, 64, [tc, v], A if tc == 'T4' else '#ffffff', A2, '#ffffff' if tc == 'T4' else A2, size=17)
s.t(400, 562, 'Gas auto ignition temperature must be above the T class value', 17, GREY)
fig(slug, 'hazardous-area-atex-marking-temperature-class-infographic',
    'Hazardous area ATEX marking II 2 G Ex d IIB T4 Gb explained with T classes',
    'Diagram by Instrumentation Blog decoding the marking II 2 G Ex d IIB T4 Gb on a temperature sensor head, with the maximum surface temperature for classes T1 to T6.',
    'How to Read the ATEX Marking on a Temperature Sensor', s.svg())

# ================= 4. Pressure gauge calibration =================
slug = 'pressure-gauge-calibration-procedure'
A, A2, L = '#15803d', '#14532d', '#dcfce7'

s = S(530, 'Pressure gauge calibration setup with hand pump comparator, gauge under test and digital reference at the same height')
s.head('Pressure Gauge Calibration Setup on a Hand Pump', A2)
cx, cy, r = 290, 255, 88
circ(s, cx, cy, r + 8, '#e5e7eb', A2, 3); circ(s, cx, cy, r, '#ffffff', A2, 2)
for v in range(0, 11):
    th = math.radians(225 - 27 * v)
    r1 = r - 10 if v % 2 else r - 16
    s.ln(cx + r1 * math.cos(th), cy - r1 * math.sin(th), cx + (r - 3) * math.cos(th), cy - (r - 3) * math.sin(th), A2, 2)
    if v % 2 == 0: s.t(round(cx + 56 * math.cos(th), 1), round(cy - 56 * math.sin(th) + 6, 1), str(v), 17, A2, 'bold')
th = math.radians(225 - 27 * 6.04)
s.ln(cx, cy, cx + 74 * math.cos(th), cy - 74 * math.sin(th), RED, 3.5); dot(s, cx, cy, A2, 6)
s.t(cx, cy + 50, 'bar', 17, GREY)
s.t(cx, 142, 'Gauge under test', 18, A2, 'bold')
s.box(450, 195, 150, 110, ['Reference', '6.00 bar', 'digital module'], L, A2, size=17)
s.t(525, 180, '4 times more accurate', 17, A, 'bold')
s.ln(cx, cy + 96, cx, 380, A2, 6); s.ln(525, 305, 525, 380, A2, 6)
rect(s, 180, 380, 460, 50, '#e5e7eb', A2, 2.5, 8)
s.t(410, 412, 'Pneumatic hand pump comparator', 18, A2, 'bold')
s.ln(180, 405, 120, 405, A2, 6); rect(s, 70, 385, 50, 40, A, A2, 2, 6)
s.t(95, 455, 'Pump', 17, A2, 'bold')
s.ln(384, 255, 448, 255, GREY, 2, '4 6'); s.ln(602, 255, 645, 255, GREY, 2, '4 6')
s.t(650, 261, 'same height', 17, GREY, 'bold', 'start')
s.t(400, 475, 'Height gap: 0.5 m of water adds 1000 × 9.81 × 0.5 = 4905 Pa', 17, A2, 'bold')
s.t(400, 502, 'about 0.05 bar error on a hydraulic comparator', 17, A2)
fig(slug, 'pressure-gauge-calibration-hand-pump-comparator-diagram',
    'Pressure gauge calibration setup with hand pump comparator, gauge under test and digital reference',
    'Diagram by Instrumentation Blog of a pressure gauge calibration bench, where a hand pump feeds the gauge under test and a 4 times better digital reference at the same height.',
    'Reference Equipment for the Test Bench', s.svg())

s = S(560, 'Pressure gauge calibration procedure flowchart with nine steps and a pass or fail decision')
s.head('9 Step Pressure Gauge Calibration Procedure', A2)
st = [('1 Inspect', 'dial, pointer, threads'), ('2 Clean and isolate', 'no oil on oxygen kit'), ('3 Mount correctly', 'level with reference'),
      ('4 Leak test', 'steady at full scale'), ('5 Exercise', '2 or 3 full cycles'), ('6 Zero reading', 'untapped, then tapped'),
      ('7 Rising points', '0, 25, 50, 75, 100 %'), ('8 Falling points', '75, 50, 25, 0 %'), ('9 Record and decide', 'error and hysteresis')]
xs = [40, 290, 540]
for i, (a, b) in enumerate(st):
    row = i // 3; col = i % 3 if row != 1 else 2 - i % 3
    x, y = xs[col], 62 + row * 130
    s.box(x, y, 220, 66, [a, b], L if i % 2 == 0 else '#ffffff', A2, size=17)
for row in range(3):
    y = 62 + row * 130 + 33
    if row == 1: s.ar(540, y, 512, y, A2); s.ar(290, y, 262, y, A2)
    else: s.ar(260, y, 288, y, A2); s.ar(510, y, 538, y, A2)
s.ar(650, 128, 650, 190, A2); s.ar(150, 258, 150, 320, A2)
s.pl([(650, 388), (650, 420), (420, 420), (420, 446)], A2, 2.5)
s.dia(420, 488, 240, 80, ['Error within class?'], '#fff7e6', A2, 17)
s.ar(300, 488, 252, 488, A2); s.t(276, 478, 'Yes', 17, A2, 'bold')
s.box(40, 463, 210, 50, ['PASS: label it'], L, A, size=17)
s.ar(540, 488, 568, 488, A2); s.t(554, 478, 'No', 17, RED, 'bold')
s.box(570, 456, 210, 64, ['FAIL: adjust zero', 'and span, as left run'], '#fee2e2', RED, size=17)
fig(slug, 'pressure-gauge-calibration-9-steps-flowchart',
    'Pressure gauge calibration procedure flowchart with nine steps from inspection to pass or fail',
    'Diagram by Instrumentation Blog of the nine step pressure gauge calibration, with rising and falling points at 0 to 100 percent and a pass or fail check against the class.',
    '9 Steps of a Practical Pressure Gauge Calibration', s.svg())

s = S(580, 'Pressure gauge error and hysteresis worked example at 6.00 bar on a 0 to 10 bar class 1.0 gauge, with a failing 25 bar gauge')
s.head('Pressure Gauge Error and Hysteresis Example', A2)
s.box(40, 56, 720, 76, ['Error % = (Gauge reading minus Reference) ÷ Span × 100', 'Hysteresis % = |Falling minus Rising| ÷ Span × 100'], L, A2, size=18)
s.t(400, 168, '0 to 10 bar class 1.0 gauge at the 6.00 bar test point', 18, A2, 'bold')
def gx(v): return 100 + (v - 5.88) * 2500
rect(s, gx(5.90), 205, gx(6.10) - gx(5.90), 40, L, A, 1.5)
s.ln(80, 245, 720, 245, A2, 2.5)
for v in (5.90, 6.10): s.ln(gx(v), 204, gx(v), 252, RED, 3)
for v, lab in ((5.90, 'limit 5.90'), (6.00, '6.00'), (6.10, 'limit 6.10')):
    s.ln(gx(v), 245, gx(v), 255, A2, 2); s.t(gx(v), 276, lab, 17, RED if 'limit' in lab else A2, 'bold')
for v, lab, c in ((6.00, 'Ref 6.00', A2), (6.04, 'Rising 6.04', BLUE), (6.09, 'Falling 6.09', '#9333ea')):
    s.raw(f'<polygon points="{gx(v)-9},{215} {gx(v)+9},{215} {gx(v)},{235}" fill="{c}"/>')
    s.t(gx(v), 194, lab, 17, c, 'bold')
for i, (a, b, c) in enumerate((('Rising error', '0.04 ÷ 10 = 0.40 %', BLUE), ('Falling error', '0.09 ÷ 10 = 0.90 %', '#9333ea'), ('Hysteresis', '0.05 ÷ 10 = 0.50 %', A))):
    x = 40 + i * 245
    s.box(x, 300, 230, 70, [a, b], '#ffffff', c, size=17)
s.t(400, 404, 'Largest value 0.90 % is within the 1.00 % limit: PASS', 19, GREEN, 'bold')
rect(s, 40, 428, 720, 120, '#fee2e2', RED, 2.5, 10)
s.t(400, 458, 'Second example: 0 to 25 bar class 1.6 gauge at 20 bar', 18, RED, 'bold')
s.t(400, 488, 'Limit 0.016 × 25 = 0.40 bar; reads 20.50 rising, 20.60 falling', 17, A2)
s.t(400, 516, 'Errors 2.0 % and 2.4 % exceed 1.6 %: FAIL, adjust the span', 17, A2, 'bold')
fig(slug, 'pressure-gauge-calibration-error-hysteresis-infographic',
    'Pressure gauge calibration error and hysteresis example at 6 bar with pass and fail results',
    'Diagram by Instrumentation Blog of the error and hysteresis formulas, where a class 1.0 gauge reading 6.04 and 6.09 bar at 6.00 bar passes with a largest error of 0.90 percent.',
    'Pressure Gauge Calibration Error Formula', s.svg())

# ================= 5. Ferrite bead =================
slug = 'ferrite-bead-emi-filter'
A, A2, L = '#7c3aed', '#4c1d95', '#ede9fe'

s = S(500, 'Ferrite bead power supply filter circuit with 1 uH bead and 10 uF capacitor resonating near 50.3 kHz and 0.05 V DC drop')
s.head('Ferrite Bead Power Supply Filter Circuit', A2)
rect(s, 280, 112, 270, 245, '#faf5ff', A, 2, 12, '8 6')
s.t(415, 104, 'LC tank can peak near 50 kHz', 17, A, 'bold')
s.box(30, 150, 170, 60, ['Noisy supply', 'switching rail'], '#ffffff', A2, size=17)
s.ln(200, 180, 300, 180, A2, 3)
rect(s, 300, 166, 100, 28, A2, A2, 2, 6)
s.t(350, 152, 'Ferrite bead', 17, A2, 'bold')
s.t(350, 222, 'L = 1 µH', 17, A2); s.t(350, 244, 'DCR = 0.1 Ω', 17, A2)
s.ln(400, 180, 560, 180, A2, 3); dot(s, 480, 180, A2, 6)
s.ln(480, 180, 480, 280, A2, 3); s.ln(455, 280, 505, 280, A2, 4); s.ln(455, 292, 505, 292, A2, 4)
s.ln(480, 292, 480, 318, A2, 3); ground(s, 480, 318, A2)
s.t(444, 292, 'C = 10 µF', 17, A2, 'bold', 'end')
s.box(560, 150, 200, 60, ['Load: ADC supply', '500 mA'], L, A2, size=17)
s.box(40, 378, 400, 92, ['Resonance', 'f = 1 ÷ (2π × √(L × C))', '= 1 ÷ (2π × 3.16 µs) ≈ 50.3 kHz'], '#ffffff', A, size=17)
s.box(460, 378, 300, 92, ['DC voltage drop', 'I × DCR = 0.5 A × 0.1 Ω', '= 0.05 V'], '#ffffff', A, size=17)
fig(slug, 'ferrite-bead-power-supply-filter-circuit-diagram',
    'Ferrite bead filter design circuit with 1 µH bead and 10 µF capacitor resonance',
    'Diagram by Instrumentation Blog of a ferrite bead and 10 µF capacitor filtering an ADC supply, showing the 50.3 kHz LC resonance and the 0.05 V drop at 500 mA.',
    'Resonance and Voltage Drop Formula', s.svg())

s = S(600, 'Ferrite bead selection flowchart checking resistive band, DC bias, LC resonance and DC voltage drop')
s.head('Ferrite Bead Filter Design Check Flowchart', A2)
s.box(120, 56, 360, 50, ['Pick bead by impedance at 100 MHz'], L, A2, size=17)
s.ar(300, 106, 300, 128, A2)
s.dia(300, 175, 300, 90, ['Noise inside the', 'resistive band?'], '#fff7e6', A2, 17)
s.ar(450, 175, 518, 175, A2); s.t(484, 165, 'No', 17, RED, 'bold')
s.box(520, 147, 250, 56, ['Wrong band', 'choose another part'], '#fee2e2', RED, size=17)
s.ar(300, 220, 300, 243, A2); s.t(312, 238, 'Yes', 17, A2, 'bold', 'start')
s.box(120, 245, 360, 56, ['Read Z curve at DC bias', 'loss can reach about 90 %'], '#ffffff', A2, size=17)
s.ar(300, 301, 300, 323, A2)
s.box(120, 325, 360, 56, ['Work out LC resonance', 'f = 1 ÷ (2π × √(L × C))'], L, A2, size=17)
s.ar(300, 381, 300, 393, A2)
s.dia(300, 440, 300, 92, ['Near a switching', 'frequency?'], '#fff7e6', A2, 17)
s.ar(450, 440, 518, 440, A2); s.t(484, 430, 'Yes', 17, RED, 'bold')
s.box(520, 412, 250, 56, ['Add damping', 'series R or ESR'], '#fee2e2', RED, size=17)
s.ar(300, 486, 300, 513, A2); s.t(312, 505, 'No', 17, A2, 'bold', 'start')
s.box(120, 515, 360, 56, ['Check DC drop I × DCR', 'within load tolerance'], '#ffffff', A2, size=17)
s.pl([(645, 468), (645, 543), (482, 543)], A2, 2.5)
fig(slug, 'ferrite-bead-filter-design-check-flowchart',
    'Ferrite bead filter design flowchart checking frequency band, DC bias, resonance and voltage drop',
    'Diagram by Instrumentation Blog of the ferrite bead design checks for the four hidden traps: wrong frequency band, DC bias saturation, LC resonance peaking and DC resistance drop.',
    '4 Hidden Ferrite Bead Traps in EMI Filtering', s.svg())

s = S(520, 'Ferrite bead impedance versus frequency chart showing inductive, resistive and capacitive regions with a 470 ohm peak near 200 MHz')
s.head('Ferrite Bead Impedance vs Frequency Curve', A2)
x0, x1, y0, y1 = 110, 740, 430, 125
def fx(f): return x0 + (math.log10(f) - 6) / 3 * (x1 - x0)
def fy(z): return y0 - z / 500 * (y0 - y1)
rect(s, fx(1e8), y1, fx(4e8) - fx(1e8), y0 - y1, L, 'none', 0)
for z in range(0, 501, 100):
    s.ln(x0, fy(z), x1, fy(z), '#e5e7eb', 1.2); s.t(x0 - 10, fy(z) + 6, str(z), 17, GREY, 'normal', 'end')
for f, lab in ((1e6, '1 MHz'), (1e7, '10 MHz'), (1e8, '100 MHz'), (1e9, '1 GHz')):
    s.ln(fx(f), y0, fx(f), y0 + 6, A2, 2); s.t(fx(f), y0 + 28, lab, 17, A2, 'bold')
s.ln(x0, y0, x1, y0, A2, 2.5); s.ln(x0, y0, x0, y1 - 10, A2, 2.5)
s.t(x0 - 10, 104, 'Ω', 18, A2, 'bold', 'end'); s.t(425, 490, 'Frequency (log scale)', 17, A2, 'bold')
Rb, Lb = 470.0, 0.5e-6; w0 = 2 * math.pi * 2e8; Cb = 1 / (w0 * w0 * Lb)
pz, pr, px = [], [], []
for i in range(0, 181):
    f = 10 ** (6 + i / 60); w = 2 * math.pi * f
    Y = complex(1 / Rb, w * Cb - 1 / (w * Lb)); Z = 1 / Y
    pz.append((round(fx(f), 1), round(fy(abs(Z)), 1))); pr.append((round(fx(f), 1), round(fy(Z.real), 1))); px.append((round(fx(f), 1), round(fy(abs(Z.imag)), 1)))
s.pl(px, GREY, 2.5, False, '7 5'); s.pl(pr, GREEN, 3, False); s.pl(pz, A, 4, False)
dot(s, fx(2e8), fy(470), RED, 7); s.t(515, fy(470) + 6, 'Peak about 470 Ω near 200 MHz', 17, RED, 'bold', 'end')
s.t(fx(4e6), 330, 'Inductive', 18, A2, 'bold'); s.t(fx(4e6), 353, 'low loss', 17, GREY)
s.t(fx(2e8), 112, 'Resistive', 18, GREEN, 'bold')
s.t(fx(1e9) + 2, 112, 'Capacitive', 18, A2, 'bold', 'end')
for i, (c, lab, d) in enumerate(((A, '|Z|', None), (GREEN, 'R', None), (GREY, '|X|', '7 5'))):
    x = 150 + i * 90
    s.ln(x, fy(390), x + 30, fy(390), c, 3.5, d); s.t(x + 38, fy(390) + 6, lab, 17, c, 'bold', 'start')
fig(slug, 'ferrite-bead-impedance-vs-frequency-chart',
    'Ferrite bead impedance curve chart with inductive, resistive and capacitive regions versus frequency',
    'Diagram by Instrumentation Blog of a ferrite bead impedance curve, where resistance R dominates around the 470 Ω peak near 200 MHz and noise turns into heat.',
    'How the Impedance Curve Works', s.svg())

# ================= 6. Internet protocols =================
slug = 'internet-protocols-explained'
A, A2, L = '#4f46e5', '#312e81', '#e0e7ff'

s = S(480, 'Internet protocols stack diagram with HTTP, HTTPS, WebSocket, SMTP and FTP port numbers over TCP, UDP and IP')
s.head('Internet Protocols Stack and Port Numbers', A2)
for y, h, a in ((66, 170, 'Application'), (252, 96, 'Transport'), (364, 96, 'Network')):
    rect(s, 20, y, 140, h, L, A2, 2, 8)
    s.t(90, y + h / 2 - 4, a, 17, A2, 'bold'); s.t(90, y + h / 2 + 18, 'layer', 17, A2)
apps = [['HTTP', 'port 80'], ['HTTPS', 'port 443'], ['WebSocket', '80 or 443'], ['SMTP', '25, 587'], ['FTP', '21 and 20']]
for i, ln in enumerate(apps):
    x = 170 + i * 124
    s.box(x, 76, 114, 70, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
s.box(300, 182, 102, 40, ['TLS'], '#fef3c7', '#b45309', size=17)
cxs = [227, 351, 475, 599, 723]
s.ar(227, 146, 227, 266, A2); s.ar(351, 146, 351, 180, A2); s.ar(351, 222, 351, 266, A2)
s.ar(475, 146, 475, 266, A2); s.ar(599, 146, 599, 266, A2)
s.pl([(723, 146), (723, 238), (620, 238), (620, 266)], A2, 2.5)
s.box(170, 268, 470, 64, ['TCP', 'reliable, ordered, three way handshake'], A, A2, '#ffffff', size=17)
s.box(660, 268, 120, 64, ['UDP', 'no ACK'], '#ffffff', A2, size=17)
s.ar(405, 332, 405, 376, A2); s.ar(720, 332, 720, 376, A2)
s.box(170, 378, 610, 64, ['IP', 'addresses and routes every packet'], L, A2, size=17)
fig(slug, 'internet-protocols-stack-port-numbers-diagram',
    'Internet protocols stack diagram with HTTP, HTTPS, WebSocket, SMTP and FTP ports over TCP',
    'Diagram by Instrumentation Blog of the application protocols HTTP 80, HTTPS 443, WebSocket, SMTP and FTP running over TCP, with UDP and IP in the layers below.',
    'Where Each Protocol Fits: Application vs Transport Layer', s.svg())

s = S(540, 'TCP three way handshake flowchart between client and server: SYN, SYN ACK, ACK, then data')
s.head('TCP Three Way Handshake Sequence', A2)
s.box(120, 60, 160, 50, ['Client'], L, A2, size=18); s.box(520, 60, 160, 50, ['Server'], L, A2, size=18)
s.ln(200, 110, 200, 490, A2, 2.5, '6 5'); s.ln(600, 110, 600, 490, A2, 2.5, '6 5')
msgs = [(150, 170, 200, 600, '1  SYN: client sequence number', A),
        (225, 245, 600, 200, '2  SYN ACK: acknowledge and own number', A),
        (300, 320, 200, 600, '3  ACK: connection established', A)]
for ya, yb, xa, xb, lab, c in msgs:
    s.ar(xa, ya, xb, yb, c, 3)
    s.t(400, (ya + yb) / 2 - 20, lab, 17, c, 'bold')
rect(s, 205, 340, 390, 34, '#dcfce7', GREEN, 2, 6); s.t(400, 363, 'Both directions open', 17, GREEN, 'bold')
s.ar(200, 412, 600, 428, '#b45309', 3); s.t(400, 400, '4  Data, for example HTTP GET', 17, '#b45309', 'bold')
s.ar(600, 462, 200, 478, '#b45309', 3); s.t(400, 450, '5  Response, for example 200 OK', 17, '#b45309', 'bold')
s.t(400, 520, 'UDP skips all of this: no handshake, no ACK, no retransmission', 17, GREY, 'bold')
fig(slug, 'internet-protocols-tcp-three-way-handshake-flowchart',
    'TCP three way handshake flowchart with SYN, SYN ACK and ACK between client and server',
    'Diagram by Instrumentation Blog of the TCP three way handshake used under internet protocols like HTTP, where SYN, SYN ACK and ACK open the connection before data flows.',
    '4. TCP (Transmission Control Protocol)', s.svg())

s = S(520, 'TCP vs UDP comparison chart of connection, handshake, delivery, order, speed, typical uses and analogy')
s.head('TCP vs UDP Comparison Chart', A2)
table(s, 40, 60, [(200, 'Feature'), (260, 'TCP'), (260, 'UDP')],
      [('Connection', 'Connection oriented', 'Connectionless'),
       ('Handshake', 'SYN, SYN ACK, ACK', 'None'),
       ('Delivery', 'Guaranteed, retransmits', 'Not guaranteed'),
       ('Order', 'Ordered', 'May arrive out of order'),
       ('Speed', 'Slower, more overhead', 'Faster, lighter'),
       ('Used by', 'HTTP, HTTPS, SMTP, FTP', 'Streaming, gaming, VoIP'),
       ('Analogy', 'Phone call', 'Radio broadcast')], A, A2, L, rh=50)
s.t(400, 490, 'Reliability first with TCP, speed first with UDP', 18, A, 'bold')
fig(slug, 'internet-protocols-tcp-vs-udp-comparison-chart',
    'TCP vs UDP comparison chart of internet protocols by handshake, delivery, speed and uses',
    'Diagram by Instrumentation Blog comparing TCP and UDP, where TCP gives reliable ordered delivery for HTTP, SMTP and FTP while UDP trades reliability for speed in streaming and VoIP.',
    '5. UDP (User Datagram Protocol)', s.svg())

# ================= 7. Industrial protocol gateway =================
slug = 'industrial-protocol-gateway'
A, A2, L = '#0e7490', '#164e63', '#cffafe'

s = S(490, 'Industrial protocol gateway diagram: Modbus RTU meter, drive and analyzer on RS485 polled by the gateway and served to a PROFINET PLC')
s.head('Industrial Protocol Gateway Data Flow', A2)
for i, ln in enumerate((['Energy meter', 'Modbus RTU'], ['Drive', 'Modbus RTU'], ['Analyzer', 'Modbus RTU'])):
    y = 80 + i * 110
    s.box(30, y, 170, 60, ln, '#ffffff', A2, size=17)
    s.ln(200, y + 30, 240, y + 30, A2, 3)
s.ln(240, 110, 240, 330, A, 5)
s.t(240, 388, 'RS485 bus', 17, A, 'bold')
s.ln(240, 145, 305, 145, A, 4)
rect(s, 290, 64, 210, 300, L, A2, 3, 12)
s.t(395, 88, 'Protocol gateway', 18, A2, 'bold')
s.box(305, 105, 180, 66, ['Client side', 'Modbus master'], '#ffffff', A2, size=17)
s.box(305, 196, 180, 66, ['Shared memory', 'mapped registers'], '#fef3c7', '#b45309', size=17)
s.box(305, 287, 180, 66, ['Server side', 'PROFINET device'], '#ffffff', A2, size=17)
s.ar(395, 171, 395, 194, A2); s.ar(395, 262, 395, 285, A2)
s.ln(500, 320, 620, 320, A2, 4); s.t(560, 307, 'PROFINET', 17, A2, 'bold')
s.box(620, 290, 160, 60, ['PLC', 'IO controller'], L, A2, size=17)
s.t(395, 390, 'DIN rail, 24 V DC', 17, GREY)
s.t(620, 150, 'Polls each slave,', 17, A, 'bold', 'start'); s.t(620, 174, 'copies values,', 17, A, 'bold', 'start'); s.t(620, 198, 'serves the PLC', 17, A, 'bold', 'start')
s.t(400, 440, 'The PLC sees data only as fresh as the last poll cycle', 18, A2, 'bold')
fig(slug, 'industrial-protocol-gateway-modbus-to-profinet-diagram',
    'Industrial protocol gateway diagram polling Modbus RTU devices on RS485 for a PROFINET PLC',
    'Diagram by Instrumentation Blog of an industrial protocol gateway that polls a meter, drive and analyzer on Modbus RTU and presents the mapped data to a PROFINET PLC.',
    'How Data Moves Through the Gateway', s.svg())

s = S(600, 'Protocol gateway register mapping and configuration flowchart from register list to testing values')
s.head('Protocol Gateway Register Mapping Steps', A2)
s.box(110, 56, 360, 50, ['Get the device register list'], L, A2, size=17)
s.ar(290, 106, 290, 124, A2)
s.box(110, 126, 360, 56, ['Pick only values the PLC needs', 'fewer registers, faster polling'], '#ffffff', A2, size=17)
s.ar(290, 182, 290, 196, A2)
s.dia(290, 240, 300, 86, ['Block over', '125 registers?'], '#fff7e6', A2, 17)
s.ar(440, 240, 518, 240, A2); s.t(479, 230, 'Yes', 17, A2, 'bold')
s.box(520, 212, 250, 56, ['Split into several', 'read requests'], L, A2, size=17)
s.ar(290, 283, 290, 306, A2); s.t(302, 300, 'No', 17, A2, 'bold', 'start')
s.pl([(645, 268), (645, 330), (472, 330)], A2, 2.5)
s.box(110, 308, 360, 56, ['Set data type and word order', '32 bit float may need a word swap'], '#ffffff', A2, size=17)
s.ar(290, 364, 290, 384, A2)
s.box(110, 386, 360, 56, ['Import the GSDML file', 'into the engineering tool'], L, A2, size=17)
s.ar(290, 442, 290, 462, A2)
s.box(110, 464, 360, 56, ['Check RS485 wiring', 'termination, biasing, length'], '#ffffff', A2, size=17)
s.ar(290, 520, 290, 540, A2)
s.box(90, 542, 400, 46, ['Test with web tool and traffic monitor'], L, A, size=17)
fig(slug, 'industrial-protocol-gateway-register-mapping-flowchart',
    'Industrial protocol gateway register mapping flowchart from register list to GSDML import and test',
    'Diagram by Instrumentation Blog of protocol gateway configuration: choose needed registers, split blocks over 125 registers, set word order, import GSDML and check RS485 wiring.',
    'Register Mapping and Configuration', s.svg())

s = S(540, 'Modbus RTU polling time formula infographic: 10 registers at 9600 baud give 47.8 ms per slave and 478 ms for 10 slaves')
s.head('Modbus RTU Polling Time Through a Gateway', A2)
s.box(40, 56, 720, 76, ['Transaction = (Request + Response bytes) × 11 ÷ Baud + Device delay', 'Cycle time = Transaction time × Number of slaves'], L, A2, size=17)
lines = ['Read 10 holding registers:', 'Request = 8 bytes', 'Response = 5 + 2 × 10 = 25 bytes', '33 bytes × 11 = 363 bits',
         '363 ÷ 9600 = 37.8 ms on the wire', '+ 10 ms device delay = 47.8 ms', '10 slaves = 478 ms full cycle']
rect(s, 40, 150, 340, 300, '#ffffff', A2, 2.5, 10)
for i, t in enumerate(lines): s.t(56, 184 + i * 38, t, 17, RED if i == 6 else A2, 'bold' if i in (0, 6) else 'normal', 'start')
s.t(580, 172, 'Time per slave, ms', 18, A2, 'bold')
bx = 450; k = 6.0
for i, (lab, wire) in enumerate((('9600', 37.8), ('19200', 18.9))):
    y = 200 + i * 110
    s.t(bx - 10, y + 32, lab, 17, A2, 'bold', 'end')
    rect(s, bx, y, wire * k, 46, A, A2, 1.5); rect(s, bx + wire * k, y, 10 * k, 46, '#fbbf24', A2, 1.5)
    s.t(bx + wire * k / 2, y + 30, f'{wire}', 17, '#ffffff', 'bold')
    s.t(bx + (wire + 5) * k, y + 30, '10', 17, A2, 'bold')
    s.t(bx, y + 72, f'= {wire + 10:.1f} ms, {10 * (wire + 10):.0f} ms for 10', 17, A2, 'normal', 'start')
s.t(450, 186, 'baud', 17, GREY, 'normal', 'end')
rect(s, 450, 418, 18, 18, A, A2, 1); s.t(476, 433, 'wire time', 17, A2, 'normal', 'start')
rect(s, 600, 418, 18, 18, '#fbbf24', A2, 1); s.t(626, 433, 'device delay', 17, A2, 'normal', 'start')
s.t(400, 492, 'Each byte is 11 bits: start, 8 data, parity and stop', 17, GREY)
s.t(400, 520, 'Doubling the baud rate halves only the wire time', 17, A2, 'bold')
fig(slug, 'industrial-protocol-gateway-modbus-polling-time-infographic',
    'Industrial protocol gateway Modbus RTU polling time calculation with 9600 and 19200 baud bars',
    'Diagram by Instrumentation Blog of the Modbus RTU polling formula, where reading 10 registers at 9600 baud takes 47.8 ms per slave and 478 ms for 10 slaves.',
    'Modbus RTU Polling Time Formula', s.svg())

# ================= 8. SIS and BPCS =================
slug = 'sis-and-bpcs-differences'
A, A2, L = '#b91c1c', '#7f1d1d', '#fee2e2'
B, B2, BL = '#2563eb', '#1e3a8a', '#dbeafe'

s = S(540, 'SIS and BPCS diagram with separate sensors, logic and valves on one vessel, BPCS reading SIS status only')
s.head('SIS and BPCS as Two Independent Systems', '#1a2b4a')
s.box(40, 64, 220, 66, ['BPCS controller', 'continuous control'], BL, B2, size=17)
s.box(540, 64, 220, 66, ['SIS logic solver', 'dormant until demand'], L, A2, size=17)
s.ar(540, 86, 262, 86, GREY, 2.5); s.t(400, 76, 'status, read only', 17, GREY, 'bold')
s.ln(262, 116, 538, 116, A, 2.5, '6 5')
s.ln(390, 106, 410, 126, A, 3); s.ln(410, 106, 390, 126, A, 3)
s.t(400, 148, 'writes into SIS blocked', 17, A, 'bold')
rect(s, 340, 210, 120, 230, '#f3f4f6', '#1a2b4a', 3, 14); s.t(400, 330, 'Vessel', 18, '#1a2b4a', 'bold')
circ(s, 300, 280, 22, BL, B2, 2.5); s.t(300, 286, 'PT', 17, B2, 'bold'); s.ln(322, 280, 340, 280, B2, 2.5)
circ(s, 500, 280, 22, L, A2, 2.5); s.t(500, 286, 'PT', 17, A2, 'bold'); s.ln(478, 280, 460, 280, A2, 2.5)
s.t(300, 326, 'Sensor', 17, B2); s.t(500, 326, 'Sensor', 17, A2)
s.pl([(300, 258), (300, 180), (150, 180), (150, 132)], B, 2.5, True, '7 5')
s.pl([(500, 258), (500, 180), (650, 180), (650, 132)], A, 2.5, True, '7 5')
s.ln(40, 400, 340, 400, '#1a2b4a', 5); s.ln(460, 400, 760, 400, '#1a2b4a', 5)
s.ar(50, 400, 120, 400, '#1a2b4a', 2.5)
hvalve(s, 200, 400, B2, BL); s.ln(200, 400, 200, 372, B2, 2.5); s.raw(f'<path d="M184 372 A16 16 0 0 1 216 372 Z" fill="{BL}" stroke="{B2}" stroke-width="2.5"/>')
hvalve(s, 620, 400, A2, L); s.ln(620, 400, 620, 372, A2, 2.5); s.raw(f'<path d="M604 372 A16 16 0 0 1 636 372 Z" fill="{L}" stroke="{A2}" stroke-width="2.5"/>')
s.pl([(80, 132), (80, 340), (200, 340), (200, 354)], B, 2.5, True, '7 5')
s.pl([(720, 132), (720, 340), (620, 340), (620, 354)], A, 2.5, True, '7 5')
s.t(200, 440, 'Control valve', 17, B2, 'bold'); s.t(620, 440, 'Shutdown valve', 17, A2, 'bold')
s.t(400, 482, 'No shared sensor, logic solver or valve:', 17, '#1a2b4a', 'bold')
s.t(400, 507, 'one failure cannot defeat both protection layers', 17, '#1a2b4a', 'bold')
fig(slug, 'sis-and-bpcs-independent-systems-diagram',
    'SIS and BPCS diagram with separate sensors, logic solvers and valves on one process vessel',
    'Diagram by Instrumentation Blog of a BPCS control loop and an independent SIS trip loop on one vessel, where the BPCS may read SIS status but cannot write into it.',
    'One System Runs the Plant, the Other Keeps It From Becoming a Disaster', s.svg())

s = S(600, 'Layers of protection flowchart from BPCS control to operator alarm, SIS safe state and physical protection')
s.head('Layers of Protection: BPCS, Alarm, SIS', '#1a2b4a')
s.box(120, 54, 360, 46, ['Process deviation starts'], '#f3f4f6', '#1a2b4a', size=17)
lv = [(152, 'BPCS corrects it?', 'Normal operation', BL, B2), (312, 'Operator recovers?', 'Back in normal range', '#fef3c7', '#b45309'), (472, 'SIS works?', 'Safe state reached', L, A2)]
mid = [(214, 'Alarm alerts the operator', '#fef3c7', '#b45309'), (374, 'SIS demand: SIF trips automatically', L, A2)]
s.ar(300, 100, 300, 112, '#1a2b4a')
for k, (cy, q, ok, f, c) in enumerate(lv):
    s.dia(300, cy, 260, 76, [q], f, c, 17)
    s.ar(430, cy, 538, cy, c); s.t(484, cy - 10, 'Yes', 17, c, 'bold')
    s.box(540, cy - 23, 230, 46, [ok], f, c, size=17)
    s.ar(300, cy + 38, 300, cy + 60, '#1a2b4a'); s.t(312, cy + 56, 'No', 17, '#1a2b4a', 'bold', 'start')
for k, (y, txt, f, c) in enumerate(mid):
    s.box(120, y, 360, 46, [txt], f, c, size=17)
    s.ar(300, y + 46, 300, y + 58, '#1a2b4a')
s.box(120, 534, 360, 50, ['Physical protection backstop'], '#e5e7eb', '#1a2b4a', size=17)
fig(slug, 'sis-and-bpcs-layers-of-protection-flowchart',
    'SIS and BPCS layers of protection flowchart from process control to alarm, SIS trip and backstop',
    'Diagram by Instrumentation Blog of the protection layers: BPCS control first, then an operator alarm, then the SIS forcing a safe state, with physical protection as the backstop.',
    'Where Each System Sits in the Layers of Protection', s.svg())

s = S(500, 'SIL levels infographic with probability of failure on demand and risk reduction for SIL 1 to SIL 4, BPCS has no SIL')
s.head('SIL Levels for SIS Functions vs BPCS', A2)
shades = ['#f87171', '#dc2626', '#b91c1c', '#7f1d1d']
data = [('SIL 1', '1 in 10 to 1 in 100', '10 to 100'), ('SIL 2', '1 in 100 to 1 in 1,000', '100 to 1,000'),
        ('SIL 3', '1 in 1,000 to 1 in 10,000', '1,000 to 10,000'), ('SIL 4', '1 in 10,000 to 1 in 100,000', '10,000 to 100,000')]
for i, (sl, pfd, rr) in enumerate(data):
    y = 66 + i * 80; w = 330 + i * 80
    s.box(40, y, 110, 64, [sl], shades[i], shades[i], '#ffffff', size=20)
    rect(s, 160, y, w, 64, '#ffffff', shades[i], 2.5, 8)
    s.t(176, y + 27, 'PFD ' + pfd, 17, A2, 'bold', 'start')
    s.t(176, y + 51, 'Risk reduction ' + rr, 17, GREY, 'normal', 'start')
s.ar(770, 76, 770, 380, A2, 3)
s.t(760, 110, 'more', 17, A2, 'bold', 'end'); s.t(760, 132, 'integrity', 17, A2, 'bold', 'end')
rect(s, 40, 400, 720, 80, BL, B2, 2.5, 10)
s.t(400, 432, 'BPCS: no SIL rating of its own', 19, B2, 'bold')
s.t(400, 460, 'a loop is credited only if it meets independence criteria', 17, B2)
fig(slug, 'sis-and-bpcs-sil-pfd-levels-infographic',
    'SIS and BPCS SIL levels infographic with PFD ranges for SIL 1 to SIL 4',
    'Diagram by Instrumentation Blog of the SIL 1 to SIL 4 bands for safety instrumented functions with their PFD and risk reduction ranges, while the BPCS carries no SIL rating.',
    'Where SIL Fits Into This Picture', s.svg())

# ================= 9. Liquid filled pressure gauge =================
slug = 'liquid-filled-pressure-gauge'
A, A2, L = '#b45309', '#78350f', '#fef3c7'

s = S(560, 'Liquid filled pressure gauge cross section with glycerine fill to 80 to 90 percent, air space, Bourdon tube, movement, pointer and vent plug')
s.head('Liquid Filled Pressure Gauge Construction', A2)
cx, cy, R = 300, 290, 170
s.raw(f'<defs><clipPath id="lfcase"><circle cx="{cx}" cy="{cy}" r="{R}"/></clipPath></defs>')
circ(s, cx, cy, R, '#ffffff', 'none', 0)
s.raw(f'<rect x="{cx-R}" y="168" width="{2*R}" height="{2*R}" fill="#fde68a" clip-path="url(#lfcase)"/>')
s.ln(cx - 109, 168, cx + 109, 168, '#d97706', 2.5)
circ(s, cx, cy, R, 'none', A2, 6)
rect(s, 288, 106, 24, 14, '#1a2b4a', '#1a2b4a', 1, 3)
pts = [(round(cx + 115 * math.cos(math.radians(t)), 1), round(cy - 115 * math.sin(math.radians(t)), 1)) for t in range(270, 19, -5)]
pts = [(cx, 440)] + pts
s.pl(pts, '#64748b', 11, False); s.pl(pts, '#cbd5e1', 5, False)
tip = pts[-1]
s.ln(tip[0], tip[1], 350, 330, A2, 3)
s.raw(f'<path d="M350 330 L380 360 A42 42 0 0 1 336 374 Z" fill="#94a3b8" stroke="{A2}" stroke-width="2"/>')
circ(s, cx, cy, 10, '#94a3b8', A2, 2)
s.ln(cx, cy, 215, 205, RED, 4); dot(s, cx, cy, A2, 5)
rect(s, 280, 460, 40, 48, '#94a3b8', A2, 2.5, 3); s.ln(cx, 440, cx, 460, '#64748b', 8)
s.ar(cx, 540, cx, 512, A2, 3); s.t(cx + 14, 536, 'Process pressure', 17, A2, 'bold', 'start')
for (x1, y1, ly, lab) in ((312, 113, 113, 'Vent plug, open after install'), (330, 150, 150, 'Air space above the fill'),
                          (440, 220, 210, 'Glycerine or silicone oil'), (tip[0], tip[1], 268, 'Bourdon tube'), (372, 352, 330, 'Segment and pinion')):
    s.ln(x1, y1, 495, ly, GREY, 1.5); s.t(500, ly + 6, lab, 17, A2, 'bold', 'start')
s.t(500, 238, 'fills 80 to 90 % of case', 17, GREY, 'normal', 'start')
s.ln(215, 205, 110, 160, GREY, 1.5); s.t(105, 156, 'Pointer', 17, RED, 'bold', 'end')
fig(slug, 'liquid-filled-pressure-gauge-construction-diagram',
    'Liquid filled pressure gauge construction diagram with glycerine fill, Bourdon tube and vent plug',
    'Diagram by Instrumentation Blog of a liquid filled pressure gauge in section, with the case filled to 80 to 90 percent around the Bourdon tube, movement and pointer.',
    'What Is a Liquid Filled Pressure Gauge?', s.svg())

s = S(600, 'Glycerine or silicone oil fill selection flowchart for a liquid filled gauge including oxygen service, temperature and pulsation checks')
s.head('Choosing Glycerine or Silicone Oil Gauge Fill', A2)
s.box(140, 54, 320, 46, ['Choose the case fill'], L, A2, size=17)
s.ar(300, 100, 300, 116, A2)
s.dia(300, 162, 300, 90, ['Oxygen or strong', 'oxidiser service?'], '#fff7e6', A2, 17)
s.ar(450, 162, 518, 162, A2); s.t(484, 152, 'Yes', 17, RED, 'bold')
s.box(520, 124, 250, 76, ['No oil fill', 'dry oxygen gauge', 'or halocarbon fill'], '#fee2e2', RED, size=17)
s.ar(300, 207, 300, 240, A2); s.t(312, 230, 'No', 17, A2, 'bold', 'start')
s.dia(300, 290, 300, 96, ['Below minus 20 °C', 'or above 60 °C?'], '#fff7e6', A2, 17)
s.ar(450, 290, 518, 290, A2); s.t(484, 280, 'Yes', 17, A2, 'bold')
s.box(520, 262, 250, 56, ['Silicone oil fill', 'down to minus 40 °C'], '#ffffff', A, size=17)
s.ar(300, 338, 300, 368, A2); s.t(312, 358, 'No', 17, A2, 'bold', 'start')
s.box(140, 370, 320, 50, ['Glycerine fill', 'strongest damping'], L, A2, size=17)
s.ar(300, 420, 300, 446, A2)
s.pl([(645, 318), (645, 478), (462, 478)], A2, 2.5)
s.box(100, 448, 400, 60, ['Strong pulsation? add a snubber', 'keep work below 2/3 of full scale'], '#ffffff', A2, size=17)
s.ar(300, 508, 300, 530, A2)
s.box(140, 532, 320, 50, ['Vent the case after installing'], L, A, size=17)
fig(slug, 'liquid-filled-pressure-gauge-fill-selection-flowchart',
    'Liquid filled pressure gauge fill selection flowchart for glycerine, silicone oil or oxygen service',
    'Diagram by Instrumentation Blog of the case fill choice: no oil for oxygen, silicone oil below minus 20 or above 60 °C, otherwise glycerine, plus snubber and venting.',
    'Glycerine vs Silicone Oil Fill', s.svg())

s = S(560, 'Liquid filled pressure gauge range selection and temperature error worked examples with working ratio bar against the 2/3 limit')
s.head('Gauge Range and Temperature Error Examples', A2)
for x, title, ln in ((40, 'Example 1: range check', ['Full scale 10 bar, class 1.6', 'Error = 1.6 ÷ 100 × 10', '= 0.16 bar', 'Working 6 ÷ 10 × 100 = 60.0 %', 'Pulsation limit 2/3 = 66.7 %']),
                     (410, 'Example 2: temperature', ['0 to 16 bar class 1.6, 50 °C', 'Class error = 0.256 bar', '30 K above 20 °C: 3 × 0.4 %', '= 1.2 % of span = 0.192 bar', 'Worst case about 0.45 bar'])):
    rect(s, x, 58, 350, 236, L, A2, 2.5, 10)
    s.t(x + 175, 90, title, 19, A2, 'bold')
    for i, t in enumerate(ln): s.t(x + 175, 126 + i * 34, t, 17, RED if i == 4 else A2, 'bold' if i == 4 else 'normal')
def bx(p): return 100 + p * 60
s.t(400, 334, 'Example 1 on a 0 to 10 bar dial, pulsating service', 18, A2, 'bold')
rect(s, bx(0), 356, 600, 44, '#ffffff', A2, 2)
rect(s, bx(0), 356, 360, 44, A, A2, 2); s.t(bx(3), 384, '6 bar working, 60.0 %', 17, '#ffffff', 'bold')
s.ln(bx(6.667), 346, bx(6.667), 410, RED, 3, '6 4')
for p in range(0, 11, 2): s.ln(bx(p), 400, bx(p), 408, A2, 2); s.t(bx(p), 430, str(p), 17, A2)
s.t(bx(6.667) + 8, 456, '2/3 limit at 6.67 bar', 17, RED, 'bold', 'start')
s.t(400, 500, 'Pick a full scale about twice the normal working pressure', 17, A2, 'bold')
s.t(400, 528, 'EN 837 1 adds up to 0.4 % of span per 10 K away from 20 °C', 17, GREY)
fig(slug, 'liquid-filled-pressure-gauge-range-error-infographic',
    'Liquid filled pressure gauge range and temperature error examples with working ratio bar',
    'Diagram by Instrumentation Blog of gauge range selection at 60.0 percent of a 10 bar scale and the temperature error of a 16 bar class 1.6 gauge at 50 °C.',
    'Range Selection Formula', s.svg())

# ================= 10. Valve packing =================
slug = 'control-valve-packing-low-emission'
A, A2, L = '#be185d', '#831843', '#fce7f3'

s = S(560, 'Live loaded valve packing cross section with stem, packing rings, gland follower, gland flange, studs, disc springs and nuts')
s.head('Live Loaded Valve Packing Cross Section', A2)
rect(s, 250, 300, 300, 220, '#e5e7eb', A2, 2.5)
rect(s, 360, 300, 80, 160, '#ffffff', A2, 2)
for i in range(5):
    y = 330 + i * 26
    for xa in (360, 415):
        rect(s, xa, y, 25, 24, '#fbcfe8' if i % 2 == 0 else '#f9a8d4', A2, 1.5)
        s.pl([(xa + 2, y + 6), (xa + 12.5, y + 16), (xa + 23, y + 6)], A2, 1.5, False)
for xa in (360, 415): rect(s, xa, 300, 25, 30, '#94a3b8', A2, 2)
rect(s, 330, 280, 55, 20, '#94a3b8', A2, 2); rect(s, 415, 280, 55, 20, '#94a3b8', A2, 2)
rect(s, 270, 255, 115, 25, '#cbd5e1', A2, 2); rect(s, 415, 255, 115, 25, '#cbd5e1', A2, 2)
for sx in (295, 505):
    rect(s, sx - 5, 150, 10, 190, '#64748b', A2, 1.5)
    for k in range(4):
        y = 230 - k * 14
        s.pl([(sx - 20, y), (sx, y - 10), (sx + 20, y)], A, 3, False)
    rect(s, sx - 18, 168, 36, 22, '#475569', A2, 2)
rect(s, 385, 64, 30, 470, '#cbd5e1', A2, 2.5)
s.t(400, 548, 'Process side', 17, GREY, 'bold')
labs_l = ((295, 179, 182, 'Gland nuts'), (285, 220, 224, 'Disc springs'), (270, 268, 270, 'Gland flange'), (360, 315, 318, 'Gland follower'), (360, 395, 398, 'Packing rings'), (250, 480, 484, 'Bonnet'))
for x1, y1, ly, lab in labs_l:
    s.ln(x1 - 14 if x1 == 295 else x1, y1, 225, ly, GREY, 1.5); s.t(220, ly + 6, lab, 17, A2, 'bold', 'end')
s.ln(415, 100, 570, 100, GREY, 1.5); s.t(576, 106, 'Valve stem', 17, A2, 'bold', 'start')
s.ln(510, 330, 570, 330, GREY, 1.5); s.t(576, 336, 'Stud', 17, A2, 'bold', 'start')
s.t(576, 196, 'Springs follow', 17, A, 'bold', 'start'); s.t(576, 220, 'ring wear and', 17, A, 'bold', 'start'); s.t(576, 244, 'hold the load', 17, A, 'bold', 'start')
s.t(576, 420, 'Gland load must', 17, A2, 'bold', 'start'); s.t(576, 444, 'exceed process', 17, A2, 'bold', 'start'); s.t(576, 468, 'pressure', 17, A2, 'bold', 'start')
fig(slug, 'valve-packing-live-loaded-cross-section-diagram',
    'Valve packing live loaded cross section diagram with disc springs, gland follower and packing rings',
    'Diagram by Instrumentation Blog of a live loaded control valve packing box, where Belleville disc springs under the gland nuts keep the ring load as the packing wears.',
    'How Live Loading Keeps the Seal Tight', s.svg())

s = S(600, 'Valve packing adjustment flowchart from leak check and spring height to tightening, stroking and repacking')
s.head('Valve Packing Adjustment Flowchart', A2)
st = [['Check for leaks', 'sniff or soap test, record it'], ['Verify disc spring height', 'compare with the tag value'],
      ['Tighten both nuts evenly', 'small equal steps to torque'], ['Stroke the valve fully', 'watch the travel feedback']]
for i, ln in enumerate(st):
    y = 56 + i * 72
    s.box(120, y, 360, 54, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    s.ar(300, y + 54, 300, y + 70 if i < 3 else y + 74, A2)
s.dia(300, 382, 260, 76, ['Travel smooth?'], '#fff7e6', A2, 17)
s.ar(430, 382, 528, 382, A2); s.t(479, 372, 'No', 17, RED, 'bold')
s.box(530, 356, 240, 52, ['Gland load too high', 'reduce it'], '#fee2e2', RED, size=17)
s.pl([(650, 356), (650, 227), (482, 227)], RED, 2.5)
s.ar(300, 420, 300, 440, A2); s.t(312, 434, 'Yes', 17, A2, 'bold', 'start')
s.dia(300, 478, 260, 76, ['Leak stopped?'], '#fff7e6', A2, 17)
s.ar(430, 478, 528, 478, A2); s.t(479, 468, 'No', 17, RED, 'bold')
s.box(530, 452, 240, 52, ['Repack: replace', 'the full ring set'], '#fee2e2', RED, size=17)
s.ar(300, 516, 300, 534, A2); s.t(312, 530, 'Yes', 17, A2, 'bold', 'start')
s.box(120, 536, 360, 46, ['Record and return to service'], L, A, size=17)
fig(slug, 'valve-packing-adjustment-steps-flowchart',
    'Valve packing adjustment flowchart from leak check to tightening, stroking and repacking',
    'Diagram by Instrumentation Blog of control valve packing adjustment: leak check, spring height, even tightening, stroke test, then reduce load or repack if needed.',
    'Valve Packing Adjustment Steps', s.svg())

s = S(540, 'Valve packing gland stress formula infographic: 12.7 mm stem, 22.2 mm bore, 260.4 square mm area, 5000 N gives 19.20 MPa')
s.head('Valve Packing Gland Stress Calculation', A2)
cx, cy = 180, 200
circ(s, cx, cy, 110, L, A2, 3); circ(s, cx, cy, 63, '#cbd5e1', A2, 3)
s.t(cx, cy + 6, 'Stem', 18, A2, 'bold')
s.t(cx, cy - 80, 'Packing', 17, A, 'bold')
s.t(cx, 340, 'Bore 22.2 mm', 17, A2, 'bold'); s.t(cx, 364, 'Stem 12.7 mm', 17, A2, 'bold')
lines = [('Area = π ÷ 4 × (Bore² minus Stem²)', 'bold', A2), ('= 0.7854 × (492.84 minus 161.29)', 'normal', A2), ('= 260.4 mm²', 'bold', A),
         ('Gland stress = Gland load ÷ Area', 'bold', A2), ('= 5000 N ÷ 260.4 mm² = 19.20 MPa', 'normal', A2),
         ('Process 100 bar = 10 MPa', 'normal', A2), ('Ratio 19.20 ÷ 10 = 1.92', 'bold', A)]
for i, (t, w, c) in enumerate(lines): s.t(345, 100 + i * 38, t, 17, c, w, 'start')
k = 20
for i, (lab, v, c) in enumerate((('Gland stress', 19.20, A), ('Process', 10.0, GREY))):
    y = 400 + i * 56
    s.t(170, y + 28, lab, 17, A2, 'bold', 'end')
    rect(s, 180, y, v * k, 40, c, A2, 1.5)
    s.t(180 + v * k + 10, y + 27, f'{v:.2f} MPa', 17, A2, 'bold', 'start')
s.t(400, 525, 'Stress above process pressure keeps the stem sealed', 17, GREEN, 'bold')
fig(slug, 'valve-packing-gland-stress-formula-infographic',
    'Valve packing gland stress formula example with 260.4 mm² area and 19.20 MPa stress',
    'Diagram by Instrumentation Blog of the gland stress check for a 12.7 mm stem in a 22.2 mm bore, where 5000 N gives 19.20 MPa, 1.92 times the 10 MPa process pressure.',
    'Gland Stress Formula', s.svg())

main()
