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
def lab(s, x, y, t, c=INK, anchor='middle', size=17, w='normal'): s.t(x, y, t, size, c, w, anchor)
def earth(s, x, y, c=INK):
    s.ln(x - 16, y, x + 16, y, c, 2.5); s.ln(x - 10, y + 6, x + 10, y + 6, c, 2.5); s.ln(x - 4, y + 12, x + 4, y + 12, c, 2.5)
def coil(s, x, y0, y1, c=INK):
    n = 4; step = (y1 - y0) / n; r = step / 2
    d = f'M{x},{y0} ' + ' '.join(f'a {r} {r} 0 0 1 0 {step}' for _ in range(n))
    s.raw(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="2.5"/>')
def cap(s, x, y0, y1, c=INK):
    m = (y0 + y1) / 2
    s.ln(x, y0, x, m - 7, c); s.ln(x, m + 7, x, y1, c)
    s.ln(x - 22, m - 7, x + 22, m - 7, c, 3.5); s.ln(x - 22, m + 7, x + 22, m + 7, c, 3.5)
def wave(s, x0, x1, yc, amp, cycles, c, w=2.5):
    pts = []
    for i in range(121):
        x = x0 + (x1 - x0) * i / 120
        pts.append((round(x, 1), round(yc - amp * math.sin(2 * math.pi * cycles * i / 120), 1)))
    s.pl(pts, c, w, False)

# ================= 1. Transistor oscillators =================
slug = 'types-of-transistor-oscillators'
A, A2, L = '#0d9488', '#134e4a', '#f0fdfa'

s = S(540, 'Hartley and Colpitts oscillator tank circuits with tapped inductor and tapped capacitor feedback')
s.head('Hartley vs Colpitts Oscillator Tank Circuits', A2)
for k in range(2):
    px = 15 + k * 390
    rect(s, px, 54, 380, 310, L, A2, 2, 12)
    lab(s, px + 190, 84, 'Hartley: tapped inductor' if k == 0 else 'Colpitts: tapped capacitor', A2, 'middle', 19, 'bold')
    xl, xr = px + 170, px + 290
    s.ln(xl, 116, xr, 116, A2); s.ln(xl, 336, xr, 336, A2)
    # left split branch
    s.ln(xl, 116, xl, 136, A2); s.ln(xl, 216, xl, 246, A2); s.ln(xl, 316, xl, 336, A2)
    if k == 0:
        coil(s, xl, 136, 216, A2); coil(s, xl, 246, 316, A2)
        lab(s, xl + 30, 182, 'L1', A2, 'start', 18, 'bold'); lab(s, xl + 30, 290, 'L2', A2, 'start', 18, 'bold')
    else:
        cap(s, xl, 136, 216, A2); cap(s, xl, 246, 316, A2)
        lab(s, xl + 30, 182, 'C1', A2, 'start', 18, 'bold'); lab(s, xl + 30, 290, 'C2', A2, 'start', 18, 'bold')
    # right single element
    s.ln(xr, 116, xr, 186, A2); s.ln(xr, 266, xr, 336, A2)
    if k == 0:
        cap(s, xr, 186, 266, A2); lab(s, xr + 30, 232, 'C', A2, 'start', 18, 'bold')
    else:
        coil(s, xr, 186, 266, A2); lab(s, xr + 30, 232, 'L', A2, 'start', 18, 'bold')
    dot(s, xl, 116, A2); dot(s, xr, 116, A2); dot(s, xl, 336, A2); dot(s, xr, 336, A2)
    dot(s, xl, 231, RED, 6)
    s.ar(xl, 231, px + 30, 231, RED)
    lab(s, px + 95, 218, 'Feedback tap', RED, 'middle', 17, 'bold')
    lab(s, px + 95, 258, 'to transistor', RED, 'middle', 17)
    s.ln(px + 230, 336, px + 230, 344, A2); earth(s, px + 230, 344, A2)
s.box(15, 378, 380, 146, ['Hartley', 'L1 and L2 in series', 'One tuning capacitor C', 'Simple to tune'], '#ffffff', A2, size=17)
s.box(405, 378, 380, 146, ['Colpitts example', 'L 100 uH, C1 100 pF, C2 220 pF', 'Ceq = 68.75 pF', 'f = about 1.92 MHz'], '#ffffff', A, size=17)
fig(slug, 'types-of-transistor-oscillators-hartley-colpitts-tank-diagram',
    'Types of transistor oscillators: Hartley and Colpitts tank circuit diagram with feedback tap',
    'Diagram by Instrumentation Blog of the Hartley split inductor tank and the Colpitts split capacitor tank, with the article example L 100 uH giving about 1.92 MHz.',
    'Colpitts Oscillator: Tapped Capacitor Feedback', s.svg())

s = S(610, 'Flowchart for choosing a crystal, negative resistance, RC or LC transistor oscillator')
s.head('Choosing an Oscillator Type: Decision Flowchart', A2)
s.box(170, 52, 260, 44, ['Start: target frequency'], L, A2, size=17)
s.ar(300, 96, 300, 110, A2)
s.dia(300, 167, 320, 110, ['One fixed, very', 'stable frequency?'], L, A2, 17)
s.dia(300, 305, 320, 110, ['Above about', '100 MHz?'], L, A2, 17)
s.dia(300, 443, 320, 110, ['Below about 1 MHz,', 'inductor impractical?'], L, A2, 17)
for cy, ttl in ((167, ['Crystal oscillator', 'Excellent stability']), (305, ['Negative resistance', 'Tunnel diode on LC tank']), (443, ['RC oscillator', 'Wien bridge: pure sine', 'Phase shift: 3 RC stages'])):
    s.ar(460, cy, 508, cy, A2); lab(s, 484, cy - 10, 'Yes', GREEN, 'middle', 17, 'bold')
    s.box(510, cy - 40, 270, 80, ttl, '#ffffff', A, size=17)
for y0, y1 in ((222, 248), (360, 386), (498, 518)):
    s.ar(300, y0, 300, y1, A2); lab(s, 312, y0 + 20, 'No', RED, 'start', 17, 'bold')
s.box(150, 520, 300, 78, ['LC oscillator for RF', 'Colpitts: best stability', 'Hartley: easy tuning'], A, A2, '#ffffff', 17)
fig(slug, 'types-of-transistor-oscillators-selection-flowchart',
    'Flowchart for choosing crystal, negative resistance, RC or LC transistor oscillators by frequency',
    'Diagram by Instrumentation Blog of the selection logic in the article: crystal for one fixed frequency, negative resistance above 100 MHz, RC below about 1 MHz, otherwise LC.',
    'Choosing Between LC and RC Oscillator Types', s.svg())

s = S(560, 'Transistor oscillator frequency ranges on a logarithmic scale from 1 Hz to 10 GHz')
s.head('Oscillator Frequency Ranges Compared', A2)
X = lambda e: 240 + 53 * e
RC, LC, OT = '#ea580c', A, '#7c3aed'
rows = [('Wien bridge', 0, 6, RC, '1 Hz to 1 MHz'), ('Phase shift', 0, 7, RC, '1 Hz to 10 MHz'),
        ('Hartley', 4, 8, LC, '10 kHz to 100 MHz'), ('Colpitts', 4, 8, LC, '10 kHz to 100 MHz'),
        ('Negative resistance', 8, 10, OT, 'Above 100 MHz'), ('Crystal', None, None, OT, 'One fixed frequency, excellent stability')]
for e in range(11):
    s.ln(X(e), 70, X(e), 455, '#d1d5db', 1.5, '4,4')
for i, (nm, a, b, c, tx) in enumerate(rows):
    y = 80 + i * 62
    lab(s, 228, y + 30, nm, INK, 'end', 17, 'bold')
    if a is None:
        lab(s, 505, y + 30, tx, c, 'middle', 17, 'bold')
        continue
    rect(s, X(a), y + 6, X(b) - X(a), 38, c, c, 1, 6)
    if b == 10:
        lab(s, X(a) - 10, y + 31, tx, c, 'end', 17, 'bold')
    else:
        lab(s, (X(a) + X(b)) / 2, y + 31, tx, '#ffffff', 'middle', 17, 'bold')
s.ln(240, 458, 770, 458, INK, 2)
for e, t in ((0, '1 Hz'), (3, '1 kHz'), (6, '1 MHz'), (9, '1 GHz')):
    s.ln(X(e), 458, X(e), 466, INK, 2); lab(s, X(e), 488, t, INK, 'middle', 17)
for k, (c, t) in enumerate(((RC, 'RC family'), (LC, 'LC family'), (OT, 'Crystal and negative resistance'))):
    x = [60, 230, 400][k]
    rect(s, x, 516, 22, 22, c, c, 1, 4); lab(s, x + 30, 533, t, INK, 'start', 17)
fig(slug, 'types-of-transistor-oscillators-frequency-range-chart',
    'Frequency range chart of Wien bridge, phase shift, Hartley, Colpitts, negative resistance and crystal oscillators',
    'Diagram by Instrumentation Blog comparing the usable frequency range of six transistor oscillator types on a log scale, from 1 Hz RC circuits to above 100 MHz.',
    'Types of Transistor Oscillators Compared by Frequency Range', s.svg())

# ================= 2. Role based access control =================
slug = 'role-based-access-control-ot'
A, A2, L = '#4f46e5', '#312e81', '#eef2ff'

s = S(560, 'Role based access control model mapping plant users to roles and permissions')
s.head('Role Based Access Control: Users, Roles, Permissions', A2)
for x, t in ((125, 'Users'), (395, 'Roles'), (670, 'Permissions')):
    lab(s, x, 80, t, A2, 'middle', 20, 'bold')
users = [['Ravi', 'Shift operator'], ['Shift in charge'], ['Control engineer'], ['OEM service partner']]
roles = [['Operator Area 3'], ['Supervisor'], ['Engineer'], ['Vendor']]
perms = [['Start equipment,', 'change setpoints'], ['Shelve alarms,', 'selected overrides'],
         ['Edit configuration,', 'download logic'], ['Time limited,', 'monitored remote']]
for i in range(4):
    y = 96 + i * 88
    s.box(20, y, 210, 66, users[i], '#ffffff', A2, size=17, bold_first=False)
    s.box(290, y, 210, 66, roles[i], A, A2, '#ffffff', 17)
    s.box(560, y, 220, 66, perms[i], L, A2, size=17, bold_first=False)
    s.ar(230, y + 33, 288, y + 33, A2); s.ar(500, y + 33, 558, y + 33, A2)
s.box(20, 462, 760, 76, ['Session: role permissions are enforced on every write', 'Every action is logged against a named user'], L, A2, size=17)
fig(slug, 'role-based-access-control-users-roles-permissions-diagram',
    'Role based access control diagram mapping plant users to operator, supervisor, engineer and vendor roles',
    'Diagram by Instrumentation Blog of how users receive roles and roles carry permissions in an OT system, so no right is ever granted straight to a person.',
    'Users, Roles and Permissions Explained', s.svg())

s = S(520, 'Six step flowchart for designing OT access roles in a plant')
s.head('6 Steps to Design OT Access Roles', A2)
steps = [['1. Inventory', 'systems and users'], ['2. Define roles', 'from job tasks'], ['3. Apply least', 'privilege'],
         ['4. Remove shared', 'accounts'], ['5. Integrate with a', 'separate OT directory'], ['6. Review and audit', 'every quarter']]
pos = [(25, 70), (290, 70), (555, 70), (555, 260), (290, 260), (25, 260)]
for i, ((x, y), st) in enumerate(zip(pos, steps)):
    s.box(x, y, 220, 90, st, A if i in (2, 5) else L, A2, '#ffffff' if i in (2, 5) else A2, 17)
s.ar(245, 115, 288, 115, A2); s.ar(510, 115, 553, 115, A2)
s.ar(665, 160, 665, 258, A2)
s.ar(553, 305, 512, 305, A2); s.ar(288, 305, 247, 305, A2)
s.ar(135, 260, 135, 162, A, 2.5, '6,4')
lab(s, 147, 216, 'Repeat', A, 'start', 17, 'bold')
s.box(25, 410, 750, 80, ['Start every role empty and add rights one by one', 'Never copy the administrator role and trim it'], '#ffffff', A2, size=17)
fig(slug, 'role-based-access-control-role-design-flowchart',
    'Flowchart of six steps to design OT access roles, from inventory to quarterly review',
    'Diagram by Instrumentation Blog of the six role design rules: inventory, roles from job tasks, least privilege, no shared accounts, OT directory and quarterly review.',
    '6 Proven Rules for Role Design in Plants', s.svg())

s = S(520, 'Access review effort with and without roles: 1000 direct grants against 90 with roles')
s.head('Access Review Effort: With and Without Roles', A2)
s.box(60, 54, 680, 104, ['Direct grants = U x P', 'With roles = U x A + R x K', 'U 40, P 25, A 1, R 5, K 10'], L, A2, size=18, bold_first=False)
lab(s, 30, 222, 'Direct grants', A2, 'start', 17, 'bold')
rect(s, 220, 194, 540, 44, RED, RED, 1, 4)
lab(s, 490, 223, '40 x 25 = 1000', '#ffffff', 'middle', 18, 'bold')
lab(s, 30, 292, 'With 5 roles', A2, 'start', 17, 'bold')
rect(s, 220, 264, round(540 * 90 / 1000), 44, GREEN, GREEN, 1, 4)
lab(s, 284, 293, '40 x 1 + 5 x 10 = 90', GREEN, 'start', 18, 'bold')
s.box(60, 336, 680, 60, ['Reduction = (1000 minus 90) / 1000 = 91.0 percent'], A, A2, '#ffffff', 18)
s.box(60, 416, 680, 80, ['Fertiliser plant example: 6 roles cover 41 people', '3 area operator roles, supervisor, engineer, vendor'], '#ffffff', A2, size=17)
fig(slug, 'role-based-access-control-review-effort-infographic',
    'Access review effort formula example: 1000 direct grants cut to 90, a 91 percent reduction',
    'Diagram by Instrumentation Blog of the article example with 40 users and 25 permissions: 5 roles cut the grants an auditor must check from 1000 to 90.',
    'Access Review Effort Formula', s.svg())

# ================= 3. Pulsating flow =================
slug = 'measure-pulsating-flow-industrial-piping'
A, A2, L = '#ea580c', '#7c2d12', '#fff7ed'

s = S(480, 'Pulsating flow measurement installation with reciprocating pump, dampener and fast flow meter')
s.head('Pulsating Flow Meter Installation Layout', A2)
s.ln(150, 192, 570, 192, A2); s.ln(150, 208, 570, 208, A2)
s.ln(690, 192, 760, 192, A2); s.ln(690, 208, 760, 208, A2)
s.ar(700, 200, 775, 200, A2); lab(s, 730, 180, 'Flow', A2, 'middle', 17, 'bold')
s.box(8, 160, 142, 80, ['Reciprocating', 'pump'], A, A2, '#ffffff', 17)
rect(s, 290, 150, 20, 42, L, A2, 2.5)
rect(s, 265, 98, 70, 54, L, A2, 2.5, 26)
lab(s, 300, 84, 'Dampener', A2, 'middle', 17, 'bold')
wave(s, 160, 262, 150, 20, 2, RED)
lab(s, 222, 238, 'Strong surges', RED, 'middle', 17, 'bold')
wave(s, 350, 550, 165, 5, 3, GREEN)
lab(s, 450, 238, 'Smoothed flow', GREEN, 'middle', 17, 'bold')
s.box(570, 172, 120, 56, ['Meter'], A2, A2, '#ffffff', 17)
s.box(565, 84, 130, 56, ['Fast', 'transmitter'], '#ffffff', A2, size=17, bold_first=False)
s.ln(630, 140, 630, 172, A2)
for k, ln in enumerate([['Dampener', 'Install upstream of', 'the meter to smooth', 'each pump stroke'],
                        ['Distance', 'Mount meter far from', 'the surge source and', 'check pipe resonance'],
                        ['Fast meter', 'Sample rate well above', 'pulsation frequency', 'to avoid aliasing']]):
    s.box(20 + k * 258, 290, 244, 150, ln, L if k != 1 else '#ffffff', A2, size=17)
fig(slug, 'pulsating-flow-meter-installation-diagram',
    'Pulsating flow meter installation diagram with reciprocating pump, pulsation dampener and fast meter',
    'Diagram by Instrumentation Blog of a pulsating flow line: a dampener upstream, distance from the pump and a fast sampling meter keep the reading accurate.',
    'Damping and Installation Strategies', s.svg())

s = S(570, 'Flowchart for measuring pulsating flow with a dampener, corrected DP meter or Coriolis meter')
s.head('Pulsating Flow Measurement: Decision Flowchart', A2)
s.box(150, 52, 300, 60, ['Pulsation from pump,', 'compressor or valve'], L, A2, size=17)
s.ar(300, 112, 300, 123, A2)
s.dia(300, 180, 300, 110, ['Dampener possible', 'upstream?'], L, A2, 17)
s.ar(450, 180, 518, 180, A2); lab(s, 484, 170, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(520, 150, 260, 60, ['Fit dampener or', 'accumulator first'], '#ffffff', A, size=17)
s.pl([(650, 210), (650, 266), (306, 266)], A2)
s.ar(300, 235, 300, 298, A2); lab(s, 290, 256, 'No', RED, 'end', 17, 'bold')
s.dia(300, 355, 300, 110, ['Must the existing', 'DP meter stay?'], L, A2, 17)
s.ar(450, 355, 498, 355, A2); lab(s, 474, 345, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(500, 315, 285, 80, ['Correct the DP meter', 'Average the square roots', 'High bandwidth transmitter'], '#ffffff', A, size=17)
s.ar(300, 410, 300, 458, A2); lab(s, 312, 440, 'No', RED, 'start', 17, 'bold')
s.box(120, 460, 360, 90, ['Choose Coriolis', 'Direct mass flow, under 1%', 'or fast sampling ultrasonic'], A, A2, '#ffffff', 17)
fig(slug, 'pulsating-flow-meter-selection-flowchart',
    'Flowchart for choosing a dampener, corrected DP meter or Coriolis meter on pulsating flow',
    'Diagram by Instrumentation Blog of the measurement choices in the article: damp the pulsation first, correct any DP meter that must stay, or use a Coriolis meter.',
    'Meter Technologies for Pulsating Flow Service', s.svg())

s = S(560, 'Pulsating flow square root error worked example: DP 50 and 150 gives about 3.5 percent over read')
s.head('Pulsating Flow Square Root Error Example', A2)
base = 410; k = 1.6
rect(s, 80, base - 50 * k, 70, 50 * k, '#fdba74', A2, 2)
rect(s, 190, base - 150 * k, 70, 150 * k, A, A2, 2)
lab(s, 115, base - 50 * k - 10, '50', A2, 'middle', 18, 'bold')
lab(s, 225, base - 150 * k - 10, '150', A2, 'middle', 18, 'bold')
s.ln(60, base - 100 * k, 290, base - 100 * k, GREY, 2.5, '8,5')
lab(s, 115, base - 100 * k - 12, 'Avg 100', GREY, 'middle', 17, 'bold')
s.ln(50, base, 300, base, INK, 2)
lab(s, 115, base + 26, 'Low DP', INK, 'middle', 17); lab(s, 225, base + 26, 'High DP', INK, 'middle', 17)
s.box(340, 60, 440, 120, ['Pressure averaged first: wrong', 'Average DP = (50 + 150) / 2 = 100', 'Square root of 100 = 10.0'], '#fef2f2', RED, size=17)
s.box(340, 200, 440, 150, ['Square roots averaged: correct', 'Square root of 150 = 12.25', 'Square root of 50 = 7.07', '(12.25 + 7.07) / 2 = 9.66'], '#f0fdf4', GREEN, size=17)
s.box(340, 370, 440, 60, ['Flow follows square root of DP'], L, A2, size=17)
s.box(20, 460, 760, 80, ['Over read = (10.0 minus 9.66) / 9.66 = about 3.5 percent', 'A steady bias from square root error alone'], A, A2, '#ffffff', 18)
fig(slug, 'pulsating-flow-square-root-error-infographic',
    'Pulsating flow square root error example: DP swinging 50 to 150 over reads about 3.5 percent',
    'Diagram by Instrumentation Blog of the worked example: averaging DP first gives 10.0, averaging the square roots gives 9.66, so the DP meter over reads about 3.5 percent.',
    'A Worked Example', s.svg())

main()
