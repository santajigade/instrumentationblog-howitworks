import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'

def dot(s, x, y, c='#1a2b4a', r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def rect(s, x, y, w, h, fill='#ffffff', stroke='#1a2b4a', sw=2.5, rx=0):
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

# ================= 1. Conveyor safety switches =================
slug = 'conveyor-safety-switches-types'
A, A2, L = '#c2410c', '#7c2d12', '#fff7ed'

s = S(560, 'Belt conveyor top view with pull cord, belt sway and zero speed switches wired to the safety circuit')
s.head('Where Conveyor Safety Switches Sit', A2)
# pulleys and belt
rect(s, 110, 185, 36, 110, '#d1d5db', '#1a2b4a', 2.5, 6)
rect(s, 640, 185, 36, 110, '#d1d5db', '#1a2b4a', 2.5, 6)
rect(s, 128, 200, 530, 80, '#374151', '#1a2b4a', 2)
s.ar(300, 240, 480, 240, '#ffffff', 3)
s.t(390, 268, 'Belt travel', 17, '#ffffff', 'bold')
s.ln(676, 240, 700, 240, '#1a2b4a', 4)
s.box(700, 212, 86, 56, ['Motor'], '#ffffff', A2, size=17)
s.t(128, 316, 'Tail pulley', 17, GREY, 'normal', 'middle')
s.t(658, 316, 'Drive pulley', 17, GREY, 'normal', 'middle')
# zero speed sensor at tail pulley
s.ln(110, 240, 90, 240, '#1a2b4a', 4)
rect(s, 40, 225, 48, 30, A, A2, 2, 4); s.t(64, 246, 'ZS', 17, '#ffffff', 'bold')
# pull ropes both sides
for y in (130, 352):
    s.ln(200, y, 600, y, A, 2.5, '8 5')
    for x in (200, 400, 600):
        rect(s, x - 16, y - 16, 32, 32, '#ffffff', A2, 2.5, 4); s.ln(x - 8, y, x + 8, y, A2, 3)
s.t(300, 120, 'pull rope', 17, A, 'normal')
s.t(108, 386, 'switches at most 100 m apart', 17, A, 'normal', 'start')
# belt sway rollers
for y, yb in ((193, 160), (287, 304)):
    s.raw(f'<circle cx="520" cy="{y}" r="8" fill="#ffffff" stroke="{A2}" stroke-width="2.5"/>')
    s.ln(520, y + (-8 if y < 240 else 8), 520, yb + (16 if y < 240 else 0), A2, 2.5)
    rect(s, 506, yb, 28, 16, A, A2, 2, 3)
num(s, 160, 130, 1, A2)
num(s, 560, 168, 2, A2)
num(s, 64, 200, 3, A2)
# safety circuit
s.box(250, 420, 300, 54, ['Safety relay or PLC'], L, A, size=17)
s.pl([(400, 368), (400, 418)], A2, 2, True, '6 4')
s.pl([(550, 447), (743, 447), (743, 270)], A2, 2, True, '6 4')
s.t(650, 438, 'trips drive', 17, A2, 'bold')
s.pl([(64, 255), (64, 447), (248, 447)], A2, 2, True, '6 4')
num(s, 225, 420, 4, A2)
for x, tx in ((95, '1 Pull cord'), (265, '2 Belt sway'), (460, '3 Zero speed sensor'), (680, '4 Interlock')): s.t(x, 506, tx, 17, A2, 'bold')
s.t(400, 538, 'Any switch opens the safety circuit and stops the belt', 17, GREY)
fig(slug, 'conveyor-safety-switches-belt-layout-diagram',
    'conveyor safety switches layout with pull cord, belt sway and zero speed switch on a belt',
    'Diagram by Instrumentation Blog of a belt conveyor with pull cord switches on both sides, belt sway rollers and a zero speed sensor wired to the safety relay.',
    'What Are Conveyor Safety Switches?', s.svg())

s = S(560, 'Flowchart of a pull cord switch trip and the four steps to restart the conveyor')
s.head('Pull Cord Trip and Safe Restart', A2)
s.box(30, 70, 220, 80, ['Rope pulled', 'anywhere on belt'], L, A, size=17)
s.box(290, 70, 220, 80, ['Switch trips', 'and latches, flag up'], L, A, size=17)
s.box(550, 70, 220, 80, ['Safety circuit opens', 'belt stops'], A, A2, '#ffffff', size=17)
s.ar(250, 110, 288, 110); s.ar(510, 110, 548, 110)
s.ar(660, 150, 660, 188)
s.box(550, 190, 220, 80, ['1 Locate switch', 'flag or indication'], L, A, size=17)
s.ar(550, 230, 512, 230)
s.box(290, 190, 220, 80, ['2 Find cause', 'person, jam, damage'], L, A, size=17)
s.ar(400, 270, 400, 298)
s.dia(400, 355, 220, 110, ['Area safe?'], '#ffffff', A2, size=17)
s.pl([(290, 355), (140, 355), (140, 272)], A2)
s.t(210, 345, 'No', 17, A2, 'bold')
s.box(30, 190, 220, 80, ['Clear fault', 'with lockout tagout'], '#ffffff', A, size=17)
s.pl([(250, 230), (288, 230)], A2)
s.ar(510, 355, 548, 355); s.t(529, 343, 'Yes', 17, A2, 'bold')
s.box(550, 315, 220, 80, ['3 Reset by hand', 'at that switch'], L, A, size=17)
s.ar(660, 395, 660, 428)
s.box(550, 430, 220, 80, ['4 Prestart warning', 'then restart from', 'control room'], A, A2, '#ffffff', size=17)
s.t(280, 470, 'Latching forces a check', 17, GREY)
s.t(280, 495, 'before any restart', 17, GREY)
fig(slug, 'conveyor-safety-switches-pull-cord-trip-flowchart',
    'pull cord switch trip flowchart with locate, find cause, manual reset and restart steps',
    'Diagram by Instrumentation Blog of what happens when a pull cord is pulled and the four steps an operator follows before the conveyor restarts.',
    '4 Steps After a Pull Cord Trip', s.svg())

s = S(540, 'Zero speed switch set point formula with belt speed 2.5 m/s and pulley 0.5 m example')
s.head('Zero Speed Switch Set Point', A2)
s.box(40, 60, 720, 100, ['N = (v × 60) ÷ (π × D)', 'Trip speed = N × underspeed percent'], L, A, size=22)
s.t(400, 190, 'N pulley rpm,  v belt speed m/s,  D pulley diameter m', 17, GREY)
s.box(40, 215, 230, 110, ['Belt speed', 'v = 2.5 m/s'], '#ffffff', A, size=20)
s.box(285, 215, 230, 110, ['Pulley', 'D = 0.5 m'], '#ffffff', A, size=20)
s.box(530, 215, 230, 110, ['Trip setting', '80 percent'], '#ffffff', A, size=20)
s.box(40, 345, 345, 100, ['Normal speed', '150 ÷ 1.571 = 95.5 rpm'], A, A2, '#ffffff', size=20)
s.box(415, 345, 345, 100, ['Trip speed', '95.5 × 0.8 = 76.4 rpm'], A2, A2, '#ffffff', size=20)
s.ar(385, 395, 413, 395)
s.t(400, 480, 'Common underspeed settings: 70 to 90 percent of normal speed', 17, A2, 'bold')
s.t(400, 510, 'Use the lagged pulley diameter; with a VFD scale the limit to commanded speed', 17, GREY)
fig(slug, 'conveyor-safety-switches-zero-speed-set-point-infographic',
    'zero speed switch set point formula worked example 95.5 rpm normal and 76.4 rpm trip',
    'Diagram by Instrumentation Blog of the zero speed switch formula with the article example: 2.5 m/s belt and 0.5 m pulley give 95.5 rpm and a 76.4 rpm trip.',
    'Zero Speed Switch Set Point Formula', s.svg())

# ================= 2. Current mirror =================
slug = 'current-mirror-bjt-mosfet-circuit'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'

def npn(s, x, y, mirror=False, c='#1a2b4a'):
    # base bar at x, collector up, emitter down; mirror puts leads on the left
    d = -1 if mirror else 1
    s.ln(x, y - 26, x, y + 26, c, 4)
    s.ln(x, y - 10, x + d * 30, y - 34, c, 2.5); s.ln(x + d * 30, y - 34, x + d * 30, y - 60, c, 2.5)
    s.ln(x, y + 10, x + d * 30, y + 34, c, 2.5); s.ln(x + d * 30, y + 34, x + d * 30, y + 60, c, 2.5)
    # emitter arrow
    ex, ey = x + d * 30, y + 34
    s.raw(f'<polygon points="{ex},{ey} {ex - d*13},{ey - 3} {ex - d*5},{ey - 12}" fill="{c}"/>')
    s.raw(f'<circle cx="{x + d*14}" cy="{y}" r="36" fill="none" stroke="{c}" stroke-width="2"/>')

s = S(560, 'Basic BJT current mirror circuit with reference resistor, diode connected Q1 and output Q2')
s.head('Basic BJT Current Mirror Circuit', A2)
s.ln(150, 80, 650, 80, '#1a2b4a', 3); s.t(400, 70, 'VCC = 12 V', 18, A2, 'bold')
s.ln(150, 480, 650, 480, '#1a2b4a', 3)
for x in (380, 400, 420): pass
s.ln(385, 490, 415, 490, '#1a2b4a', 2.5); s.ln(392, 498, 408, 498, '#1a2b4a', 2.5); s.ln(398, 506, 402, 506, '#1a2b4a', 2.5)
s.ln(400, 480, 400, 490)
# R
s.ln(250, 80, 250, 110)
rect(s, 236, 110, 28, 80, L, A2, 2.5)
s.t(226, 145, 'R', 20, A2, 'bold', 'end'); s.t(226, 170, '11.3 kΩ', 17, A2, 'normal', 'end')
s.ln(250, 190, 250, 270)
# Q1 (leads on left side: mirror)
npn(s, 280, 330, mirror=True)
s.ln(250, 390, 250, 480)
# diode connection: collector node to base
dot(s, 250, 230); s.pl([(250, 230), (300, 230), (300, 330), (280, 330)], '#1a2b4a', 2.5, False)
# Q2 leads on right
npn(s, 520, 330)
s.ln(550, 390, 550, 480)
s.ln(280, 330, 520, 330, '#1a2b4a', 2.5); dot(s, 300, 330)
s.t(400, 356, 'shared base, same VBE', 17, A, 'bold')
# load
s.ln(550, 80, 550, 110)
rect(s, 536, 110, 28, 80, '#ffffff', A2, 2.5)
s.raw('<line x1="526" y1="182" x2="576" y2="118" stroke="#1a2b4a" stroke-width="2" marker-end="url(#ah)"/>')
s.t(590, 150, 'RL load', 17, A2, 'bold', 'start')
s.ln(550, 190, 550, 270)
s.t(222, 318, 'Q1', 18, A2, 'bold', 'end'); s.t(598, 318, 'Q2', 18, A2, 'bold', 'start')
s.ar(270, 205, 270, 255, RED, 2.5); s.t(282, 222, 'Iref', 17, RED, 'bold', 'start')
s.ar(570, 205, 570, 255, RED, 2.5); s.t(582, 222, 'Iout', 17, RED, 'bold', 'start')
s.t(400, 535, 'Iref = (12 − 0.7) ÷ 11.3 kΩ = 1.00 mA,  Iout ≈ 0.98 mA', 18, A2, 'bold')
fig(slug, 'current-mirror-bjt-circuit-diagram',
    'current mirror circuit diagram with diode connected Q1, output Q2 and reference resistor',
    'Diagram by Instrumentation Blog of a basic NPN current mirror: R sets Iref in diode connected Q1, and Q2 with the same VBE copies it into the load.',
    'How the Basic Current Mirror Works', s.svg())

s = S(580, 'Flowchart of the step by step design of a BJT current mirror')
s.head('Designing a BJT Current Mirror', A2)
steps = [['1 Choose Iref and VCC', 'Iref = 1 mA, VCC = 12 V'],
         ['2 Assume VBE', '0.7 V for silicon'],
         ['3 Calculate R', '(12 − 0.7) ÷ 0.001 = 11.3 kΩ'],
         ['4 Base current correction', 'β = 100: Iout = 0.980 mA']]
for i, st in enumerate(steps):
    y = 62 + i * 88
    s.box(150, y, 500, 68, st, L, A, size=18)
    if i < 3: s.ar(400, y + 68, 400, y + 86)
s.ar(400, 394, 400, 412)
s.dia(400, 460, 300, 92, ['VCE2 above', '0.2 to 0.3 V?'], '#ffffff', A2, size=17)
s.ar(250, 460, 212, 460); s.t(231, 450, 'No', 17, A2, 'bold')
s.box(20, 425, 190, 70, ['Reduce RL', 'or raise VCC'], '#ffffff', A, size=17)
s.ar(550, 460, 588, 460); s.t(569, 450, 'Yes', 17, A2, 'bold')
s.box(590, 425, 190, 70, ['5 Match Q1, Q2', 'same temperature'], A, A2, '#ffffff', size=17)
s.t(400, 545, 'Early error too large? Add emitter resistors, Wilson or cascode', 17, GREY)
fig(slug, 'current-mirror-bjt-design-steps-flowchart',
    'current mirror circuit using BJT design flowchart from reference current to matching',
    'Diagram by Instrumentation Blog of the BJT current mirror design steps using the article values: 1 mA, 12 V, 11.3 kΩ and β of 100.',
    'Current Mirror Circuit Using BJT: Step by Step Design', s.svg())

s = S(590, 'Current mirror formula card with base current and Early effect worked example')
s.head('Current Mirror Formulas and Errors', A2)
s.box(30, 60, 360, 150, ['Reference current', 'Iref = (VCC − VBE) ÷ R', '(12 − 0.7) ÷ 11.3 kΩ', '= 1.00 mA'], L, A, size=18)
s.box(410, 60, 360, 150, ['Base current error', 'Iout = Iref × β ÷ (β + 2)', '1.00 × 100 ÷ 102', '= 0.980 mA'], L, A, size=18)
s.box(30, 230, 740, 120, ['Early effect: Iout × (1 + (VCE2 − VCE1) ÷ VA)', 'VA = 100 V, VCE2 = 5 V, VCE1 = 0.7 V', '0.9804 × 1.043 ≈ 1.023 mA'], A, A2, '#ffffff', size=18)
# small bar chart
X0, Y0 = 200, 520
vals = [('Iref', 1.000), ('β error', 0.980), ('with Early', 1.023)]
for i, (lab, v) in enumerate(vals):
    x = 110 + i * 150
    h = (v - 0.9) * 900
    rect(s, x, Y0 - h, 90, h, [A, '#a78bfa', A2][i], A2, 2)
    s.t(x + 45, Y0 - h - 8, f'{v:.3f} mA', 17, A2, 'bold')
    s.t(x + 45, Y0 + 24, lab, 17, GREY)
s.ln(80, Y0, 560, Y0, '#1a2b4a', 2)
s.t(320, 576, 'Bar scale starts at 0.9 mA to show the small errors', 17, GREY)
s.t(670, 430, 'Wilson and', 17, A2, 'bold'); s.t(670, 455, 'cascode cut', 17, A2, 'bold'); s.t(670, 480, 'both errors', 17, A2, 'bold')
fig(slug, 'current-mirror-formula-early-effect-infographic',
    'current mirror formula worked example showing 1.00 mA reference and 1.023 mA output',
    'Diagram by Instrumentation Blog of the current mirror formulas with the article example: 1.00 mA reference, 0.980 mA after base current and 1.023 mA with Early effect.',
    'Current Mirror Formulas', s.svg())

# ================= 3. Servo level gauge =================
slug = 'servo-level-gauge-working-principle'
A, A2, L = '#0e7490', '#164e63', '#ecfeff'

s = S(580, 'Servo level gauge parts on a tank: servo motor, magnetic coupling, Hall sensors, drum, wire and displacer')
s.head('Servo Level Gauge Parts on a Tank', A2)
rect(s, 100, 80, 330, 130, '#f3f4f6', '#1a2b4a', 2.5, 8)
s.box(115, 100, 90, 50, ['Motor'], A, A2, '#ffffff', size=17)
s.ln(205, 125, 230, 125, '#1a2b4a', 4)
rect(s, 230, 105, 16, 40, '#fca5a5', '#1a2b4a', 2); rect(s, 250, 105, 16, 40, '#93c5fd', '#1a2b4a', 2)
s.ln(248, 95, 248, 155, GREY, 2, '4 3')
s.ln(266, 125, 298, 125, '#1a2b4a', 4)
s.raw(f'<circle cx="330" cy="135" r="32" fill="{L}" stroke="#1a2b4a" stroke-width="2.5"/>')
for k in range(-24, 25, 8): s.ln(330 + k, 107 + abs(k)//4, 330 + k, 163 - abs(k)//4, A, 1.2)
for x in (236, 248, 260): rect(s, x - 5, 155, 10, 10, '#fde68a', '#1a2b4a', 1.5)
s.raw('<path d="M60 210 L60 540 L460 540 L460 210" fill="none" stroke="#1a2b4a" stroke-width="3"/>')
s.ln(60, 210, 460, 210, '#1a2b4a', 3)
s.raw('<rect x="62" y="380" width="396" height="158" fill="#bae6fd" opacity="0.8"/>')
s.ln(62, 380, 458, 380, A, 2.5)
s.ln(362, 135, 362, 362, '#1a2b4a', 1.8)
rect(s, 342, 362, 40, 40, A2, '#1a2b4a', 2, 6)
num(s, 160, 180, 5, A2); num(s, 248, 190, 4, A2); num(s, 248, 70, 3, A2); num(s, 395, 100, 2, A2); num(s, 412, 350, 1, A2)
for i, tx in enumerate(['1 Displacer', '2 Wire and grooved drum', '3 Magnetic coupling', '4 Hall effect sensors', '5 Servo motor and control']):
    s.t(490, 250 + i * 32, tx, 17, A2, 'normal', 'start')
s.t(490, 430, 'Displacer is denser than', 17, GREY, 'normal', 'start')
s.t(490, 455, 'the liquid and hangs at', 17, GREY, 'normal', 'start')
s.t(490, 480, 'the surface on the wire', 17, GREY, 'normal', 'start')
s.t(240, 470, 'Wire position = level', 18, A2, 'bold')
s.t(240, 500, 'accuracy about ±0.4 to 0.7 mm', 17, GREY)
fig(slug, 'servo-level-gauge-working-principle-parts-diagram',
    'servo level gauge working principle diagram with displacer, wire drum, magnetic coupling and motor',
    'Diagram by Instrumentation Blog of the five core parts of a servo level gauge: displacer, wire and drum, magnetic coupling, Hall sensors and servo motor.',
    'The 5 Core Parts of a Servo Level Gauge', s.svg())

s = S(560, 'Null balance control loop flowchart of a servo level gauge')
s.head('Null Balance Control Loop', A2)
s.box(270, 60, 260, 70, ['Hall sensors read', 'apparent weight'], L, A, size=17)
s.ar(400, 130, 400, 160)
s.dia(400, 215, 300, 110, ['Compare with', 'reference weight'], '#ffffff', A2, size=17)
s.ar(250, 215, 192, 215); s.t(220, 205, 'Lower', 17, A2, 'bold')
s.ar(550, 215, 608, 215); s.t(580, 205, 'Higher', 17, A2, 'bold')
s.box(20, 175, 170, 160, ['Level rose', 'buoyancy up', 'motor winds in,', 'raises displacer'], L, A, size=17)
s.box(610, 175, 170, 160, ['Level fell', 'buoyancy down', 'motor pays out,', 'lowers displacer'], L, A, size=17)
s.ar(400, 270, 400, 310); s.t(416, 296, 'Equal', 17, A2, 'bold', 'start')
s.box(270, 312, 260, 70, ['Balanced', 'error = zero'], A, A2, '#ffffff', size=17)
s.pl([(105, 335), (105, 420), (268, 420)], A2)
s.pl([(695, 335), (695, 420), (532, 420)], A2)
s.ar(400, 382, 400, 398)
s.box(270, 400, 260, 70, ['Drum position', 'converted to level'], A, A2, '#ffffff', size=17)
s.pl([(400, 470), (400, 525), (792, 525), (792, 95), (533, 95)], GREY, 2, True, '6 4')
s.t(230, 515, 'loop repeats continuously', 17, GREY)
fig(slug, 'servo-level-gauge-working-principle-null-balance-flowchart',
    'null balance control loop flowchart of a servo tank gauge tracking the liquid surface',
    'Diagram by Instrumentation Blog of the servo gauge null balance loop: the motor moves the displacer until apparent weight returns to the reference, then reads wire position.',
    'How Null-Balance Control Actually Works', s.svg())

s = S(540, 'Servo gauge density formula from buoyancy with worked example of 815 kg per cubic metre')
s.head('Density From a Servo Gauge', A2)
s.box(40, 60, 720, 90, ['Fb = ρ × g × A × h', 'ρ = ΔF ÷ (g × A × Δh)'], L, A, size=22)
s.t(400, 178, 'ΔF change in apparent weight,  A displacer area,  Δh change in immersion', 17, GREY)
s.box(40, 200, 230, 100, ['ΔF', '0.4 N'], '#ffffff', A, size=20)
s.box(285, 200, 230, 100, ['A', '0.001 m²'], '#ffffff', A, size=20)
s.box(530, 200, 230, 100, ['Δh', '0.05 m'], '#ffffff', A, size=20)
s.box(40, 325, 345, 100, ['Denominator', '9.81 × 0.001 × 0.05', '= 0.0004905'], L, A, size=18)
s.box(415, 325, 345, 100, ['Liquid density', '0.4 ÷ 0.0004905', '≈ 815 kg/m³'], A, A2, '#ffffff', size=18)
s.ar(385, 375, 413, 375)
s.t(400, 465, 'Raise the displacer by Δh, read the weight change, solve for ρ', 17, A2, 'bold')
s.t(400, 495, 'Repeat at several depths to profile a stratified tank', 17, GREY)
fig(slug, 'servo-level-gauge-working-principle-density-formula-infographic',
    'servo gauge liquid density formula worked example giving about 815 kg per cubic metre',
    'Diagram by Instrumentation Blog of how a servo gauge calculates density from buoyancy, using 0.4 N, 0.001 square metre and 0.05 m to get about 815 kg per cubic metre.',
    'Live Liquid Density Calculator (Buoyancy Method)', s.svg())

# ================= 4. Single line diagram =================
slug = 'single-line-diagram-symbols-and-how-to-read-one'
A, A2, L = '#15803d', '#14532d', '#f0fdf4'

def cb_ansi(s, x, y, c='#1a2b4a'):  # square breaker in vertical line centered y
    rect(s, x - 13, y - 13, 26, 26, '#ffffff', c, 2.5)
def xfmr(s, x, y, c='#1a2b4a'):
    s.raw(f'<circle cx="{x}" cy="{y-14}" r="20" fill="none" stroke="{c}" stroke-width="2.5"/>')
    s.raw(f'<circle cx="{x}" cy="{y+14}" r="20" fill="none" stroke="{c}" stroke-width="2.5"/>')
def ground(s, x, y, c='#1a2b4a'):
    s.ln(x - 16, y, x + 16, y, c, 2.5); s.ln(x - 10, y + 7, x + 10, y + 7, c, 2.5); s.ln(x - 4, y + 14, x + 4, y + 14, c, 2.5)

s = S(600, 'Example single line diagram from utility source through transformer, bus bars, breakers, CT and motor')
s.head('Single Line Diagram Example', A2)
s.raw(f'<circle cx="300" cy="90" r="24" fill="{L}" stroke="#1a2b4a" stroke-width="2.5"/>'); s.t(300, 97, 'U', 18, A2, 'bold')
s.t(340, 96, 'Utility source, highest voltage', 17, A2, 'normal', 'start')
s.ln(300, 114, 300, 140); cb_ansi(s, 300, 153); s.ln(300, 166, 300, 190)
s.t(325, 159, 'Main breaker', 17, A2, 'normal', 'start')
xfmr(s, 300, 224); s.t(332, 214, 'Transformer, steps voltage down', 17, A2, 'normal', 'start')
s.pl([(320, 240), (380, 240), (380, 256)], '#1a2b4a', 2.5, False); ground(s, 380, 256); s.t(404, 268, 'Neutral earthed', 17, A2, 'normal', 'start')
s.ln(300, 258, 300, 290)
s.ln(120, 290, 680, 290, A2, 7); s.t(690, 296, 'Bus', 17, A2, 'bold', 'start')
s.t(120, 278, 'LV bus bar', 17, GREY, 'normal', 'start')
feeders = [(180, 'M', 'Motor'), (400, 'L', 'Panel'), (600, None, 'Tie, NO')]
for x, sym, lab in feeders:
    dot(s, x, 290, A2, 5)
    s.ln(x, 290, x, 320)
    if sym is None:
        # normally open tie breaker
        cb_ansi(s, x, 333); s.t(x + 22, 339, 'NO tie', 17, RED, 'bold', 'start'); s.ln(x, 346, x, 380); s.t(x, 400, 'to 2nd bus', 17, GREY)
        continue
    cb_ansi(s, x, 333); s.ln(x, 346, x, 400)
    s.raw(f'<circle cx="{x}" cy="380" r="9" fill="none" stroke="{A}" stroke-width="2.5"/>')
    s.ln(x, 400, x, 430)
    if sym == 'M':
        s.raw(f'<circle cx="{x}" cy="456" r="26" fill="{L}" stroke="#1a2b4a" stroke-width="2.5"/>'); s.t(x, 463, 'M', 20, A2, 'bold')
    else:
        rect(s, x - 36, 430, 72, 52, L, '#1a2b4a', 2.5, 4); s.t(x, 463, 'Load', 17, A2, 'bold')
    s.t(x + 16, 386, 'CT', 17, A, 'bold', 'start')
s.t(180, 510, 'CT 600 to 5 for', 17, GREY); s.t(180, 534, 'metering, protection', 17, GREY)
s.t(400, 580, 'One line stands for all three phase conductors', 18, A2, 'bold')
fig(slug, 'single-line-diagram-example-symbols-diagram',
    'single line diagram example with utility source, breaker, transformer, bus bar, CT and motor',
    'Diagram by Instrumentation Blog of a simple single line diagram read top to bottom from the utility source through the transformer to the bus, feeders and a normally open tie.',
    'Common SLD Symbols', s.svg())

s = S(600, 'Flowchart of the five steps to read a single line diagram')
s.head('5 Steps to Read a Single Line Diagram', A2)
s.box(200, 70, 400, 64, ['Check the legend first', 'IEC or ANSI symbols?'], '#ffffff', A2, size=17)
s.ar(400, 134, 400, 172)
steps = [['1 Start at the top', 'utility feed or generator'],
         ['2 Follow voltage down', 'primary and secondary at each transformer'],
         ['3 Identify each symbol', 'breaker, switch, fuse, motor, load'],
         ['4 Trace bus bars and lines', 'what feeds what, check NO tie breakers'],
         ['5 Read ratings and tags', 'fault kA, breaker rating, relay settings']]
for i, st in enumerate(steps):
    y = 174 + i * 78
    s.box(130, y, 540, 62, st, L if i % 2 == 0 else '#ffffff', A, size=17)
    if i < 4: s.ar(400, y + 62, 400, y + 76)
s.t(400, 582, 'Top to bottom, highest voltage to lowest', 17, GREY)
fig(slug, 'single-line-diagram-reading-steps-flowchart',
    'how to read a single line diagram in five steps flowchart from source to ratings',
    'Diagram by Instrumentation Blog of the five step reading order for an SLD, starting with the legend and working top to bottom from the highest voltage source.',
    '5 Steps to Read an SLD', s.svg())

s = S(560, 'IEC and ANSI single line diagram symbols compared for breaker, fuse, transformer and disconnect')
s.head('IEC vs ANSI SLD Symbols', A2)
s.box(40, 55, 200, 44, ['Equipment'], A2, A2, '#ffffff', size=18)
s.box(260, 55, 240, 44, ['IEC style'], A, A2, '#ffffff', size=18)
s.box(520, 55, 240, 44, ['ANSI style'], A, A2, '#ffffff', size=18)
rows = ['Circuit breaker', 'Fuse', 'Transformer', 'Disconnect']
for i, r in enumerate(rows):
    yc = 150 + i * 100
    rect(s, 40, yc - 42, 720, 84, L if i % 2 == 0 else '#ffffff', '#cbd5e1', 1.5, 6)
    s.t(140, yc + 6, r, 18, A2, 'bold')
for i in range(4):
    yc = 150 + i * 100
    xi, xa = 380, 640
    if i == 0:
        s.ln(xi, yc - 36, xi, yc - 14); s.ln(xi, yc - 14, xi - 16, yc + 16); s.ln(xi, yc + 18, xi, yc + 36)
        s.ln(xi - 7, yc - 21, xi + 7, yc - 7, '#1a2b4a', 2.5); s.ln(xi + 7, yc - 21, xi - 7, yc - 7, '#1a2b4a', 2.5)
        s.t(xi + 22, yc + 6, 'crossbars', 17, GREY, 'normal', 'start')
        s.ln(xa, yc - 36, xa, yc - 14); rect(s, xa - 14, yc - 14, 28, 28, '#ffffff'); s.ln(xa, yc + 14, xa, yc + 36)
        s.t(xa + 24, yc + 6, 'box', 17, GREY, 'normal', 'start')
    if i == 1:
        s.ln(xi, yc - 36, xi, yc + 36); rect(s, xi - 9, yc - 20, 18, 40, 'none')
        s.ln(xa, yc - 36, xa, yc - 16)
        s.raw(f'<path d="M{xa} {yc-16} C{xa+18} {yc-16} {xa+18} {yc} {xa} {yc} C{xa-18} {yc} {xa-18} {yc+16} {xa} {yc+16}" fill="none" stroke="#1a2b4a" stroke-width="2.5"/>')
        s.ln(xa, yc + 16, xa, yc + 36)
    if i == 2:
        s.raw(f'<circle cx="{xi}" cy="{yc-11}" r="18" fill="none" stroke="#1a2b4a" stroke-width="2.5"/>')
        s.raw(f'<circle cx="{xi}" cy="{yc+11}" r="18" fill="none" stroke="#1a2b4a" stroke-width="2.5"/>')
        for k, d in ((xa - 12, 1), (xa + 12, -1)):
            p = f'M{k} {yc-30} ' + ' '.join(f'a8 8 0 0 {1 if d==1 else 0} 0 15' for _ in range(4))
            s.raw(f'<path d="{p}" fill="none" stroke="#1a2b4a" stroke-width="2.5" transform="scale(1,1)"/>')
        s.ln(xa - 2, yc - 30, xa - 2, yc + 30, '#1a2b4a', 1.5); s.ln(xa + 2, yc - 30, xa + 2, yc + 30, '#1a2b4a', 1.5)
    if i == 3:
        for x, lab in ((xi, 'QS'), (xa, 'DS')):
            s.ln(x, yc - 36, x, yc - 14); s.ln(x, yc - 14, x - 18, yc + 14); s.ln(x, yc + 18, x, yc + 36)
            s.ln(x - 6, yc + 18, x + 6, yc + 18)
            s.t(x + 22, yc + 6, lab, 18, A2, 'bold', 'start')
s.t(400, 545, 'Keep one convention per drawing and confirm it in the legend', 17, GREY)
fig(slug, 'single-line-diagram-iec-vs-ansi-symbols-infographic',
    'IEC vs ANSI single line diagram symbols for breaker, fuse, transformer and disconnect switch',
    'Diagram by Instrumentation Blog comparing IEC and ANSI symbols for a circuit breaker, fuse, transformer and disconnect switch as listed in the article.',
    'IEC vs ANSI Symbol Differences', s.svg())

# ================= 5. Thermowells =================
slug = 'types-of-thermowells'
A, A2, L = '#be123c', '#881337', '#fff1f2'

s = S(585, 'Thermowell stem profiles straight, tapered and stepped with bore, connection and insertion length')
s.head('Thermowell Stem Profiles', A2)
cols = [(150, 'Straight'), (400, 'Tapered'), (650, 'Stepped')]
top, conn_b, tip = 80, 140, 440
for cx, name in cols:
    # process connection block (hex)
    rect(s, cx - 50, top, 100, conn_b - top, '#e5e7eb', '#1a2b4a', 2.5, 4)
    if name == 'Straight':
        pts = [(cx - 26, conn_b), (cx - 26, tip), (cx + 26, tip), (cx + 26, conn_b)]
    elif name == 'Tapered':
        pts = [(cx - 32, conn_b), (cx - 18, tip), (cx + 18, tip), (cx + 32, conn_b)]
    else:
        pts = [(cx - 32, conn_b), (cx - 32, 300), (cx - 18, 300), (cx - 18, tip), (cx + 18, tip), (cx + 18, 300), (cx + 32, 300), (cx + 32, conn_b)]
    d = 'M' + ' L'.join(f'{x} {y}' for x, y in pts)
    s.raw(f'<path d="{d}" fill="{L}" stroke="#1a2b4a" stroke-width="2.5"/>')
    # bore
    s.raw(f'<rect x="{cx-8}" y="{top}" width="16" height="{tip - 14 - top}" fill="#ffffff" stroke="{A}" stroke-width="2"/>')
    s.t(cx, 478, name, 20, A2, 'bold')
# insertion length dimension on straight
s.ln(80, conn_b, 98, conn_b, GREY, 1.5); s.ln(80, tip, 98, tip, GREY, 1.5)
s.raw(f'<line x1="88" y1="{conn_b+4}" x2="88" y2="{tip-4}" stroke="{GREY}" stroke-width="2" marker-end="url(#ah)" marker-start="url(#ah)"/>')
s.t(68, 300, 'U', 20, A2, 'bold', 'end')
s.t(400, 112, 'connection', 17, '#1a2b4a', 'normal') if False else None
s.t(150, 70, 'process connection', 17, GREY) if False else None
num(s, 150 + 74, 110, 1, A2); num(s, 150 + 52, 260, 2, A2); num(s, 150 + 46, 410, 3, A2)
for x, tx in ((115, '1 Process connection'), (330, '2 Stem with bore'), (500, '3 Solid tip'), (670, 'U insertion length')): s.t(x, 512, tx, 17, A2, 'normal')
s.t(400, 556, 'Tapered: stiffest, highest natural frequency.  Stepped: thin tip, faster response', 17, GREY)
fig(slug, 'types-of-thermowells-stem-profiles-diagram',
    'types of thermowells by stem profile straight, tapered and stepped with insertion length',
    'Diagram by Instrumentation Blog of straight, tapered and stepped thermowell stems showing the process connection, sensor bore, solid tip and insertion length U.',
    'Thermowell Types by Stem Profile and Process Connection', s.svg())

s = S(600, 'Thermowell type selection flowchart by service severity and connection need')
s.head('Choosing a Thermowell Type', A2)
s.dia(400, 105, 380, 90, ['Severe pressure, temperature', 'or vibration?'], '#ffffff', A2, size=17)
s.pl([(210, 105), (120, 105), (120, 158)], A2); s.t(165, 95, 'Yes', 17, A2, 'bold')
s.pl([(590, 105), (680, 105), (680, 158)], A2); s.t(635, 95, 'No', 17, A2, 'bold')
s.box(20, 160, 200, 70, ['Bar stock', 'one solid bar'], A, A2, '#ffffff', size=17)
s.box(580, 160, 200, 70, ['Fabricated', 'tube plus tip'], L, A, size=17)
s.ln(120, 230, 120, 260); s.ln(680, 230, 680, 260); s.ln(120, 260, 680, 260)
s.ar(400, 260, 400, 288)
s.dia(400, 335, 340, 90, ['How is it fixed', 'and maintained?'], '#ffffff', A2, size=17)
opts = [(20, ['Threaded', 'small lines,', 'low to medium P']),
        (215, ['Flanged', 'frequent sensor', 'removal']),
        (410, ['Weld in', 'permanent,', 'vibration proof']),
        (605, ['Van Stone', 'corrosive,', 'easy removal'])]
s.ln(115, 410, 700, 410, A2, 2.5); s.ln(400, 380, 400, 410, A2, 2.5)
for x, t in opts:
    s.ar(x + 95, 410, x + 95, 438)
    s.box(x, 440, 175, 90, t, L, A, size=17)
s.t(400, 565, 'Hygienic: sanitary.  Removal while running: retractable', 17, GREY)
s.t(400, 590, 'Then check wake frequency and stress to ASME PTC 19.3 TW', 17, GREY)
fig(slug, 'types-of-thermowells-selection-flowchart',
    'thermowell selection flowchart choosing bar stock or fabricated and threaded, flanged or weld in',
    'Diagram by Instrumentation Blog of how to choose a thermowell: bar stock or fabricated by service severity, then the connection by installation and maintenance needs.',
    'How to Choose the Right Type of Thermowell', s.svg())

s = S(550, 'Thermowell insertion length guide for liquids and gases with minimum immersion')
s.head('Thermowell Insertion Length Guide', A2)
def well(x, extra_px, label, extra_lab, extra_txt, fluid):
    yflu = 150
    s.raw(f'<rect x="{x-150}" y="{yflu}" width="300" height="290" fill="{fluid}" opacity="0.7"/>')
    s.ln(x - 150, yflu, x + 150, yflu, A2, 2.5)
    s.t(x, yflu + 275, label, 20, A2, 'bold')
    rect(s, x - 40, 90, 80, 40, '#e5e7eb', '#1a2b4a', 2.5, 4)
    sens = 90
    tipy = yflu + extra_px + sens + 12
    s.raw(f'<path d="M{x-20} 130 L{x-20} {tipy} L{x+20} {tipy} L{x+20} 130" fill="{L}" stroke="#1a2b4a" stroke-width="2.5"/>')
    top = yflu + extra_px
    rect(s, x - 8, top, 16, sens, A, A2, 1.5, 3)
    # sensitive length bracket on right
    s.ln(x + 28, top, x + 46, top, GREY, 1.5); s.ln(x + 28, top + sens, x + 46, top + sens, GREY, 1.5); s.ln(x + 40, top, x + 40, top + sens, GREY, 1.5)
    s.t(x + 52, top + sens / 2 - 4, 'sensitive', 17, A2, 'normal', 'start')
    s.t(x + 52, top + sens / 2 + 18, 'length', 17, A2, 'normal', 'start')
    # extra depth bracket on left
    s.raw(f'<line x1="{x-34}" y1="{yflu+3}" x2="{x-34}" y2="{top-3}" stroke="{RED}" stroke-width="2" marker-end="url(#ah)" marker-start="url(#ah)"/>')
    s.t(x - 44, (yflu + top) / 2 + 6, extra_lab, 17, RED, 'bold', 'end')
    s.t(x, tipy + 36, extra_txt, 18, RED, 'bold')
well(200, 32, 'Liquid', '+1 inch', 'sensitive length + 1 inch', '#bfdbfe')
well(600, 96, 'Gas or air', '+3 inches', 'sensitive length + 3 inches', '#e0e7ff')
s.t(400, 495, 'RTD, bimetal and glass thermometers: at least 2½ inches in liquid', 17, A2, 'bold')
s.t(400, 526, 'Thermocouples and thermistors have short sensitive sections', 17, GREY)
fig(slug, 'types-of-thermowells-insertion-length-infographic',
    'thermowell insertion length for liquid and gas, sensitive length plus one or three inches',
    'Diagram by Instrumentation Blog of thermowell immersion: sensitive length plus one inch in liquids and plus about three inches in gas or air.',
    'Insertion Length of a Thermowell', s.svg())

if __name__ == '__main__': main()
