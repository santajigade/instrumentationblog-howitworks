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
def bowtie(s, x, y, c, sz=16, fill='#ffffff'):
    s.raw(f'<polygon points="{x-sz},{y-sz*0.75} {x-sz},{y+sz*0.75} {x+sz},{y-sz*0.75} {x+sz},{y+sz*0.75}" fill="{fill}" stroke="{c}" stroke-width="2.5"/>')
def no_contact(s, x, y, c, gap=40):
    s.ln(x, y - 18, x, y + 18, c, 3); s.ln(x + gap, y - 18, x + gap, y + 18, c, 3)
def nc_contact(s, x, y, c, gap=40):
    no_contact(s, x, y, c, gap); s.ln(x - 8, y + 20, x + gap + 8, y - 20, c, 3)

# ================= 1. HIPPS =================
slug = 'hipps-system-in-oil-and-gas'
A, A2, L = '#b91c1c', '#7f1d1d', '#fee2e2'

s = S(540, 'HIPPS loop with three pressure transmitters, 2oo3 logic solver and two shutdown valves in series protecting a low rated downstream section')
s.head('HIPPS in Oil and Gas: Loop Layout', A2)
s.box(30, 290, 130, 90, ['Gas well', 'high', 'pressure'], L, A2, size=17)
rect(s, 160, 322, 430, 26, '#e5e7eb', A2, 2.5)
rect(s, 590, 322, 160, 26, L, A2, 2.5)
s.ln(752, 308, 752, 362, A2, 7)
s.t(690, 300, 'Blocked outlet', 17, A2, 'bold')
for x, nm in [(220, 'PT A'), (290, 'PT B'), (360, 'PT C')]:
    s.ln(x, 257, x, 322, A2, 2.5)
    circ(s, x, 230, 28, '#ffffff', A2)
    s.t(x, 236, nm, 17, A2, 'bold')
    s.ln(x, 202, x, 140, A, 2.5, '6 5')
s.box(190, 70, 220, 70, ['Logic solver', '2oo3 voting'], L, A2, size=17)
s.pl([(410, 105), (530, 105), (530, 262)], A, 2.5, False, '6 5')
s.ln(450, 105, 450, 262, A, 2.5, '6 5')
s.t(490, 92, 'Trip signal', 17, A, 'bold')
for x, nm in [(450, 'XV1'), (530, 'XV2')]:
    s.ln(x, 286, x, 323, A2, 2.5)
    rect(s, x - 26, 262, 52, 26, '#ffffff', A2, 2.5, 4)
    s.t(x, 281, nm, 17, A2, 'bold')
    bowtie(s, x, 335, A2, 15)
s.t(490, 400, 'Two fast closing', 17, A2, 'bold'); s.t(490, 422, 'valves in series', 17, A2, 'bold')
s.t(670, 400, 'Protected low', 17, A2, 'bold'); s.t(670, 422, 'rated section', 17, A2, 'bold')
s.t(290, 400, 'Transmitters read', 17, GREY); s.t(290, 422, 'upstream pressure', 17, GREY)
s.box(30, 460, 740, 56, ['On high pressure the solenoids de energise and both valves close'], '#ffffff', A2, size=17, bold_first=False)
fig(slug, 'hipps-system-in-oil-and-gas-2oo3-loop-diagram',
    'HIPPS in oil and gas loop diagram with three pressure transmitters, logic solver and two valves',
    'Diagram by Instrumentation Blog of a HIPPS loop where three pressure transmitters vote 2oo3 in a logic solver that closes two fast closing valves in series to protect a low rated section.',
    'Understanding the HIPPS System in Oil and Gas', s.svg())

s = S(620, 'HIPPS workflow flowchart from screening and LOPA to SIS design, integrity management and final approval')
s.head('HIPPS Workflow: From LOPA to Approval', A2)
s.box(40, 56, 380, 64, ['1. Is HIPPS the right solution?', 'criteria met, relief options checked'], L, A2, size=17)
s.ar(230, 120, 230, 138, A2)
s.dia(230, 190, 280, 100, ['Relief valves', 'adequate?'], '#fff7e6', A2, 17)
s.ar(370, 190, 468, 190, A2); s.t(418, 180, 'Yes', 17, A2, 'bold')
s.box(470, 150, 300, 80, ['Use conventional', 'relief devices'], '#ffffff', A2, size=17)
s.ar(230, 240, 230, 258, A2); s.t(245, 255, 'No', 17, A2, 'bold', 'start')
steps = [['2. Perform LOPA', 'IPLs found, required SIL set'], ['3. Design as SIS lifecycle', 'SIF, redundancy, proof tests'],
         ['4. Integrity management', 'tracked, audited, tested'], ['5. Final review and approval', 'end user accepts, files updated']]
for i, ln in enumerate(steps):
    y = 260 + i * 84
    s.box(40, y, 380, 64, ln, L if i % 2 else '#ffffff', A2, size=17)
    if i < 3: s.ar(230, y + 64, 230, y + 82, A2)
s.ar(420, 544, 468, 544, A2)
s.box(470, 494, 300, 100, ['Registered in relief', 'registry with LOPA', 'scenario and SIF numbers'], '#ffffff', A, size=17)
s.box(470, 290, 300, 150, ['LOPA decides', 'consequence severity', 'initiating frequency', 'risk reduction needed'], '#ffffff', A, size=17)
fig(slug, 'hipps-system-in-oil-and-gas-workflow-flowchart',
    'HIPPS system in oil and gas workflow flowchart from LOPA to final review and approval',
    'Diagram by Instrumentation Blog of the five step HIPPS workflow, from checking whether relief valves are adequate through LOPA, SIS design and integrity management to final approval.',
    'HIPPS Workflow Explained Step-by-Step', s.svg())

s = S(470, 'HIPPS three main components infographic: transmitters, logic solver and final elements with trip sequence')
s.head('What Is HIPPS: Sense, Decide, Act', A2)
cards = [('Sense', ['3 pressure transmitters', 'measure line pressure', '2oo3 voting']),
         ('Decide', ['SIL rated logic solver', 'compares with setpoint', 'sends the trip']),
         ('Act', ['2 shutdown valves', 'in series, fail safe', 'actuators and SOVs'])]
for i, (big, lines) in enumerate(cards):
    x = 30 + i * 255
    card(s, x, 60, 230, 150, big, lines, A if i != 1 else A2, L if i == 1 else '#ffffff')
    if i < 2: s.ar(x + 232, 135, x + 253, 135, A2)
s.t(400, 250, 'How the loop acts', 20, A2, 'bold')
s.ln(100, 285, 700, 285, A2, 2.5)
for i, (a, b) in enumerate([('Pressure', 'rises'), ('Vote', 'confirms'), ('Solenoids', 'de energise'), ('Valves', 'close'), ('Manual', 'reset')]):
    x = 100 + i * 150
    num(s, x, 285, i + 1, A)
    s.t(x, 325, a, 17, A2, 'bold'); s.t(x, 347, b, 17, GREY)
s.box(30, 380, 740, 66, ['SIL set by LOPA, usually SIL 3 under IEC 61511', 'every component needs regular proof testing'], L, A2, size=17)
fig(slug, 'hipps-system-in-oil-and-gas-components-infographic',
    'What is HIPPS in oil and gas: sensors, logic solver and shutdown valves infographic',
    'Diagram by Instrumentation Blog of the three HIPPS components, sense, decide and act, with the five step trip sequence and the SIL requirement set by LOPA.',
    'HIPPS Meaning and Its Three Main Components', s.svg())

# ================= 2. Bubbler =================
slug = 'bubbler-level-measurement-purge'
A, A2, L = '#0e7490', '#164e63', '#cffafe'

s = S(560, 'Bubbler level measurement setup with air supply, regulator, purge rotameter, dip tube in an open tank and pressure transmitter')
s.head('Bubbler Level Measurement: Dip Tube Setup', A2)
s.box(30, 112, 110, 56, ['Air or', 'N2'], L, A2, size=17)
s.box(170, 112, 130, 56, ['Regulator'], '#ffffff', A2, size=17)
s.box(330, 112, 120, 56, ['Purge', 'rotameter'], L, A2, size=17)
s.ar(140, 140, 168, 140, A2); s.ar(300, 140, 328, 140, A2)
s.ln(450, 140, 600, 140, A2, 3)
s.box(600, 112, 170, 56, ['Pressure', 'transmitter'], '#ffffff', A2, size=17)
dot(s, 560, 140, A2, 6)
rect(s, 362, 270, 296, 248, L, L, 0)
s.pl([(360, 210), (360, 520), (660, 520), (660, 210)], A2, 3, False)
s.ln(360, 270, 660, 270, A, 2.5)
s.ln(560, 140, 560, 495, A2, 4)
for bx, by, r in [(552, 486, 5), (548, 466, 6), (556, 444, 5), (549, 422, 6), (557, 398, 5)]: circ(s, bx, by, r, '#ffffff', A, 2)
s.ln(380, 495, 545, 495, GREY, 2, '6 5'); s.ln(575, 495, 658, 495, GREY, 2, '6 5')
s.ar(430, 380, 430, 274, A2); s.ar(430, 385, 430, 491, A2)
s.t(442, 390, 'h = 2.00 m', 17, A2, 'bold', 'start')
s.t(612, 340, 'SG 1.25', 17, A2, 'bold')
s.ln(640, 495, 640, 520, A2, 2.5)
s.t(672, 505, '0.10 m', 17, A2, 'bold', 'start'); s.t(672, 527, 'tip gap', 17, GREY, 'normal', 'start')
s.t(685, 194, 'reads 24.5 kPa', 17, A2, 'bold')
s.box(30, 230, 300, 100, ['Supply pressure', 'about 10 psi above', 'max line pressure'], '#ffffff', A2, size=17)
s.box(30, 350, 300, 100, ['Purge rotameter', 'standard 2 SCFH', 'small steady flow'], '#ffffff', A2, size=17)
s.box(30, 470, 300, 72, ['Tubing at least', '6 mm bore'], '#ffffff', A2, size=17)
fig(slug, 'bubbler-level-measurement-dip-tube-purge-diagram',
    'Bubbler level measurement diagram of an open tank dip tube with purge rotameter and transmitter',
    'Diagram by Instrumentation Blog of a bubbler on an open tank, where purge gas bubbles from the dip tube tip and the transmitter reads 24.5 kPa back pressure as 2.00 m of liquid.',
    'How the Dip Tube System Works', s.svg())

s = S(570, 'Five step bubbler commissioning flowchart with verification decision')
s.head('5 Steps to Commission a Bubbler', A2)
steps = [['1. Check the gas', 'dry, oil free air or nitrogen'], ['2. Cut a notched tip', 'slanted end, small regular bubbles'],
         ['3. Set purge flow', 'just enough to bubble steadily'], ['4. Zero with tank empty', 'or with tip above the liquid'],
         ['5. Verify at two levels', 'compare with dip or gauge glass']]
for i, ln in enumerate(steps):
    y = 60 + i * 82
    s.box(40, y, 360, 62, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 4: s.ar(220, y + 62, 220, y + 80, A2)
s.ar(400, 419, 458, 419, A2)
s.dia(600, 419, 280, 110, ['Readings', 'agree?'], '#fff7e6', A2, 18)
s.ar(600, 364, 600, 292, A2); s.t(615, 335, 'No', 17, A2, 'bold', 'start')
s.box(440, 200, 330, 90, ['Check purge flow,', 'tube tip for blockage,', 'air dew point'], '#ffffff', A, size=17)
s.pl([(440, 255), (402, 255)], A2, 2.5)
s.ar(600, 474, 600, 498, A2); s.t(615, 492, 'Yes', 17, A2, 'bold', 'start')
s.box(440, 500, 330, 50, ['Bubbler in service'], L, A2, size=18)
s.box(440, 60, 330, 110, ['Why dry gas?', 'wet air can freeze in', 'tubing; oil coats the tip'], '#ffffff', A2, size=17)
fig(slug, 'bubbler-level-measurement-commissioning-steps-flowchart',
    'bubbler commissioning flowchart: dry gas, notched tip, purge flow, zero and verify',
    'Diagram by Instrumentation Blog of the five steps to commission a bubbler, from checking the gas and cutting the tip to setting purge flow, zeroing and verifying at two levels.',
    '5 Simple Steps to Commission a Bubbler', s.svg())

s = S(470, 'Bubbler level formula card with worked example 24.5 kPa and SG 1.25 giving 2.10 m above floor')
s.head('Bubbler Level Formula: Worked Example', A2)
s.box(40, 58, 720, 70, ['h = P ÷ (SG × 9.807)', 'P in kPa, h in m above the tube tip'], L, A2, size=18)
cards = [('24.5 kPa', ['back pressure', 'SG 1.25']), ('12.26', ['1.25 × 9.807', 'kPa per metre']),
         ('2.00 m', ['24.5 ÷ 12.26', 'above tube tip']), ('2.10 m', ['plus 0.10 m tip', 'above floor'])]
for i, (big, lines) in enumerate(cards):
    x = 40 + i * 185
    card(s, x, 148, 170, 132, big, lines, A if i < 3 else A2, L if i == 3 else '#ffffff', 24)
    if i < 3: s.ar(x + 171, 214, x + 184, 214, A2)
s.box(40, 305, 350, 140, ['Density error', 'SG up 5 percent', 'reads about 5 percent low', 'add a second dip tube'], '#ffffff', A2, size=17)
s.box(410, 305, 350, 140, ['Blocked tube', 'reading rises, never falls', 'loss of air reads zero', 'use high flow blowback'], '#ffffff', A2, size=17)
fig(slug, 'bubbler-level-measurement-formula-example-infographic',
    'bubbler level formula worked example from 24.5 kPa back pressure to 2.10 m tank level',
    'Diagram by Instrumentation Blog of the bubbler level formula worked for 24.5 kPa and SG 1.25, giving 2.00 m above the tip and 2.10 m above the floor, with density and blockage errors.',
    'Bubbler Level Formula and Density', s.svg())

# ================= 3. Emergency stop =================
slug = 'emergency-stop-push-buttons'
A, A2, L = '#c2410c', '#7c2d12', '#ffedd5'

s = S(530, 'Emergency stop control circuit with NC stop contact, start button, holding contact and contactor coil, plus motor power circuit')
s.head('Emergency Stop Circuit with NC Contact', A2)
s.t(70, 72, 'Control circuit', 18, A2, 'bold', 'start')
s.ln(70, 90, 70, 300, A2, 4); s.ln(730, 90, 730, 300, A2, 4)
s.t(70, 322, 'Supply', 17, GREY, 'normal', 'middle'); s.t(730, 322, '0 V', 17, GREY)
s.ln(70, 170, 150, 170, A2); nc_contact(s, 150, 170, RED); s.ln(190, 170, 330, 170, A2)
no_contact(s, 330, 170, A2); s.ln(370, 170, 576, 170, A2)
circ(s, 600, 170, 24, L, A2); s.t(600, 176, 'K', 18, A2, 'bold'); s.ln(624, 170, 730, 170, A2)
s.t(170, 132, 'E stop (NC)', 17, RED, 'bold'); s.t(350, 132, 'Start (NO)', 17, A2, 'bold'); s.t(600, 132, 'Contactor coil', 17, A2, 'bold')
s.pl([(270, 170), (270, 250), (330, 250)], A2, 2.5, False); no_contact(s, 330, 250, A2); s.pl([(370, 250), (430, 250), (430, 170)], A2, 2.5, False)
dot(s, 270, 170, A2); dot(s, 430, 170, A2)
s.t(350, 292, 'Holding contact K', 17, A2, 'bold')
s.ln(30, 345, 770, 345, GREY, 2, '8 6')
s.t(70, 378, 'Power circuit', 18, A2, 'bold', 'start')
s.box(60, 395, 180, 60, ['3 phase supply'], '#ffffff', A2, size=17)
s.ln(240, 425, 330, 425, A2, 3); no_contact(s, 330, 425, A2); s.ln(370, 425, 528, 425, A2, 3)
circ(s, 560, 425, 32, L, A2); s.t(560, 432, 'M', 20, A2, 'bold')
s.t(350, 395, 'K main contacts', 17, A2, 'bold'); s.t(640, 432, 'Motor', 17, A2, 'bold', 'start')
s.t(400, 505, 'Press E stop or break a wire: coil K drops and the motor stops', 17, GREY)
fig(slug, 'emergency-stop-nc-contact-circuit-diagram',
    'Emergency stop circuit diagram with NC contact, start button, holding contact and contactor coil',
    'Diagram by Instrumentation Blog of an emergency stop wired as a normally closed contact in series with the start button and holding contact feeding contactor coil K, which switches the motor.',
    'Logical View of a Typical Emergency Stop Circuit', s.svg())

s = S(590, 'Emergency stop shutdown flowchart showing that pressing the button or a broken wire both open the NC circuit')
s.head('How an Emergency Stop Shuts Down a Machine', A2)
s.box(40, 58, 320, 60, ['E stop pressed'], L, A2, size=18)
s.box(440, 58, 320, 60, ['Wire breaks or', 'terminal loosens'], '#ffffff', RED, size=17)
s.pl([(200, 118), (200, 138), (380, 138), (380, 158)], A2)
s.pl([(600, 118), (600, 138), (420, 138), (420, 158)], RED)
chain = [['NC contact opens'], ['Control circuit breaks'], ['Contactor coil de energises'], ['Power to motor removed'], ['Machine stops, fault shown']]
for i, ln in enumerate(chain):
    y = 160 + i * 86
    s.box(210, y, 380, 56, ln, L if i in (0, 4) else '#ffffff', A2, size=18)
    if i < 4: s.ar(400, y + 56, 400, y + 84, A2)
s.box(620, 300, 150, 120, ['Hardwired', 'works even', 'if the PLC', 'freezes'], '#ffffff', A, size=17)
s.box(30, 300, 160, 120, ['Fail safe', 'fault is', 'not hidden'], '#ffffff', A, size=17)
fig(slug, 'emergency-stop-shutdown-sequence-flowchart',
    'emergency stop button shutdown sequence flowchart from NC contact opening to machine stop',
    'Diagram by Instrumentation Blog of the emergency stop sequence, where pressing the button or a broken wire opens the NC circuit, drops the contactor and removes motor power.',
    'How an Emergency Stop Circuit Works', s.svg())

s = S(530, 'NC versus NO contact comparison for emergency stop push buttons')
s.head('NC vs NO Contacts for Emergency Stop', A2)
s.box(260, 58, 250, 52, ['NC contact'], '#dcfce7', GREEN, size=20)
s.box(520, 58, 250, 52, ['NO contact'], '#fee2e2', RED, size=20)
rows = [('Healthy state', ['Current flows', 'circuit closed'], ['No current', 'circuit open']),
        ('Button pressed', ['Opens, coil drops', 'machine stops'], ['Closes, needs a', 'signal to stop']),
        ('Broken wire', ['Machine stops,', 'fault revealed'], ['Stays hidden until', 'a real emergency']),
        ('Used for', ['E stop, safety doors,', 'interlocks'], ['Start, reset,', 'acknowledge'])]
for i, (lab, nc, no) in enumerate(rows):
    y = 122 + i * 88
    s.box(30, y, 220, 76, [lab], L, A2, size=18)
    s.box(260, y, 250, 76, nc, '#ffffff', GREEN, size=17, bold_first=False)
    s.box(520, y, 250, 76, no, '#ffffff', RED, size=17, bold_first=False)
s.box(30, 480, 740, 40, ['Two NC contacts can feed channel A and B of a safety relay'], L, A2, size=17, bold_first=False)
fig(slug, 'emergency-stop-nc-vs-no-contacts-infographic',
    'NC vs NO contact comparison for emergency stop push buttons with broken wire behaviour',
    'Diagram by Instrumentation Blog comparing normally closed and normally open contacts for an emergency stop in the healthy state, when pressed, with a broken wire and in typical use.',
    'Why Normally Open Contacts Are Unsafe for Emergency Stop', s.svg())

# ================= 4. Flow meter factors =================
slug = '13-important-factors-affecting-flow-meter-readings-and-their-solutions'
A, A2, L = '#7c3aed', '#4c1d95', '#ede9fe'

s = S(440, 'Flow meter installation with elbow, 10D upstream straight run, meter, 5D downstream run and valve')
s.head('Flow Meter Straight Run: 10D Up, 5D Down', A2)
rect(s, 60, 90, 30, 150, L, A2, 2.5)
rect(s, 60, 210, 640, 30, L, A2, 2.5)
rect(s, 62, 205, 26, 33, L, L, 0)
s.ar(75, 110, 75, 190, A2); s.t(100, 140, 'Flow', 17, A2, 'bold', 'start')
rect(s, 390, 188, 60, 74, A, A2, 2.5, 6)
bowtie(s, 640, 225, A2, 15)
for x in (90, 390, 450, 600): s.ln(x, 160, x, 205, GREY, 2, '5 4')
s.ar(240, 175, 92, 175, A2); s.ar(240, 175, 388, 175, A2); s.t(240, 162, '10D upstream', 17, A2, 'bold')
s.ar(525, 175, 452, 175, A2); s.ar(525, 175, 598, 175, A2); s.t(525, 162, '5D downstream', 17, A2, 'bold')
s.ln(700, 210, 740, 210, GREY, 2, '4 3'); s.ln(700, 240, 740, 240, GREY, 2, '4 3'); s.ar(730, 190, 730, 208, A2); s.ar(730, 260, 730, 242, A2); s.t(748, 232, 'D', 18, A2, 'bold', 'start')
s.t(75, 268, 'Elbow', 17, GREY); s.t(420, 285, 'Meter', 17, A2, 'bold'); s.t(640, 268, 'Valve', 17, GREY)
s.box(40, 320, 350, 100, ['Too close to a bend', 'swirl and turbulence', 'unstable reading'], '#fee2e2', RED, size=17)
s.box(410, 320, 350, 100, ['Fix', 'about 10 × D upstream', 'about 5 × D downstream'], '#ffffff', A2, size=17)
fig(slug, 'factors-affecting-flow-meter-readings-straight-run-diagram',
    'flow meter installation diagram with 10D upstream and 5D downstream straight pipe run',
    'Diagram by Instrumentation Blog of a flow meter installed with about 10 pipe diameters of straight run upstream of the meter and 5 diameters downstream, away from bends and valves.',
    '5. Improper Installation', s.svg())

s = S(590, 'Flow meter reading troubleshooting flowchart checking wiring, signal scaling, firmware and then process causes')
s.head('Unstable Flow Meter Reading: Diagnostic Check', A2)
s.box(80, 52, 300, 50, ['Reading unstable'], L, A2, size=18)
s.ar(230, 102, 230, 118, A2)
ds = [(170, ['Wiring and', 'terminals OK?'], ['Fix loose terminal', 'or broken cable']),
      (300, ['Signal scaling', 'correct?'], ['Correct scaling', 'and configuration']),
      (430, ['Firmware and', 'settings verified?'], ['Update firmware,', 'restore backup'])]
for i, (cy, q, fix) in enumerate(ds):
    s.dia(230, cy, 300, 100, q, '#fff7e6', A2, 17)
    s.ar(380, cy, 438, cy, A2); s.t(409, cy - 10, 'No', 17, A2, 'bold')
    s.box(440, cy - 40, 320, 80, fix, '#ffffff', A, size=17)
    s.ar(230, cy + 50, 230, cy + 78, A2); s.t(245, cy + 70, 'Yes', 17, A2, 'bold', 'start')
s.box(40, 510, 720, 60, ['Check the process', 'air bubbles, vibration, pulsation, temperature, fouling'], L, A2, size=17)
fig(slug, 'factors-affecting-flow-meter-readings-troubleshooting-flowchart',
    'unstable flow meter reading troubleshooting flowchart for wiring, scaling and firmware checks',
    'Diagram by Instrumentation Blog of a systematic check for unstable flow readings, testing wiring, signal scaling and firmware settings before looking at process causes.',
    '13. Human and Instrumentation Errors', s.svg())

s = S(560, 'Thirteen factors affecting flow meter readings with the fix for each')
s.head('13 Factors Affecting Flow Meter Readings', A2)
items = [('1. Fluid properties', 'density compensation'), ('2. Air bubbles', 'air eliminator, vent'), ('3. Pipe vibration', 'damping supports'),
         ('4. Pulsating flow', 'pulse dampener'), ('5. Installation', '10D up, 5D down'), ('6. Temperature', 'temp compensation'),
         ('7. Electrical noise', 'shielded cable, ground'), ('8. Wear and tear', 'periodic inspection'), ('9. Calibration', 'traceable schedule'),
         ('10. Pressure swings', 'pressure dampers'), ('11. Fouling', 'clean and flush'), ('12. Software', 'update firmware'),
         ('13. Human errors', 'diagnostic check')]
for i, (t1, t2) in enumerate(items):
    r, c = divmod(i, 3)
    if i == 12: c = 1
    x = 30 + c * 250; y = 58 + r * 96
    s.box(x, y, 240, 82, [t1, t2], L if (r + c) % 2 == 0 else '#ffffff', A2 if (r + c) % 2 == 0 else A, size=17)
fig(slug, 'factors-affecting-flow-meter-readings-13-fixes-infographic',
    'Factors affecting flow meter readings infographic with 13 causes and the fix for each',
    'Diagram by Instrumentation Blog of the 13 factors affecting flow meter readings, from fluid properties and air bubbles to software and human errors, each paired with its solution.',
    'Factors affecting flow meter readings - Introduction', s.svg())

# ================= 5. Tri state buffer =================
slug = 'tri-state-buffer-high-impedance'
A, A2, L = '#a16207', '#713f12', '#fef9c3'

s = S(520, 'CMOS tri state output stage shown as P and N switches for output high, output low and high impedance')
s.head('Tri State Buffer Output: High, Low and Z', A2)
panels = [(140, 'Output high', True, False, 'drives H'), (400, 'Output low', False, True, 'drives L'), (660, 'High Z', False, False, 'floats, Z')]
for cx, title, pon, non, res in panels:
    s.t(cx, 74, title, 20, A2, 'bold')
    s.t(cx, 102, 'VCC', 17, GREY)
    s.ln(cx, 108, cx, 130, A2, 3)
    dot(s, cx, 130, A2, 4); dot(s, cx, 185, A2, 4)
    if pon: s.ln(cx, 130, cx, 185, GREEN, 4)
    else: s.ln(cx, 130, cx + 26, 178, RED, 4)
    s.ln(cx, 185, cx, 285, A2, 3)
    dot(s, cx, 235, A2, 6)
    s.ln(cx, 235, cx + 80, 235, A2, 3); s.t(cx + 90, 241, 'Y', 18, A2, 'bold', 'start')
    dot(s, cx, 285, A2, 4); dot(s, cx, 340, A2, 4)
    if non: s.ln(cx, 285, cx, 340, GREEN, 4)
    else: s.ln(cx, 285, cx + 26, 333, RED, 4)
    s.ln(cx, 340, cx, 362, A2, 3); ground(s, cx, 362, A2)
    s.t(cx - 14, 164, 'P on' if pon else 'P off', 17, GREEN if pon else RED, 'bold', 'end')
    s.t(cx - 14, 318, 'N on' if non else 'N off', 17, GREEN if non else RED, 'bold', 'end')
    s.t(cx, 420, res, 18, A2, 'bold')
for x in (270, 530): s.ln(x, 60, x, 430, '#d1d5db', 2, '6 5')
s.box(30, 450, 740, 52, ['High Z leakage: ±0.5 µA at 25 °C, ±5 µA at 85 °C (74HC125)'], L, A2, size=17, bold_first=False)
fig(slug, 'tri-state-buffer-high-impedance-output-diagram',
    'tri state buffer output stage diagram showing high, low and high impedance Z states',
    'Diagram by Instrumentation Blog of a CMOS tri state output as two switches, with the P side on for high, the N side on for low and both off for the high impedance state.',
    'How the High Impedance State Works', s.svg())

s = S(520, 'Shared bus flowchart with address decode, single enable check, data read and bus release')
s.head('Sharing a Bus With Tri State Buffers', A2)
s.box(40, 55, 380, 62, ['Address decoded', 'logic selects one device'], L, A2, size=17)
s.ar(230, 117, 230, 133, A2)
s.dia(230, 185, 300, 100, ['Only one', 'enable active?'], '#fff7e6', A2, 17)
s.ar(380, 185, 448, 185, A2); s.t(414, 175, 'No', 17, A2, 'bold')
s.box(450, 140, 320, 90, ['Bus contention', 'two outputs fight,', 'fix enable timing'], '#fee2e2', RED, size=17)
s.ar(230, 235, 230, 258, A2); s.t(245, 253, 'Yes', 17, A2, 'bold', 'start')
chain = [['Selected buffer drives', 'all other outputs in Z'], ['Data read', 'receiver latches on clock edge'], ['Enable removed', 'bus released for next device']]
for i, ln in enumerate(chain):
    y = 260 + i * 84
    s.box(40, y, 380, 62, ln, '#ffffff' if i % 2 == 0 else L, A2, size=17)
    if i < 2: s.ar(230, y + 62, 230, y + 82, A2)
s.pl([(40, 459), (20, 459), (20, 86), (38, 86)], A2)
s.box(450, 270, 320, 190, ['Quick tip', 'leave a gap between', 'one device releasing', 'and the next driving;', 'enable time is about', '15 ns for the 74HC125'], '#ffffff', A, size=17)
fig(slug, 'tri-state-buffer-bus-sharing-flowchart',
    'Tri state buffer bus sharing flowchart with one enable active and others in high Z',
    'Diagram by Instrumentation Blog of the shared bus cycle, where the address decoder enables one tri state buffer, the others stay in Z and the bus is released after the read.',
    'Sharing a Bus Without Collisions', s.svg())

s = S(510, 'Pull resistor formula card with 25 kilohm limit and 1100 ns idle rise time example for a tri state bus')
s.head('Sizing the Pull Resistor on a Tri State Bus', A2)
s.box(30, 58, 360, 100, ['Largest pull resistor', 'R max = ΔV ÷ (n × I leak)'], L, A2, size=18)
s.box(410, 58, 360, 100, ['Idle rise time', 't = 2.2 × R × C bus'], L, A2, size=18)
s.box(30, 176, 360, 180, ['Example 1', 'n = 8, I leak = 5 µA', 'ΔV = 1.0 V', 'R max = 1.0 ÷ (8 × 5 µA)', '= 25 kΩ'], '#ffffff', A, size=18)
s.box(410, 176, 360, 180, ['Rise time', 'R = 10 kΩ, C = 50 pF', 't = 2.2 × 10 kΩ × 50 pF', '= 1100 ns'], '#ffffff', A, size=18)
s.box(30, 376, 740, 110, ['Too large: 100 kΩ', 'leakage can drop the idle level by up to 4 V', 'rise time 11 µs, so 10 kΩ is safer'], '#fee2e2', RED, size=17)
fig(slug, 'tri-state-buffer-pull-resistor-infographic',
    'pull up resistor sizing for a tri state bus: 25 kΩ limit, 1100 ns rise time',
    'Diagram by Instrumentation Blog of the pull resistor formulas for a floating bus, worked for 8 devices at 5 µA leakage giving 25 kΩ maximum and 1100 ns rise time with 10 kΩ.',
    'Floating Bus Lines and Pull Resistors', s.svg())

# ================= 6. Magnetic proximity sensors =================
slug = 'magnetic-proximity-sensors'
A, A2, L = '#be185d', '#831843', '#fce7f3'

s = S(500, 'Reed switch closing near a magnet and Hall effect plate producing a voltage across a current carrying plate')
s.head('How Magnetic Proximity Sensors Work', A2)
s.t(210, 78, 'Reed switch', 20, A2, 'bold'); s.t(600, 78, 'Hall effect sensor', 20, A2, 'bold')
s.raw(f'<rect x="70" y="150" width="280" height="60" rx="30" fill="#f0f9ff" stroke="{A2}" stroke-width="2.5"/>')
s.ln(40, 176, 222, 176, A2, 4); s.ln(380, 184, 198, 184, A2, 4)
s.t(210, 135, 'Glass tube', 17, A2, 'bold')
rect(s, 130, 262, 80, 46, '#fecaca', A2, 2.5); rect(s, 210, 262, 80, 46, '#bfdbfe', A2, 2.5)
s.t(170, 292, 'N', 18, A2, 'bold'); s.t(250, 292, 'S', 18, A2, 'bold')
s.ar(210, 258, 210, 218, A)
s.t(210, 336, 'Permanent magnet', 17, GREY)
s.t(210, 380, 'Field pulls the reeds', 17, A2, 'bold'); s.t(210, 402, 'together, circuit closes', 17, A2, 'bold')
s.ln(400, 60, 400, 420, '#d1d5db', 2, '6 5')
rect(s, 490, 150, 200, 100, L, A2, 2.5)
for bx, by in [(540, 180), (640, 180), (540, 222), (640, 222)]:
    circ(s, bx, by, 9, '#ffffff', A, 2); s.ln(bx - 6, by - 6, bx + 6, by + 6, A, 2); s.ln(bx - 6, by + 6, bx + 6, by - 6, A, 2)
s.ar(590, 104, 590, 148, A2); s.t(604, 124, 'I', 18, A2, 'bold', 'start')
s.ar(590, 252, 590, 282, A2)
s.pl([(490, 200), (455, 200), (455, 335), (568, 335)], A2, 2.5, False)
s.pl([(690, 200), (725, 200), (725, 335), (612, 335)], A2, 2.5, False)
circ(s, 590, 335, 22, '#ffffff', A2); s.t(590, 342, 'V', 18, A2, 'bold')
s.t(590, 384, 'Field B into the plate', 17, A2, 'bold'); s.t(590, 406, 'gives a Hall voltage', 17, A2, 'bold')
s.box(30, 430, 740, 50, ['Both detect a magnet without any physical contact'], L, A2, size=17, bold_first=False)
fig(slug, 'magnetic-proximity-sensors-reed-and-hall-diagram',
    'magnetic proximity sensor working diagram of a reed switch and a Hall effect sensor',
    'Diagram by Instrumentation Blog of two magnetic proximity sensors, a reed switch whose reeds close near a magnet and a Hall effect plate that gives a voltage in a magnetic field.',
    'Types of Magnetic Proximity Sensors', s.svg())

s = S(540, 'Seven step selection flowchart for magnetic proximity sensor specifications')
s.head('Choosing a Magnetic Proximity Sensor', A2)
steps = [['1. Sensing range', 'max distance to detect magnet'], ['2. Switching frequency', 'how fast it switches on and off'],
         ['3. Output type', 'digital ON/OFF or analog'], ['4. Operating voltage', '5 V, 12 V or 24 V DC'],
         ['5. Temperature range', 'ambient the sensor handles'], ['6. Housing material', 'plastic or metal'], ['7. Mounting style', 'flush or non flush']]
for i, ln in enumerate(steps):
    y = 56 + i * 66
    s.box(40, y, 400, 54, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 6: s.ar(240, y + 54, 240, y + 64, A2)
s.box(490, 120, 280, 170, ['Match type to job', 'Reed: door sensing', 'Hall: speed, motors', 'Magnetostrictive:', 'cylinder position'], '#ffffff', A, size=17)
s.ar(440, 479, 488, 479, A2)
s.box(490, 450, 280, 58, ['Order the sensor'], L, A2, size=18)
fig(slug, 'magnetic-proximity-sensors-selection-flowchart',
    'magnetic proximity sensor selection flowchart from sensing range to mounting style',
    'Diagram by Instrumentation Blog of seven specifications to check when choosing a magnetic proximity sensor, from sensing range and switching frequency to housing and mounting style.',
    'Magnetic Proximity Sensor Specifications', s.svg())

s = S(500, 'Magnetic proximity sensor applications in automotive, automation, security, electronics, medical, elevators and railways')
s.head('Where Magnetic Proximity Sensors Are Used', A2)
apps = [('Automotive', 'speed, gear position,', 'crankshaft and camshaft'), ('Industrial automation', 'parts on lines,', 'robot arm positioning'),
        ('Security systems', 'door and window', 'open or close'), ('Consumer electronics', 'phone and laptop', 'lid closure'),
        ('Medical equipment', 'safe contactless', 'motion sensing'), ('Elevators and doors', 'door fully open', 'or fully closed'),
        ('Railways', 'moving parts and', 'safety mechanisms'), ('Why magnetic?', 'no contact, works in', 'dirty, harsh areas')]
for i, (t1, a, b) in enumerate(apps):
    r, c = divmod(i, 2)
    x = 30 + c * 385; y = 56 + r * 108
    s.box(x, y, 355, 96, [t1, a, b], A2 if i == 7 else (L if (r + c) % 2 == 0 else '#ffffff'), A2, '#ffffff' if i == 7 else '#1a2b4a', size=17)
fig(slug, 'magnetic-proximity-sensors-applications-infographic',
    'Magnetic proximity sensors applications in cars, automation, security, phones, lifts and railways',
    'Diagram by Instrumentation Blog of where magnetic proximity sensors are used, from automotive speed sensing and assembly lines to door security, laptop lids, elevators and railways.',
    'Magnetic Proximity Sensor Applications', s.svg())

# ================= 7. Interface level =================
slug = 'interface-level-measurement'
A, A2, L = '#15803d', '#14532d', '#dcfce7'

s = S(560, 'Oil and water separator vessel with gas, oil, rag layer and water, and a guided wave radar probe')
s.head('Interface Level Measurement in a Separator', A2)
rect(s, 250, 100, 250, 400, '#ffffff', A2, 3, 18)
rect(s, 252, 190, 246, 120, '#fde68a', '#fde68a', 0)
rect(s, 252, 310, 246, 35, '#d6d3d1', '#d6d3d1', 0)
rect(s, 252, 345, 246, 152, '#bfdbfe', '#bfdbfe', 0, 16)
rect(s, 252, 345, 246, 20, '#bfdbfe', '#bfdbfe', 0)
s.ln(252, 190, 498, 190, A2, 2.5); s.ln(252, 327, 498, 327, A2, 2.5, '6 4')
rect(s, 340, 62, 70, 36, L, A2, 2.5, 4); s.t(375, 86, 'GWR', 17, A2, 'bold')
s.ln(375, 98, 375, 485, A2, 4)
s.ar(390, 188, 420, 160, A); s.ar(390, 325, 420, 297, A)
s.t(520, 150, 'Gas', 18, A2, 'bold', 'start')
s.t(520, 245, 'Oil: SG 0.75 to 0.90', 17, A2, 'bold', 'start'); s.t(520, 268, 'dielectric about 2', 17, GREY, 'normal', 'start')
s.t(520, 333, 'Rag (emulsion) layer', 17, A2, 'bold', 'start')
s.t(520, 410, 'Water: SG 1.00', 17, A2, 'bold', 'start'); s.t(520, 433, 'dielectric about 80', 17, GREY, 'normal', 'start')
s.t(235, 196, 'Total level', 17, A2, 'bold', 'end'); s.t(235, 333, 'Interface', 17, A2, 'bold', 'end')
s.t(235, 356, 'level', 17, A2, 'bold', 'end')
s.t(400, 535, 'Radar echoes return from both dielectric steps', 17, GREY)
fig(slug, 'interface-level-measurement-oil-water-separator-diagram',
    'Interface level measurement diagram of an oil water separator with rag layer and radar probe',
    'Diagram by Instrumentation Blog of a separator holding gas, oil, a rag layer and water, where a guided wave radar probe returns echoes from the total level and the interface.',
    'What Is an Interface in a Process Tank?', s.svg())

s = S(590, 'Interface level technology selection flowchart covering ultrasonic, multi parameter, gamma, guided wave radar and displacer')
s.head('Choosing an Interface Level Technology', A2)
s.box(70, 52, 300, 48, ['Two layers in a vessel'], L, A2, size=18)
s.ar(220, 100, 220, 108, A2)
ds = [(160, ['Solid and liquid', '(sludge, sediment)?'], ['Ultrasonic', 'time of flight echo']),
      (290, ['Thick or variable', 'rag layer?'], ['Multi parameter GWR', 'plus capacitance;', 'gamma if no nozzles']),
      (420, ['Dielectric step', '10 or more?'], ['Guided wave radar', 'total and interface'])]
for cy, q, ans in ds:
    s.dia(220, cy, 320, 100, q, '#fff7e6', A2, 17)
    s.ar(380, cy, 468, cy, A2); s.t(424, cy - 10, 'Yes', 17, A2, 'bold')
    s.box(470, cy - 45, 300, 90, ans, '#ffffff', A, size=17)
    s.ar(220, cy + 50, 220, cy + 78, A2); s.t(235, cy + 70, 'No', 17, A2, 'bold', 'start')
s.box(40, 500, 360, 70, ['Displacer or DP cell', 'needs stable, known densities'], L, A2, size=17)
s.box(470, 500, 300, 70, ['Also consider capacitance', 'for conductive water under oil'], '#ffffff', A2, size=17)
fig(slug, 'interface-level-measurement-technology-selection-flowchart',
    'interface level technology selection flowchart for rag layer, dielectric step and solids',
    'Diagram by Instrumentation Blog of a selection path for interface level measurement, choosing between ultrasonic, multi parameter radar, gamma, guided wave radar and displacer or DP cell.',
    'Interface Level Measurement Technology Selection Guide', s.svg())

s = S(510, 'Seven interface level technologies compared by principle, rag layer handling and cost, plus the oil water density difference')
s.head('7 Interface Level Technologies at a Glance', A2)
techs = [('1. Float and displacer', 'buoyant force change', 'very low cost, no rag'), ('2. Capacitance', 'dielectric 2 oil, 80 water', 'low to medium cost'),
         ('3. Guided wave radar', 'echo time, both levels', 'needs dielectric step 10'), ('4. Multi parameter', 'radar plus capacitance', 'handles thick rag'),
         ('5. Gamma radiometric', 'absorption, non invasive', 'very high cost'), ('6. Ultrasonic', 'sound echo, 40 to 200 kHz', 'solid and liquid only'),
         ('7. DP, sight glass, bubbler', 'hydrostatic head', 'very low cost'), ('Density difference', 'oil and water 0.10 to 0.25', 'heavy oil only 0.07')]
for i, (t1, a, b) in enumerate(techs):
    r, c = divmod(i, 2)
    x = 30 + c * 385; y = 56 + r * 110
    s.box(x, y, 355, 96, [t1, a, b], A2 if i == 7 else (L if (r + c) % 2 == 0 else '#ffffff'), A2, '#ffffff' if i == 7 else '#1a2b4a', size=17)
fig(slug, 'interface-level-measurement-7-technologies-infographic',
    'seven interface level measurement technologies compared by principle, rag layer and cost',
    'Diagram by Instrumentation Blog comparing seven interface level technologies, from displacers and capacitance to guided wave radar, gamma and ultrasonic, with the oil and water density difference.',
    '7 Technologies Used for Interface Level Measurement', s.svg())

# ================= 8. Phase angle =================
slug = 'phase-angle-in-ac-circuits'
A, A2, L = '#1d4ed8', '#1e3a8a', '#dbeafe'
CUR = '#dc2626'

s = S(460, 'Voltage and current sine waves with current lagging voltage by 53.1 degrees')
s.head('Phase Angle: Current Lagging Voltage', A2)
X0, PX, Y0 = 100, 560 / 360, 230
s.ln(80, Y0, 765, Y0, GREY, 2); s.ln(X0, 90, X0, 370, GREY, 2)
s.t(785, 260, 'time', 17, GREY, 'normal', 'end')
vp = [(round(X0 + d * PX, 1), round(Y0 - 130 * math.sin(math.radians(d)), 1)) for d in range(0, 425, 4)]
ip = [(round(X0 + d * PX, 1), round(Y0 - 90 * math.sin(math.radians(d - 53.13)), 1)) for d in range(0, 425, 4)]
s.pl(vp, A, 3.5, False); s.pl(ip, CUR, 3.5, False)
xa, xb = X0 + 180 * PX, X0 + 233.13 * PX
s.ln(xa, Y0, xa, 112, GREY, 2, '5 4'); s.ln(xb, Y0, xb, 112, GREY, 2, '5 4')
s.ar((xa + xb) / 2, 125, xa + 2, 125, A2); s.ar((xa + xb) / 2, 125, xb - 2, 125, A2)
s.t((xa + xb) / 2 + 40, 104, 'θ = 53.1°', 18, A2, 'bold')
s.ln(110, 64, 150, 64, A, 3.5); s.t(160, 70, 'Voltage', 17, A, 'bold', 'start')
s.ln(300, 64, 340, 64, CUR, 3.5); s.t(350, 70, 'Current (lags)', 17, CUR, 'bold', 'start')
s.t(400, 420, 'Inductive load: current crosses zero 53.1° after voltage', 17, GREY)
fig(slug, 'phase-angle-in-ac-circuits-voltage-current-waveform-diagram',
    'Phase angle in AC circuits waveform diagram with current lagging voltage by 53.1 degrees',
    'Diagram by Instrumentation Blog of voltage and current sine waves in an inductive circuit, where the current crosses zero 53.1 degrees after the voltage.',
    'Visualizing Phase Angle on a Waveform', s.svg())

s = S(580, 'Phase angle worked example flowchart: 30 ohm resistance and 40 ohm reactance give 50 ohm impedance, 53.1 degrees and power factor 0.6')
s.head('Phase Angle Worked Example, Step by Step', A2)
steps = [['1. Read circuit values', 'R = 30 Ω, X = 40 Ω inductive'], ['2. Impedance', 'Z = √(30² + 40²) = 50 Ω'],
         ['3. Phase angle', 'θ = arctan(40 ÷ 30) = 53.1°'], ['4. Power factor', 'PF = cos 53.1° = 0.6']]
for i, ln in enumerate(steps):
    y = 55 + i * 85
    s.box(40, y, 400, 64, ln, L if i % 2 == 0 else '#ffffff', A2, size=18)
    s.ar(240, y + 64, 240, y + 83, A2)
s.dia(240, 440, 260, 90, ['X positive?'], '#fff7e6', A2, 18)
s.ar(370, 440, 498, 440, A2); s.t(434, 430, 'Yes', 17, A2, 'bold')
s.box(500, 400, 270, 80, ['Lagging', 'current behind voltage'], '#ffffff', CUR, size=17)
s.ar(240, 485, 240, 503, A2); s.t(255, 500, 'No', 17, A2, 'bold', 'start')
s.box(90, 505, 300, 58, ['Leading, capacitive'], '#ffffff', A, size=18)
s.ar(635, 480, 635, 503, A2)
s.box(500, 505, 270, 58, ['Add capacitor bank', 'for PF correction'], L, A2, size=17)
s.box(500, 55, 270, 200, ['Formulas', 'θ = arctan(X ÷ R)', 'X = XL minus XC', 'PF = cos θ'], '#ffffff', A2, size=18)
fig(slug, 'phase-angle-in-ac-circuits-worked-example-flowchart',
    'phase angle calculation flowchart with 30 Ω, 40 Ω example giving 53.1 degrees and 0.6 PF',
    'Diagram by Instrumentation Blog of the phase angle worked example, where 30 ohms and 40 ohms give 50 ohms impedance, a 53.1 degree lagging angle and a power factor of 0.6.',
    'A Real Worked Example', s.svg())

s = S(480, 'Impedance triangle with R 30 ohm, X 40 ohm, Z 50 ohm and phase angle to power factor table')
s.head('Impedance Triangle and Power Factor', A2)
s.t(175, 72, 'R, X and Z triangle', 18, A2, 'bold')
s.raw(f'<polygon points="70,400 280,400 280,120" fill="{L}" stroke="{A2}" stroke-width="3"/>')
s.raw(f'<path d="M120,400 A50,50 0 0,0 100,360" fill="none" stroke="{CUR}" stroke-width="2.5"/>')
s.t(128, 383, 'θ = 53.1°', 17, CUR, 'bold', 'start')
s.t(175, 430, 'R = 30 Ω', 18, A2, 'bold'); s.t(292, 265, 'X = 40 Ω', 18, A2, 'bold', 'start')
s.t(160, 245, 'Z = 50 Ω', 18, A2, 'bold', 'end')
s.t(600, 72, 'Power factor = cos θ', 18, A2, 'bold')
for i, (a, pf) in enumerate([('0°', '1.0'), ('25.8°', '0.9'), ('45°', '0.707'), ('53.1°', '0.6')]):
    s.box(430, 88 + i * 78, 340, 66, [f'θ = {a}', f'power factor {pf}'], L if i == 3 else '#ffffff', A2, size=17)
s.box(430, 410, 340, 50, ['Pure L: plus 90°, pure C: minus 90°'], '#ffffff', A, size=17, bold_first=False)
fig(slug, 'phase-angle-in-ac-circuits-impedance-triangle-infographic',
    'impedance triangle with 30 Ω resistance, 40 Ω reactance and power factor table',
    'Diagram by Instrumentation Blog of the impedance triangle for 30 ohms resistance and 40 ohms reactance, with a table linking phase angles of 0 to 53.1 degrees to power factor.',
    'The Impedance Triangle', s.svg())

# ================= 9. Temperature classes =================
slug = 'temperature-classes-in-hazardous-areas'
A, A2, L = '#4338ca', '#312e81', '#e0e7ff'

s = S(480, 'T4 device in an area needing T6 is not safe, T6 device in an area needing T4 is safe')
s.head('Temperature Classes: T4 vs T6 in Practice', A2)
for cx, area, dev, surf, lim, ok in [(205, 'T6', 'T4', 'surface up to 135 °C', 'T6 limit 85 °C', False),
                                       (595, 'T4', 'T6', 'surface max 85 °C', 'T4 limit 135 °C', True)]:
    s.raw(f'<ellipse cx="{cx}" cy="210" rx="180" ry="122" fill="{"#fef2f2" if not ok else "#f0fdf4"}" stroke="{RED if not ok else GREEN}" stroke-width="2.5" stroke-dasharray="8 6"/>')
    s.t(cx, 125, f'Area requires {area}', 18, A2, 'bold')
    s.box(cx - 70, 148, 140, 76, ['Device', f'rated {dev}'], L, A2, size=18)
    s.t(cx, 260, surf, 17, A2, 'bold'); s.t(cx, 284, lim, 17, GREY)
    if ok: s.box(cx - 150, 355, 300, 76, ['Safe', '85 °C is below 135 °C'], '#dcfce7', GREEN, size=18)
    else: s.box(cx - 150, 355, 300, 76, ['Not safe', 'hot surface can ignite gas'], '#fee2e2', RED, size=18)
s.t(400, 462, 'A higher T number means a cooler maximum surface', 17, GREY)
fig(slug, 'temperature-classes-t4-vs-t6-diagram',
    'Temperature classes diagram: T4 device unsafe in a T6 area, T6 device safe in T4',
    'Diagram by Instrumentation Blog comparing a T4 rated device that can reach 135 degrees C in an area needing T6 with a T6 device that stays below 85 degrees C.',
    'Why T4 and T6 Matter Most', s.svg())

s = S(560, 'Hazardous area equipment selection flowchart by temperature class')
s.head('Selecting Equipment by Temperature Class', A2)
s.box(40, 55, 360, 64, ['1. Know the substance', 'MSDS auto ignition temperature'], L, A2, size=17)
s.ar(220, 119, 220, 143, A2)
s.box(40, 145, 360, 64, ['2. Check ambient', 'sunlight, ventilation, heat'], '#ffffff', A2, size=17)
s.ar(220, 209, 220, 233, A2)
s.dia(220, 290, 340, 110, ['Device T class', 'below AIT with margin?'], '#fff7e6', A2, 17)
s.ar(390, 290, 468, 290, A2); s.t(429, 280, 'No', 17, A2, 'bold')
s.box(470, 245, 300, 90, ['Choose a higher', 'T number', '(cooler surface)'], '#fee2e2', RED, size=17)
s.ar(220, 345, 220, 373, A2); s.t(235, 366, 'Yes', 17, A2, 'bold', 'start')
s.box(40, 375, 360, 64, ['3. Review marking', 'e.g. Ex d T4 or Ex ia T6'], L, A2, size=17)
s.ar(220, 439, 220, 463, A2)
s.box(40, 465, 360, 64, ['4. Inspect regularly', 'dust buildup causes overheating'], '#ffffff', A2, size=17)
s.box(470, 375, 300, 154, ['Rule', 'max surface temperature', 'must stay below the', 'gas auto ignition', 'temperature'], '#ffffff', A, size=17)
s.box(470, 55, 300, 154, ['Also check', 'ATEX or IECEx', 'certificate alone is', 'not enough: match', 'the T class'], '#ffffff', A, size=17)
fig(slug, 'temperature-classes-selection-flowchart',
    'hazardous area equipment selection flowchart using temperature class and auto ignition temperature',
    'Diagram by Instrumentation Blog of how to select hazardous area equipment by temperature class, checking the gas ignition temperature, ambient conditions, Ex marking and inspection.',
    'Tips for Selecting Equipment Based on Temperature Class', s.svg())

s = S(510, 'Bar chart of temperature classes T1 to T6 maximum surface temperatures with example gases')
s.head('Temperature Classes T1 to T6: Max Surface', A2)
rows = [('T1', 450, 'Hydrogen, methane'), ('T2', 300, 'Ethylene'), ('T3', 200, 'Kerosene, gasoline'),
        ('T4', 135, 'Diethyl ether'), ('T5', 100, 'Some chemical vapors'), ('T6', 85, 'Carbon disulfide')]
cols = ['#a5b4fc', '#818cf8', '#6366f1', '#4f46e5', '#4338ca', '#312e81']
for i, (tc, temp, gas) in enumerate(rows):
    y = 66 + i * 62
    s.t(70, y + 28, tc, 20, A2, 'bold', 'end')
    rect(s, 90, y, temp, 40, cols[i], cols[i], 0, 4)
    s.t(90 + temp - 8, y + 27, f'{temp} °C', 17, '#ffffff', 'bold', 'end')
    s.t(90 + temp + 14, y + 27, gas, 17, A2, 'normal', 'start')
s.ln(90, 60, 90, 440, A2, 2.5)
s.t(400, 478, 'Device surface must stay below the gas ignition temperature', 17, GREY)
fig(slug, 'temperature-classes-t1-to-t6-chart',
    'temperature class chart T1 to T6 with maximum surface temperature and example gases',
    'Diagram by Instrumentation Blog of the six temperature classes as bars, from T1 at 450 degrees C down to T6 at 85 degrees C, with an example gas for each class.',
    'Common Temperature Classes (Simplified Table)', s.svg())

if __name__ == '__main__': main()
