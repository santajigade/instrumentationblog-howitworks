import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'

def dot(s, x, y, c='#1a2b4a', r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def rect(s, x, y, w, h, fill='#ffffff', stroke='#1a2b4a', sw=2.5, rx=0):
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def circ(s, x, y, r, fill='#ffffff', stroke='#1a2b4a', sw=2.5, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def ground(s, x, y, c='#1a2b4a'):
    s.ln(x - 18, y, x + 18, y, c, 3); s.ln(x - 11, y + 8, x + 11, y + 8, c, 3); s.ln(x - 4, y + 16, x + 4, y + 16, c, 3)
def card(s, x, y, w, h, big, lines, c, fill='#ffffff', bsize=26):
    rect(s, x, y, w, h, fill, c, 2.5, 10)
    s.t(x + w / 2, y + 38, big, bsize, c, 'bold')
    for i, ln in enumerate(lines): s.t(x + w / 2, y + 68 + i * 23, ln, 17, '#1a2b4a')
def res_h(s, x1, x2, y, c, fill='#ffffff'):  # horizontal resistor body
    rect(s, x1, y - 10, x2 - x1, 20, fill, c, 2.5, 2)
def res_v(s, x, y1, y2, c, fill='#ffffff'):
    rect(s, x - 10, y1, 20, y2 - y1, fill, c, 2.5, 2)
def cap_v(s, x, y, c):  # plates vertical, wire horizontal
    s.ln(x - 6, y - 18, x - 6, y + 18, c, 3.5); s.ln(x + 6, y - 18, x + 6, y + 18, c, 3.5)
def cap_h(s, x, y, c):  # plates horizontal, wire vertical
    s.ln(x - 18, y - 6, x + 18, y - 6, c, 3.5); s.ln(x - 18, y + 6, x + 18, y + 6, c, 3.5)
def tri(s, x, y1, y2, xt, c, fill='#ffffff'):
    s.raw(f'<polygon points="{x},{y1} {x},{y2} {xt},{(y1+y2)/2}" fill="{fill}" stroke="{c}" stroke-width="2.5"/>')
def minus(s, x, y, c): s.ln(x - 5, y, x + 5, y, c, 2.5)
def plus(s, x, y, c): s.ln(x - 5, y, x + 5, y, c, 2.5); s.ln(x, y - 5, x, y + 5, c, 2.5)

# ================= 1. IO modules =================
slug = 'io-modules-in-industrial-automation'
A, A2, L = '#0e7490', '#164e63', '#cffafe'

s = S(510, 'Centralized IO rack wired to every field device versus distributed remote IO racks on a network')
s.head('Centralized vs Distributed I/O Architecture', A2)
s.ln(400, 60, 400, 490, '#9ca3af', 2, '6 6')
s.t(205, 72, 'Centralized I/O', 19, A, 'bold')
rect(s, 40, 90, 330, 90, L, A2, 2.5, 6)
for i, nm in enumerate(['CPU', 'DI', 'AI', 'DO', 'AO']):
    rect(s, 50 + i * 62, 100, 58, 70, '#ffffff' if i else '#e5e7eb', A2, 2, 3)
    s.t(79 + i * 62, 141, nm, 17, A2, 'bold')
devs = [('Switch', 79, 141, 250), ('Sensor', 164, 203, 270), ('Motor', 249, 265, 290), ('Valve', 334, 327, 310)]
for nm, dx, sx, yk in devs:
    s.pl([(dx, 380), (dx, yk), (sx, yk), (sx, 180)], A, 3, False)
    rect(s, dx - 39, 380, 78, 50, '#ffffff', A2, 2, 6); s.t(dx, 411, nm, 17, A2, 'bold')
s.t(205, 462, 'Every wire runs back to one rack', 17, GREY)
s.t(205, 486, 'suits small machines and skids', 17, GREY)
s.t(600, 72, 'Distributed (Remote) I/O', 19, A, 'bold')
rect(s, 430, 95, 120, 80, L, A2, 2.5, 6); s.t(490, 130, 'PLC', 19, A2, 'bold'); s.t(490, 154, 'CPU', 17, A2)
s.pl([(490, 175), (490, 215), (690, 215), (690, 250)], A2, 3, False, '8 5')
s.ln(520, 215, 520, 250, A2, 3, '8 5')
s.t(640, 205, 'Network', 17, A2, 'bold')
for x0, nm in ((450, 'Area 1'), (620, 'Area 2')):
    rect(s, x0, 250, 140, 60, L, A2, 2.5, 6); s.t(x0 + 70, 276, 'Remote I/O', 17, A2, 'bold'); s.t(x0 + 70, 298, nm, 17, A2)
for dx, nm in ((482, 'Sensor'), (562, 'Motor'), (652, 'Switch'), (732, 'Valve')):
    s.ln(dx, 310, dx, 380, A, 3)
    rect(s, dx - 38, 380, 76, 50, '#ffffff', A2, 2, 6); s.t(dx, 411, nm, 17, A2, 'bold')
s.t(600, 462, 'Short wires in each area', 17, GREY)
s.t(600, 486, 'but needs a healthy network', 17, GREY)
fig(slug, 'io-modules-centralized-vs-distributed-architecture-diagram',
    'IO modules centralized vs distributed architecture of industrial automation system with remote IO racks',
    'Diagram by Instrumentation Blog comparing centralized I/O, with every field wire running back to one PLC rack, against distributed remote I/O racks linked to the controller over a network.',
    'Centralized vs Distributed I/O Architecture', s.svg())

s = S(600, 'Packaging line flowchart showing analog input, digital input and digital output modules working with the PLC')
s.head('I/O Modules on a Packaging Line', A2)
s.box(60, 56, 340, 64, ['Fill head pressure', 'read by analog input module'], L, A2, size=17)
s.ar(230, 120, 230, 143, A2)
s.dia(230, 200, 300, 110, ['Fill pressure', 'in range?'], '#fff7e6', A2, 17)
s.ar(380, 200, 438, 200, A2); s.t(409, 190, 'No', 17, A2, 'bold')
s.box(440, 160, 330, 80, ['PLC slows the line', 'or triggers an alert'], '#ffffff', RED, size=17)
s.ar(230, 255, 230, 288, A2); s.t(242, 278, 'Yes', 17, A2, 'bold', 'start')
s.dia(230, 345, 300, 110, ['Bottle in position?', 'proximity via DI'], '#fff7e6', A2, 17)
s.ar(380, 345, 438, 345, A2); s.t(409, 335, 'No', 17, A2, 'bold')
s.box(440, 305, 330, 80, ['Sealer stays closed,', 'DI module keeps checking'], '#ffffff', A2, size=17)
s.ar(230, 400, 230, 428, A2); s.t(242, 420, 'Yes', 17, A2, 'bold', 'start')
s.box(60, 430, 340, 64, ['Digital output module', 'opens and closes the sealer'], L, A2, size=17)
s.ar(230, 494, 230, 518, A2)
s.box(60, 520, 340, 64, ['Digital output modules', 'drive the label applicators'], L, A2, size=17)
s.box(440, 420, 330, 164, ['No direct wires', 'every signal passes', 'through the PLC, so it is', 'monitored, logged and', 'adjusted centrally'], '#ffffff', A, size=17)
fig(slug, 'io-modules-packaging-line-signal-flowchart',
    'IO modules flowchart for a packaging line with fill pressure, bottle detection and sealer output',
    'Diagram by Instrumentation Blog of a packaging line where an analog input checks fill pressure, a digital input confirms the bottle and digital outputs drive the sealer and label applicators.',
    'I/O Modules in Action: A Packaging Line Example', s.svg())

s = S(540, 'Four types of IO modules: digital input, analog input, digital output and analog output with examples')
s.head('4 Types of I/O Modules with Examples', A2)
cards = [('Digital input', ['on or off signals from', 'switches, proximity and', 'limit switches'], L),
         ('Analog input', ['continuous voltage or current', 'for temperature, pressure,', 'speed or flow'], '#ffffff'),
         ('Digital output', ['on or off commands to', 'relays, motors', 'and alarms'], '#ffffff'),
         ('Analog output', ['continuous signal to', 'variable speed drives,', 'valves and flow regulators'], L)]
for i, (big, lines, f) in enumerate(cards):
    x = 40 + (i % 2) * 370; y = 62 + (i // 2) * 170
    card(s, x, y, 350, 150, big, lines, A if i in (0, 3) else A2, f)
s.box(40, 410, 720, 52, ['Digital answers yes or no. Analog answers how much.'], L, A2, size=18)
s.t(400, 492, '4 to 20 mA and 0 to 10 V are common analog ranges,', 17, GREY)
s.t(400, 518, 'but not interchangeable without configuration', 17, GREY)
fig(slug, 'io-modules-digital-analog-input-output-types-infographic',
    'digital input, analog input, digital output and analog output module types with field device examples',
    'Diagram by Instrumentation Blog of the four I/O module types, digital and analog inputs and outputs, with the switches, sensors, relays and drives each one handles.',
    'Types of I/O Modules', s.svg())

# ================= 2. DCS control modes =================
slug = 'dcs-control-modes-manual-auto-cascade'
A, A2, L = '#4338ca', '#312e81', '#e0e7ff'

s = S(440, 'Cascade control loop with primary PID in AUTO and secondary PID in CAS, PV feedback and back calculation')
s.head('Cascade Loop: Primary in AUTO, Secondary in CAS', A2)
s.box(30, 90, 130, 60, ['Operator', 'setpoint'], '#ffffff', A2, size=17)
s.ar(160, 120, 208, 120, A2)
s.box(210, 80, 170, 80, ['Primary PID', 'mode AUTO'], L, A2, size=17)
s.ar(380, 100, 448, 100, A2); s.t(415, 72, 'OUT1 = SP2', 17, A2, 'bold')
s.ar(450, 145, 382, 145, A, 2.5, '6 4')
s.box(450, 80, 170, 80, ['Secondary PID', 'mode CAS'], L, A2, size=17)
s.ar(620, 120, 658, 120, A2)
s.box(660, 90, 110, 60, ['Valve'], '#ffffff', A2, size=17)
s.ar(715, 150, 715, 228, A2)
s.box(560, 230, 210, 60, ['Secondary process'], '#ffffff', A2, size=17)
s.ar(560, 260, 442, 260, A2)
s.box(240, 230, 200, 60, ['Primary process'], '#ffffff', A2, size=17)
s.ar(580, 230, 580, 162, A); s.t(590, 202, 'PV2', 17, A, 'bold', 'start')
s.ar(300, 230, 300, 162, A); s.t(310, 202, 'PV1', 17, A, 'bold', 'start')
s.t(400, 335, 'Secondary put in MAN: the primary goes to IMAN,', 17, GREY)
s.t(400, 359, 'so its output cannot wind up while it has no effect', 17, GREY)
s.ln(140, 405, 200, 405, A, 2.5, '6 4')
s.t(212, 411, 'Back calculation lets the cascade close without a bump', 17, A, 'normal', 'start')
fig(slug, 'dcs-control-modes-cascade-loop-auto-cas-diagram',
    'DCS control modes cascade loop with primary PID in AUTO and secondary in CAS',
    'Diagram by Instrumentation Blog of a cascade loop where the operator sets the primary in AUTO, its output becomes the secondary setpoint in CAS and back calculation prevents a bump.',
    'Who Owns the Setpoint and Output', s.svg())

s = S(540, 'Five step flowchart to close a DCS cascade loop safely with tracking enabled')
s.head('5 Steps to Close a DCS Cascade Safely', A2)
steps = [['1. Stabilize the secondary', 'put it in AUTO, tune it first'], ['2. Enable tracking', 'setpoint and back calculation'],
         ['3. Switch secondary to CAS', 'it now waits for the primary'], ['4. Place primary in AUTO', 'output initializes to secondary SP'],
         ['5. Watch the transfer', 'valve and PV move smoothly']]
for i, ln in enumerate(steps):
    y = 60 + i * 92
    s.box(60, y, 420, 70, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 4: s.ar(270, y + 70, 270, y + 90, A2)
s.box(520, 60, 240, 438, ['Golden rule', '', 'Close the inner', 'loop first,', 'open the outer', 'loop first.', '', 'Same order for', 'split range and', 'ratio loops.'], '#ffffff', A, size=17)
fig(slug, 'dcs-control-modes-close-cascade-steps-flowchart',
    'five steps to close a DCS cascade loop safely from secondary AUTO to primary AUTO',
    'Diagram by Instrumentation Blog of the five steps to close a cascade, tuning the secondary in AUTO, enabling tracking, switching to CAS and then placing the primary in AUTO.',
    '5 Steps to Close a Cascade Safely', s.svg())

s = S(500, 'Mode change bump formula with Kc 2.0, SP 60 percent, PV 55 percent giving a 10 percent output jump')
s.head('Mode Change Bump: MAN to AUTO', A2)
s.box(40, 62, 360, 150, ['Output bump', '= Kc × (SP minus PV)', 'no setpoint tracking,', 'proportional on error'], L, A2, size=18)
s.box(40, 232, 360, 210, ['Worked example', 'Kc = 2.0', 'SP = 60%, PV = 55%', 'Error = 60 minus 55 = 5%', 'Bump = 2.0 × 5 = 10%'], '#ffffff', A, size=18)
s.t(615, 80, 'Valve output', 18, A2, 'bold')
s.ln(470, 110, 470, 400, A2, 2.5); s.ln(470, 400, 760, 400, A2, 2.5)
s.ln(600, 110, 600, 400, '#9ca3af', 2, '5 5')
s.t(535, 140, 'MAN', 17, A2, 'bold'); s.t(680, 140, 'AUTO', 17, A2, 'bold')
s.pl([(470, 320), (600, 320), (600, 240), (760, 240)], RED, 3.5, False)
s.ln(600, 320, 760, 320, GREEN, 3.5, '9 5')
s.t(610, 285, '10% jump', 17, RED, 'bold', 'start')
s.t(680, 350, 'With tracking: 0%', 17, GREEN, 'bold')
s.t(600, 425, 'switchover', 17, GREY); s.t(745, 425, 'time', 17, GREY)
s.t(400, 475, 'PV tracking makes the error zero at switchover, so the bump disappears', 17, GREY)
fig(slug, 'dcs-control-modes-bump-formula-infographic',
    'DCS mode change bump formula with Kc 2.0 example giving a 10 percent valve jump',
    'Diagram by Instrumentation Blog of the MAN to AUTO bump formula, where Kc 2.0 and a 5 percent error give a 10 percent valve jump that PV tracking removes.',
    'Mode Change Bump Formula', s.svg())

# ================= 3. Wien bridge oscillator =================
slug = 'wien-bridge-oscillator-circuit'
A, A2, L = '#c2410c', '#7c2d12', '#ffedd5'

s = S(520, 'Wien bridge oscillator circuit with series RC, parallel RC, op amp, RF 20 kilohm and RG 10 kilohm')
s.head('Wien Bridge Oscillator Circuit with Op Amp', A2)
tri(s, 420, 170, 290, 530, A2, L)
s.t(460, 236, 'Op amp', 17, A2, 'bold')
plus(s, 432, 200, A2); minus(s, 432, 260, A2)
s.ln(530, 230, 690, 230, A2, 2.5); dot(s, 690, 230, A2)
s.ar(690, 230, 740, 230, A2); s.t(745, 236, 'Vout', 17, A2, 'bold', 'start')
# series RC on top
s.ln(690, 230, 690, 90, A2); s.ln(690, 90, 606, 90, A2); cap_v(s, 600, 90, A2); s.ln(594, 90, 470, 90, A2)
res_h(s, 400, 470, 90, A2, L); s.ln(400, 90, 300, 90, A2); s.ln(300, 90, 300, 200, A2); s.ln(300, 200, 420, 200, A2)
dot(s, 300, 200, A2)
s.t(600, 66, 'C 10 nF', 17, A2, 'bold'); s.t(435, 66, 'R 10 kΩ', 17, A2, 'bold')
s.t(520, 125, 'series RC arm', 17, A, 'normal')
# parallel RC to ground
s.ln(300, 200, 300, 250, A2); s.ln(250, 250, 350, 250, A2)
s.ln(250, 250, 250, 275, A2); res_v(s, 250, 275, 325, A2, L); s.ln(250, 325, 250, 350, A2)
s.ln(350, 250, 350, 294, A2); cap_h(s, 350, 300, A2); s.ln(350, 306, 350, 350, A2)
s.ln(250, 350, 350, 350, A2); s.ln(300, 350, 300, 370, A2); ground(s, 300, 370, A2)
s.t(232, 306, 'R 10 kΩ', 17, A2, 'bold', 'end'); s.t(360, 378, 'C 10 nF', 17, A2, 'bold')
s.t(300, 418, 'parallel RC arm', 17, A, 'normal')
# negative feedback
s.ln(420, 260, 410, 260, A2); s.ln(410, 260, 410, 380, A2); dot(s, 410, 380, A2)
s.ln(410, 380, 500, 380, A2); res_h(s, 500, 580, 380, A2, '#ffffff'); s.ln(580, 380, 690, 380, A2); s.ln(690, 380, 690, 230, A2)
s.t(540, 362, 'RF 20 kΩ', 17, A2, 'bold')
s.ln(410, 380, 410, 400, A2); res_v(s, 410, 400, 450, A2, '#ffffff'); s.ln(410, 450, 410, 470, A2); ground(s, 410, 470, A2)
s.t(430, 431, 'RG 10 kΩ', 17, A2, 'bold', 'start')
s.box(560, 402, 220, 100, ['f0 = 1.59 kHz', 'Gain = 1 + RF ÷ RG', '= 1 + 20 ÷ 10 = 3'], '#ffffff', A, size=17)
fig(slug, 'wien-bridge-oscillator-op-amp-circuit-diagram',
    'Wien bridge oscillator circuit diagram with series and parallel RC arms and RF, RG gain resistors',
    'Diagram by Instrumentation Blog of a Wien bridge oscillator with 10 kΩ and 10 nF in both RC arms and RF 20 kΩ over RG 10 kΩ, giving 1.59 kHz at a gain of 3.',
    'How the RC Bridge Selects One Frequency', s.svg())

s = S(540, 'Five Wien bridge oscillator design steps beside the 1 kHz test oscillator worked example')
s.head('Wien Bridge Oscillator Design: 1 kHz Example', A2)
steps = [['1. Choose the frequency', 'f0 and tuning range'], ['2. Pick C first', 'stable film capacitor'], ['3. Calculate R', 'R = 1 ÷ (2π × f0 × C)'],
         ['4. Set the gain', 'RF slightly above 2 × RG'], ['5. Test and trim', 'frequency, amplitude, THD']]
ex = [['Target', 'f0 = 1 kHz test source'], ['C = 10 nF', 'film or C0G part'], ['R = 15915 Ω', 'nearest E24 16 kΩ, f = 995 Hz'],
      ['RG = 10 kΩ', 'RF = 20 kΩ plus small trim'], ['Trim on the scope', 'until the wave stops clipping']]
s.t(220, 76, 'Design step', 18, A2, 'bold'); s.t(605, 76, '1 kHz example', 18, A, 'bold')
for i in range(5):
    y = 90 + i * 90
    s.box(40, y, 360, 70, steps[i], L, A2, size=17)
    s.box(440, y, 330, 70, ex[i], '#ffffff', A, size=17)
    s.ln(400, y + 35, 440, y + 35, '#9ca3af', 2, '4 4')
    if i < 4: s.ar(220, y + 70, 220, y + 88, A2)
fig(slug, 'wien-bridge-oscillator-design-steps-flowchart',
    'Wien bridge oscillator design steps flowchart for a 1 kHz example',
    'Diagram by Instrumentation Blog of the five Wien bridge design steps, worked for a 1 kHz source with C 10 nF, R 16 kΩ giving 995 Hz and RF 20 kΩ over RG 10 kΩ.',
    '5 Steps to Design a Wien Bridge Oscillator', s.svg())

s = S(520, 'Distortion of Wien bridge oscillators with no gain control, lamp and JFET AGC, and four stabiliser types')
s.head('Wien Bridge Amplitude Stabilisation and Distortion', A2)
bars = [('No gain control', 2.8, '2.8%', RED), ('JFET AGC', 0.2, 'below 0.2%', A), ('Lamp', 0.1, 'below 0.1%', GREEN)]
for i, (nm, v, txt, c) in enumerate(bars):
    y = 70 + i * 52
    s.t(40, y + 23, nm, 18, A2, 'bold', 'start')
    rect(s, 230, y, v * 180, 34, c, c, 1, 3)
    if v > 1: s.t(230 + v * 180 - 10, y + 23, txt, 18, '#ffffff', 'bold', 'end')
    else: s.t(230 + v * 180 + 12, y + 23, txt, 18, c, 'bold', 'start')
s.t(400, 248, 'Distortion measured by TI at 1.57 kHz', 17, GREY)
cds = [('Lamp', ['replaces RG, resistance rises', 'as it warms, lowest distortion']), ('NTC thermistor', ['replaces RF, resistance falls', 'as it heats, compact designs']),
       ('Diode limiter', ['back to back diodes on part of RF,', 'simple, bends the peaks']), ('JFET AGC', ['rectified output sets the gate,', 'fast settling, wide range'])]
for i, (big, lines) in enumerate(cds):
    x = 40 + (i % 2) * 370; y = 270 + (i // 2) * 120
    card(s, x, y, 350, 106, big, lines, A if i % 2 == 0 else A2, L if i in (0, 3) else '#ffffff', 22)
fig(slug, 'wien-bridge-oscillator-amplitude-stabilisation-infographic',
    'Wien bridge oscillator distortion with lamp, NTC thermistor, diode and JFET amplitude stabilisation',
    'Diagram by Instrumentation Blog of Wien bridge distortion, 2.8 percent with no gain control against below 0.1 percent with a lamp and below 0.2 percent with JFET AGC.',
    'Amplitude Stabilisation Methods Compared', s.svg())

# ================= 4. 555 timer =================
slug = '555-timer-ic-explained'
A, A2, L = '#b91c1c', '#7f1d1d', '#fee2e2'

s = S(500, '555 timer internal block diagram with three 5 kilohm divider, two comparators, flip flop, output stage and discharge transistor')
s.head('555 Timer IC Internal Block Diagram', A2)
s.ln(200, 90, 200, 105, A2); s.ln(185, 90, 215, 90, A2, 3); s.t(178, 96, 'Pin 8 Vcc', 17, A2, 'bold', 'end')
res_v(s, 200, 105, 155, A2, L); s.ln(200, 155, 200, 210, A2); res_v(s, 200, 210, 260, A2, L); s.ln(200, 260, 200, 315, A2)
res_v(s, 200, 315, 365, A2, L); s.ln(200, 365, 200, 390, A2); ground(s, 200, 390, A2)
s.t(175, 412, 'Pin 1 GND', 17, A2, 'bold', 'end')
for yy in (135, 240, 345): s.t(225, yy, '5 kΩ', 17, A2, 'normal', 'start')
dot(s, 200, 180, A2); dot(s, 200, 290, A2)
s.ln(200, 180, 60, 180, A2); s.t(30, 172, 'Pin 5 Control', 17, A2, 'bold', 'start'); s.t(125, 205, '2/3 Vcc', 17, A, 'bold')
s.t(125, 296, '1/3 Vcc', 17, A, 'bold')
tri(s, 300, 140, 220, 390, A2, '#ffffff'); tri(s, 300, 250, 330, 390, A2, '#ffffff')
plus(s, 312, 160, A2); minus(s, 312, 200, A2); plus(s, 312, 270, A2); minus(s, 312, 310, A2)
s.pl([(200, 180), (260, 180), (260, 200), (300, 200)], A2, 2.5, False)
s.pl([(200, 290), (260, 290), (260, 270), (300, 270)], A2, 2.5, False)
s.pl([(300, 160), (280, 160), (280, 100)], A2, 2.5, False); s.t(300, 92, 'Pin 6 Threshold', 17, A2, 'bold')
s.pl([(300, 310), (280, 310), (280, 380)], A2, 2.5, False); s.t(300, 402, 'Pin 2 Trigger', 17, A2, 'bold')
rect(s, 450, 140, 120, 190, L, A2, 2.5, 6); s.t(510, 228, 'Flip', 18, A2, 'bold'); s.t(510, 250, 'flop', 18, A2, 'bold')
s.ar(390, 180, 448, 180, A2); s.t(460, 186, 'R', 17, A2, 'bold', 'start')
s.ar(390, 290, 448, 290, A2); s.t(460, 296, 'S', 17, A2, 'bold', 'start')
s.ar(510, 92, 510, 138, A2); s.t(510, 82, 'Pin 4 Reset', 17, A2, 'bold')
s.ar(570, 180, 618, 180, A2); s.box(620, 150, 140, 60, ['Output', 'stage'], '#ffffff', A2, size=17)
s.ar(690, 210, 690, 238, A2); s.t(690, 258, 'Pin 3 Output', 17, A2, 'bold')
s.ar(570, 300, 618, 300, A2); s.box(620, 272, 140, 60, ['Discharge', 'transistor'], '#ffffff', A2, size=17)
s.ar(690, 332, 690, 370, A2); s.t(690, 390, 'Pin 7 Discharge', 17, A2, 'bold')
s.t(400, 455, 'Three 5 kΩ resistors set 1/3 and 2/3 of Vcc, which gives the 555 its name', 17, GREY)
fig(slug, '555-timer-internal-block-diagram',
    '555 timer internal block diagram with comparators, flip flop, discharge transistor and 8 pins',
    'Diagram by Instrumentation Blog of the 555 timer inside, with three 5 kΩ resistors setting 1/3 and 2/3 Vcc for two comparators that drive the flip flop, output and discharge.',
    '555 Timer Block Diagram?', s.svg())

s = S(560, 'Monostable 555 timer flowchart from trigger below one third Vcc to timed pulse of 1.1 RC')
s.head('555 Timer Monostable Mode Sequence', A2)
s.box(60, 60, 380, 64, ['Stable state', 'output low, capacitor discharged'], L, A2, size=17)
s.ar(250, 124, 250, 148, A2)
s.dia(250, 200, 340, 100, ['Trigger pin below', '1/3 Vcc?'], '#fff7e6', A2, 17)
s.pl([(420, 200), (470, 200), (470, 92), (442, 92)], A2); s.t(480, 150, 'No', 17, A2, 'bold', 'start')
s.ar(250, 250, 250, 278, A2); s.t(262, 270, 'Yes', 17, A2, 'bold', 'start')
s.box(60, 280, 380, 64, ['Lower comparator sets flip flop', 'output high, discharge transistor off'], '#ffffff', A2, size=17)
s.ar(250, 344, 250, 368, A2)
s.box(60, 370, 380, 64, ['C charges through R', 'for T = 1.1 × R × C'], L, A2, size=17)
s.ar(250, 434, 250, 458, A2)
s.box(60, 460, 380, 64, ['C reaches 2/3 Vcc', 'upper comparator resets flip flop'], '#ffffff', A2, size=17)
s.pl([(60, 492), (30, 492), (30, 92), (58, 92)], A2)
s.box(510, 150, 260, 300, ['Worked example', 'R = 100 kΩ', 'C = 10 µF', '', 'T = 1.1 × 100,000', '× 0.00001', '', 'T = 1.1 seconds'], '#ffffff', A, size=18)
fig(slug, '555-timer-monostable-operation-flowchart',
    '555 timer monostable mode flowchart from trigger to timed output pulse and reset',
    'Diagram by Instrumentation Blog of the 555 monostable sequence, where a trigger below 1/3 Vcc starts a pulse that ends at 2/3 Vcc after T = 1.1 RC, here 1.1 seconds.',
    'The Three Operating Modes', s.svg())

s = S(520, '555 timer formulas for monostable pulse width and astable frequency and duty cycle, with the three modes compared')
s.head('555 Timer Formulas and Modes', A2)
s.box(40, 62, 350, 196, ['Monostable pulse', 'T = 1.1 × R × C', 'R = 100 kΩ, C = 10 µF', 'T = 1.1 s'], L, A2, size=18)
s.box(410, 62, 350, 196, ['Astable mode', 'f = 1.44 ÷ ((R1 + 2R2) × C)', 'Duty = (R1 + R2) ÷ (R1 + 2R2)', 'R1 = R2 gives a 2/3 duty'], '#ffffff', A, size=18)
md = [('Astable', ['0 stable states', 'R1, R2 and C', 'oscillator, clock']), ('Monostable', ['1 stable state', 'R and C', 'one shot, debounce']),
      ('Bistable', ['2 stable states', 'no timing RC', 'latch, flip flop'])]
for i, (big, lines) in enumerate(md):
    card(s, 40 + i * 245, 290, 230, 150, big, lines, A if i != 1 else A2, L if i == 1 else '#ffffff', 22)
s.t(400, 482, 'Duty stays above 50% unless a diode is added across R2', 17, GREY)
fig(slug, '555-timer-formulas-and-modes-infographic',
    '555 timer formulas for monostable pulse width, astable frequency and duty cycle with mode comparison',
    'Diagram by Instrumentation Blog of the 555 timer formulas, T = 1.1 RC giving 1.1 s for 100 kΩ and 10 µF, plus astable frequency, duty cycle and the three modes.',
    '555 Timer Formulas', s.svg())

# ================= 5. Instrumentation and control standards =================
slug = 'instrumentation-and-control-standards'
A, A2, L = '#1d4ed8', '#1e3a8a', '#dbeafe'

s = S(560, 'Instrumentation standards grouped by five engineering activities with example standards in each')
s.head('Instrumentation Standards by Engineering Activity', A2)
s.box(290, 240, 220, 80, ['I&C standards', '5 activities'], L, A2, size=18)
s.ln(330, 240, 250, 192, A2); s.ln(470, 240, 550, 192, A2); s.ln(260, 280, 290, 280, A2); s.ln(510, 280, 540, 280, A2); s.ln(400, 320, 400, 380, A2)
s.box(30, 62, 340, 130, ['1. Design and documentation', 'ISA 5.1 symbols and tags', 'P&IDs, loop diagrams'], '#ffffff', A, size=17)
s.box(430, 62, 340, 130, ['2. Field instruments', 'IEC 60529 IP code', 'IEC 60079 hazardous areas'], '#ffffff', A, size=17)
s.box(30, 215, 230, 130, ['3. Control systems', 'IEC 61131 3, 61158', 'IEC 61784, 62453'], '#ffffff', A, size=17)
s.box(540, 215, 230, 130, ['4. Functional safety', 'IEC 61511', 'SIS lifecycle'], '#ffffff', A, size=17)
s.box(200, 380, 400, 120, ['5. Alarms, HMI, human factors', 'ISA 18.2, IEC 62682, EEMUA 191', 'ISA 101, ISO 11064'], '#ffffff', A, size=17)
s.t(400, 535, 'Classify by activity first, then apply only the standard in scope', 17, GREY)
fig(slug, 'instrumentation-and-control-standards-activity-diagram',
    'instrumentation standards grouped by design, field, control systems, functional safety and alarm activities',
    'Diagram by Instrumentation Blog of instrumentation and control standards grouped into five engineering activities, from ISA 5.1 documentation to IEC 61511 safety and ISA 18.2 alarms.',
    'A Safer Way to Understand Standards: Activity-Based Classification', s.svg())

s = S(560, 'Flowchart for applying instrumentation and control standards correctly with scope check')
s.head('How to Apply Instrumentation Standards Correctly', A2)
s.box(60, 60, 380, 60, ['Define the engineering activity'], L, A2, size=17)
s.ar(250, 120, 250, 143, A2)
s.dia(250, 200, 360, 110, ['Scope fits activity', 'and industry?'], '#fff7e6', A2, 17)
s.ar(430, 200, 498, 200, A2); s.t(464, 190, 'No', 17, A2, 'bold')
s.box(500, 160, 270, 80, ['Choose the standard', 'written for that scope'], '#ffffff', RED, size=17)
s.pl([(635, 160), (635, 90), (442, 90)], A2)
s.ar(250, 255, 250, 283, A2); s.t(262, 275, 'Yes', 17, A2, 'bold', 'start')
s.box(60, 285, 380, 60, ['Align with client and', 'regulatory requirements'], '#ffffff', A2, size=17)
s.ar(250, 345, 250, 368, A2)
s.box(60, 370, 380, 60, ['Refer to the latest', 'published edition'], L, A2, size=17)
s.ar(250, 430, 250, 453, A2)
s.box(60, 455, 380, 70, ['Apply with engineering judgment', 'standards guide, not replace it'], '#ffffff', A2, size=17)
s.box(500, 285, 270, 240, ['Common mistakes', 'one standard for all', 'wrong standard numbers', 'mixing safety, control', 'and documentation', 'ignoring client specs'], '#fff1f2', RED, size=17)
fig(slug, 'instrumentation-and-control-standards-best-practice-flowchart',
    'Instrumentation and Control Standards selection flowchart with scope check and common mistakes',
    'Diagram by Instrumentation Blog of how to apply instrumentation and control standards, defining the activity, checking scope and industry, then client needs, latest edition and judgment.',
    'Best Practices for Using Instrumentation and Control Standards', s.svg())

s = S(590, 'Ten core instrumentation standards with their scope, from IEC 60529 to ISA 101')
s.head('Core Instrumentation Standards and Their Scope', A2)
stds = [('IEC 60529', 'IP code for enclosures'), ('IEC 60534', 'control valves, multi part series'), ('IEC 61131 3', 'PLC programming languages'),
        ('IEC 61158 and 61784', 'fieldbus networks and profiles'), ('IEC 60079', 'explosive atmospheres'), ('NAMUR NE 43', '4 to 20 mA fault signal ranges'),
        ('ISA 5.1', 'symbols and identification'), ('IEC 61511', 'SIS lifecycle, process industry'), ('ISA 18.2 and IEC 62682', 'alarm management'),
        ('ISA 101', 'HMI for process automation')]
for i, (nm, sc) in enumerate(stds):
    x = 40 + (i % 2) * 370; y = 60 + (i // 2) * 104
    s.box(x, y, 350, 90, [nm, sc], L if (i // 2 + i % 2) % 2 == 0 else '#ffffff', A2 if i % 2 else A, size=18)
fig(slug, 'instrumentation-and-control-standards-scope-infographic',
    'instrumentation standards list with scope of IEC 60529, IEC 61511, ISA 5.1 and ISA 18.2',
    'Diagram by Instrumentation Blog of ten core instrumentation and control standards and the scope of each, from the IP code and control valves to SIS, alarms and HMI.',
    'Core Instrumentation and Control Standards by Application', s.svg())

# ================= 6. MCB rating =================
slug = 'how-to-calculate-mcb-rating-circuit'
A, A2, L = '#15803d', '#14532d', '#dcfce7'

s = S(440, 'MCB rating rule Ib less than or equal to In less than or equal to Iz with 2300 W load example on a current scale')
s.head('MCB Rating Rule: Ib ≤ In ≤ Iz', A2)
s.box(30, 80, 130, 70, ['Supply', '230 V'], '#ffffff', A2, size=17)
s.ln(160, 115, 230, 115, A2, 3)
s.box(230, 70, 140, 90, ['MCB', 'In = 16 A'], L, A2, size=18)
s.ln(370, 115, 580, 115, '#92400e', 8)
s.t(475, 98, 'Cable, Iz ≥ 16 A', 17, '#92400e', 'bold')
s.box(580, 80, 190, 70, ['Load 2300 W', 'Ib = 10 A'], '#ffffff', A2, size=17)
sc = lambda a: 80 + a * 26.4
s.ln(80, 280, 740, 280, A2, 2.5)
for a in (0, 5, 10, 15, 20, 25):
    s.ln(sc(a), 275, sc(a), 285, A2, 2); s.t(sc(a), 306, f'{a} A', 17, GREY)
s.ln(sc(10), 258, sc(10), 280, A, 3.5); s.t(sc(10), 250, 'Ib 10 A', 17, A2, 'bold')
s.ln(sc(12.5), 228, sc(12.5), 280, '#ca8a04', 3.5); s.t(sc(12.5), 218, '× 1.25 = 12.5 A', 17, '#a16207', 'bold')
s.ln(sc(16), 258, sc(16), 280, RED, 3.5); s.t(sc(16) + 20, 250, 'In 16 A, next size', 17, RED, 'bold')
rect(s, sc(16), 322, 740 - sc(16), 18, L, A, 2, 3)
s.t(sc(16) + (740 - sc(16)) / 2, 364, 'Iz must be 16 A or more', 17, A, 'bold')
s.t(400, 408, 'Too small: nuisance trips. Above Iz: the cable overheats without a trip.', 17, GREY)
fig(slug, 'calculate-mcb-rating-ib-in-iz-rule-diagram',
    'calculate MCB rating with the Ib In Iz rule for a 2300 W load',
    'Diagram by Instrumentation Blog of the Ib, In and Iz rule: a 2300 W load draws 10 A, 12.5 A with margin, so a 16 A MCB needs a cable rated 16 A or more.',
    'The Fundamental Rule: Ib ≤ In ≤ Iz', s.svg())

s = S(566, 'How to calculate MCB rating in four steps with the 2300 W single phase worked example')
s.head('How to Calculate MCB Rating in 4 Steps', A2)
steps = [['1. Design current Ib', 'Ib = P ÷ (V × PF)'], ['2. Continuous margin', '× 1.25 if 3 hours or more'], ['3. Choose trip curve', 'B, C or D by inrush']]
ex = [['2300 ÷ (230 × 1)', 'Ib = 10 A'], ['10 × 1.25 = 12.5 A', 'next standard size: 16 A'], ['Resistive load: Type B', 'instant trip 48 to 80 A']]
for i in range(3):
    y = 60 + i * 92
    s.box(40, y, 360, 72, steps[i], L, A2, size=17)
    s.box(450, y, 320, 72, ex[i], '#ffffff', A, size=17)
    s.ln(400, y + 36, 450, y + 36, '#9ca3af', 2, '4 4')
    s.ar(220, y + 72, 220, y + 90, A2)
s.dia(220, 394, 360, 116, ['4. In ≤ Iz', 'after derating?'], '#fff7e6', A2, 17)
s.ar(400, 394, 478, 394, A2); s.t(439, 384, 'No', 17, A2, 'bold')
s.box(480, 354, 290, 80, ['Use a larger cable', 'so Iz is at least In'], '#ffffff', RED, size=17)
s.ar(220, 452, 220, 476, A2); s.t(232, 470, 'Yes', 17, A2, 'bold', 'start')
s.box(40, 478, 360, 70, ['Fit the 16 A MCB', 'and check breaking capacity kA'], L, A2, size=17)
fig(slug, 'calculate-mcb-rating-4-steps-flowchart',
    'how to calculate MCB rating flowchart with design current, 1.25 margin, trip curve and cable check',
    'Diagram by Instrumentation Blog of the four MCB sizing steps for 2300 W at 230 V: 10 A, then 12.5 A with margin, a 16 A Type B breaker and a cable check.',
    'The 4 Steps to Calculate MCB Rating', s.svg())

s = S(450, 'B, C and D curve instantaneous trip bands for a 16 A MCB on a current scale from 0 to 320 A')
s.head('B, C and D Curve Trip Bands for a 16 A MCB', A2)
px = lambda a: 160 + a * 1.875
rows = [('Type B', '3 to 5 × In', 48, 80, '#16a34a', 'lighting, sockets, resistive loads'),
        ('Type C', '5 to 10 × In', 80, 160, '#ca8a04', 'motors, fluorescent lighting'),
        ('Type D', '10 to 20 × In', 160, 320, RED, 'transformers, capacitors, high inrush')]
for i, (nm, mult, a, b, c, use) in enumerate(rows):
    y = 66 + i * 82
    s.t(30, y + 20, nm, 18, A2, 'bold', 'start'); s.t(30, y + 42, mult, 17, GREY, 'normal', 'start')
    rect(s, px(a), y, px(b) - px(a), 40, c, c, 1, 4)
    lbl = f'{a} to {b} A'
    if px(b) - px(a) > 110: s.t((px(a) + px(b)) / 2, y + 27, lbl, 18, '#ffffff', 'bold')
    else: s.t(px(b) + 10, y + 27, lbl, 18, c, 'bold', 'start')
    s.t(160, y + 64, use, 17, GREY, 'normal', 'start')
s.ln(160, 320, 760, 320, A2, 2.5)
for a in (0, 80, 160, 240, 320):
    s.ln(px(a), 314, px(a), 326, A2, 2); s.t(px(a), 348, str(a), 17, GREY)
s.t(460, 378, 'Instantaneous trip current, A', 17, A2, 'bold')
s.t(400, 425, 'All curves: 1.13 × In no trip, 1.45 × In trips within 1 hour', 17, GREY)
fig(slug, 'calculate-mcb-rating-b-c-d-trip-curve-chart',
    'B, C and D curve MCB trip ranges for a 16 A breaker',
    'Diagram by Instrumentation Blog of IEC 60898 trip bands for a 16 A breaker: Type B 48 to 80 A, Type C 80 to 160 A, Type D 160 to 320 A.',
    'B, C, and D Curve Trip Characteristics (IEC 60898-1)', s.svg())

# ================= 7. Types of pressure transmitters =================
slug = 'top-3-types-and-applications-of-pressure-transmitters'
A, A2, L = '#0369a1', '#0c4a6e', '#e0f2fe'

s = S(480, 'DP transmitter measuring flow across an orifice plate with HP and LP impulse lines and 4 to 20 mA output')
s.head('DP Transmitter Flow Measurement with Orifice Plate', A2)
rect(s, 40, 300, 720, 60, L, L, 0)
s.ln(40, 300, 760, 300, A2, 4); s.ln(40, 360, 760, 360, A2, 4)
rect(s, 394, 280, 12, 38, '#475569', '#475569', 1); rect(s, 394, 342, 12, 38, '#475569', '#475569', 1)
s.ar(60, 330, 160, 330, A2, 3); s.t(110, 320, 'Flow', 17, A2, 'bold')
s.ar(640, 330, 740, 330, A2, 3)
s.ln(340, 300, 340, 200, A2, 3); s.ln(460, 300, 460, 200, A2, 3)
s.t(328, 255, 'HP', 18, RED, 'bold', 'end'); s.t(472, 255, 'LP', 18, A, 'bold', 'start')
s.box(320, 110, 160, 90, ['DP', 'transmitter'], '#ffffff', A2, size=18)
s.ar(480, 155, 638, 155, A2); s.t(560, 140, '4 to 20 mA', 17, A2, 'bold')
s.box(640, 125, 130, 60, ['Panel', 'indicator'], '#ffffff', A2, size=17)
s.t(400, 405, 'Orifice plate', 17, A2, 'bold')
s.t(200, 405, 'upstream, high pressure', 17, GREY); s.t(600, 405, 'downstream, low pressure', 17, GREY)
s.t(400, 448, 'Flow is proportional to √ΔP, so ΔP rises with flow squared', 18, A, 'bold')
fig(slug, 'types-and-applications-of-pressure-transmitters-dp-flow-diagram',
    'DP transmitter flow measurement across an orifice plate with HP and LP impulse lines',
    'Diagram by Instrumentation Blog of a differential pressure transmitter reading the drop across an orifice plate through HP and LP lines and sending 4 to 20 mA to a panel indicator.',
    'DP Transmitter for flow measurement', s.svg())

s = S(540, 'Differential pressure transmitter working sequence from diaphragms to sensor, millivolts and 4 to 20 mA')
s.head('How a Differential Pressure Transmitter Works', A2)
steps = [['HP and LP diaphragms', 'see the two process pressures'], ['Sensor element deflects', 'capacitance, inductance or strain gauge'],
         ['Millivolt change', 'proportional to the pressure difference'], ['Smart electronics', 'convert millivolts to 4 to 20 mA'],
         ['Control system', 'flow, level or filter monitoring']]
for i, ln in enumerate(steps):
    y = 60 + i * 94
    circ(s, 110, y + 36, 22, A2, A2); s.t(110, y + 42, str(i + 1), 18, '#ffffff', 'bold')
    s.box(150, y, 520, 72, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 4: s.ar(410, y + 72, 410, y + 92, A2)
fig(slug, 'types-and-applications-of-pressure-transmitters-dp-working-flowchart',
    'differential pressure transmitter working flowchart from diaphragms and sensor to 4 to 20 mA output',
    'Diagram by Instrumentation Blog of how a DP transmitter works, from high and low pressure diaphragms through the sensing element and millivolt signal to a 4 to 20 mA output.',
    'Differential Pressure Transmitter', s.svg())

s = S(420, 'Types of pressure transmitters compared: fixed, smart with 0 to 5 bar rerange example, and differential')
s.head('Types of Pressure Transmitters Compared', A2)
tps = [('Fixed (FPT)', ['compact, fixed range', '24 V DC, 2 wire', '4 to 20 mA output', 'pipeline pressure', 'leak detection']),
       ('Smart (SPT)', ['adjustable range', 'optional HART', '0 to 10 bar unit set', 'to 0 to 5 bar:', '4 mA at 0, 20 mA at 5']),
       ('Differential (DP)', ['difference of two', 'pressure points', 'orifice flow', 'tank liquid level', 'filter monitoring'])]
for i, (big, lines) in enumerate(tps):
    card(s, 30 + i * 252, 62, 236, 200, big, lines, A if i != 1 else A2, L if i == 1 else '#ffffff', 22)
s.box(30, 290, 740, 56, ['All three usually give a 4 to 20 mA signal'], L, A2, size=18)
s.t(400, 385, 'Used in water treatment, RO plants, oil and gas and process plants', 17, GREY)
fig(slug, 'types-and-applications-of-pressure-transmitters-comparison-infographic',
    'Types and Applications of Pressure Transmitters compared: fixed, smart and differential',
    'Diagram by Instrumentation Blog comparing fixed, smart and differential pressure transmitters, including the smart 0 to 10 bar unit reranged to 0 to 5 bar with 4 to 20 mA output.',
    'Types of Pressure Transmitters', s.svg())

# ================= 8. Control valve seat leakage classes =================
slug = 'control-valve-seat-leakage-classes'
A, A2, L = '#7e22ce', '#581c87', '#f3e8ff'

s = S(520, 'Metal seated control valve plug and lapped seat versus soft seated plug with PTFE insert under actuator thrust')
s.head('Metal Seated vs Soft Seated Valve Seats', A2)
s.ln(400, 60, 400, 500, '#9ca3af', 2, '6 6')
for x, soft in ((200, False), (600, True)):
    s.t(x, 74, 'Soft seated' if soft else 'Metal seated', 19, A, 'bold')
    rect(s, x - 8, 92, 16, 108, '#9ca3af', A2, 2)
    s.t(x + 18, 150, 'Stem', 17, A2, 'normal', 'start')
    s.ar(x - 60, 100, x - 60, 190, RED, 3); s.t(x - 72, 150, 'Thrust', 17, RED, 'bold', 'end')
    s.raw(f'<polygon points="{x-60},200 {x+60},200 {x+42},280 {x-42},280" fill="{L}" stroke="{A2}" stroke-width="2.5"/>')
    s.t(x, 238, 'Plug', 17, A2, 'bold')
    rect(s, x - 136, 262, 90, 30, '#d1d5db', A2, 2); rect(s, x + 46, 262, 90, 30, '#d1d5db', A2, 2)
    if soft:
        rect(s, x - 54, 255, 14, 14, '#f97316', '#9a3412', 2); rect(s, x + 40, 255, 14, 14, '#f97316', '#9a3412', 2)
    s.t(x, 324, 'PTFE soft insert' if soft else 'Lapped metal seat', 17, '#9a3412' if soft else A2, 'bold')
s.box(40, 350, 320, 140, ['Metal seated', 'Class II to Class V', 'Class V needs hardfaced,', 'precision lapped seats', 'high temperature service'], '#ffffff', A2, size=17)
s.box(440, 350, 320, 140, ['Soft seated', 'reaches Class VI', 'PTFE, RTFE, PEEK', 'or elastomer seat', 'not for very high temperature'], L, A2, size=17)
fig(slug, 'control-valve-seat-leakage-classes-metal-vs-soft-seat-diagram',
    'control valve seat leakage classes for metal seated and PTFE soft seated plug and seat designs',
    'Diagram by Instrumentation Blog comparing a metal seated plug on a lapped seat, good for Class II to V, with a PTFE soft seated design that reaches Class VI under actuator thrust.',
    'Metal Seated vs Soft Seated: Which Classes Apply', s.svg())

s = S(590, 'Flowchart for choosing a control valve seat leakage class by service: isolation, toxic gas, steam or modulating loop')
s.head('Choosing a Control Valve Leakage Class', A2)
qs = [(110, ['True isolation', 'or LOTO needed?'], ['Add a block valve', 'tested to API 598']),
      (222, ['Toxic gas or', 'ESD isolation?'], ['Class VI soft seat', 'check temperature limit']),
      (334, ['High ΔP steam or', 'boiler feedwater?'], ['Class V lapped seat', 'size actuator thrust']),
      (446, ['Standard', 'modulating loop?'], ['Class IV metal seat', '0.01% of rated capacity'])]
for i, (cy, q, r) in enumerate(qs):
    s.dia(220, cy, 320, 96, q, '#fff7e6', A2, 17)
    s.ar(380, cy, 438, cy, A2); s.t(409, cy - 8, 'Yes', 17, A2, 'bold')
    s.box(440, cy - 36, 330, 72, r, L if i % 2 == 0 else '#ffffff', A, size=17)
    s.ar(220, cy + 48, 220, cy + 62, A2); s.t(232, cy + 60, 'No', 17, A2, 'bold', 'start')
s.box(60, 510, 320, 64, ['Class II or III', 'utility water, air and steam'], '#ffffff', A2, size=17)
fig(slug, 'control-valve-seat-leakage-classes-selection-flowchart',
    'flowchart to choose a control valve leakage class by service and isolation need',
    'Diagram by Instrumentation Blog of a selection path for seat leakage class, from a separate API 598 block valve for isolation to Class VI, V, IV or II and III by service.',
    'Where Each Leakage Class Gets Specified', s.svg())

s = S(560, 'ANSI FCI 70 2 control valve seat leakage classes I to VI with allowed leakage and test medium, plus Class V example')
s.head('Control Valve Seat Leakage Classes I to VI', A2)
cls = [('I', 'No shop test required', 'same design as II, III or IV, by agreement'), ('II', '0.5% of rated capacity', 'air or water, 45 to 60 psi'),
       ('III', '0.1% of rated capacity', 'air or water, 45 to 60 psi'), ('IV', '0.01% of rated capacity', 'air or water, 45 to 60 psi'),
       ('V', '0.0005 mL/min per inch port per psi', 'water at maximum operating ΔP'), ('VI', 'bubbles per minute by port size', 'air or nitrogen, soft seat')]
for i, (n, a, b) in enumerate(cls):
    y = 58 + i * 68
    circ(s, 66, y + 29, 26, A if i < 5 else A2, A2); s.t(66, y + 36, n, 18, '#ffffff', 'bold')
    rect(s, 106, y, 654, 58, L if i % 2 == 0 else '#ffffff', A2, 2, 8)
    s.t(122, y + 24, a, 18, A2, 'bold', 'start'); s.t(122, y + 47, b, 17, GREY, 'normal', 'start')
s.box(40, 478, 720, 62, ['Class V example: Q = 0.0005 × 4 in × 500 psi = 1.0 mL/min'], '#fff7e6', A, size=18, bold_first=True)
fig(slug, 'control-valve-seat-leakage-classes-i-to-vi-infographic',
    'control valve seat leakage classes I to VI with allowed leakage and a Class V example',
    'Diagram by Instrumentation Blog of the six ANSI FCI 70 2 seat leakage classes from no test to bubble tight, with the Class V example of 1.0 mL per minute.',
    'The 6 ANSI/FCI 70-2 Control Valve Seat Leakage Classes', s.svg())

# ================= 9. ChatGPT for PLC programming =================
slug = 'chatgpt-for-plc-programming'
A, A2, L = '#0f766e', '#134e4a', '#ccfbf1'

s = S(510, 'Structured text motor start logic from ChatGPT with NO start button and NC stop and overload contacts')
s.head('Structured Text Motor Start with NC Stop', A2)
s.t(125, 72, 'Field wiring', 18, A, 'bold'); s.t(325, 72, 'PLC inputs', 18, A, 'bold'); s.t(605, 72, 'AI draft in ST', 18, A, 'bold')
rows = [(122, 'Start, NO', 'Start_PB', False), (212, 'Stop, NC', 'Stop_OK', True), (302, 'Overload, NC', 'OL_OK', True)]
for cy, lab_, tag, nc in rows:
    s.ln(40, cy, 100, cy, A2, 2.5); s.ln(100, cy - 16, 100, cy + 16, A2, 3); s.ln(120, cy - 16, 120, cy + 16, A2, 3)
    if nc: s.ln(94, cy + 18, 126, cy - 18, A2, 2.5)
    s.ar(120, cy, 238, cy, A2)
    s.t(110, cy - 26, lab_, 17, A2, 'bold')
    s.box(240, cy - 22, 170, 44, [tag], L, A2, size=17)
    s.ar(410, cy, 438, cy, A2)
rect(s, 440, 84, 330, 246, '#f8fafc', A2, 2.5, 8)
code = ['IF Start_PB AND Stop_OK', '   AND OL_OK THEN', '   Motor_Run := TRUE;', 'END_IF;', 'IF NOT Stop_OK OR', '   NOT OL_OK THEN', '   Motor_Run := FALSE;', 'END_IF;']
for i, ln in enumerate(code): s.t(456 + (24 if ln.startswith(' ') else 0), 112 + i * 28, ln.strip(), 17, A2 if i < 4 else RED, 'bold' if ln.startswith(('IF', 'END')) else 'normal', 'start')
s.ar(605, 330, 605, 370, A2)
s.box(480, 372, 250, 50, ['Motor_Run output'], L, A2, size=17)
s.t(220, 395, 'Stop logic runs last', 17, A2, 'bold'); s.t(220, 419, 'in the scan, so stop wins', 17, A2)
s.t(400, 476, 'If the AI assumed a NO stop button, a broken wire leaves the motor unstoppable', 17, GREY)
fig(slug, 'chatgpt-for-plc-programming-structured-text-motor-start-diagram',
    'ChatGPT for PLC programming structured text motor start with NC stop and overload',
    'Diagram by Instrumentation Blog of a structured text motor start drafted by AI, with a NO start button, NC stop and overload contacts and the stop logic written last.',
    'Structured Text Prompt Examples That Work', s.svg())

s = S(580, 'Flowchart to verify AI generated PLC code from prompt and draft through desk review, simulation and FAT SAT')
s.head('How to Verify AI Generated PLC Code', A2)
bx = [(56, ['Prompt', 'clear rules, real tag list']), (132, ['AI draft', 'model writes the block']), (208, ['Desk review', 'line by line by an engineer']), (284, ['Simulate', 'emulator or PLCSIM'])]
for i, (y, ln) in enumerate(bx):
    s.box(50, y, 360, 56, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    s.ar(230, y + 56, 230, y + 74, A2)
s.ar(230, 340, 230, 358, A2)
s.dia(230, 412, 340, 104, ['All test cases', 'pass?'], '#fff7e6', A2, 17)
s.ar(400, 412, 478, 412, A2); s.t(439, 402, 'No', 17, A2, 'bold')
s.box(480, 372, 290, 80, ['Fix tags, priority,', 'resets or edge detection'], '#ffffff', RED, size=17)
s.pl([(625, 372), (625, 236), (412, 236)], A2)
s.ar(230, 464, 230, 490, A2); s.t(242, 482, 'Yes', 17, A2, 'bold', 'start')
s.box(50, 492, 360, 64, ['FAT and SAT', 'witnessed tests before handover'], L, A, size=17)
fig(slug, 'chatgpt-for-plc-programming-code-verification-flowchart',
    'flowchart to verify AI generated PLC code with desk review, simulation, FAT and SAT',
    'Diagram by Instrumentation Blog of the review path for AI written PLC code, from a clear prompt and draft through desk review and simulation to test cases, FAT and SAT.',
    'How to Verify AI Generated PLC Code', s.svg())

s = S(510, 'Test case count for AI written PLC logic: 16 interlock cases, 12 step cases, 6 analog cases, 34 in total')
s.head('Test Cases for AI Written PLC Logic', A2)
tc = [('16', ['interlock, 4 inputs', '2^4 = 16 cases']), ('12', ['6 steps × 2', 'entry and timeout']), ('6', ['2 analog trips × 3', 'below, at, above'])]
for i, (big, lines) in enumerate(tc):
    card(s, 30 + i * 260, 66, 220, 130, big, lines, A if i != 1 else A2, L if i == 1 else '#ffffff', 34)
s.t(270, 142, '+', 30, A2, 'bold'); s.t(530, 142, '+', 30, A2, 'bold')
s.box(30, 230, 740, 70, ['Total = 16 + 12 + 6 = 34 test cases'], L, A2, size=22)
s.box(30, 330, 740, 70, ['34 × 5 min = 170 min, about 2.8 hours of simulation'], '#ffffff', A, size=20)
s.t(400, 445, 'Each extra boolean input doubles the truth table,', 17, GREY)
s.t(400, 470, 'so split logic above about 8 inputs', 17, GREY)
fig(slug, 'chatgpt-for-plc-programming-test-case-calculator-infographic',
    'test case count for AI written PLC logic with 34 cases and 170 minutes of simulation',
    'Diagram by Instrumentation Blog of the test case planning rule for AI drafted PLC logic, 16 interlock, 12 sequence and 6 analog cases giving 34 cases and about 2.8 hours.',
    'Test Case Calculator for AI Generated Logic', s.svg())

# ================= 10. Piping and instrumentation diagram =================
slug = 'piping-and-instrumentation-diagram'
A, A2, L = '#be185d', '#831843', '#fce7f3'

s = S(470, 'P&ID flow control loop with field FT 101, control room FIC 101 and FV 101 valve, solid process line and dotted signal lines')
s.head('P&ID Flow Loop: Process and Signal Lines', A2)
s.ln(40, 360, 560, 360, A2, 4); s.ln(600, 360, 760, 360, A2, 4)
s.ar(40, 360, 150, 360, A2, 4); s.t(90, 348, 'Flow', 17, A2, 'bold')
s.raw(f'<polygon points="560,344 560,376 580,360" fill="#ffffff" stroke="{A2}" stroke-width="2.5"/>')
s.raw(f'<polygon points="600,344 600,376 580,360" fill="#ffffff" stroke="{A2}" stroke-width="2.5"/>')
s.ln(580, 360, 580, 312, A2, 2.5)
s.raw(f'<path d="M558 312 A22 22 0 0 1 602 312 Z" fill="{L}" stroke="{A2}" stroke-width="2.5"/>')
s.t(614, 316, 'FV 101', 17, A2, 'bold', 'start')
s.ln(220, 286, 220, 360, A2, 3)
circ(s, 220, 250, 36, '#ffffff', A2); s.t(220, 247, 'FT', 17, A2, 'bold'); s.t(220, 268, '101', 17, A2)
s.t(172, 256, 'Field', 17, GREY, 'normal', 'end')
circ(s, 400, 140, 36, L, A2); s.ln(364, 140, 436, 140, A2, 2.5)
s.t(400, 132, 'FIC', 17, A2, 'bold'); s.t(400, 162, '101', 17, A2)
s.t(400, 92, 'Control room', 17, GREY)
s.pl([(220, 214), (220, 140), (364, 140)], A, 2.5, False, '4 5')
s.pl([(436, 140), (580, 140), (580, 290)], A, 2.5, False, '4 5')
s.ln(60, 422, 140, 422, A2, 4); s.t(152, 428, 'Process piping', 17, A2, 'normal', 'start')
s.ln(420, 422, 500, 422, A, 2.5, '4 5'); s.t(512, 428, 'Electrical signal', 17, A2, 'normal', 'start')
fig(slug, 'piping-and-instrumentation-diagram-flow-loop-diagram',
    'Piping and Instrumentation Diagram flow loop with FT, FIC, FV tags and signal lines',
    'Diagram by Instrumentation Blog of a P&ID flow loop, a field FT 101 transmitter, a control room FIC 101 controller and FV 101 valve, with solid piping and dotted signal lines.',
    'P&ID Piping and Connections', s.svg())

s = S(540, 'Five step flowchart for reading a P&ID: lines, tags, circles, line styles and control loops')
s.head('How to Read a P&ID in 5 Steps', A2)
steps = [['Follow the process lines', 'flow arrows through the equipment'], ['Read each tag', 'variable, device, loop number'],
         ['Check the instrument circle', 'no line field, solid line control room'], ['Read the line styles', 'solid process piping, dotted signal'],
         ['Trace each control loop', 'sensor to controller to valve']]
for i, ln in enumerate(steps):
    y = 60 + i * 94
    circ(s, 110, y + 36, 22, A, A); s.t(110, y + 42, str(i + 1), 18, '#ffffff', 'bold')
    s.box(150, y, 520, 72, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 4: s.ar(410, y + 72, 410, y + 92, A2)
fig(slug, 'piping-and-instrumentation-diagram-how-to-read-flowchart',
    'how to read a P&ID flowchart: process lines, tags, instrument circles, line styles and loops',
    'Diagram by Instrumentation Blog of the five steps to read a piping and instrumentation diagram, from following process lines and tags to tracing each control loop.',
    'Piping and Instrumentation Diagram (P&ID)', s.svg())

s = S(450, 'P&ID instrument tag breakdown TT 01 and the three instrument location circle symbols')
s.head('P&ID Instrument Tag and Location Symbols', A2)
for x, big, l1, l2, l3 in ((180, 'T', 'First letter', 'measured variable', 'T = temperature'), (400, 'T', 'Next letter', 'device type', 'T = transmitter'),
                           (620, '01', 'Number', 'unique loop ID', 'traced on drawings')):
    rect(s, x - 60, 60, 120, 70, L, A2, 2.5, 8); s.t(x, 110, big, 36, A2, 'bold')
    s.t(x, 158, l1, 17, A, 'bold'); s.t(x, 181, l2, 17, A2); s.t(x, 204, l3, 17, GREY)
s.ln(40, 230, 760, 230, '#e5e7eb', 2)
s.t(400, 262, 'Instrument location', 19, A2, 'bold')
for x, kind, a, b in ((160, None, 'No line', 'Field mounted'), (400, 'solid', 'Solid line', 'Control room or panel'), (640, 'dot', 'Dotted line', 'Not normally accessible')):
    circ(s, x, 330, 42, '#ffffff', A2)
    if kind == 'solid': s.ln(x - 42, 330, x + 42, 330, A2, 2.5)
    if kind == 'dot': s.ln(x - 42, 330, x + 42, 330, A2, 2.5, '4 4')
    s.t(x, 322, 'TT', 17, A2, 'bold'); s.t(x, 352, '01', 17, A2)
    s.t(x, 402, a, 17, A, 'bold'); s.t(x, 425, b, 17, A2)
fig(slug, 'piping-and-instrumentation-diagram-tag-and-location-infographic',
    'P&ID instrument tag letters and circle symbols for field, control room and inaccessible location',
    'Diagram by Instrumentation Blog of a P&ID tag split into variable letter, device letter and loop number, and the circle with no line, solid line or dotted line for location.',
    'P&ID Instruments Location', s.svg())

if __name__ == '__main__': main()
