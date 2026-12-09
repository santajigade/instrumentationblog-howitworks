import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'
AMB = '#b45309'

def dot(s, x, y, c='#1a2b4a', r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def rect(s, x, y, w, h, fill='#ffffff', stroke='#1a2b4a', sw=2.5, rx=0, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def circ(s, x, y, r, fill='#ffffff', stroke='#1a2b4a', sw=2.5):
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def table(s, x0, y0, cols, rows, A, A2, L, rh=48, size=17, colors=None):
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
            c = A2
            if colors and (i, j) in colors: c = colors[(i, j)]
            s.t(x + w / 2, y + rh / 2 + 6, v, size, c, 'bold' if j == 0 or (colors and (i, j) in colors) else 'normal'); x += w
    x = x0
    for w, _ in cols[:-1]:
        x += w; s.ln(x, y0, x, y0 + rh * (len(rows) + 1), A2, 1.5)
def zz_v(s, x, y1, y2, c, n=6, a=10, w=2.5):
    st = (y2 - y1) / n
    pts = [(x, y1)] + [(x + (a if i % 2 == 0 else -a), y1 + st * (i + 0.5)) for i in range(n)] + [(x, y2)]
    s.pl(pts, c, w, False)

# ================= 1. Bad PV =================
slug = 'dcs-bad-pv-signal-quality-handling'
A, A2, L = '#b45309', '#78350f', '#fffbeb'

s = S(460, 'Bad PV handling signal path in a DCS from transmitter and input card status to PID, AO block, alarm and interlock voting')
s.head('Bad PV Handling: How Status Flows Through a DCS', A2)
s.box(30, 75, 150, 95, ['Transmitter', '4 to 20 mA', 'or fieldbus'], L, A2, size=17)
s.box(215, 75, 170, 95, ['Input card', 'sets Good,', 'Uncertain, Bad'], '#fef3c7', A, size=17)
s.box(420, 75, 150, 95, ['PID block', 'Bad PV: sheds', 'to MAN'], L, A2, size=17)
s.box(605, 75, 165, 95, ['AO block', 'holds output', 'or fault state'], L, A2, size=17)
s.ar(180, 122, 213, 122, A2); s.ar(385, 122, 418, 122, A2); s.ar(570, 122, 603, 122, A2)
s.ln(300, 170, 300, 200, A2, 2.5)
s.ln(200, 200, 595, 200, A2, 2.5)
s.ar(200, 200, 200, 223, A2); s.ar(595, 200, 595, 223, A2)
s.box(60, 225, 280, 100, ['Alarm system', 'one IOP alarm per tag', 'HI and LO suppressed'], '#fee2e2', RED, size=17)
s.box(420, 225, 350, 100, ['Interlock voting', '2oo3: Bad input votes tripped', 'logic degrades to 1oo2'], '#fee2e2', RED, size=17)
rect(s, 30, 355, 740, 80, L, A2, 2, 10)
s.t(400, 388, 'Status travels with the value through every block,', 17, A2, 'bold')
s.t(400, 414, 'so no block acts on data it should not trust', 17, A2, 'bold')
fig(slug, 'bad-pv-signal-path-dcs-diagram',
    'Bad PV handling diagram showing status flow from input card to PID, alarm and voting',
    'Diagram by Instrumentation Blog of bad PV handling in a DCS: the input card marks the value Good, Uncertain or Bad and that status drives the PID, AO, alarm and voting logic.',
    'What Is Bad PV Handling?', s.svg())

s = S(580, 'DCS mode shedding flowchart when a PID loop PV turns Bad, from input fault to recovery in AUTO')
s.head('Mode Shedding Sequence When the PV Turns Bad', A2)
steps = [('Input fault', 'Wire break or NE 43 failure current'),
         ('Status Bad', 'Card or block marks the PV'),
         ('Mode shed', 'PID moves from AUTO to MAN'),
         ('Output held', 'Last output kept or safe value applied'),
         ('Alarm', 'Operator told which tag failed'),
         ('Recovery', 'PV Good again, operator returns to AUTO')]
for i, (t, d) in enumerate(steps):
    y = 62 + i * 84
    c = RED if i in (0, 1) else (GREEN if i == 5 else A)
    s.box(70, y, 430, 62, [t, d], '#fee2e2' if i in (0, 1) else ('#dcfce7' if i == 5 else L), c, size=17)
    num(s, 40, y + 31, i + 1, c, 15)
    if i < 5: s.ar(285, y + 62, 285, y + 82, A2)
s.box(530, 62, 240, 190, ['Cascade loops', 'Bad secondary PV', 'also breaks the', 'outer loop: it stops', 'integrating and', 'tracks its output'], '#fef3c7', A, size=17)
s.box(530, 290, 240, 190, ['Fieldbus option', 'PID passes Bad', 'status to the AO,', 'which drives the', 'valve to its safe', 'fault state position'], L, A2, size=17)
fig(slug, 'bad-pv-mode-shedding-flowchart',
    'PID mode shedding flowchart for a Bad process value from input fault to recovery',
    'Diagram by Instrumentation Blog of DCS mode shedding: a failed input turns the PV Bad, the PID drops from AUTO to MAN, the output is held and an alarm is raised.',
    'How a PID Loop Reacts: Mode Shedding', s.svg())

s = S(520, 'NAMUR NE 43 loop current bands with Good, Uncertain and Bad status and a 20.8 mA worked example on a 0 to 200 degree range')
s.head('NAMUR NE 43 Status Bands for Bad PV Detection', A2)
rows = [('3.6 mA or less', 'Failure, downscale', 'Bad'), ('3.6 to 3.8 mA', 'Below range', 'Uncertain'),
        ('3.8 to 20.5 mA', 'Valid measurement', 'Good'), ('20.5 to 21 mA', 'Above saturation', 'Uncertain'),
        ('21 mA or more', 'Failure, upscale', 'Bad'), ('Near 0 mA', 'Open wire, no power', 'Bad')]
sc = {'Bad': RED, 'Uncertain': AMB, 'Good': GREEN}
cols = [(150, 'Loop current'), (200, 'Meaning'), (125, 'Status')]
table(s, 25, 60, cols, rows, A, A2, L, 46, 17, {(i, 2): sc[r[2]] for i, r in enumerate(rows)})
rect(s, 520, 60, 250, 262, '#ffffff', A, 2.5, 10)
s.t(645, 92, 'Example', 20, A, 'bold')
for k, ln in enumerate(['20.8 mA on a', '0 to 200 °C range', 'PV = 16.8 ÷ 16 × 200', '= 210 °C', '105 % of span']):
    s.t(645, 124 + k * 26, ln, 17, A2)
s.t(645, 262, 'Status: Uncertain', 18, AMB, 'bold')
s.t(645, 296, '3.7 mA = minus 3.75 °C', 17, AMB, 'bold')
rect(s, 25, 405, 745, 92, L, A2, 2, 10)
s.t(400, 440, 'PV = LRV + (mA minus 4) ÷ 16 × (URV minus LRV)', 19, A2, 'bold')
s.t(400, 474, 'Force about 3.5 mA and 22 mA in loop checks to prove Bad status', 17, A2)
fig(slug, 'bad-pv-namur-ne-43-status-bands-infographic',
    'NAMUR NE 43 current bands for Good, Uncertain and Bad status with a 20.8 mA example',
    'Diagram by Instrumentation Blog of NAMUR NE 43 bands: 3.8 to 20.5 mA is Good, 3.6 mA or less and 21 mA or more are Bad, with a 20.8 mA worked example.',
    'NAMUR NE 43 Limits for 4 to 20 mA', s.svg())

# ================= 2. How to test an RTD =================
slug = 'how-to-test-an-rtd-pt100'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'
WH = '#9ca3af'

s = S(520, '3 wire Pt100 RTD multimeter test points: red to white element reading, white to white lead loop and megger insulation test')
s.head('3 Wire Pt100 RTD Multimeter Test Points', A2)
rect(s, 40, 105, 230, 230, L, A2, 2.5, 14, '7 5')
s.t(155, 96, 'Pt100 in sheath', 18, A2, 'bold')
zz_v(s, 120, 150, 290, A, 7, 12, 3)
s.t(145, 226, 'Pt100', 17, A, 'bold', 'start')
s.ln(120, 150, 420, 150, RED, 4)
s.ln(120, 290, 420, 290, WH, 5)
s.ln(200, 290, 200, 240, WH, 5); s.ln(200, 240, 420, 240, WH, 5)
dot(s, 120, 150, A2, 6); dot(s, 120, 290, A2, 6); dot(s, 200, 290, A2, 6)
for y, lab, c in ((150, 'Red', RED), (240, 'White', GREY), (290, 'White', GREY)):
    circ(s, 420, y, 8, '#ffffff', A2, 2.5)
    s.t(345, y - 10, lab, 17, c, 'bold')
s.box(480, 95, 290, 80, ['Red to white', '110.50 Ω = element', 'plus lead loop'], '#fee2e2', RED, size=17)
s.box(480, 195, 290, 80, ['White to white', '0.60 Ω lead loop', 'well below 1 Ω'], '#f3f4f6', GREY, size=17)
s.box(480, 295, 290, 80, ['Corrected element', '110.50 minus 0.60', '= 109.90 Ω'], L, A, size=17)
s.ln(430, 150, 478, 135, RED, 2, '5 4')
s.ln(430, 265, 478, 235, GREY, 2, '5 4')
s.ln(420, 248, 420, 282, GREY, 2, '5 4')
s.box(40, 400, 730, 100, ['Insulation test with a megger', 'All wires joined, tested to the sheath at 250 V DC maximum', 'Pass: at least 100 MΩ. Never test across the element'], '#fef3c7', AMB, size=17)
fig(slug, 'how-to-test-an-rtd-3-wire-pt100-multimeter-diagram',
    'How to test an RTD: 3 wire Pt100 multimeter readings and megger insulation test points',
    'Diagram by Instrumentation Blog of 3 wire Pt100 test points: red to white reads the element plus lead loop, white to white reads the lead loop, then a low voltage megger test.',
    '3 Wire RTD Testing and 2 and 4 Wire Checks', s.svg())

s = S(610, 'Flowchart of the 7 steps to test a Pt100 RTD with a multimeter, from isolating the loop to the insulation test')
s.head('Pt100 RTD Multimeter Test in 7 Steps', A2)
steps = [('Isolate the loop', 'Loop in manual, disconnect RTD wires'),
         ('Note the process temperature', 'Read a nearby thermometer or indicator'),
         ('Identify the wires', 'One red and two white on a 3 wire Pt100'),
         ('Measure same colour pair', 'Lead loop, close to zero ohms'),
         ('Measure the element', 'Red to each white: table plus lead loop'),
         ('Compare and correct', 'Subtract lead loop, convert to °C'),
         ('Test the insulation', 'All wires to sheath, low voltage megger')]
for i, (t, d) in enumerate(steps):
    y = 60 + i * 77
    s.box(70, y, 460, 58, [t, d], L if i % 2 == 0 else '#ffffff', A, size=17)
    num(s, 40, y + 29, i + 1, A, 15)
    if i < 6: s.ar(300, y + 58, 300, y + 75, A2)
s.box(560, 60, 210, 140, ['Quick tip', 'Measure at the', 'head first, then', 'at the cabinet'], '#fef3c7', AMB, size=17)
s.box(560, 225, 210, 140, ['Head good,', 'cabinet bad:', 'fault is in cable', 'or junction box'], '#fee2e2', RED, size=17)
s.box(560, 390, 210, 140, ['All good?', 'Reconnect, restore', 'the loop and watch', 'the value settle'], '#dcfce7', GREEN, size=17)
fig(slug, 'how-to-test-an-rtd-7-steps-flowchart',
    'Pt100 multimeter test flowchart in 7 steps from loop isolation to insulation check',
    'Diagram by Instrumentation Blog of the 7 step Pt100 multimeter test: isolate, note the temperature, identify wires, measure lead loop and element, correct, then megger test.',
    'How to Test an RTD With a Multimeter in 7 Steps', s.svg())

s = S(540, 'Pt100 resistance to temperature worked example with lead correction, Callendar Van Dusen formula and Class B check, plus Pt100 table values')
s.head('Pt100 Resistance to Temperature: Solved Example', A2)
rect(s, 25, 60, 455, 420, '#ffffff', A, 2.5, 10)
s.t(252, 96, 'Rt = R0 (1 + A·T + B·T²)', 22, A, 'bold')
s.t(252, 126, 'A = 0.0039083, B = minus 0.0000005775', 17, A2)
lines = ['Measured red to white = 110.50 Ω', 'Lead loop white to white = 0.60 Ω', 'Corrected Rt = 109.90 Ω',
         'Solved temperature T = 25.43 °C', 'Reference thermometer = 25.20 °C', 'Deviation = 0.23 °C',
         'Class B limit = 0.30 + 0.005 × 25']
for k, ln in enumerate(lines):
    s.t(45, 168 + k * 33, ln, 17, A2, 'bold' if k in (2, 3) else 'normal', 'start')
s.t(45, 168 + 7 * 33, '= ±0.43 °C', 17, A2, 'normal', 'start')
rect(s, 330, 405, 130, 50, '#dcfce7', GREEN, 2.5, 25)
s.t(395, 437, 'PASS', 22, GREEN, 'bold')
table(s, 500, 60, [(120, '°C'), (155, 'Pt100 Ω')],
      [('0', '100.00'), ('20', '107.79'), ('25', '109.73'), ('50', '119.40'), ('100', '138.51'), ('200', '175.86'), ('400', '247.09')], A, A2, L, 46, 17)
s.t(637, 455, 'About 0.385 Ω per °C', 17, A, 'bold')
s.t(400, 515, 'Values follow IEC 60751, alpha 0.00385. Multiply by 10 for a Pt1000.', 17, GREY)
fig(slug, 'how-to-test-an-rtd-pt100-resistance-to-temperature-infographic',
    'Pt100 resistance to temperature solved example with lead correction and Class B pass check',
    'Diagram by Instrumentation Blog of a Pt100 solved example: 110.50 Ω minus a 0.60 Ω lead loop gives 25.43 °C, within the Class B limit of 0.43 °C, plus table values.',
    'Resistance to Temperature Formula With Solved Example', s.svg())

# ================= 3. Bench set =================
slug = 'actuator-bench-set-spring-range'
A, A2, L = '#0f766e', '#134e4a', '#f0fdfa'

s = S(540, 'Air to open spring and diaphragm actuator showing spring force, process unbalance, packing friction and resulting seat load')
s.head('Bench Set and Seat Load on an Air to Open Valve', A2)
rect(s, 150, 60, 300, 160, L, A2, 3, 14)
s.ln(160, 160, 440, 160, A2, 5)
zz_v(s, 300, 66, 156, A, 8, 22, 3)
s.t(340, 100, 'Spring', 17, A, 'bold', 'start')
s.t(140, 158, 'Diaphragm', 17, A2, 'bold', 'end')
s.t(140, 180, '445 cm²', 17, A2, 'normal', 'end')
s.ar(40, 200, 148, 200, '#2563eb', 3)
s.t(94, 225, 'Air in', 17, '#2563eb', 'bold')
s.ln(300, 220, 300, 385, A2, 6)
s.t(312, 270, 'Stem', 17, A2, 'bold', 'start')
rect(s, 200, 300, 200, 150, '#ffffff', A2, 3, 10)
s.raw(f'<polygon points="270,385 330,385 318,415 282,415" fill="{A}" stroke="{A2}" stroke-width="2"/>')
s.ln(210, 415, 275, 415, A2, 5); s.ln(325, 415, 390, 415, A2, 5)
s.t(340, 398, 'Plug', 17, A2, 'bold', 'start')
s.t(345, 440, 'Seat', 17, A2, 'bold', 'start')
s.ar(300, 515, 300, 425, RED, 3)
s.t(312, 500, 'ΔP 10 bar', 17, RED, 'bold', 'start')
s.box(480, 60, 290, 85, ['Spring force down', '0.4 bar × 445 × 10', '= 1780 N'], L, A, size=17)
s.box(480, 155, 290, 85, ['Unbalance up', '10 bar × 4.909 cm² × 10', '= 490.9 N'], '#fee2e2', RED, size=17)
s.box(480, 250, 290, 60, ['Packing friction', '180 N'], '#f3f4f6', GREY, size=17)
s.box(480, 320, 290, 85, ['Seat load', '1780 minus 490.9 minus 180', '= 1109.1 N'], '#dcfce7', GREEN, size=17)
s.box(480, 415, 290, 85, ['Per mm of 25 mm port', '1109.1 ÷ 78.54', '= 14.12 N per mm'], L, A2, size=17)
fig(slug, 'bench-set-air-to-open-seat-load-diagram',
    'Bench set seat load diagram for an air to open valve with spring and friction forces',
    'Diagram by Instrumentation Blog of an air to open actuator: the lower bench set pressure of 0.4 bar on 445 cm² gives 1780 N, leaving 1109.1 N of seat load.',
    'Why Spring Preload Decides Seat Load', s.svg())

s = S(570, 'Flowchart of the 6 steps to check the bench set of a spring and diaphragm control valve actuator')
s.head('6 Steps to Check the Bench Set', A2)
steps = [['1 Isolate valve', 'Depressurise and', 'disconnect the', 'positioner output'],
         ['2 Connect test kit', 'Clean regulator and', 'certified test gauge', 'on diaphragm port'],
         ['3 Check coupling', 'Plug seats fully,', 'indicator matches', 'rated travel'],
         ['4 Set start point', 'Turn spring adjuster', 'until stem moves at', 'first nameplate value'],
         ['5 Verify travel', 'Full rated travel', 'at the second', 'nameplate pressure'],
         ['6 Record, restore', 'Stroke several times,', 'record both values,', 'calibrate positioner']]
xs = [25, 285, 545, 545, 285, 25]
for i, ln in enumerate(steps):
    x = xs[i]; y = 60 if i < 3 else 240
    s.box(x, y, 230, 125, ln, L if i % 2 == 0 else '#ffffff', A, size=17)
s.ar(255, 122, 283, 122, A2); s.ar(515, 122, 543, 122, A2)
s.ar(660, 185, 660, 238, A2)
s.ar(545, 302, 517, 302, A2); s.ar(285, 302, 257, 302, A2)
s.box(25, 395, 750, 70, ['Test gauge', 'Zero to 0.3 bar (5 psig) above the upper nameplate pressure'], '#fef3c7', AMB, size=17)
s.box(25, 480, 750, 70, ['Example, air to open at 7 to 15 psi', 'Stem starts moving at 7 psi and reaches full travel at 15 psi'], '#dcfce7', GREEN, size=17)
fig(slug, 'bench-set-check-6-steps-flowchart',
    'Bench set check flowchart in 6 steps with regulator, test gauge and spring adjuster',
    'Diagram by Instrumentation Blog of the 6 step bench set check: isolate, fit a regulator and test gauge, check the stem coupling, set the start point, verify travel and record.',
    '6 Essential Steps to Check the Bench Set', s.svg())

s = S(520, 'Seat load comparison for the same actuator in air to open and air to close service with worked numbers')
s.head('Bench Set Seat Load: Air to Open vs Air to Close', A2)
for x, c, f, title, sub, lines, big, per in (
        (25, A, L, 'Air to open, fail closed', 'Spring seats the plug',
         ['Spring: 0.4 × 445 × 10 = 1780 N', 'minus unbalance 490.9 N', 'minus friction 180 N'], '1109.1 N', '14.12 N per mm'),
        (410, '#2563eb', '#eff6ff', 'Air to close, fail open', 'Air seats the plug',
         ['Bench 0.4 to 1.0 bar, supply 2.4 bar', '(2.4 minus 1.0) × 445 × 10 = 6230 N', 'minus 490.9 N and 180 N'], '5559.1 N', '70.78 N per mm')):
    rect(s, x, 60, 365, 320, '#ffffff', c, 2.5, 10)
    rect(s, x, 60, 365, 46, c, c, 2.5, 10)
    s.t(x + 182, 91, title, 19, '#ffffff', 'bold')
    s.t(x + 182, 138, sub, 18, c, 'bold')
    for k, ln in enumerate(lines): s.t(x + 182, 178 + k * 30, ln, 17, A2)
    rect(s, x + 40, 275, 285, 90, f, c, 2, 10)
    s.t(x + 182, 312, 'Seat load ' + big, 22, c, 'bold')
    s.t(x + 182, 344, per, 18, c, 'bold')
s.t(400, 420, 'Same actuator: 445 cm² diaphragm, 25 mm port, 10 bar shutoff ΔP', 17, A2, 'bold')
s.t(400, 455, 'With only a 15 psi signal an air to close valve has little spare force,', 17, GREY)
s.t(400, 482, 'so it normally needs a positioner with full supply', 17, GREY)
fig(slug, 'bench-set-seat-load-air-to-open-vs-air-to-close-infographic',
    'Seat load from bench set for air to open and air to close valves compared',
    'Diagram by Instrumentation Blog comparing seat load from one actuator: 1109.1 N in air to open service against 5559.1 N in air to close service with a 2.4 bar supply.',
    'Second Example: Air to Close Seat Load', s.svg())

# ================= 4. CT secondary open circuit =================
slug = 'ct-secondary-open-circuit-risks'
A, A2, L = '#b91c1c', '#7f1d1d', '#fef2f2'

s = S(470, 'Current transformer wiring with primary conductor through the CT core, S1 and S2 secondary, shorting terminal block and meter or relay')
s.head('CT Secondary Wiring With a Shorting Link', A2)
s.t(40, 100, 'Primary conductor, live', 17, A2, 'bold', 'start')
rect(s, 40, 140, 340, 20, '#d97706', '#92400e', 2, 4)
circ(s, 210, 150, 40, 'none', '#6b7280', 14)
s.t(270, 125, 'CT core', 17, GREY, 'bold', 'start')
s.ln(195, 189, 195, 230, A2, 3); s.ln(225, 189, 225, 230, A2, 3)
dot(s, 195, 230, A2, 6); dot(s, 225, 230, A2, 6)
s.t(183, 236, 'S1', 17, A2, 'bold', 'end'); s.t(237, 236, 'S2', 17, A2, 'bold', 'start')
s.ln(195, 230, 195, 285, A2, 3); s.ln(225, 230, 225, 285, A2, 3)
rect(s, 165, 262, 90, 46, '#f3f4f6', GREY, 2, 6)
dot(s, 195, 285, A2, 6); dot(s, 225, 285, A2, 6)
s.ln(195, 285, 225, 285, GREEN, 6)
s.t(268, 280, 'Shorting link closed', 17, GREEN, 'bold', 'start')
s.t(268, 302, 'before meter removal', 17, GREY, 'normal', 'start')
s.ln(195, 285, 195, 390, A2, 3); s.ln(195, 390, 520, 390, A2, 3)
s.ln(225, 285, 225, 345, A2, 3); s.ln(225, 345, 520, 345, A2, 3)
s.box(520, 320, 220, 95, ['Meter or relay', 'secondary burden'], '#ffffff', A2, size=17)
s.box(520, 70, 250, 175, ['Safe rule', 'Close the shorting', 'link before you', 'remove the meter', 'while primary is live'], '#dcfce7', GREEN, size=17)
s.t(400, 450, 'A closed secondary loop keeps the CT voltage low and safe', 18, A2, 'bold')
fig(slug, 'ct-secondary-open-circuit-shorting-link-wiring-diagram',
    'CT secondary open circuit prevention wiring with S1, S2, shorting link and meter',
    'Diagram by Instrumentation Blog of CT secondary wiring: S1 and S2 run through a shorting terminal block to the meter or relay, and the link is closed before any device is removed.',
    'Working Safely Around CT Secondary Circuits', s.svg())

s = S(540, 'What happens if a CT secondary is open: four step flowchart from load removal to a dangerous voltage, with the five risks')
s.head('What Happens if a CT Secondary Is Open', A2)
steps = [('Load removed from secondary', 'Meter, relay or link opened, primary live'),
         ('Secondary flux drops to zero', 'No current path, no opposing flux'),
         ('Net flux rises sharply', 'Full primary flux passes through the core'),
         ('Dangerously high voltage', 'Hundreds or thousands of volts appear')]
fills = ['#fff7ed', '#ffedd5', '#fee2e2', '#fecaca']
for i, (t, d) in enumerate(steps):
    y = 60 + i * 100
    s.box(70, y, 440, 72, [t, d], fills[i], A, size=17)
    num(s, 40, y + 36, i + 1, A, 15)
    if i < 3: s.ar(290, y + 72, 290, y + 98, A2)
s.box(540, 150, 230, 210, ['5 risks', 'High voltage spike', 'Electric shock', 'Fire hazard', 'Insulation damage', 'Missed fault on', 'protection CTs'], '#fee2e2', RED, size=17)
s.pl([(510, 396), (655, 396), (655, 362)], A2, 2.5)
s.box(70, 460, 700, 60, ['Prevention', 'Always short the CT secondary before disconnecting any device'], '#dcfce7', GREEN, size=17)
fig(slug, 'ct-secondary-open-circuit-what-happens-flowchart',
    'What happens if CT secondary is open flowchart from lost flux to high voltage and risks',
    'Diagram by Instrumentation Blog of a CT secondary open circuit: the opposing flux disappears, net core flux rises and a very high voltage appears, causing five safety risks.',
    'What Happens When CT Secondary Is Left Open: 4 Steps', s.svg())

s = S(530, 'CT secondary closed vs open comparison of net core flux, secondary voltage, shock risk and fire risk with the voltage formula')
s.head('CT Secondary Closed vs Open: Flux and Voltage', A2)
s.t(40, 92, 'Closed', 18, GREEN, 'bold', 'start')
rect(s, 150, 74, 110, 26, GREEN, GREEN, 1, 4)
s.t(274, 93, 'Low net flux', 17, GREEN, 'bold', 'start')
s.t(40, 138, 'Open', 18, RED, 'bold', 'start')
rect(s, 150, 120, 420, 26, RED, RED, 1, 4)
s.t(584, 139, 'High net flux', 17, RED, 'bold', 'start')
rect(s, 100, 168, 600, 56, L, A, 2.5, 10)
s.t(400, 204, 'VS = 4.44 × net flux × F × NS', 22, A, 'bold')
table(s, 30, 245, [(240, 'Point'), (250, 'Secondary closed'), (250, 'Secondary open')],
      [('Net core flux', 'Low', 'High'), ('Secondary voltage', 'Low and safe', 'Very high'), ('Shock risk', 'Very low', 'High'),
       ('Fire, insulation risk', 'Very low', 'High')], A, A2, L, 46, 17,
      {(i, j): (GREEN if j == 1 else RED) for i in range(4) for j in (1, 2)})
s.t(400, 510, 'F = frequency, NS = secondary turns', 17, GREY)
fig(slug, 'ct-secondary-open-circuit-flux-voltage-infographic',
    'CT secondary closed vs open comparison of net flux, voltage, shock and fire risk',
    'Diagram by Instrumentation Blog comparing a closed and an open CT secondary: with the secondary open the net flux and VS = 4.44 × net flux × F × NS rise sharply.',
    'Closed Secondary vs Open Secondary: Flux Comparison', s.svg())

# ================= 5. DP flow measurement =================
slug = 'mistakes-in-dp-flow-measurement'
A, A2, L = '#1d4ed8', '#1e3a8a', '#eff6ff'

def orifice_pipe(x0, py):
    rect(s, x0 + 10, py, 340, 40, L, A2, 2.5, 4)
    s.raw(f'<rect x="{x0+177}" y="{py-6}" width="6" height="18" fill="{A2}"/>')
    s.raw(f'<rect x="{x0+177}" y="{py+28}" width="6" height="18" fill="{A2}"/>')
    s.ar(x0 + 30, py + 20, x0 + 100, py + 20, A, 3)
    s.t(x0 + 290, py + 27, 'Flow', 17, A, 'bold')
def dptx(x0, ty):
    s.box(x0 + 110, ty, 140, 70, ['DP', 'transmitter'], '#ffffff', A2, size=17)

s = S(500, 'DP flow transmitter impulse line routing: transmitter below the taps for liquid and above the taps for gas')
s.head('DP Flow Impulse Line Routing: Liquid vs Gas', A2)
s.ln(400, 60, 400, 470, '#cbd5e1', 2, '6 5')
s.t(200, 78, 'Liquid service', 20, A2, 'bold')
orifice_pipe(20, 100)
s.ln(160, 140, 160, 300, A, 3); s.ln(240, 140, 240, 300, A, 3)
dptx(20, 300)
s.t(150, 290, 'H', 17, A2, 'bold', 'end'); s.t(230, 290, 'L', 17, A2, 'bold', 'end')
s.t(255, 215, 'Lines full', 17, A, 'bold', 'start'); s.t(255, 237, 'of liquid', 17, A, 'normal', 'start')
s.t(200, 410, 'Transmitter below taps', 18, A2, 'bold')
s.t(200, 436, 'no trapped air in the lines', 17, GREY)
s.t(600, 78, 'Gas service', 20, A2, 'bold')
dptx(420, 100)
orifice_pipe(420, 300)
s.ln(560, 170, 560, 300, A, 3); s.ln(640, 170, 640, 300, A, 3)
s.t(550, 194, 'H', 17, A2, 'bold', 'end'); s.t(630, 194, 'L', 17, A2, 'bold', 'end')
s.t(655, 235, 'Liquid', 17, A, 'bold', 'start'); s.t(655, 257, 'drains back', 17, A, 'normal', 'start')
s.t(600, 410, 'Transmitter above taps', 18, A2, 'bold')
s.t(600, 436, 'no liquid pockets in the lines', 17, GREY)
s.t(400, 482, 'Both: slope at least 1:10, equal lengths, drain and vent points', 17, A2, 'bold')
fig(slug, 'dp-flow-measurement-impulse-line-routing-diagram',
    'DP flow measurement impulse line routing with transmitter below taps for liquid and above for gas',
    'Diagram by Instrumentation Blog of DP flow impulse line routing: mount the transmitter below the taps for liquid and above them for gas, with a 1:10 slope and equal lines.',
    'Mistake 1: Wrong Impulse Line Routing', s.svg())

s = S(570, 'Dry zero calibration flowchart for a DP flow transmitter before commissioning, with the effects of skipping it')
s.head('DP Transmitter Dry Zero Check Before Service', A2)
steps = [('Install, do not run yet', 'Check zero before commissioning'), ('Equalize both impulse lines', 'Open the equalizing path'),
         ('Confirm zero pressure difference', 'No DP across the transmitter'), ('Set output exactly at zero DP', 'Trim the transmitter zero')]
for i, (t, d) in enumerate(steps):
    y = 60 + i * 80
    s.box(60, y, 400, 58, [t, d], L if i % 2 == 0 else '#ffffff', A, size=17)
    if i < 3: s.ar(260, y + 58, 260, y + 78, A2)
s.ar(260, 358, 260, 378, A2)
s.dia(260, 420, 240, 80, ['Zero correct?'], '#fff7e6', A2, 17)
s.pl([(140, 420), (35, 420), (35, 329), (58, 329)], A2, 2.5)
s.t(95, 410, 'No', 17, RED, 'bold')
s.ar(260, 460, 260, 488, A2); s.t(272, 480, 'Yes', 17, GREEN, 'bold', 'start')
s.box(60, 490, 400, 56, ['Put the transmitter in service'], '#dcfce7', GREEN, size=17)
s.box(500, 60, 270, 140, ['If zero is skipped', 'Flow shows on an', 'empty line, negative', 'flow, wrong totalizer'], '#fee2e2', RED, size=17)
s.box(500, 230, 270, 140, ['Repeat the zero', 'after maintenance,', 'impulse line cleaning', 'and long shutdowns'], L, A, size=17)
s.box(500, 400, 270, 146, ['Why it matters', 'Flow varies as √DP,', 'so a small zero shift', 'is a large low flow error'], '#fef3c7', AMB, size=17)
fig(slug, 'dp-flow-measurement-dry-zero-calibration-flowchart',
    'DP transmitter dry zero calibration flowchart before commissioning a flow loop',
    'Diagram by Instrumentation Blog of a DP transmitter dry zero: equalize both impulse lines, confirm zero pressure difference, set the output at zero DP, then put it in service.',
    'Mistake 3: Improper Zero Calibration (Dry Zero Ignored)', s.svg())

s = S(540, 'DP flow square root relation chart: flow percent equals 10 times the square root of DP percent, with straight run rule')
s.head('DP Flow Square Root Formula: Flow Varies as √DP', A2)
X0, Y0, W, H = 90, 430, 380, 340
for v in (0, 25, 50, 75, 100):
    x = X0 + v / 100 * W; y = Y0 - v / 100 * H
    s.ln(x, Y0, x, Y0 - H, '#e5e7eb', 1.5); s.ln(X0, y, X0 + W, y, '#e5e7eb', 1.5)
    s.t(x, Y0 + 24, str(v), 17, GREY); s.t(X0 - 10, y + 6, str(v), 17, GREY, 'normal', 'end')
s.ln(X0, Y0, X0 + W, Y0, A2, 2.5); s.ln(X0, Y0, X0, Y0 - H, A2, 2.5)
pts = [(X0 + d / 100 * W, Y0 - 10 * math.sqrt(d) / 100 * H) for d in [i * 0.5 for i in range(0, 201)]]
s.pl([(round(a, 1), round(b, 1)) for a, b in pts], A, 3.5, False)
for d in (1, 25, 100):
    dot(s, X0 + d / 100 * W, Y0 - 10 * math.sqrt(d) / 100 * H, RED, 6)
s.t(115, 402, '1 % DP = 10 % flow', 17, RED, 'bold', 'start')
s.t(200, 275, '25 % DP = 50 % flow', 17, RED, 'bold', 'start')
s.t(470, 70, '100 % DP = 100 % flow', 17, RED, 'bold', 'end')
s.t(X0 + W / 2, 485, 'DP, % of span', 18, A2, 'bold')
s.t(30, 66, 'Flow %', 18, A2, 'bold', 'start')
s.box(505, 80, 265, 150, ['Square root law', 'Flow % = 10 × √DP %', '64 % DP = 80 % flow', '4 % DP = 20 % flow'], L, A, size=17)
s.box(505, 255, 265, 175, ['Orifice straight run', '10D upstream', '5D downstream', 'or use a flow', 'conditioner'], '#fef3c7', AMB, size=17)
s.t(400, 522, 'Small DP errors become large flow errors at low flow', 17, GREY)
fig(slug, 'dp-flow-measurement-square-root-formula-chart',
    'DP flow square root formula chart showing flow percent against DP percent',
    'Diagram by Instrumentation Blog of the DP flow square root law: 1 % DP gives 10 % flow and 25 % DP gives 50 % flow, so zero errors grow large at low flow.',
    'Why DP Flow Measurement is So Sensitive?', s.svg())

# ================= 6. PLC online offline programming =================
slug = 'plc-online-offline-programming'
A, A2, L = '#c2410c', '#7c2d12', '#fff7ed'

s = S(520, 'PLC online edit vs offline download: PC connected to a running PLC versus full program download in Program mode')
s.head('PLC Online Edit vs Offline Download', A2)
rect(s, 25, 60, 750, 170, '#f0fdf4', GREEN, 2, 10)
s.t(40, 86, 'Online edit', 19, GREEN, 'bold', 'start')
s.box(45, 105, 190, 90, ['Programming PC', 'edits one rung'], '#ffffff', A2, size=17)
s.box(400, 105, 190, 90, ['PLC in RUN', 'keeps scanning'], '#ffffff', GREEN, size=17)
s.ar(237, 140, 398, 140, A2); s.ar(398, 168, 237, 168, A2)
s.t(318, 128, 'in sync', 17, A2, 'bold')
s.box(610, 95, 150, 115, ['Machine runs', 'Live data kept', 'Next scan', 'applies edit'], '#dcfce7', GREEN, size=17, bold_first=False)
rect(s, 25, 250, 750, 170, L, A, 2, 10)
s.t(40, 276, 'Offline download', 19, A, 'bold', 'start')
s.box(45, 295, 190, 90, ['PC offline', 'full program'], '#ffffff', A2, size=17)
s.box(400, 295, 190, 90, ['PLC in PROGRAM', 'outputs stop'], '#ffffff', RED, size=17)
s.ar(237, 345, 398, 345, A2)
s.t(318, 333, 'download', 17, A2, 'bold')
s.box(610, 285, 150, 115, ['Machine stops', 'All data', 'overwritten', 'after download'], '#fee2e2', RED, size=17, bold_first=False)
s.box(25, 440, 750, 62, ['Before any download', 'Upload from the PLC and compare, so online edits are not lost'], '#fef3c7', AMB, size=17)
fig(slug, 'plc-online-offline-programming-modes-diagram',
    'PLC online offline programming diagram comparing a live rung edit with a full download',
    'Diagram by Instrumentation Blog of PLC online and offline programming: an online edit changes rungs while the PLC runs, a download stops it in Program mode and overwrites data.',
    'PLC Online, Offline Programming: What Each Mode Means', s.svg())

s = S(600, 'Decision flowchart for PLC online edit or offline download, with the safe six step download procedure')
s.head('Online Edit or Offline Download? Decision Flow', A2)
s.box(45, 60, 330, 50, ['Change needed on a live PLC'], L, A2, size=17)
s.ar(210, 110, 210, 133, A2)
s.dia(210, 190, 300, 110, ['Interrupt, config,', 'safety or motion?'], '#fff7e6', A2, 17)
s.ar(210, 245, 210, 293, A2); s.t(222, 275, 'No', 17, A2, 'bold', 'start')
s.dia(210, 350, 300, 110, ['Small change:', '1 or 2 rungs?'], '#fff7e6', A2, 17)
s.ar(210, 405, 210, 438, A2); s.t(222, 428, 'Yes', 17, GREEN, 'bold', 'start')
s.box(40, 440, 340, 90, ['Online edit', 'guard new outputs with', 'a condition contact'], '#dcfce7', GREEN, size=17)
s.pl([(360, 190), (420, 190), (420, 82), (468, 82)], A2, 2.5); s.t(386, 180, 'Yes', 17, RED, 'bold')
s.pl([(360, 350), (445, 350), (445, 98), (468, 98)], A2, 2.5); s.t(392, 340, 'No', 17, A2, 'bold')
s.box(470, 60, 300, 50, ['Offline download'], '#fee2e2', RED, size=18)
ps = ['Upload and compare', 'Back up live data', 'PLC to Program mode', 'Download full program', 'Verify the download', 'Back to Run mode']
for i, p in enumerate(ps):
    y = 128 + i * 66
    s.box(470, y, 300, 48, [f'{i+1}  {p}'], L, A, size=17, bold_first=False)
    s.ar(620, y - 18 if i else 110, 620, y - 2, A2)
s.t(400, 575, 'A download overwrites recipes, setpoints and counter values', 17, GREY)
fig(slug, 'plc-online-offline-programming-decision-flowchart',
    'Flowchart to choose a PLC online edit or an offline download with safe download steps',
    'Diagram by Instrumentation Blog of the PLC online or offline decision: interrupt, configuration, safety and motion changes need a full download, small rung edits can go online.',
    'Changes That Cannot Be Made Online', s.svg())

s = S(560, 'PLC online edit vs offline download comparison table covering machine stop, live data, verification, risk and best use')
s.head('PLC Online Edit vs Offline Download Comparison', A2)
rows = [('Machine must stop?', 'No', 'Yes, Program mode'), ('Live data preserved?', 'Yes', 'No, overwritten'),
        ('Change applies', 'Next scan after accept', 'After full download'), ('Verify before apply?', 'No, only after', 'Yes, simulate offline'),
        ('Risk of an error', 'Instant, on live machine', 'Only after restart'), ('Interrupt routines', 'Not permitted', 'Required'),
        ('System configuration', 'Not permitted', 'Required'), ('Best for', 'Minor live corrections', 'Major changes, new code')]
table(s, 30, 60, [(250, 'Feature'), (245, 'Online edit'), (245, 'Offline download')], rows, A, A2, L, 48, 17)
s.t(400, 532, 'Always upload and compare before downloading to a live PLC', 18, A, 'bold')
fig(slug, 'plc-online-offline-programming-comparison-infographic',
    'Online edit vs offline download comparison chart for PLC programming',
    'Diagram by Instrumentation Blog comparing a PLC online edit and an offline download by machine stop, live data, verification, risk, restricted areas and best use.',
    'Online Edit vs Offline Download: Full Comparison', s.svg())

# ================= 7. DCS fieldbus =================
slug = 'dcs-fieldbus-integration-hart-foundation-fieldbus-profibus-pa'
A, A2, L = '#0369a1', '#0c4a6e', '#f0f9ff'

s = S(540, 'DCS fieldbus architecture: HART AI card, FOUNDATION Fieldbus H1 interface card with power conditioner, and Profibus DP master with DP/PA coupler')
s.head('DCS Fieldbus Architecture: HART, FF H1, Profibus PA', A2)
s.box(250, 58, 300, 52, ['DCS controller'], L, A2, size=18)
s.ln(400, 110, 400, 135, A2, 3); s.ln(140, 135, 660, 135, A2, 3)
for x in (140, 400, 660): s.ar(x, 135, x, 158, A2)
s.box(30, 160, 220, 80, ['HART aware AI', 'card, 250 Ω'], '#ffffff', A, size=17)
s.box(290, 160, 220, 80, ['H1 interface', 'card with LAS'], '#ffffff', A, size=17)
s.box(550, 160, 220, 80, ['Profibus DP', 'master card'], '#ffffff', A, size=17)
s.ln(140, 240, 140, 370, '#16a34a', 3)
s.t(152, 300, '4 to 20 mA', 17, '#16a34a', 'bold', 'start'); s.t(152, 322, 'plus HART', 17, '#16a34a', 'normal', 'start')
s.box(60, 370, 160, 60, ['Transmitter'], '#dcfce7', '#16a34a', size=17)
s.ln(400, 240, 400, 268, A2, 3)
s.box(310, 268, 180, 46, ['Power conditioner'], '#fef3c7', AMB, size=17)
s.ln(400, 314, 400, 350, A, 4); s.ln(320, 350, 480, 350, A, 5)
for x, tg in ((335, 'PT'), (400, 'FT'), (465, 'FV')):
    s.ln(x, 350, x, 380, A, 3); s.box(x - 24, 380, 48, 40, [tg], '#ffffff', A, size=17)
s.ln(660, 240, 660, 290, '#7c3aed', 3)
s.t(672, 272, 'DP', 17, '#7c3aed', 'bold', 'start')
s.box(570, 290, 180, 46, ['DP/PA coupler'], '#f5f3ff', '#7c3aed', size=17)
s.ln(660, 336, 660, 350, '#7c3aed', 4); s.ln(580, 350, 740, 350, '#7c3aed', 5)
for x, tg in ((595, 'LT'), (660, 'PT'), (725, 'TT')):
    s.ln(x, 350, x, 380, '#7c3aed', 3); s.box(x - 24, 380, 48, 40, [tg], '#ffffff', '#7c3aed', size=17)
for cx, c, l1, l2 in ((140, '#16a34a', 'Point to point', '1,200 bps digital'), (400, A, '31.25 kbps H1 trunk', 'Up to 32, 12 to 16 used'),
                     (660, '#7c3aed', '31.25 kbps PA', 'Up to 32 per segment')):
    s.t(cx, 470, l1, 17, c, 'bold'); s.t(cx, 496, l2, 17, c)
s.t(400, 528, 'DP backbone runs at up to 12 Mbps', 17, GREY)
fig(slug, 'dcs-fieldbus-hart-ff-profibus-pa-architecture-diagram',
    'DCS fieldbus architecture diagram for HART, FOUNDATION Fieldbus H1 and Profibus PA connections',
    'Diagram by Instrumentation Blog of DCS fieldbus integration: HART uses an AI card, FF H1 needs an H1 card and power conditioner, Profibus PA needs a DP master and DP/PA coupler.',
    'The Three DCS Fieldbus Protocols and DCS Integration Architecture', s.svg())

s = S(530, 'DCS fieldbus protocol selection flowchart: HART for brownfield wiring reuse, FF H1 for DeltaV or Experion, Profibus PA for PCS 7 or 800xA')
s.head('Choosing a DCS Fieldbus Protocol', A2)
s.box(230, 58, 340, 46, ['New or upgraded DCS project'], L, A2, size=17)
s.ar(400, 104, 400, 123, A2)
s.dia(400, 175, 340, 100, ['Reuse existing', '4 to 20 mA wiring?'], '#fff7e6', A2, 17)
s.ar(570, 175, 613, 175, A2); s.t(591, 164, 'Yes', 17, GREEN, 'bold')
s.box(615, 145, 160, 60, ['HART'], '#dcfce7', '#16a34a', size=20)
s.ar(400, 225, 400, 268, A2); s.t(412, 252, 'No', 17, A2, 'bold', 'start')
s.dia(400, 320, 260, 100, ['Which DCS', 'platform?'], '#fff7e6', A2, 17)
s.ar(270, 320, 242, 320, A2); s.ar(530, 320, 558, 320, A2)
s.box(30, 290, 210, 60, ['FOUNDATION', 'Fieldbus H1'], L, A, size=17)
s.t(135, 376, 'Emerson DeltaV,', 17, A2); s.t(135, 398, 'Honeywell Experion', 17, A2)
s.box(560, 290, 210, 60, ['Profibus PA'], '#f5f3ff', '#7c3aed', size=18)
s.t(665, 376, 'Siemens PCS 7,', 17, A2); s.t(665, 398, 'ABB 800xA', 17, A2)
s.box(30, 430, 740, 70, ['Design rule', 'Plan 20 % spare capacity on every segment from day one'], '#fef3c7', AMB, size=17)
fig(slug, 'dcs-fieldbus-protocol-selection-flowchart',
    'DCS fieldbus protocol selection flowchart for HART, FF H1 or Profibus PA by wiring and platform',
    'Diagram by Instrumentation Blog of DCS fieldbus protocol selection: HART for reused 4 to 20 mA wiring, FF H1 for DeltaV or Experion, Profibus PA for PCS 7 or 800xA.',
    'DCS Fieldbus Protocol Recommender', s.svg())

s = S(555, 'HART vs FOUNDATION Fieldbus H1 vs Profibus PA comparison table for speed, DCS interface, devices per segment and best use')
s.head('HART vs FF H1 vs Profibus PA for a DCS', A2)
rows = [('Speed', '1,200 bps', '31.25 kbps', '31.25 kbps'), ('Field signal', '4 to 20 mA + FSK', 'Fully digital', 'Fully digital'),
        ('DCS interface', 'AI card or mux', 'H1 card', 'DP/PA coupler'), ('Devices', '1 per loop', 'Up to 32', 'Up to 32'),
        ('Practical', 'Multidrop rare', '12 to 16', '10 to 20 in Ex'), ('Wiring reuse', 'Yes', 'New trunk', 'New trunk'),
        ('Strong on', 'All platforms', 'DeltaV, Experion', 'PCS 7, 800xA'), ('Best for', 'Retrofit', 'Greenfield', 'Siemens based')]
table(s, 30, 60, [(190, 'Parameter'), (180, 'HART'), (185, 'FF H1'), (185, 'Profibus PA')], rows, A, A2, L, 48, 17)
s.t(400, 530, 'All three use a 2 wire field cable; the DCS side hardware differs', 17, A, 'bold')
fig(slug, 'dcs-fieldbus-hart-vs-ff-vs-profibus-pa-infographic',
    'DCS fieldbus comparison chart of HART, FOUNDATION Fieldbus H1 and Profibus PA',
    'Diagram by Instrumentation Blog comparing HART, FF H1 and Profibus PA by speed, DCS interface card, devices per segment, wiring reuse and the DCS platforms they suit.',
    'HART vs FOUNDATION Fieldbus vs Profibus PA: DCS Fieldbus Integration Comparison', s.svg())

# ================= 8. Natural gas flow meters =================
slug = 'types-of-natural-gas-flow-meters'
A, A2, L = '#15803d', '#14532d', '#f0fdf4'

s = S(470, 'Ultrasonic natural gas flow meter transit time diagram with two transducers and sound pulses with and against the flow')
s.head('Ultrasonic Gas Flow Meter: Transit Time Principle', A2)
rect(s, 40, 150, 720, 140, L, A2, 3, 6)
s.ar(70, 220, 170, 220, A, 4); s.t(120, 200, 'Gas flow', 17, A, 'bold')
rect(s, 222, 128, 36, 22, A2, A2, 2, 3); rect(s, 542, 290, 36, 22, A2, A2, 2, 3)
s.t(240, 116, 'Transducer A', 17, A2, 'bold')
s.t(560, 335, 'Transducer B', 17, A2, 'bold')
s.ar(228, 152, 542, 287, '#2563eb', 3)
s.ar(574, 288, 260, 153, AMB, 3, '8 6')
s.box(40, 360, 230, 90, ['A to B', 'with the flow:', 'faster pulse'], '#eff6ff', '#2563eb', size=17)
s.box(285, 360, 230, 90, ['B to A', 'against the flow:', 'slower pulse'], '#fef3c7', AMB, size=17)
s.box(530, 360, 230, 90, ['Time difference', 'gives the flow', 'rate'], L, A, size=17)
s.t(620, 100, 'No moving parts', 17, A, 'bold'); s.t(620, 124, 'low pressure loss', 17, A)
fig(slug, 'natural-gas-flow-meter-ultrasonic-transit-time-diagram',
    'Ultrasonic natural gas flow meter transit time diagram with two transducers',
    'Diagram by Instrumentation Blog of an ultrasonic gas meter: pulses travel faster with the flow and slower against it, and the time difference gives the gas flow rate.',
    'Ultrasonic Flow Meters', s.svg())

s = S(610, 'Natural gas flow meter selection flowchart by custody transfer, mass flow, low flow and steady flow needs')
s.head('How to Choose a Natural Gas Flow Meter', A2)
qs = [['Custody transfer or', 'large pipeline?'], ['Direct mass', 'flow needed?'], ['Low flow, homes or', 'small commercial?'], ['Steady flow,', 'pipeline monitoring?']]
outs = [['Ultrasonic', 'no moving parts'], ['Coriolis, or', 'thermal mass if gas', 'is clean and dry'], ['Rotary', 'displacement'], ['Turbine', 'steady flow']]
for i, (q, o) in enumerate(zip(qs, outs)):
    cy = 110 + i * 120
    s.dia(250, cy, 380, 90, q, '#fff7e6', A2, 17)
    s.ar(440, cy, 498, cy, A2); s.t(468, cy - 10, 'Yes', 17, GREEN, 'bold')
    s.box(500, cy - 45, 270, 90, o, L, A, size=17)
    if i < 3: s.ar(250, cy + 45, 250, cy + 73, A2); s.t(262, cy + 66, 'No', 17, A2, 'bold', 'start')
s.ar(250, 515, 250, 528, A2); s.t(262, 524, 'No', 17, A2, 'bold', 'start')
s.box(60, 530, 400, 64, ['DP flow meter, low cost,', 'needs P and T compensation'], '#fef3c7', AMB, size=17)
fig(slug, 'natural-gas-flow-meter-selection-flowchart',
    'Natural gas flow meter selection flowchart for ultrasonic, Coriolis, rotary, turbine and DP meters',
    'Diagram by Instrumentation Blog of natural gas flow meter selection by billing accuracy, mass flow, flow rate and flow stability, from ultrasonic to DP meters.',
    'Choosing the Right Natural Gas Flow Meter', s.svg())

s = S(560, 'Six types of natural gas flow meters with principle, measured quantity and key trait: turbine, ultrasonic, Coriolis, thermal mass, DP and rotary')
s.head('6 Types of Natural Gas Flow Meters', A2)
cards = [('Turbine', '#0e7490', ['Rotor speed', 'proportional to flow'], 'Volume', 'Moving parts'),
         ('Ultrasonic', '#2563eb', ['Transit time of', 'sound pulses'], 'Volume', 'No moving parts'),
         ('Coriolis', '#7c3aed', ['Tube twist from', 'Coriolis effect'], 'Mass', 'Costly, bulky'),
         ('Thermal mass', '#b45309', ['Heat carried', 'away by the gas'], 'Mass', 'Clean, dry gas'),
         ('DP meter', '#be123c', ['Pressure drop across', 'a restriction'], 'Volume', 'Needs P, T compensation'),
         ('Rotary', A, ['Fixed volume', 'per rotation'], 'Volume', 'No power needed')]
for i, (t, c, pr, m, k) in enumerate(cards):
    x = 25 + (i % 3) * 255; y = 60 + (i // 3) * 245
    rect(s, x, y, 240, 225, '#ffffff', c, 2.5, 10)
    rect(s, x, y, 240, 46, c, c, 2.5, 10)
    s.t(x + 120, y + 31, t, 20, '#ffffff', 'bold')
    for j, ln in enumerate(pr): s.t(x + 120, y + 82 + j * 24, ln, 17, '#1a2b4a')
    s.ln(x + 20, y + 130, x + 220, y + 130, '#e5e7eb', 2)
    s.t(x + 120, y + 165, m, 18, c, 'bold')
    s.t(x + 120, y + 200, k, 17, GREY)
fig(slug, 'natural-gas-flow-meter-types-infographic',
    'Types of natural gas flow meter compared by working principle, volume or mass and key trait',
    'Diagram by Instrumentation Blog of six natural gas flow meter types: turbine, ultrasonic, Coriolis, thermal mass, differential pressure and rotary displacement, with principle and trait.',
    'Different Types of Natural Gas Flow Meters', s.svg())

# ================= 9. System architecture =================
slug = 'system-architecture-in-industrial-automation'
A, A2, L = '#4338ca', '#312e81', '#eef2ff'

s = S(610, 'PLC system architecture drawing with MES, SCADA server, historian, engineering station, Ethernet switch, PLC, HMI, remote IO and Modbus RTU devices')
s.head('PLC System Architecture Drawing Example', A2)
s.box(300, 55, 200, 45, ['MES or ERP'], '#f3f4f6', GREY, size=17)
s.pl([(300, 77), (150, 77), (150, 138)], A2, 2.5)
s.t(225, 68, 'OPC UA', 17, A, 'bold')
s.box(60, 140, 180, 55, ['SCADA server'], L, A, size=17)
s.box(310, 140, 180, 55, ['Historian'], L, A, size=17)
s.box(560, 140, 180, 55, ['Engineering PC'], L, A, size=17)
s.pl([(150, 195), (150, 220), (330, 220), (330, 238)], A2, 2.5)
s.ar(400, 195, 400, 238, A2)
s.pl([(650, 195), (650, 220), (470, 220), (470, 238)], A2, 2.5)
s.box(250, 240, 300, 42, ['Managed Ethernet switch'], '#fef3c7', AMB, size=17)
s.ar(400, 282, 400, 318, A2); s.t(388, 306, 'PROFINET', 17, A, 'bold', 'end')
s.pl([(520, 282), (520, 300), (685, 300), (685, 318)], A2, 2.5)
s.box(300, 320, 200, 60, ['PLC CPU', 'local IO rack'], '#ffffff', A2, size=17)
s.box(600, 320, 170, 60, ['Local HMI'], '#ffffff', A2, size=17)
s.pl([(300, 350), (155, 350), (155, 448)], A2, 2.5)
s.box(60, 450, 190, 56, ['Remote IO', 'PROFIBUS DP'], L, A, size=17)
s.ln(400, 380, 400, 430, '#16a34a', 3); s.ln(400, 430, 680, 430, '#16a34a', 4)
s.t(560, 418, 'Modbus RTU, RS485', 17, '#16a34a', 'bold')
s.ln(470, 430, 470, 458, '#16a34a', 3); s.ln(680, 430, 680, 458, '#16a34a', 3)
s.box(380, 458, 180, 56, ['Energy meter', 'slave 1'], '#dcfce7', '#16a34a', size=17)
s.box(590, 458, 180, 56, ['VFD', 'slave 2'], '#dcfce7', '#16a34a', size=17)
s.ln(155, 506, 155, 540, A2, 2.5)
s.box(60, 540, 710, 50, ['Field: transmitters, valves, 4 to 20 mA, HART, digital IO'], '#f3f4f6', GREY, size=17, bold_first=False)
fig(slug, 'system-architecture-in-industrial-automation-plc-diagram',
    'PLC system architecture diagram with SCADA, switch, HMI, remote IO and Modbus devices',
    'Diagram by Instrumentation Blog of a PLC system architecture drawing: SCADA, historian and engineering PC on a switch, the PLC, HMI, remote IO and a Modbus RTU bus with slave addresses.',
    'Step 3: Draw the Architecture Starting from the PLC', s.svg())

s = S(480, 'Five step flowchart to design a system architecture drawing in industrial automation, from device list to spare ports')
s.head('5 Steps to Design an Automation Architecture', A2)
steps = [('List all devices', 'Type, model, quantity and ports'), ('Know the protocols', 'A protocol for every connection'),
         ('Draw from the PLC', 'PLC, switch, SCADA, HMI, serial bus'), ('Choose the topology', 'Star, ring, daisy chain or redundant'),
         ('Document spare ports', 'DI, DO, AI, AO and spare comms ports')]
for i, (t, d) in enumerate(steps):
    y = 60 + i * 82
    s.box(70, y, 450, 62, [t, d], L if i % 2 == 0 else '#ffffff', A, size=17)
    num(s, 40, y + 31, i + 1, A, 15)
    if i < 4: s.ar(295, y + 62, 295, y + 80, A2)
s.box(550, 60, 220, 165, ['Rule', 'Do not open a', 'drawing tool until', 'the device list', 'is complete'], '#fef3c7', AMB, size=17)
s.box(550, 260, 220, 190, ['Rule', 'Label every line', 'with its protocol', 'and port; an', 'unlabelled line is', 'not complete'], '#fee2e2', RED, size=17)
fig(slug, 'system-architecture-in-industrial-automation-design-flowchart',
    'System architecture in industrial automation design flowchart in 5 steps',
    'Diagram by Instrumentation Blog of the 5 design steps for an automation architecture drawing: list devices, know the protocols, draw from the PLC, choose the topology, document spares.',
    'Step 1: List All Your Devices Before You Draw Anything', s.svg())

s = S(560, 'Industrial automation architecture layer model from Layer 0 field devices to Layer 5 enterprise with typical protocols')
s.head('Automation Architecture Layer Model: Layer 0 to 5', A2)
layers = [('Layer 5', 'Enterprise', 'ERP, MES, cloud platforms', 'OPC UA, REST API', '#6b7280'),
          ('Layer 4', 'Supervision', 'SCADA server, historian, engineering PC', 'Ethernet, OPC UA', '#4338ca'),
          ('Layer 3', 'Control', 'PLC, DCS, PAC', 'EtherNet/IP, PROFINET, Modbus TCP', '#0369a1'),
          ('Layer 2', 'HMI', 'Touchscreen panels, local operator stations', 'Ethernet, RS485', '#0f766e'),
          ('Layer 1', 'IO and smart devices', 'Remote IO, VFDs, energy meters, positioners', 'PROFIBUS, Modbus RTU, CANopen', '#15803d'),
          ('Layer 0', 'Field', 'Sensors, transmitters, actuators', '4 to 20 mA, HART, digital IO', '#b45309')]
for i, (l, n, d, p, c) in enumerate(layers):
    y = 58 + i * 72
    rect(s, 30, y, 210, 64, c, c, 2, 8)
    s.t(135, y + 27, l, 18, '#ffffff', 'bold'); s.t(135, y + 51, n, 17, '#ffffff')
    rect(s, 240, y, 530, 64, '#ffffff', c, 2, 8)
    s.t(255, y + 27, d, 17, '#1a2b4a', 'normal', 'start'); s.t(255, y + 51, p, 17, c, 'bold', 'start')
s.box(30, 500, 740, 46, ['Show Layer 0 to Layer 4 at minimum; add Layer 5 only for business systems'], L, A2, size=17, bold_first=False)
fig(slug, 'system-architecture-in-industrial-automation-layer-infographic',
    'System architecture in industrial automation layer model with devices and protocols per layer',
    'Diagram by Instrumentation Blog of the automation layer model from Layer 0 field devices to Layer 5 enterprise, listing typical devices and protocols for each layer.',
    'System Architecture in Industrial Automation: The Layer Model', s.svg())

# ================= 10. Cold junction compensation =================
slug = 'cold-junction-compensation-in-thermocouple'
A, A2, L = '#a21caf', '#701a75', '#fdf4ff'

s = S(480, 'Thermocouple cold junction compensation diagram with hot junction in the process, cold junction at the terminals, CJC sensor and instrument')
s.head('Cold Junction Compensation in a Thermocouple', A2)
rect(s, 30, 110, 170, 200, '#fff7ed', AMB, 2.5, 10)
s.t(80, 140, 'Process', 18, AMB, 'bold')
dot(s, 150, 210, RED, 9)
s.pl([(150, 210), (190, 170), (470, 170)], '#ca8a04', 4, False)
s.pl([(150, 210), (190, 250), (470, 250)], '#dc2626', 4, False)
s.t(330, 158, 'Chromel wire', 17, '#a16207', 'bold')
s.t(330, 275, 'Alumel wire', 17, RED, 'bold')
s.t(115, 340, 'Hot junction, T_hot', 17, RED, 'bold')
rect(s, 470, 140, 60, 140, '#f3f4f6', GREY, 2.5, 6)
dot(s, 490, 170, A2, 6); dot(s, 490, 250, A2, 6)
s.t(500, 125, 'Cold junction, T_cold', 17, A2, 'bold')
s.ln(530, 170, 610, 170, '#b45309', 3); s.ln(530, 250, 610, 250, '#b45309', 3)
s.box(420, 300, 180, 58, ['CJC sensor', 'RTD or thermistor'], L, A, size=17)
s.ln(500, 280, 500, 300, A, 2, '4 3')
s.pl([(600, 329), (690, 329), (690, 302)], A2, 2.5)
s.box(610, 120, 160, 180, ['Instrument', 'E_meas', 'plus E_cold', '= E_total'], L, A2, size=17)
rect(s, 30, 380, 740, 80, '#ffffff', A2, 2, 10)
s.t(400, 412, 'Seebeck EMF depends on T_hot minus T_cold', 17, A2, 'bold')
s.t(400, 440, 'Tables (IEC 60584, NIST) assume a 0 °C cold junction', 17, A2)
fig(slug, 'cold-junction-compensation-thermocouple-diagram',
    'Cold junction compensation diagram with hot junction, cold junction terminals and CJC sensor',
    'Diagram by Instrumentation Blog of thermocouple cold junction compensation: a CJC sensor measures the terminal temperature so the instrument can add E_cold to the measured EMF.',
    'Why Cold Junction Compensation Is Needed in Thermocouple Measurements', s.svg())

s = S(500, 'Cold junction compensation formula flowchart in five steps from measured EMF to the true hot junction temperature')
s.head('Cold Junction Compensation Formula in 5 Steps', A2)
steps = [('Measure E_meas', 'Thermocouple EMF in mV at the input'), ('Measure T_cold', 'CJC sensor at the terminals'),
         ('Look up E_cold', 'EMF at T_cold from the 0 °C table'), ('Add the EMF values', 'E_total = E_meas + E_cold'),
         ('Inverse lookup', 'T_hot from E_total in the same table')]
for i, (t, d) in enumerate(steps):
    y = 60 + i * 84
    s.box(70, y, 430, 62, [t, d], L if i % 2 == 0 else '#ffffff', A, size=17)
    num(s, 40, y + 31, i + 1, A, 15)
    if i < 4: s.ar(285, y + 62, 285, y + 82, A2)
s.box(530, 60, 240, 190, ['Key rule', 'Add millivolts,', 'never degrees:', 'Seebeck sensitivity', 'is not constant'], '#fee2e2', RED, size=17)
s.box(530, 285, 240, 160, ['Done by software', 'in smart transmitters', 'and DCS input cards', 'with NIST equations'], '#dcfce7', GREEN, size=17)
fig(slug, 'cold-junction-compensation-formula-flowchart',
    'Cold junction compensation formula flowchart from measured EMF to true temperature',
    'Diagram by Instrumentation Blog of the cold junction compensation steps: measure E_meas and T_cold, look up E_cold, add the EMF values, then convert E_total to temperature.',
    'Cold Junction Compensation Formula for Thermocouple Measurements', s.svg())

s = S(565, 'Type K cold junction compensation worked example: 2.000 mV plus 1.000 mV gives 73.6 degrees, with E_cold at 25 degrees for K, J, T and E')
s.head('Type K Cold Junction Compensation Example', A2)
rect(s, 25, 60, 380, 220, '#ffffff', A, 2.5, 10)
rect(s, 25, 60, 380, 44, A, A, 2.5, 10)
s.t(215, 90, 'With CJC', 20, '#ffffff', 'bold')
for k, ln in enumerate(['E_meas = 2.000 mV, T_cold = 25 °C', 'E_cold at 25 °C = 1.000 mV', 'E_total = 2.000 + 1.000 = 3.000 mV']):
    s.t(215, 135 + k * 30, ln, 17, A2)
s.t(215, 255, 'T_hot = 73.6 °C', 24, A, 'bold')
rect(s, 420, 60, 355, 220, '#ffffff', RED, 2.5, 10)
rect(s, 420, 60, 355, 44, RED, RED, 2.5, 10)
s.t(597, 90, 'Without CJC', 20, '#ffffff', 'bold')
for k, ln in enumerate(['2.000 mV reads 49.4 °C', 'Not exactly 25 °C because', 'the Seebeck coefficient', 'is non linear']):
    s.t(597, 135 + k * 26, ln, 17, A2)
s.t(597, 255, 'Error = 24.2 °C', 24, RED, 'bold')
table(s, 30, 300, [(180, 'Type'), (280, 'E_cold at 25 °C'), (280, 'Sensitivity at 25 °C')],
      [('Type K', '1.000 mV', '40.6 µV/°C'), ('Type J', '1.277 mV', '51.7 µV/°C'), ('Type T', '0.992 mV', '40.7 µV/°C'), ('Type E', '1.495 mV', '60.9 µV/°C')], A, A2, L, 44, 17)
s.t(400, 550, 'Values from the NIST ITS 90 reference tables', 17, GREY)
fig(slug, 'cold-junction-compensation-type-k-example-infographic',
    'Cold junction compensation Type K worked example with E_cold values for K, J, T and E',
    'Diagram by Instrumentation Blog of a Type K worked example: 2.000 mV plus 1.000 mV at a 25 °C cold junction gives 3.000 mV, or 73.6 °C, instead of 49.4 °C.',
    'Worked Example: Type K Thermocouple Cold Junction Compensation Calculation', s.svg())

main()
