import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'

def dot(s, x, y, c='#1a2b4a', r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def rect(s, x, y, w, h, fill='#ffffff', stroke='#1a2b4a', sw=2.5, rx=0, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def circ(s, x, y, r, fill='#ffffff', stroke='#1a2b4a', sw=2.5):
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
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
            s.t(x + w / 2, y + rh / 2 + 6, v, size, A2, 'bold' if j == 0 else 'normal'); x += w
    x = x0
    for w, _ in cols[:-1]:
        x += w; s.ln(x, y0, x, y0 + rh * (len(rows) + 1), A2, 1.5)
def zz_h(s, x1, x2, y, c, n=6, a=10):
    st = (x2 - x1) / n
    pts = [(x1, y)] + [(x1 + st * (i + 0.5), y + (a if i % 2 == 0 else -a)) for i in range(n)] + [(x2, y)]
    s.pl(pts, c, 2.5, False)
def zz_v(s, x, y1, y2, c, n=6, a=10):
    st = (y2 - y1) / n
    pts = [(x, y1)] + [(x + (a if i % 2 == 0 else -a), y1 + st * (i + 0.5)) for i in range(n)] + [(x, y2)]
    s.pl(pts, c, 2.5, False)
def lab(s, x, y, t, c, anchor='middle', size=17, w='normal'): s.t(x, y, t, size, c, w, anchor)

# ================= 1. Metal tube rotameter =================
slug = 'metal-tube-rotameter-working'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'

s = S(580, 'Metal tube rotameter construction with tapered metal tube, float with magnet, follower magnet and pointer indicator')
s.head('Metal Tube Rotameter Construction and Indicator', A2)
# fluid in tapered tube
poly(s, [(155, 470), (185, 470), (215, 150), (125, 150)], L, L, 1)
s.ln(155, 470, 125, 150, GREY, 5); s.ln(185, 470, 215, 150, GREY, 5)
# outlet pipe and inlet pipe
rect(s, 150, 100, 40, 50, L, GREY, 3); rect(s, 155, 470, 30, 50, L, GREY, 3)
s.ar(170, 548, 170, 488, A, 3); s.ar(170, 140, 170, 66, A, 3)
lab(s, 200, 540, 'Flow in at bottom', A2, 'start', 17, 'bold')
lab(s, 200, 82, 'Flow out at top', A2, 'start', 17, 'bold')
# float with magnet
poly(s, [(145, 290), (195, 290), (170, 345)], '#ffffff', A2)
rect(s, 160, 293, 20, 14, RED, RED, 1)
# indicator housing
rect(s, 250, 200, 200, 190, '#ffffff', A2, 2.5, 10)
lab(s, 350, 228, 'Indicator', A2, 'middle', 18, 'bold')
rect(s, 258, 293, 22, 14, RED, RED, 1)
s.ln(182, 300, 256, 300, RED, 2, '4 4')
s.raw('<path d="M 300 330 A 50 50 0 0 1 400 330" fill="none" stroke="#1a2b4a" stroke-width="2.5"/>')
for k in range(6):
    an = math.pi - k * math.pi / 5
    s.ln(350 + 50 * math.cos(an), 330 - 50 * math.sin(an), 350 + 40 * math.cos(an), 330 - 40 * math.sin(an), '#1a2b4a', 2)
s.ln(350, 330, 350 + 42 * math.cos(math.radians(120)), 330 - 42 * math.sin(math.radians(120)), RED, 3)
dot(s, 350, 330, A2, 5)
lab(s, 350, 372, '4 to 20 mA, HART', A2)
# number callouts
for n, (x, y) in enumerate([(100, 205), (112, 335), (170, 268), (269, 272), (425, 262), (226, 340)], 1):
    num(s, x, y, n, A, 13)
items = ['Tapered tube, wider at top', 'Float, rises with flow', 'Permanent magnet in float', 'Follower magnet outside', 'Pointer and scale', 'Annular area round float']
for i, t in enumerate(items):
    y = 105 + i * 50
    num(s, 500, y, i + 1, A, 13); lab(s, 522, y + 6, t, '#1a2b4a', 'start')
s.box(485, 410, 295, 110, ['Magnetic coupling', 'needs no hole in the tube,', 'so there is no leak path'], L, A2, size=17)
fig(slug, 'metal-tube-rotameter-construction-diagram',
    'Metal tube rotameter construction diagram with tapered tube, float magnet and pointer indicator',
    'Diagram by Instrumentation Blog of a metal tube rotameter: flow lifts the float in a tapered metal tube and a magnet couples float height to the outside indicator.',
    'Main Elements of a Metal Tube Rotameter', s.svg())

s = S(570, 'Metal tube rotameter working principle flowchart from float at rest to force balance and flow indication')
s.head('How a Metal Tube Rotameter Works: Step by Step', A2)
s.box(120, 55, 420, 50, ['No flow: float rests at the bottom'], L, A2, size=17)
s.ar(330, 105, 330, 127, A2)
s.box(120, 128, 420, 50, ['Fluid flows upward through tapered tube'], L, A2, size=17)
s.ar(330, 178, 330, 200, A2)
s.box(120, 201, 420, 50, ['Flow force pushes the float upward'], L, A2, size=17)
s.ar(330, 251, 330, 270, A2)
s.dia(330, 325, 320, 108, ['Upward force equal', 'to float weight?'], '#fff7ed', A2, 17)
s.box(590, 290, 190, 72, ['Float rises,', 'annular area grows'], '#ffffff', A, size=17)
s.ar(490, 325, 588, 325, A2)
lab(s, 535, 314, 'No', A2, 'middle', 17, 'bold')
s.pl([(685, 290), (685, 226), (542, 226)], A, 2.5)
s.ar(330, 379, 330, 405, A2)
lab(s, 345, 398, 'Yes', A2, 'start', 17, 'bold')
s.box(120, 406, 420, 50, ['Float stabilizes at a fixed height'], '#ede9fe', A2, size=17)
s.ar(330, 456, 330, 478, A2)
s.box(120, 479, 420, 50, ['Magnet drives scale or 4 to 20 mA'], '#ede9fe', A2, size=17)
lab(s, 660, 470, 'Higher flow,', A2, 'middle', 17, 'bold')
lab(s, 660, 495, 'higher float', A2, 'middle', 17, 'bold')
for n, y in enumerate([80, 153, 226, 325, 431, 504], 1):
    num(s, 85, y, n, A, 15)
fig(slug, 'metal-tube-rotameter-working-principle-flowchart',
    'Metal tube rotameter working principle flowchart showing float force balance and flow reading',
    'Diagram by Instrumentation Blog of the variable area working sequence: upward flow lifts the float until its weight balances the flow force, then the magnet shows the height.',
    'Working Principle of Metal Tube Rotameter', s.svg())

s = S(480, 'Metal tube rotameter formula Q equals k A root g H with the meaning of each symbol')
s.head('Metal Tube Rotameter Flow Formula and Symbols', A2)
rect(s, 150, 60, 500, 80, L, A, 3, 12)
lab(s, 400, 112, 'Q = k × A × √(g × H)', A2, 'middle', 34, 'bold')
table(s, 60, 160, [(150, 'Symbol'), (530, 'Meaning')],
      [['Q', 'Volumetric flow rate'], ['k', 'Meter constant'], ['A', 'Annular area between float and tube'],
       ['g', 'Acceleration due to gravity'], ['H', 'Pressure drop across the float']], A, A2, L, 44)
lab(s, 400, 458, 'Flow rises with annular area and with pressure drop round the float', A2, 'middle', 17, 'bold')
fig(slug, 'metal-tube-rotameter-flow-formula-infographic',
    'Metal tube rotameter flow formula card with annular area and pressure drop symbols',
    'Diagram by Instrumentation Blog of the simplified rotameter formula Q equals k A root g H, listing flow rate, meter constant, annular area, gravity and pressure drop.',
    'Basic Rotameter Formula', s.svg())

# ================= 2. Lenz law =================
slug = 'lenzs-law-electromagnetic-induction'
A, A2, L = '#b45309', '#78350f', '#fffbeb'

s = S(520, 'Lenz law example with a magnet north pole approaching a 500 turn coil, induced north face, galvanometer and 50 ohm circuit')
s.head("Lenz's Law: Magnet Approaching a Coil", A2)
rect(s, 30, 150, 80, 60, '#bfdbfe', '#1e3a8a', 2.5); lab(s, 70, 187, 'S', '#1e3a8a', 'middle', 22, 'bold')
rect(s, 110, 150, 80, 60, '#fecaca', RED, 2.5); lab(s, 150, 187, 'N', RED, 'middle', 22, 'bold')
s.ar(60, 125, 180, 125, A2, 3); lab(s, 110, 112, 'Magnet moves in', A2, 'middle', 17, 'bold')
for i in range(6):
    s.raw(f'<ellipse cx="{300 + i * 30}" cy="180" rx="13" ry="60" fill="none" stroke="{A}" stroke-width="3"/>')
lab(s, 375, 100, 'Coil, 500 turns', A2, 'middle', 17, 'bold')
lab(s, 285, 268, 'Near face becomes N', RED, 'end', 17, 'bold')
s.ar(262, 160, 205, 160, RED, 3)
lab(s, 232, 145, 'Push', RED, 'middle', 17, 'bold')
s.pl([(300, 240), (300, 300), (240, 300), (240, 420), (355, 420)], A2, 2.5, False)
circ(s, 380, 420, 25, '#ffffff', A2); lab(s, 380, 427, 'G', A2, 'middle', 20, 'bold')
s.pl([(405, 420), (470, 420), (470, 390)], A2, 2.5, False)
zz_v(s, 470, 390, 320, A2)
s.pl([(470, 320), (470, 240), (452, 232)], A2, 2.5, False)
lab(s, 490, 362, '50 Ω', A2, 'start', 17, 'bold')
lab(s, 380, 470, 'Galvanometer swings', A2, 'middle', 17)
s.box(555, 80, 225, 400, ['Worked example', 'Flux 0 to 2 mWb', 'in 0.1 s', 'EMF = 500 × 0.002', '÷ 0.1 = 10 V', 'I = 10 ÷ 50', '= 0.2 A', 'Pull magnet away:', 'current reverses'], L, A, size=17)
fig(slug, 'lenzs-law-magnet-coil-diagram',
    'Lenz law magnet and coil diagram with induced north face opposing the approaching magnet',
    'Diagram by Instrumentation Blog of a north pole approaching a 500 turn coil: the near face becomes north, pushes back, and 10 V drives 0.2 A through 50 ohms.',
    'Second Worked Example: Magnet Approaching a Coil', s.svg())

s = S(580, 'Lenz law flowchart with 4 steps to find induced current direction for increasing or decreasing flux')
s.head("Lenz's Law: 4 Steps to Find Current Direction", A2)
s.box(150, 55, 500, 55, ['Find the original flux direction in the loop'], L, A2, size=17)
num(s, 120, 82, 1, A)
s.ar(400, 110, 400, 140, A2)
s.dia(400, 195, 320, 110, ['Is the flux', 'increasing?'], '#fff7ed', A2, 18)
num(s, 520, 240, 2, A)
s.pl([(240, 195), (195, 195), (195, 285)], A2, 2.5)
s.pl([(560, 195), (605, 195), (605, 285)], A2, 2.5)
lab(s, 212, 182, 'Yes', A2, 'middle', 17, 'bold'); lab(s, 588, 182, 'No', A2, 'middle', 17, 'bold')
s.box(50, 287, 290, 95, ['Flux increasing', 'induced field points', 'against the original'], '#fee2e2', RED, size=17)
s.box(460, 287, 290, 95, ['Flux decreasing', 'induced field points', 'the same way'], '#dcfce7', GREEN, size=17)
num(s, 400, 335, 3, A)
s.pl([(195, 382), (195, 420)], A2, 2.5); s.pl([(605, 382), (605, 420)], A2, 2.5)
s.ln(195, 420, 605, 420, A2, 2.5); s.ar(400, 420, 400, 445, A2)
s.box(150, 447, 500, 60, ['Right hand grip rule', 'thumb on induced field, fingers give current'], L, A2, size=17)
num(s, 120, 477, 4, A)
lab(s, 400, 545, 'The induced current always opposes the change in flux', A2, 'middle', 18, 'bold')
fig(slug, 'lenzs-law-induced-current-direction-flowchart',
    'Lenz law flowchart to find induced current direction for rising or falling magnetic flux',
    'Diagram by Instrumentation Blog of the four steps: find the flux, check whether it rises or falls, choose the induced field, then apply the right hand grip rule.',
    '4 Steps to Find the Induced Current Direction', s.svg())

s = S(520, 'Lenzs law worked example with 200 turns, flux falling from 0.6 T to 0.2 T in 50 ms giving 1.6 V and 0.2 A')
s.head("Faraday and Lenz Worked Example: EMF = minus N dΦ/dt", A2)
s.box(30, 70, 230, 330, ['Given', 'N = 200 turns', 'A = 0.001 m²', 'B1 = 0.6 T', 'B2 = 0.2 T', 'Δt = 50 ms', 'R = 8 Ω'], L, A, size=18)
steps = [('Change in flux', 'ΔΦ = 0.001 × (0.2 minus 0.6) = minus 0.0004 Wb'),
         ('Induced EMF', 'EMF = minus 200 × (minus 0.0004) ÷ 0.05 = 1.6 V'),
         ('Induced current', 'I = 1.6 ÷ 8 = 0.2 A')]
for i, (h, v) in enumerate(steps):
    y = 70 + i * 115
    s.box(290, y, 480, 85, [h, v], '#ffffff', A, size=17)
    if i < 2: s.ar(530, y + 85, 530, y + 113, A2)
rect(s, 30, 420, 740, 80, '#fef3c7', A, 2.5, 10)
lab(s, 400, 452, 'Flux is falling, so the induced field aids the original field', A2, 'middle', 18, 'bold')
lab(s, 400, 480, 'The minus sign in the equation is the Lenz direction rule', A2, 'middle', 17)
fig(slug, 'lenzs-law-faraday-equation-worked-example-infographic',
    'Lenzs law worked example infographic using Faraday equation for EMF and induced current',
    'Diagram by Instrumentation Blog of the article worked example: 200 turns, flux falling by 0.0004 Wb in 50 ms gives 1.6 V and 0.2 A in 8 ohms.',
    "The Minus Sign in Faraday's Equation", s.svg())

# ================= 3. HART loop resistor =================
slug = 'hart-loop-resistor-in-hart-communication'
A, A2, L = '#2563eb', '#1e3a8a', '#eff6ff'

s = S(500, 'HART loop resistor wiring diagram with DC supply, 250 ohm resistor in series, transmitter and HART modem across the resistor')
s.head('HART Loop Resistor Wiring: Series Resistor, Parallel Modem', A2)
s.box(30, 220, 170, 210, ['DC power', 'supply'], L, A2, size=18)
lab(s, 185, 256, '+', A2, 'middle', 20, 'bold')
s.box(580, 220, 190, 210, ['HART', 'transmitter'], L, A2, size=18)
lab(s, 598, 256, '+', A2, 'middle', 20, 'bold')
s.ln(200, 250, 270, 250, A2, 3); zz_h(s, 270, 390, 250, RED, 8, 12); s.ln(390, 250, 580, 250, A2, 3)
lab(s, 330, 290, '250 Ω loop resistor', RED, 'middle', 17, 'bold')
s.ln(200, 400, 580, 400, A2, 3)
s.ar(470, 400, 330, 400, A, 2.5)
lab(s, 390, 435, '4 to 20 mA loop current', A2, 'middle', 17)
dot(s, 255, 250, A2, 6); dot(s, 405, 250, A2, 6)
s.ln(255, 250, 255, 150, '#0f766e', 2.5); s.ln(405, 250, 405, 150, '#0f766e', 2.5)
s.box(210, 70, 240, 80, ['HART modem', 'across the resistor'], '#ecfdf5', '#0f766e', size=17)
lab(s, 400, 478, 'Resistor in SERIES with the loop, modem in PARALLEL', A2, 'middle', 17, 'bold')
fig(slug, 'hart-loop-resistor-wiring-diagram',
    'HART loop resistor wiring diagram with 250 ohm resistor in series and modem across it',
    'Diagram by Instrumentation Blog of a bench HART loop: DC supply, 250 ohm resistor in series with the transmitter, and the HART modem connected across the resistor.',
    'Using a HART Loop Resistor During Bench Testing', s.svg())

s = S(600, 'HART loop resistor placement flowchart from PLC input card to marshalling cabinet to field instrument')
s.head('Where to Install a HART Loop Resistor', A2)
s.box(110, 55, 300, 50, ['Loop needs a HART resistor'], L, A2, size=17)
s.ar(260, 105, 260, 128, A2)
s.dia(260, 180, 330, 100, ['Built in 250 Ω', 'in the PLC AI card?'], '#fff7ed', A2, 17)
s.ar(425, 180, 488, 180, A2); lab(s, 456, 168, 'Yes', A2, 'middle', 17, 'bold')
s.box(490, 140, 280, 80, ['Use the card resistor', 'no extra wiring'], '#dcfce7', GREEN, size=17)
s.ar(260, 230, 260, 280, A2); lab(s, 272, 262, 'No', A2, 'start', 17, 'bold')
s.dia(260, 332, 330, 100, ['Room in the', 'marshalling cabinet?'], '#fff7ed', A2, 17)
s.ar(425, 332, 488, 332, A2); lab(s, 456, 320, 'Yes', A2, 'middle', 17, 'bold')
s.box(490, 285, 280, 95, ['Marshalling cabinet', 'easy access, field', 'devices undisturbed'], '#e0f2fe', A, size=17)
s.ar(260, 382, 260, 425, A2); lab(s, 272, 410, 'No', A2, 'start', 17, 'bold')
s.box(90, 427, 340, 75, ['At the field instrument', 'least preferred'], '#fee2e2', RED, size=17)
s.box(490, 410, 280, 92, ['Loop must be opened', 'to fit the resistor,', 'avoid on running plant'], '#ffffff', RED, size=17)
s.ln(430, 465, 490, 465, RED, 2, '5 4')
rect(s, 30, 525, 740, 60, L, A2, 2, 10)
lab(s, 400, 562, 'Always: resistor in series, modem in parallel', A2, 'middle', 18, 'bold')
fig(slug, 'hart-loop-resistor-placement-flowchart',
    'HART loop resistor placement flowchart: PLC card, marshalling cabinet or field instrument',
    'Diagram by Instrumentation Blog of the order of preference for fitting a HART loop resistor: inside the PLC input card, then the marshalling cabinet, then the field instrument.',
    'Where to Install the HART Loop Resistor in a Plant?', s.svg())

s = S(480, 'HART loop resistor value range 230 to 600 ohm with 250 ohm typical and V equals I times R voltage table')
s.head('HART Loop Resistor Value: 230 to 600 Ω, 250 Ω Typical', A2)
def hx(r): return 80 + (r - 200) * 640 / 450
s.ln(80, 150, 720, 150, GREY, 3)
rect(s, hx(230), 135, hx(600) - hx(230), 30, '#bfdbfe', A, 2, 4)
for r in (230, 600):
    s.ln(hx(r), 165, hx(r), 180, A2, 2.5); lab(s, hx(r), 200, f'{r} Ω', A2, 'middle', 17, 'bold')
s.ln(hx(250), 110, hx(250), 165, RED, 3)
lab(s, hx(250) + 8, 102, '250 Ω most used', RED, 'start', 17, 'bold')
lab(s, (hx(230) + hx(600)) / 2 + 60, 102, 'HART standard range', A2, 'start', 17, 'bold')
rect(s, 40, 240, 330, 200, L, A, 2.5, 12)
lab(s, 205, 300, 'V = I × R', A2, 'middle', 34, 'bold')
lab(s, 205, 345, 'R = 250 Ω in series', A2, 'middle', 18)
lab(s, 205, 375, 'gives an easy current', A2, 'middle', 17)
lab(s, 205, 400, 'to voltage conversion', A2, 'middle', 17)
table(s, 420, 240, [(170, 'Loop current'), (170, 'Voltage drop')],
      [['4 mA', '1 V'], ['12 mA', '3 V'], ['20 mA', '5 V']], A, A2, L, 50)
fig(slug, 'hart-loop-resistor-value-voltage-infographic',
    'HART loop resistor value chart, 230 to 600 ohm range and 250 ohm voltage drop table',
    'Diagram by Instrumentation Blog of the HART loop resistor range of 230 to 600 ohms and the 250 ohm voltage drop of 1 V at 4 mA and 5 V at 20 mA.',
    'What is HART Loop Resistor Value?', s.svg())

# ================= 4. Thermistor vs thermocouple =================
slug = 'thermistor-vs-thermocouple'
A, A2, L = '#be123c', '#881337', '#fff1f2'

s = S(520, 'Thermistor vs thermocouple circuit diagram: excited NTC thermistor and two metal thermocouple with cold junction')
s.head('Thermistor vs Thermocouple: How Each Sensor Works', A2)
rect(s, 15, 60, 380, 440, L, A, 2, 12); rect(s, 405, 60, 380, 440, '#eff6ff', '#1d4ed8', 2, 12)
lab(s, 205, 92, 'Thermistor, resistance', A2, 'middle', 20, 'bold')
lab(s, 595, 92, 'Thermocouple, Seebeck', '#1e3a8a', 'middle', 20, 'bold')
# thermistor circuit
circ(s, 90, 270, 28, '#ffffff', A2); s.ar(90, 290, 90, 252, A2, 2.5)
lab(s, 102, 335, 'Excitation', A2, 'start'); lab(s, 102, 357, 'current', A2, 'start')
s.pl([(90, 242), (90, 150), (300, 150), (300, 210)], A2, 2.5, False)
rect(s, 285, 210, 30, 110, '#ffffff', A2, 2.5)
s.ln(272, 330, 328, 200, A, 2.5)
s.pl([(300, 320), (300, 400), (90, 400), (90, 298)], A2, 2.5, False)
dot(s, 300, 190, A2, 5); dot(s, 300, 340, A2, 5)
s.pl([(300, 190), (355, 190), (355, 243)], A2, 2, False); s.pl([(300, 340), (355, 340), (355, 287)], A2, 2, False)
circ(s, 355, 265, 22, '#ffffff', A2); lab(s, 355, 272, 'V', A2, 'middle', 18, 'bold')
lab(s, 262, 272, 'NTC', A, 'end', 18, 'bold')
lab(s, 205, 445, 'Needs power, R falls as T rises', A2)
lab(s, 205, 473, 'Range up to about 150 to 300 °C', A2)
# thermocouple
dot(s, 470, 270, '#1e3a8a', 7)
s.pl([(470, 270), (520, 230), (640, 230)], RED, 3.5, False); s.pl([(470, 270), (520, 310), (640, 310)], '#2563eb', 3.5, False)
lab(s, 580, 218, 'Metal A', RED, 'middle', 17, 'bold'); lab(s, 580, 336, 'Metal B', '#2563eb', 'middle', 17, 'bold')
lab(s, 470, 305, 'Hot', '#1e3a8a', 'middle', 17, 'bold'); lab(s, 470, 326, 'junction', '#1e3a8a', 'middle', 17)
rect(s, 640, 210, 24, 120, '#ffffff', '#1e3a8a', 2, 0, '4 3')
lab(s, 652, 196, 'Cold junction', '#1e3a8a', 'middle', 17)
s.pl([(664, 230), (730, 230), (730, 244)], '#1e3a8a', 2.5, False); s.pl([(664, 310), (730, 310), (730, 296)], '#1e3a8a', 2.5, False)
circ(s, 730, 270, 26, '#ffffff', '#1e3a8a'); lab(s, 730, 277, 'mV', '#1e3a8a', 'middle', 18, 'bold')
lab(s, 652, 360, 'needs CJC', '#1e3a8a', 'middle', 17, 'bold')
lab(s, 595, 445, 'Self generated mV, no power', '#1e3a8a')
lab(s, 595, 473, 'About minus 200 to over 1800 °C', '#1e3a8a')
fig(slug, 'thermistor-vs-thermocouple-working-principle-diagram',
    'Thermistor vs thermocouple working principle diagram comparing resistance and Seebeck voltage circuits',
    'Diagram by Instrumentation Blog comparing an NTC thermistor read with an excitation current against a thermocouple whose hot junction generates millivolts that need cold junction compensation.',
    'Thermistor vs Thermocouple: Two Completely Different Physics', s.svg())

s = S(600, 'Thermistor or thermocouple selection flowchart based on temperature range, resolution, response and stability')
s.head('Thermistor or Thermocouple? Selection Flowchart', A2)
def tbox(y, lines, tc):
    s.box(520, y, 250, 90, lines, '#ffffff', tc, size=17)
s.dia(270, 130, 360, 110, ['Process hotter than', 'about 150 to 300 °C?'], '#fff7ed', A2, 17)
s.ar(450, 130, 518, 130, A2); lab(s, 484, 118, 'Yes', A2, 'middle', 17, 'bold'); tbox(85, ['Thermocouple', 'up to over 1800 °C'], '#1d4ed8')
s.ar(270, 185, 270, 225, A2); lab(s, 282, 212, 'No', A2, 'start', 17, 'bold')
s.dia(270, 280, 360, 110, ['Need high resolution', 'or fast response?'], '#fff7ed', A2, 17)
s.ar(450, 280, 518, 280, A2); lab(s, 484, 268, 'Yes', A2, 'middle', 17, 'bold'); tbox(235, ['Thermistor', 'high sensitivity,', 'about 1 s response'], A)
s.ar(270, 335, 270, 375, A2); lab(s, 282, 362, 'No', A2, 'start', 17, 'bold')
s.dia(270, 430, 360, 110, ['Long term stability', 'or vibration critical?'], '#fff7ed', A2, 17)
s.ar(450, 430, 518, 430, A2); lab(s, 484, 418, 'Yes', A2, 'middle', 17, 'bold'); tbox(385, ['Thermocouple', 'very stable,', 'rugged'], '#1d4ed8')
s.ar(270, 485, 270, 515, A2); lab(s, 282, 505, 'No', A2, 'start', 17, 'bold')
s.box(110, 517, 320, 70, ['Thermistor', 'low cost, no CJC needed'], L, A, size=17)
fig(slug, 'thermistor-vs-thermocouple-selection-flowchart',
    'Thermistor or thermocouple selection flowchart by temperature range, resolution and stability',
    'Diagram by Instrumentation Blog of a sensor choice flow: thermocouples above the thermistor limit or where stability matters, thermistors for fine resolution and fast response.',
    '6 Key Differences Between Thermistor and Thermocouple', s.svg())

s = S(500, 'NTC thermistor beta equation worked example: 10000 ohm at 25 C, beta 3950, measured 6530 ohm gives 34.9 C')
s.head('NTC Thermistor Beta Equation: Worked Example', A2)
rect(s, 120, 58, 560, 70, L, A, 3, 12)
lab(s, 400, 103, '1/T = 1/T0 + ln(R ÷ R0) ÷ β', A2, 'middle', 28, 'bold')
s.box(30, 150, 230, 220, ['Given', 'R0 = 10000 Ω', 'at T0 = 25 °C', '= 298.15 K', 'β = 3950 K', 'R = 6530 Ω'], '#ffffff', A, size=18)
st = [('Step 1', 'ln(6530 ÷ 10000) = minus 0.4262'),
      ('Step 2', '1/T = 0.0033540 minus 0.0001079 = 0.0032461'),
      ('Step 3', 'T = 308.06 K = 34.9 °C')]
for i, (h, v) in enumerate(st):
    y = 150 + i * 75
    s.box(290, y, 480, 62, [h, v], L if i < 2 else '#ffe4e6', A, size=17)
rect(s, 30, 395, 740, 80, '#ffffff', A2, 2, 10)
lab(s, 400, 427, 'R below R0 means hotter than 25 °C for an NTC thermistor', A2, 'middle', 18, 'bold')
lab(s, 400, 456, 'Full accuracy needs the Steinhart Hart A, B, C coefficients', A2, 'middle', 17)
fig(slug, 'thermistor-vs-thermocouple-ntc-beta-calculation-infographic',
    'NTC thermistor beta equation example converting 6530 ohm to 34.9 degrees Celsius',
    'Diagram by Instrumentation Blog of the article calculator example: a 10000 ohm, beta 3950 NTC thermistor reading 6530 ohm is at about 34.9 degrees Celsius.',
    'NTC Thermistor Temperature Calculator', s.svg())

# ================= 5. Peltier effect =================
slug = 'peltier-effect'
A, A2, L = '#0284c7', '#0c4a6e', '#f0f9ff'

s = S(540, 'Peltier effect thermoelectric cooler with n type and p type legs in series, cold plate absorbing heat and hot plate with heat sink')
s.head('Peltier Effect Thermoelectric Cooler Construction', A2)
lab(s, 320, 72, 'Heat absorbed: cold side', A, 'middle', 18, 'bold')
for x in (200, 320, 440): s.ar(x, 82, x, 125, A, 3)
rect(s, 120, 128, 400, 22, '#dbeafe', A2, 2)
rect(s, 150, 150, 150, 14, '#f59e0b', '#92400e', 1.5); rect(s, 340, 150, 150, 14, '#f59e0b', '#92400e', 1.5)
for x, t in ((150, 'n'), (250, 'p'), (340, 'n'), (440, 'p')):
    rect(s, x, 164, 50, 150, '#cffafe' if t == 'n' else '#fde68a', A2, 2)
    lab(s, x + 25, 200, t, A2, 'middle', 22, 'bold')
    if t == 'n': s.ar(x + 25, 295, x + 25, 225, '#1a2b4a', 2.5)
    else: s.ar(x + 25, 225, x + 25, 295, '#1a2b4a', 2.5)
rect(s, 250, 314, 140, 14, '#f59e0b', '#92400e', 1.5)
rect(s, 110, 314, 90, 14, '#f59e0b', '#92400e', 1.5); rect(s, 440, 314, 90, 14, '#f59e0b', '#92400e', 1.5)
rect(s, 120, 328, 400, 22, '#fee2e2', RED, 2)
for i in range(9): rect(s, 130 + i * 44, 350, 18, 45, '#d1d5db', GREY, 1.5)
lab(s, 320, 422, 'Heat released: hot side heat sink', RED, 'middle', 18, 'bold')
s.pl([(110, 321), (60, 321), (60, 480), (220, 480)], RED, 2.5, False)
s.pl([(530, 321), (580, 321), (580, 480), (420, 480)], '#1a2b4a', 2.5, False)
s.box(220, 448, 200, 64, ['DC supply', '+ feeds the n leg'], '#ffffff', A2, size=17)
items = [('#cffafe', 'n type leg'), ('#fde68a', 'p type leg'), ('#f59e0b', 'Copper strip'), ('#dbeafe', 'Ceramic plate')]
for i, (c, t) in enumerate(items):
    y = 140 + i * 45
    rect(s, 610, y, 28, 24, c, A2, 1.5); lab(s, 648, y + 18, t, A2, 'start')
lab(s, 610, 343, 'Arrows show', A2, 'start', 17, 'bold'); lab(s, 610, 366, 'current flow', A2, 'start', 17, 'bold')
s.box(605, 400, 180, 100, ['Reverse the', 'current and the', 'sides swap'], L, A, size=17)
fig(slug, 'peltier-effect-thermoelectric-cooler-diagram',
    'Peltier effect explained: thermoelectric cooler diagram with n and p legs and hot side',
    'Diagram by Instrumentation Blog of a thermoelectric cooler: current through n and p type legs in series absorbs heat at the cold plate and releases it at the hot side heat sink.',
    'The Mechanism Behind the Peltier Effect', s.svg())

s = S(580, 'Peltier effect thermoelectric cooler sizing flowchart: heat load, margin, COP at actual delta T and hot side heat sink check')
s.head('Sizing a Peltier Thermoelectric Cooler: Flowchart', A2)
st = [['Calculate the heat load', 'conduction, radiation, electronics'], ['Add a comfortable margin', 'above the calculated load'],
      ['Check COP at the actual', 'temperature difference'], ['Hot side sink must reject', 'heat load plus electrical power']]
for i, ln in enumerate(st):
    y = 55 + i * 82
    s.box(100, y, 400, 62, ln, L, A2, size=17); num(s, 70, y + 31, i + 1, A)
    s.ar(300, y + 62, 300, y + 80, A2)
s.dia(300, 430, 340, 100, ['Reaches target', 'temperature?'], '#fff7ed', A2, 17)
s.ar(470, 430, 548, 430, A2); lab(s, 510, 418, 'No', A2, 'middle', 17, 'bold')
s.box(550, 375, 230, 110, ['Undersized:', 'insulate cold side,', 'recheck the load', 'and module'], '#fee2e2', RED, size=17)
s.pl([(665, 375), (665, 86), (502, 86)], RED, 2.5)
s.ar(300, 480, 300, 508, A2); lab(s, 312, 500, 'Yes', A2, 'start', 17, 'bold')
s.box(170, 510, 260, 50, ['Design is sized well'], '#dcfce7', GREEN, size=17)
fig(slug, 'peltier-effect-cooler-sizing-flowchart',
    'Thermoelectric cooler sizing flowchart for heat load, COP and hot side heat sink checks',
    'Diagram by Instrumentation Blog of the four sizing steps for a Peltier module, with insulation and a load recheck when the cooler never reaches its target temperature.',
    'Sizing a Thermoelectric Cooler for an Instrument', s.svg())

s = S(500, 'Peltier effect thermoelectric cooler COP versus temperature difference chart from module performance data')
s.head('Peltier Cooler COP Falls as Temperature Difference Grows', A2)
def cx(v): return 300 + v * 440
for v in (0, 0.2, 0.4, 0.6, 0.8, 1.0):
    s.ln(cx(v), 75, cx(v), 330, '#e5e7eb', 1.5)
    lab(s, cx(v), 355, f'{v:.1f}', A2)
s.ln(cx(0), 330, cx(1.0), 330, A2, 2.5)
lab(s, cx(0.5), 385, 'Coefficient of performance, COP', A2, 'middle', 17, 'bold')
rows = [('ΔT 10 to 20 °C', 0.6, 1.0, '#22c55e', '0.6 to 1.0'), ('ΔT 40 to 50 °C', 0.3, 0.5, '#f59e0b', '0.3 to 0.5'), ('ΔT above 65 °C', 0.0, 0.2, '#ef4444', 'below 0.2')]
for i, (t, lo, hi, c, vt) in enumerate(rows):
    y = 95 + i * 80
    lab(s, 280, y + 30, t, A2, 'end', 18, 'bold')
    rect(s, cx(lo), y + 5, cx(hi) - cx(lo), 40, c, c, 1, 6)
    if hi < 0.5: lab(s, cx(hi) + 12, y + 32, vt, A2, 'start', 17, 'bold')
    else: lab(s, cx(lo) - 12, y + 32, vt, A2, 'end', 17, 'bold')
rect(s, 40, 410, 720, 72, L, A, 2, 10)
lab(s, 400, 440, 'Single stage maximum ΔT is about 70 °C', A2, 'middle', 18, 'bold')
lab(s, 400, 467, 'Deeper cooling uses multistage modules', A2, 'middle', 17)
fig(slug, 'peltier-effect-cop-temperature-difference-chart',
    'Peltier effect cooler COP chart against temperature difference for a thermoelectric module',
    'Diagram by Instrumentation Blog of typical thermoelectric cooler performance: COP 0.6 to 1.0 at small temperature differences, falling below 0.2 above 65 degrees Celsius.',
    'Real Thermoelectric Cooler Module Performance', s.svg())


# ================= 6. Auto negotiation =================
slug = 'auto-negotiation-in-networking'
A, A2, L = '#16a34a', '#14532d', '#f0fdf4'

s = S(480, 'Auto negotiation between a 1 Gbps full duplex industrial switch and an old 10 Mbps half duplex PLC agreeing on 10 Mbps half duplex')
s.head('Auto Negotiation: Industrial Switch and an Old PLC', A2)
s.box(30, 110, 200, 140, ['Industrial switch', '1 Gbps full duplex', 'auto negotiation on'], L, A2, size=17)
s.box(570, 110, 200, 140, ['Old PLC', '10 Mbps half duplex', 'auto negotiation on'], '#fefce8', '#a16207', size=17)
s.ar(232, 160, 568, 160, A, 3); lab(s, 400, 148, 'Offers 1000, 100, 10 Mbps', A2, 'middle', 17, 'bold')
s.ar(568, 215, 232, 215, '#a16207', 3); lab(s, 400, 203, 'Offers 10 Mbps half only', '#a16207', 'middle', 17, 'bold')
s.ar(400, 255, 400, 293, A2)
s.box(150, 295, 500, 75, ['Both agree: 10 Mbps half duplex', 'the best mode both ends support'], '#dcfce7', GREEN, size=18)
s.box(60, 392, 680, 72, ['Switch port forced to 1000 full, PLC cannot negotiate:', 'link errors and failed communication'], '#fee2e2', RED, size=17)
fig(slug, 'auto-negotiation-switch-plc-example-diagram',
    'Auto negotiation example: gigabit switch and old PLC settling on 10 Mbps half duplex',
    'Diagram by Instrumentation Blog of a new industrial switch and an older PLC exchanging capabilities and agreeing on 10 Mbps half duplex, the best mode both support.',
    'Example in Automation', s.svg())

s = S(570, 'Ethernet auto negotiation decision flowchart showing matching settings, stable link and duplex mismatch with collisions')
s.head('Ethernet Auto Negotiation and Duplex Mismatch Flow', A2)
s.dia(250, 125, 380, 110, ['Auto negotiation on', 'at both ends?'], '#fff7ed', A2, 17)
s.ar(250, 180, 250, 218, A2); lab(s, 262, 206, 'Yes', A2, 'start', 17, 'bold')
s.box(90, 220, 320, 50, ['Exchange capabilities'], L, A2, size=17)
s.ar(250, 270, 250, 296, A2)
s.box(90, 298, 320, 70, ['Pick highest common', 'speed and duplex'], L, A2, size=17)
s.ar(250, 368, 250, 406, A2)
s.box(90, 408, 320, 55, ['Stable link'], '#dcfce7', GREEN, size=18)
s.pl([(440, 125), (600, 125), (600, 168)], A2, 2.5); lab(s, 520, 113, 'No', A2, 'middle', 17, 'bold')
s.dia(600, 225, 320, 110, ['Both set manually', 'to matching values?'], '#fff7ed', A2, 17)
s.pl([(440, 225), (425, 225), (425, 435), (412, 435)], GREEN, 2.5); lab(s, 452, 213, 'Yes', GREEN, 'middle', 17, 'bold')
s.ar(600, 280, 600, 318, A2); lab(s, 612, 306, 'No', A2, 'start', 17, 'bold')
s.box(470, 320, 300, 60, ['Speed or duplex', 'mismatch'], '#fee2e2', RED, size=17)
s.ar(620, 380, 620, 406, RED)
s.box(470, 408, 300, 75, ['Collisions on the half side,', 'slow or unstable link'], '#fee2e2', RED, size=17)
rect(s, 30, 505, 740, 50, L, A2, 2, 10)
lab(s, 400, 537, 'Golden rule: negotiate at both ends, or set both ends the same', A2, 'middle', 17, 'bold')
fig(slug, 'auto-negotiation-duplex-mismatch-flowchart',
    'Ethernet auto negotiation flowchart showing stable link or speed and duplex mismatch',
    'Diagram by Instrumentation Blog of the auto negotiation rule: both ends negotiate or both are set the same, otherwise a mismatch causes collisions and a slow link.',
    'When Auto Negotiation Fails', s.svg())

s = S(470, 'Half duplex vs full duplex vs duplex mismatch comparison infographic for Ethernet auto negotiation')
s.head('Half Duplex, Full Duplex and Duplex Mismatch', A2)
cards = [('Half duplex', '#2563eb', '#eff6ff', ['Like a walkie talkie', 'One direction at a time', 'Watches the Rx line', 'Collision: stop, wait', 'a random delay, retry']),
         ('Full duplex', GREEN, L, ['Like a phone call', 'Send and receive', 'at the same time', 'Does not watch Rx', 'No collisions']),
         ('Duplex mismatch', RED, '#fef2f2', ['Full side sends freely', 'Half side waits for Rx', 'Collisions pile up', 'on the half side', 'Slow, unstable link'])]
for i, (t, c, f, lines) in enumerate(cards):
    x = 20 + i * 257
    rect(s, x, 60, 245, 390, f, c, 2.5, 12)
    lab(s, x + 122, 92, t, c, 'middle', 20, 'bold')
    if i == 0:
        s.ar(x + 50, 135, x + 195, 135, c, 3); s.ln(x + 50, 165, x + 195, 165, '#d1d5db', 3, '6 5')
    elif i == 1:
        s.ar(x + 50, 135, x + 195, 135, c, 3); s.ar(x + 195, 165, x + 50, 165, c, 3)
    else:
        s.ar(x + 50, 135, x + 195, 135, c, 3); s.ar(x + 195, 165, x + 50, 165, '#d1d5db', 3)
        s.ln(x + 110, 140, x + 135, 160, c, 4); s.ln(x + 135, 140, x + 110, 160, c, 4)
    for j, ln in enumerate(lines):
        lab(s, x + 122, 225 + j * 42, ln, '#1a2b4a', 'middle', 17, 'bold' if j in (0,) else 'normal')
fig(slug, 'auto-negotiation-half-full-duplex-infographic',
    'Half duplex vs full duplex and duplex mismatch comparison for Ethernet devices',
    'Diagram by Instrumentation Blog comparing half duplex, full duplex and a duplex mismatch, where the half duplex side records too many collisions and the link slows down.',
    'What Happens in a Duplex Mismatch?', s.svg())

# ================= 7. PFC circuit =================
slug = 'pfc-circuit-boost-power-factor-correction'
A, A2, L = '#c2410c', '#7c2d12', '#fff7ed'

s = S(520, 'Boost PFC circuit diagram with AC mains, bridge rectifier, inductor, MOSFET, diode, bulk capacitor, 390 to 400 V DC bus and controller')
s.head('Boost PFC Circuit: Bridge, Inductor, MOSFET, Diode', A2)
circ(s, 70, 250, 30, '#ffffff', A2)
s.raw(f'<path d="M 50 250 Q 60 230 70 250 T 90 250" fill="none" stroke="{A}" stroke-width="2.5"/>')
lab(s, 70, 350, 'AC mains', A2, 'middle', 17, 'bold')
s.pl([(70, 220), (70, 200), (140, 200)], A2, 2.5, False); s.pl([(70, 280), (70, 300), (140, 300)], A2, 2.5, False)
s.box(140, 170, 110, 160, ['Bridge', 'rectifier'], L, A2, size=17)
s.pl([(250, 190), (270, 190), (270, 150), (290, 150)], A2, 2.5, False)
s.raw(f'<path d="M 290 150 a 14 14 0 0 1 28 0 a 14 14 0 0 1 28 0 a 14 14 0 0 1 28 0 a 14 14 0 0 1 28 0" fill="none" stroke="{A}" stroke-width="3"/>')
lab(s, 346, 122, 'Inductor L', A2, 'middle', 17, 'bold')
s.ln(402, 150, 500, 150, A2, 2.5); dot(s, 440, 150, A2, 5)
poly(s, [(500, 135), (500, 165), (526, 150)], '#ffffff', A2, 2.5); s.ln(526, 135, 526, 165, A2, 3)
lab(s, 513, 122, 'Diode', A2, 'middle', 17, 'bold')
s.ln(526, 150, 715, 150, A2, 2.5); dot(s, 560, 150, A2, 5)
s.ln(440, 150, 440, 230, A2, 2.5)
s.box(415, 230, 50, 70, ['Q'], '#ffffff', A, size=20)
lab(s, 405, 272, 'MOSFET', A2, 'end', 17, 'bold')
s.ln(440, 300, 440, 380, A2, 2.5)
s.ln(560, 150, 560, 255, A2, 2.5); s.ln(540, 255, 580, 255, A2, 3.5); s.ln(540, 270, 580, 270, A2, 3.5); s.ln(560, 270, 560, 380, A2, 2.5)
lab(s, 590, 268, 'C bus', A2, 'start', 17, 'bold')
s.pl([(250, 310), (270, 310), (270, 380), (715, 380)], A2, 2.5, False)
dot(s, 440, 380, A2, 5); dot(s, 560, 380, A2, 5)
s.ln(715, 150, 715, 200, A2, 2.5); s.ln(715, 330, 715, 380, A2, 2.5)
s.box(650, 200, 130, 130, ['DC bus', '390 to 400 V', 'to DC to DC', 'stage'], '#ffedd5', A, size=17)
s.box(150, 410, 260, 75, ['PFC controller', 'senses V in, I L, V bus'], '#ffffff', A2, size=17)
s.pl([(410, 447), (490, 447), (490, 265), (467, 265)], RED, 2.5, True, '6 4')
lab(s, 500, 470, 'Gate drive, tens of kHz', RED, 'start', 17, 'bold')
fig(slug, 'pfc-circuit-boost-converter-diagram',
    'PFC circuit diagram of a boost converter with bridge, inductor, MOSFET, diode and DC bus',
    'Diagram by Instrumentation Blog of an active boost PFC circuit: bridge rectifier, inductor, MOSFET switch, diode and bulk capacitor holding the DC bus near 390 to 400 V.',
    'What Is a PFC Circuit?', s.svg())

s = S(520, 'Boost PFC circuit working flowchart: rectify, sense, switch, shape current and regulate DC bus with voltage feedback')
s.head('How the Boost PFC Circuit Works: 5 Stages', A2)
st = [['Rectify', 'Bridge produces a rectified sine'], ['Sense', 'Controller reads input V and inductor current'],
      ['Switch', 'MOSFET turns on and off at tens of kHz'], ['Shape current', 'Average inductor current follows the voltage'],
      ['Regulate bus', 'Output held near 390 V to 400 V DC']]
for i, ln in enumerate(st):
    y = 58 + i * 82
    s.box(110, y, 480, 62, ln, L if i != 3 else '#ffedd5', A2, size=17); num(s, 75, y + 31, i + 1, A)
    if i < 4: s.ar(350, y + 62, 350, y + 80, A2)
s.pl([(590, 417), (680, 417), (680, 171), (592, 171)], RED, 2.5, True, '6 4')
lab(s, 697, 290, 'Bus V', RED, 'start', 17, 'bold'); lab(s, 697, 313, 'feedback', RED, 'start', 17, 'bold')
lab(s, 400, 500, 'Input current becomes a sine in phase with the mains voltage', A2, 'middle', 17, 'bold')
fig(slug, 'pfc-circuit-working-stages-flowchart',
    'Boost PFC circuit working flowchart from rectifier to current shaping and DC bus regulation',
    'Diagram by Instrumentation Blog of the five boost PFC stages: rectify, sense, switch the MOSFET, shape the inductor current and regulate the DC bus with voltage feedback.',
    'How the Boost PFC Circuit Works', s.svg())

s = S(520, 'PFC circuit power factor formula and input current worked example: 1200 W at 230 V draws 5.55 A with PFC and 8.2 A without')
s.head('Power Factor and Input Current: With vs Without PFC', A2)
rect(s, 40, 55, 720, 90, L, A, 2.5, 12)
lab(s, 400, 90, 'PF = cos φ ÷ √(1 + THD²)', A2, 'middle', 22, 'bold')
lab(s, 400, 126, 'I in = P out ÷ (η × V rms × PF), 1200 W, η 0.95, 230 V', A2, 'middle', 18)
s.box(40, 165, 345, 150, ['With PFC', 'THD 10 percent, cos φ 0.995', 'PF = 0.995 ÷ 1.005 = 0.990', 'I = 5.55 A'], '#dcfce7', GREEN, size=17)
s.box(415, 165, 345, 150, ['Without PFC', 'THD 100 percent, cos φ 0.95', 'PF = 0.95 ÷ 1.414 = 0.67', 'I = 8.2 A'], '#fee2e2', RED, size=17)
def bx(a): return 190 + a * 62
s.ln(bx(0), 340, bx(0), 450, A2, 2.5)
rect(s, bx(0), 350, bx(5.55) - bx(0), 38, '#22c55e', GREEN, 1.5, 4); lab(s, bx(5.55) + 10, 376, '5.55 A', GREEN, 'start', 17, 'bold')
rect(s, bx(0), 402, bx(8.2) - bx(0), 38, '#ef4444', RED, 1.5, 4); lab(s, bx(8.2) + 10, 428, '8.2 A', RED, 'start', 17, 'bold')
lab(s, 180, 376, 'With PFC', A2, 'end', 17, 'bold'); lab(s, 180, 428, 'Without PFC', A2, 'end', 17, 'bold')
lab(s, 400, 490, 'PFC cuts the input current by about one third', A2, 'middle', 18, 'bold')
fig(slug, 'pfc-circuit-power-factor-input-current-infographic',
    'PFC circuit power factor formula with 1200 W input current example, 5.55 A vs 8.2 A',
    'Diagram by Instrumentation Blog of the article example: a 1200 W supply at 230 V draws 5.55 A with PFC at PF 0.99 and 8.2 A without at PF 0.67.',
    'Power Factor and Input Current Formula', s.svg())

# ================= 8. Patch panel =================
slug = 'patch-panel-explained-types-and-how-it-works'
A, A2, L = '#4f46e5', '#312e81', '#eef2ff'

s = S(520, 'Patch panel diagram with field junction box, workstation, CCTV and printer cables punched down at the rear and patch cords to a switch')
s.head('How a Patch Panel Works in a Control Room Rack', A2)
srcs = ['Junction box', 'Workstation', 'CCTV camera', 'Printer']
for i, t in enumerate(srcs):
    y = 95 + i * 70
    s.box(20, y, 180, 50, [t], '#ffffff', A2, size=17)
    s.pl([(200, y + 25), (250, y + 25), (290, 135 + i * 25)], GREY, 2.5, False)
rect(s, 290, 115, 480, 105, L, A2, 2.5, 6)
lab(s, 530, 100, 'Patch panel: passive, numbered ports', A2, 'middle', 17, 'bold')
for i in range(8):
    x = 315 + i * 56
    lab(s, x + 17, 147, str(i + 1), A2, 'middle', 17, 'bold')
    rect(s, x, 160, 34, 30, '#ffffff', A2, 2, 3)
rect(s, 290, 330, 480, 105, '#f1f5f9', '#0f172a', 2.5, 6)
lab(s, 530, 465, 'Switch: active, forwards traffic', '#0f172a', 'middle', 17, 'bold')
for i in range(8):
    x = 315 + i * 56
    rect(s, x, 380, 34, 30, '#ffffff', '#0f172a', 2, 3)
cords = [(0, 2, '#ef4444'), (1, 0, '#22c55e'), (2, 1, '#f59e0b'), (4, 5, '#0ea5e9')]
for a, b, c in cords:
    x1 = 315 + a * 56 + 17; x2 = 315 + b * 56 + 17
    s.raw(f'<path d="M {x1} 190 C {x1} 290, {x2} 290, {x2} 380" fill="none" stroke="{c}" stroke-width="4"/>')
lab(s, 110, 400, 'Fixed runs punched', GREY, 'middle', 17, 'bold')
lab(s, 110, 423, 'down at the rear', GREY, 'middle', 17, 'bold')
lab(s, 400, 505, 'Rerouting means moving a short patch cord, not recabling', A2, 'middle', 17, 'bold')
fig(slug, 'patch-panel-cabling-diagram',
    'Patch panel cabling diagram with field cables at the rear and patch cords to a switch',
    'Diagram by Instrumentation Blog of a patch panel: fixed cables from field and office devices end at the rear, and short patch cords link numbered ports to the switch.',
    'What Is a Patch Panel', s.svg())

s = S(480, 'Patch panel selection flowchart: port count, connector type, 1U or 2U size, angled design, labels and certification testing')
s.head('Choosing the Right Patch Panel: 6 Steps', A2)
st = [['Count ports needed', 'plus room to grow'], ['Match the connector', 'punch down for CAT6,', 'LC or SC for fiber'], ['Pick 1U or 2U', '24 or 48 ports'],
      ['Angled design', 'in tight cabinets,', 'fewer sharp bends'], ['Label every port', 'with the cable origin'], ['Test and certify', 'wire map, length, signal']]
pos = [(90, 60), (90, 190), (90, 320), (450, 320), (450, 190), (450, 60)]
for i, (ln, (x, y)) in enumerate(zip(st, pos)):
    s.box(x, y, 280, 95, ln, L if i < 4 else '#e0e7ff', A2, size=17)
    num(s, x - 25 if x < 400 else x + 305, y + 47, i + 1, A)
s.ar(230, 155, 230, 188, A2); s.ar(230, 285, 230, 318, A2)
s.ar(370, 367, 423, 367, A2); s.ar(590, 320, 590, 287, A2); s.ar(590, 190, 590, 157, A2)
lab(s, 400, 455, 'A 24 port panel fits in one 1.75 inch rack unit', A2, 'middle', 17, 'bold')
fig(slug, 'patch-panel-selection-flowchart',
    'Patch panel selection flowchart for port count, connector type, rack size and labeling',
    'Diagram by Instrumentation Blog of six steps for choosing and installing a patch panel, from port count and connector type to labeling and certification testing.',
    'Choosing the Right Panel for a Job', s.svg())

s = S(480, 'Patch panel types table: copper punch down, fiber optic, coaxial and feed through with connectors and typical uses')
s.head('Patch Panel Types, Connectors and Typical Uses', A2)
table(s, 30, 65, [(200, 'Type'), (250, 'Connector'), (290, 'Typical use')],
      [['Copper punch down', 'RJ45 front, IDC rear', 'Office and control room LAN'], ['Fiber optic', 'LC or SC adapters', 'Long backbone runs'],
       ['Coaxial', 'BNC or F type', 'CCTV and video'], ['Feed through', 'RJ45 both sides', 'Pre terminated cables']], A, A2, L, 54)
s.box(30, 365, 355, 95, ['Patch panel', 'passive, no power,', 'terminates cabling'], L, A, size=17)
s.box(415, 365, 355, 95, ['Switch', 'active device that', 'forwards traffic'], '#f1f5f9', '#0f172a', size=17)
fig(slug, 'patch-panel-types-connectors-infographic',
    'Patch panel types chart: copper RJ45, fiber LC or SC, coaxial BNC and feed through',
    'Diagram by Instrumentation Blog of the four common patch panel types with their connectors and uses, plus the difference between a passive panel and an active switch.',
    'Three Common Types', s.svg())

# ================= 9. dv/dt filter =================
slug = 'dv-dt-filter-vfd-motor-protection'
A, A2, L = '#ca8a04', '#713f12', '#fefce8'

s = S(520, 'DV DT filter between VFD and motor on a long cable with motor voltage waveforms without filter peaking near 1300 V and with filter')
s.head('DV DT Filter Between a VFD and a Long Motor Cable', A2)
s.box(20, 90, 160, 120, ['VFD', 'fast IGBT edges', '650 V DC bus'], '#ffffff', A2, size=17)
s.box(225, 80, 180, 140, ['dv/dt filter', 'series L plus', 'damped RC', 'at the drive'], L, A, size=17)
s.ln(180, 150, 225, 150, A2, 4)
s.ln(405, 150, 600, 150, A2, 4)
lab(s, 502, 132, 'Long motor cable', A2, 'middle', 17, 'bold')
circ(s, 665, 150, 55, '#ffffff', A2); lab(s, 665, 158, 'Motor', A2, 'middle', 18, 'bold')
lab(s, 502, 182, 'wave reflects at motor', A2, 'middle', 17)
def wave(x0, title, filt):
    rect(s, x0, 250, 360, 250, '#ffffff', A2, 2, 10)
    lab(s, x0 + 180, 278, title, A2 if filt else RED, 'middle', 17, 'bold')
    s.ln(x0 + 25, 470, x0 + 270, 470, GREY, 2)
    s.ln(x0 + 25, 410, x0 + 270, 410, GREY, 1.5, '5 4'); s.ln(x0 + 25, 350, x0 + 270, 350, GREY, 1.5, '5 4')
    lab(s, x0 + 280, 416, '650 V', A2, 'start'); lab(s, x0 + 280, 356, '1300 V', A2, 'start')
    if not filt:
        pts = [(x0 + 30, 470), (x0 + 70, 470), (x0 + 72, 350), (x0 + 85, 440), (x0 + 98, 385), (x0 + 111, 425), (x0 + 124, 400), (x0 + 137, 415), (x0 + 150, 410), (x0 + 250, 410)]
        s.pl(pts, RED, 3, False)
    else:
        pts = [(x0 + 30, 470), (x0 + 70, 470), (x0 + 110, 402), (x0 + 125, 412), (x0 + 140, 410), (x0 + 250, 410)]
        s.pl(pts, GREEN, 3, False)
wave(30, 'Motor voltage without filter', False)
wave(410, 'Motor voltage with filter', True)
lab(s, 210, 320, 'Spike up to 2 × DC bus', RED, 'middle', 17, 'bold')
lab(s, 590, 320, 'Slower rise, no doubling', GREEN, 'middle', 17, 'bold')
fig(slug, 'dv-dt-filter-vfd-motor-diagram',
    'DV DT filter diagram between VFD and motor with reflected wave voltage waveforms',
    'Diagram by Instrumentation Blog of a dv/dt filter at the VFD output: without it the reflected wave nearly doubles the 650 V bus at the motor, with it the rise is slower.',
    'What Is a DV DT Filter?', s.svg())

s = S(580, 'DV DT protection check flowchart: rise time, critical cable length, peak voltage, motor rating and choice of reactor, dv/dt or sine filter')
s.head('DV DT Protection Check: Step by Step', A2)
s.box(60, 50, 400, 55, ['Find drive rise time tr', 'IGBTs switch in about 50 to 400 ns'], L, A2, size=17)
s.ar(260, 105, 260, 123, A2)
s.box(60, 125, 400, 55, ['Critical length lc = v × tr ÷ 2', '0.1 µs and 150 m per µs give 7.5 m'], L, A2, size=17)
s.ar(260, 180, 260, 198, A2)
s.dia(260, 240, 300, 84, ['Cable longer', 'than lc?'], '#fff7ed', A2, 17)
s.ar(410, 240, 518, 240, A2); lab(s, 464, 228, 'No', A2, 'middle', 17, 'bold')
s.box(520, 205, 250, 70, ['No full reflection,', 'lower peak'], '#dcfce7', GREEN, size=17)
s.ar(260, 282, 260, 303, A2); lab(s, 272, 298, 'Yes', A2, 'start', 17, 'bold')
s.box(60, 305, 400, 55, ['Peak up to 2 × DC bus', 'over 1300 V on a 480 V drive'], '#fee2e2', RED, size=17)
s.ar(260, 360, 260, 378, A2)
s.dia(260, 425, 340, 92, ['Above motor rating', 'or 1000 V per µs?'], '#fff7ed', A2, 17)
s.ar(430, 425, 518, 425, A2); lab(s, 474, 413, 'No', A2, 'middle', 17, 'bold')
s.box(520, 385, 250, 80, ['Within limits, e.g.', 'inverter duty motor,', 'about 1600 V peak'], '#dcfce7', GREEN, size=17)
s.ar(260, 471, 260, 493, A2); lab(s, 272, 488, 'Yes', A2, 'start', 17, 'bold')
s.box(60, 495, 400, 65, ['Choose filter by cable length,', 'mount close to the VFD'], '#fef3c7', A, size=17)
s.ar(460, 527, 518, 527, A2)
s.box(520, 485, 250, 85, ['Under 300 ft: reactor', '300 to 1000 ft: dv/dt', 'Very long: sine filter'], '#ffffff', A, size=17, bold_first=False)
fig(slug, 'dv-dt-filter-protection-check-flowchart',
    'DV DT filter selection flowchart using critical cable length, peak voltage and motor rating',
    'Diagram by Instrumentation Blog of the dv/dt protection check: rise time, critical length, peak voltage against the motor rating, then reactor, dv/dt or sine filter by cable length.',
    'DV DT Protection Check: Step by Step Method', s.svg())

s = S(500, 'DV DT filter worked example: critical length 7.5 m, unfiltered 13000 V per microsecond, filtered 1000 V per microsecond')
s.head('Critical Cable Length and dv/dt: 480 V Drive Example', A2)
cards = [('Critical length', ['lc = v × tr ÷ 2', '= 150 × 0.1 ÷ 2', '= 7.5 m'], A2, L),
         ('Without filter', ['dv/dt = 1300 V', '÷ 0.1 µs', '= 13000 V per µs'], RED, '#fee2e2'),
         ('With dv/dt filter', ['tr stretched to 1.3 µs', '1300 V ÷ 1.3 µs', '= 1000 V per µs'], GREEN, '#dcfce7')]
for i, (t, lines, c, f) in enumerate(cards):
    s.box(20 + i * 257, 60, 245, 170, [t] + lines, f, c, size=18)
rows = [['dv/dt guideline, 480 V', 'about 1000 V per µs'], ['DC bus, 480 V drive', 'about 650 V'],
        ['Reflected peak', 'over 1300 V'], ['NEMA MG1 Part 31 motor', 'about 1600 V peak']]
table(s, 60, 255, [(360, 'Item'), (320, 'Typical value')], rows, A, A2, L, 46)
fig(slug, 'dv-dt-filter-critical-cable-length-infographic',
    'DV DT filter critical cable length and dv/dt calculation for a 480 V VFD',
    'Diagram by Instrumentation Blog of the worked example: 0.1 microsecond rise time gives a 7.5 m critical length, 13000 V per microsecond unfiltered and 1000 V filtered.',
    'Critical Cable Length and dv/dt', s.svg())

# ================= 10. Pressure switch vs transmitter =================
slug = 'pressure-switch-vs-pressure-transmitter'
A, A2, L = '#0d9488', '#134e4a', '#f0fdfa'

s = S(500, 'Pressure switch vs pressure transmitter signal path diagram with sensing elements, micro switch contact and 4 to 20 mA output to PLC')
s.head('Pressure Switch vs Pressure Transmitter: Signal Path', A2)
lab(s, 30, 75, 'Pressure switch: ON or OFF at a set point', '#9a3412', 'start', 18, 'bold')
r1 = [['Process', 'pressure'], ['Diaphragm,', 'piston or', 'bellows'], ['Micro switch', 'contact opens', 'or closes'], ['Pump or', 'compressor', 'ON or OFF']]
r2 = [['Process', 'pressure'], ['Sensing element', 'strain gauge,', 'piezoresistive,', 'capacitive or', 'resonant silicon'], ['Electronics', '4 to 20 mA', 'or 0 to 10 V'], ['PLC, DCS', 'or SCADA', 'display, log,', 'control']]
for i, ln in enumerate(r1):
    x = 25 + i * 192
    s.box(x, 90, 170, 115, ln, '#fff7ed', '#c2410c', size=17)
    if i < 3: s.ar(x + 171, 147, x + 190, 147, '#9a3412', 2.5)
lab(s, 30, 252, 'Pressure transmitter: continuous measurement', A2, 'start', 18, 'bold')
for i, ln in enumerate(r2):
    x = 25 + i * 192
    s.box(x, 267, 170, 140, ln, L, A, size=17)
    if i < 3: s.ar(x + 171, 337, x + 190, 337, A2, 2.5)
rect(s, 25, 425, 750, 55, '#ffffff', A2, 2, 10)
lab(s, 400, 459, 'Both can be used together: one measures, one is the safety backup', A2, 'middle', 17, 'bold')
fig(slug, 'pressure-switch-vs-pressure-transmitter-diagram',
    'Pressure switch vs pressure transmitter diagram showing contact output and 4 to 20 mA signal path',
    'Diagram by Instrumentation Blog comparing a pressure switch, whose sensing element trips a micro switch, with a transmitter whose sensor and electronics send 4 to 20 mA.',
    '3. What Is a Pressure Transmitter?', s.svg())

s = S(560, 'Pressure switch or pressure transmitter selection flowchart for on off control, continuous monitoring and safety backup')
s.head('Pressure Switch or Transmitter: Which to Use', A2)
s.dia(250, 125, 380, 110, ['Only start or stop', 'a device on pressure?'], '#fff7ed', A2, 17)
s.ar(440, 125, 518, 125, A2); lab(s, 479, 113, 'Yes', A2, 'middle', 17, 'bold')
s.box(520, 85, 250, 80, ['Pressure switch', 'low cost, no PLC needed'], '#fff7ed', '#c2410c', size=17)
s.ar(250, 180, 250, 218, A2); lab(s, 262, 205, 'No', A2, 'start', 17, 'bold')
s.box(80, 220, 340, 90, ['Pressure transmitter', 'continuous 4 to 20 mA', 'to PLC, DCS or SCADA'], L, A, size=17)
s.ar(250, 310, 250, 338, A2)
s.dia(250, 395, 320, 110, ['Safety backup', 'also needed?'], '#fff7ed', A2, 17)
s.ar(410, 395, 518, 395, A2); lab(s, 464, 383, 'Yes', A2, 'middle', 17, 'bold')
s.box(520, 345, 250, 100, ['Use both', 'transmitter measures,', 'switch protects'], '#e0f2fe', '#0369a1', size=17)
s.ar(250, 450, 250, 478, A2); lab(s, 262, 468, 'No', A2, 'start', 17, 'bold')
s.box(110, 480, 280, 55, ['Transmitter alone'], L, A, size=17)
fig(slug, 'pressure-switch-vs-pressure-transmitter-selection-flowchart',
    'Flowchart to choose a pressure switch, a pressure transmitter or both for a process',
    'Diagram by Instrumentation Blog of the selection rule: a pressure switch for simple start and stop, a transmitter for continuous values, and both when a safety backup is needed.',
    '5. Which One Should You Use?', s.svg())

s = S(530, 'Pressure switch on off step output versus pressure transmitter 4 to 20 mA linear output with comparison of accuracy, integration and cost')
s.head('Switch Output vs Transmitter Output Compared', A2)
s.ln(70, 230, 360, 230, GREY, 2.5); s.ln(70, 230, 70, 90, GREY, 2.5)
s.pl([(70, 210), (220, 210), (220, 115), (350, 115)], '#c2410c', 3.5, False)
s.ln(220, 230, 220, 210, '#c2410c', 1.5, '4 3')
lab(s, 62, 121, 'ON', '#9a3412', 'end', 17, 'bold'); lab(s, 62, 216, 'OFF', '#9a3412', 'end', 17, 'bold')
lab(s, 285, 103, 'Set point 6 bar', '#9a3412', 'middle', 17, 'bold')
lab(s, 215, 72, 'Pressure switch output', '#9a3412', 'middle', 18, 'bold')
lab(s, 215, 255, 'Pressure', GREY)
s.ln(450, 230, 740, 230, GREY, 2.5); s.ln(450, 230, 450, 90, GREY, 2.5)
s.ln(450, 210, 730, 100, A, 3.5)
lab(s, 442, 216, '4 mA', A2, 'end', 17, 'bold'); lab(s, 442, 106, '20 mA', A2, 'end', 17, 'bold')
lab(s, 595, 72, 'Pressure transmitter output', A2, 'middle', 18, 'bold')
lab(s, 595, 255, 'Pressure, 0 to 100 percent of range', GREY)
table(s, 30, 285, [(180, 'Aspect'), (260, 'Pressure switch'), (300, 'Pressure transmitter')],
      [['Output', 'ON or OFF', '4 to 20 mA or voltage'], ['Accuracy', 'Low', 'High'], ['Integration', 'Direct to equipment', 'PLC, DCS or SCADA'], ['Cost', 'Low', 'Higher']], A, A2, L, 46)
fig(slug, 'pressure-switch-vs-pressure-transmitter-output-infographic',
    'Pressure switch on off output vs pressure transmitter 4 to 20 mA output and accuracy compared',
    'Diagram by Instrumentation Blog comparing the step ON or OFF output of a pressure switch at a 6 bar set point with the linear 4 to 20 mA output of a transmitter.',
    '4. Pressure Switch vs Pressure Transmitter: The Core Differences', s.svg())

main()
