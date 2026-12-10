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
def hvalve(s, x, y, c=INK):
    poly(s, [(x - 12, y - 10), (x - 12, y + 10), (x, y)], '#ffffff', c, 2)
    poly(s, [(x + 12, y - 10), (x + 12, y + 10), (x, y)], '#ffffff', c, 2)

# ================= 1. What is a semiconductor =================
slug = 'what-is-a-semiconductor'
A, A2, L = '#0f766e', '#134e4a', '#f0fdfa'
CB, VB = '#99f6e4', '#5eead4'

s = S(540, 'Energy band diagram comparing a conductor, a semiconductor and an insulator with band gap values')
s.head('Energy Band Diagram: Conductor, Semiconductor, Insulator', A2)
s.ar(40, 420, 40, 90, A2, 2.5); lab(s, 44, 76, 'Energy', A2, 'middle', 17, 'bold')
cols = [(170, 'Conductor'), (420, 'Semiconductor'), (670, 'Insulator')]
for cx, t in cols: lab(s, cx, 96, t, A2, 'middle', 19, 'bold')
# conductor: overlapping bands
rect(s, 80, 115, 180, 130, CB, A2, 2, 4)
rect(s, 80, 205, 180, 130, VB, A2, 2, 4)
s.raw(f'<rect x="80" y="205" width="180" height="40" fill="{A}" fill-opacity="0.35"/>')
lab(s, 170, 160, 'Conduction band', A2, 'middle', 17)
lab(s, 170, 230, 'Overlap', A2, 'middle', 17, 'bold')
lab(s, 170, 300, 'Valence band', A2, 'middle', 17)
# semiconductor: small gap
rect(s, 330, 115, 180, 90, CB, A2, 2, 4)
rect(s, 330, 265, 180, 90, VB, A2, 2, 4)
lab(s, 420, 150, 'Conduction band', A2, 'middle', 17)
lab(s, 420, 330, 'Valence band', A2, 'middle', 17)
for x in (370, 440): dot(s, x, 185, A2, 6)
for x in (370, 440): circ(s, x, 285, 6, '#ffffff', A2, 2)
s.ar(470, 262, 470, 212, RED, 2.5)
lab(s, 420, 242, 'Si 1.12 eV', RED, 'middle', 17, 'bold')
# insulator: large gap
rect(s, 580, 115, 180, 60, CB, A2, 2, 4)
rect(s, 580, 295, 180, 60, VB, A2, 2, 4)
lab(s, 670, 151, 'Conduction band', A2, 'middle', 17)
lab(s, 670, 331, 'Valence band', A2, 'middle', 17)
lab(s, 670, 230, 'Wide gap', A2, 'middle', 17, 'bold')
lab(s, 670, 254, 'above 3.0 eV', A2, 'middle', 17)
for cx, g, ex in ((170, 'Gap: zero', 'Copper, aluminum'), (420, 'Gap: 0.1 to 3.0 eV', 'Si, Ge, GaAs'), (670, 'Gap: above 3.0 eV', 'Glass, rubber')):
    lab(s, cx, 400, g, A2, 'middle', 17, 'bold'); lab(s, cx, 428, ex, INK, 'middle', 17)
s.box(60, 456, 700, 56, ['Heat, light or voltage lifts electrons across the small gap'], A, A2, '#ffffff', 18)
fig(slug, 'what-is-a-semiconductor-energy-band-gap-diagram',
    'What is a semiconductor energy band diagram with conductor, semiconductor and insulator band gaps',
    'Diagram by Instrumentation Blog of conduction and valence bands: overlapping in a conductor, a 1.12 eV gap in silicon and a gap above 3.0 eV in an insulator.',
    'What Actually Makes a Material a Semiconductor', s.svg())

s = S(580, 'N type and P type semiconductor doping flowchart: pentavalent donors and trivalent acceptors in silicon')
s.head('N Type and P Type Semiconductor Doping Flowchart', A2)
s.box(200, 54, 400, 60, ['Pure silicon crystal', '4 valence electrons per atom'], L, A2, size=17)
s.ar(400, 114, 400, 134)
s.dia(400, 180, 340, 90, ['Dopant valence', 'electrons?'], '#fff7e6', A2, 17)
s.pl([(230, 180), (200, 180), (200, 236)], INK); lab(s, 188, 218, 'Five', A2, 'end', 17, 'bold')
s.pl([(570, 180), (600, 180), (600, 236)], INK); lab(s, 612, 218, 'Three', A2, 'start', 17, 'bold')
for x, rows in ((30, [['P, As or Sb added', 'pentavalent donor'], ['Fifth electron loosely held', 'donor level near conduction band'], ['N type', 'electrons majority, holes minority']]),
                (430, [['B, Ga or Al added', 'trivalent acceptor'], ['Missing bond leaves a hole', 'acceptor level near valence band'], ['P type', 'holes majority, electrons minority']])):
    for i, r in enumerate(rows):
        y = 238 + i * 88
        last = i == 2
        s.box(x, y, 340, 66, r, A if last else '#ffffff', A2, '#ffffff' if last else A2, 17)
        if not last: s.ar(x + 170, y + 66, x + 170, y + 86)
s.ln(200, 480, 200, 500, INK); s.ln(600, 480, 600, 500, INK); s.ln(200, 500, 600, 500, INK)
s.ar(400, 500, 400, 514)
s.box(130, 516, 540, 50, ['Crystal stays electrically neutral overall'], L, A2, size=18)
fig(slug, 'what-is-a-semiconductor-n-type-p-type-doping-flowchart',
    'N type and P type semiconductor doping flowchart with donor and acceptor elements in silicon',
    'Diagram by Instrumentation Blog of semiconductor doping: phosphorus, arsenic or antimony make N type silicon, while boron, gallium or aluminum make P type silicon.',
    'N Type and P Type Semiconductors Explained', s.svg())

s = S(560, 'Semiconductor band gap chart for germanium, silicon and gallium arsenide and mass action law example')
s.head('Semiconductor Band Gaps and Mass Action Law', A2)
x0, k = 150, 150
s.ln(x0 + 3.0 * k, 74, x0 + 3.0 * k, 240, RED, 2.5, '7 5')
lab(s, x0 + 3.0 * k, 66, '3.0 eV limit', RED, 'middle', 17, 'bold')
for i, (n, v) in enumerate((('Germanium', 0.67), ('Silicon', 1.12), ('GaAs', 1.42))):
    y = 84 + i * 52
    rect(s, x0, y, v * k, 38, A if i == 1 else '#5eead4', A2, 2, 3)
    lab(s, x0 - 10, y + 25, n, A2, 'end', 17, 'bold')
    lab(s, x0 + v * k + 10, y + 25, f'{v:.2f} eV', A2, 'start', 17, 'bold')
s.box(615, 110, 170, 74, ['SiC, GaN', 'above 3 eV'], L, A2, size=17)
s.ln(x0, 245, x0 + 3 * k, 245, INK, 2)
for m in range(4):
    s.ln(x0 + m * k, 245, x0 + m * k, 253, INK, 2); lab(s, x0 + m * k, 274, str(m), INK, 'middle', 17)
lab(s, x0 + 1.5 * k, 298, 'Band gap, eV', INK, 'middle', 17)
card(s, 25, 320, 365, ['n × p = ni²', 'Silicon ni ≈ 1.5 × 10^10 /cm³', 'Ge ni ≈ 2.4 × 10^13 /cm³'], A2, L, 18, 32, 'Mass action law')
card(s, 410, 320, 365, ['Donors 10^16 /cm³', '*n ≈ 10^16 /cm³, majority', '*p = (1.5 × 10^10)² ÷ 10^16', '*p ≈ 2.25 × 10^4 /cm³'], A2, L, 18, 32, 'N type silicon example')
lab(s, 400, 532, 'Doping shifts carriers by many orders of magnitude', A2, 'middle', 18, 'bold')
fig(slug, 'what-is-a-semiconductor-band-gap-mass-action-law-infographic',
    'Semiconductor band gap chart for germanium, silicon and GaAs with mass action law carrier example',
    'Diagram by Instrumentation Blog of band gaps of 0.67, 1.12 and 1.42 eV against the 3.0 eV limit, and the mass action law applied to N type silicon.',
    'Semiconductor Doping and Carrier Concentration Estimator', s.svg())

# ================= 2. Hydrogen permeation =================
slug = 'hydrogen-permeation-gold-plated-diaphragm'
A, A2, L = '#b45309', '#78350f', '#fffbeb'
GOLD = '#eab308'

s = S(540, 'Hydrogen permeation through a pressure transmitter diaphragm into the fill fluid, with gold layer and five steps')
s.head('Hydrogen Permeation Through a Transmitter Diaphragm', A2)
rect(s, 30, 70, 266, 310, '#f8fafc', GREY, 2, 0)
rect(s, 324, 70, 246, 310, '#fef3c7', A2, 2, 0)
rect(s, 302, 70, 22, 310, '#9ca3af', INK, 2, 0)
rect(s, 296, 70, 6, 310, GOLD, A2, 1, 0)
lab(s, 163, 100, 'Process gas with H2', INK, 'middle', 17, 'bold')
lab(s, 447, 100, 'Fill fluid, oil', A2, 'middle', 17, 'bold')
for (x, y) in ((70, 160), (150, 200), (90, 270), (210, 150), (200, 320), (120, 340)):
    circ(s, x - 8, y, 9, '#fde68a', A2, 2); circ(s, x + 8, y, 9, '#fde68a', A2, 2)
for (x, y) in ((280, 190), (282, 250)): circ(s, x, y, 6, '#fca5a5', RED, 2)
for (x, y) in ((308, 160), (316, 230), (310, 300)): dot(s, x, y, RED, 5)
for (x, y, r) in ((370, 180, 14), (440, 250, 22), (390, 320, 11), (510, 170, 13)): circ(s, x, y, r, '#ffffff', A, 2.5)
lab(s, 470, 345, 'Trapped H2 gas', A2, 'middle', 17, 'bold')
rect(s, 580, 140, 90, 150, L, A2, 2.5, 8)
lab(s, 625, 222, 'Sensor', A2, 'middle', 17, 'bold')
s.ar(670, 215, 690, 215, A2)
lab(s, 742, 210, 'Zero and', RED, 'middle', 17, 'bold'); lab(s, 742, 234, 'span drift', RED, 'middle', 17, 'bold')
lab(s, 163, 370, 'Gold layer on wetted face', A2, 'middle', 17, 'bold')
s.ar(268, 364, 293, 350, A2, 2)
lab(s, 313, 404, 'Steel diaphragm', INK, 'middle', 17, 'bold')
steps = [('Adsorption', 'H2 on face'), ('Dissociation', 'H2 to 2 H'), ('Diffusion', 'through metal'), ('Recombination', 'H atoms to H2'), ('Accumulation', 'bubbles grow')]
for i, (a, b) in enumerate(steps):
    x = 20 + i * 156
    s.box(x, 424, 140, 72, [a, b], L if i < 4 else A, A2, A2 if i < 4 else '#ffffff', 17)
    if i < 4: s.ar(x + 140, 460, x + 154, 460, A2, 2)
lab(s, 400, 524, 'Gas cannot return through the metal, so it keeps growing', A2, 'middle', 17, 'bold')
fig(slug, 'hydrogen-permeation-diaphragm-fill-fluid-diagram',
    'Hydrogen permeation diagram showing H2 atoms diffusing through a steel diaphragm into fill oil',
    'Diagram by Instrumentation Blog of hydrogen permeation: H2 splits into atoms, diffuses through the diaphragm, recombines as gas in the fill fluid and causes zero drift.',
    'How Hydrogen Gets Through a Steel Diaphragm', s.svg())

s = S(550, 'Hydrogen permeation detection flowchart from as found zero check to gold plated diaphragm fix')
s.head('Hydrogen Permeation Detection Flowchart', A2)
s.box(150, 54, 500, 60, ['1. Isolate, vent, let temperature settle,', 'then read the output at zero pressure'], L, A2, size=17)
s.ar(400, 114, 400, 132)
s.box(150, 134, 500, 60, ['2. Zero error % = (I minus 4) ÷ 16 × 100', 'drift rate = error ÷ months in service'], L, A2, size=17)
s.ar(400, 194, 400, 214)
s.dia(400, 262, 380, 92, ['Steady one way shift,', 'worse after hot periods?'], '#fff7e6', A2, 17)
s.pl([(590, 262), (670, 262), (670, 318)], INK); lab(s, 630, 252, 'No', RED, 'middle', 17, 'bold')
s.box(560, 320, 220, 84, ['Ordinary drift', 'recalibrate and', 'keep trending'], '#ffffff', A2, size=17)
s.ar(400, 308, 400, 330); lab(s, 412, 326, 'Yes', GREEN, 'start', 17, 'bold')
s.box(40, 332, 500, 90, ['3. Suspect hydrogen permeation', 'check for span error and sluggish response,', 'inspect for a domed, bulged diaphragm'], L, A2, size=17)
s.ar(290, 422, 290, 440)
s.box(40, 442, 500, 90, ['4. Fix the cause, not just the zero', 'gold plated diaphragm, cooler mounting', 'or a dry ceramic sensor'], A, A2, '#ffffff', 17)
s.ar(540, 487, 558, 487)
s.box(560, 452, 220, 70, ['5. Log the next', 'as found reading'], L, A2, size=17)
fig(slug, 'hydrogen-permeation-detection-flowchart',
    'Flowchart to detect hydrogen permeation from zero drift and fix it with gold plating',
    'Diagram by Instrumentation Blog of the field check for hydrogen permeation: as found zero, drift rate, one way shift test, then a gold plated or ceramic fix.',
    'Detecting Hydrogen Permeation in the Field', s.svg())

s = S(560, 'Hydrogen permeation zero drift worked examples: 2.00 percent at 0.33 percent per month and 3.00 percent at 0.30 percent per month')
s.head('Hydrogen Permeation Zero Drift Worked Examples', A2)
card(s, 25, 56, 365, ['Span 100 bar, 4.32 mA at zero', '6 months in service', 'Error (4.32 minus 4) ÷ 16 × 100', '*Zero error 2.00 % = 2.00 bar', '*Rate 0.33 % per month'], A2, L, 18, 32, 'Pressure transmitter')
card(s, 410, 56, 365, ['Span 2500 mm, 4.48 mA vented', '10 months in service', 'Error 0.48 ÷ 16 × 100', '*Zero error 3.00 % = 75 mm', '*Rate 0.30 % per month, upward'], A2, L, 18, 32, 'DP level on a separator')
x0, k = 220, 140
s.ln(x0 + 0.5 * k, 292, x0 + 0.5 * k, 400, RED, 2.5, '7 5')
lab(s, x0 + 0.5 * k, 288, '0.5 % allowed', RED, 'middle', 17, 'bold')
for i, (n, v) in enumerate((('Pressure TX', 2.00), ('DP level', 3.00))):
    y = 302 + i * 50
    rect(s, x0, y, v * k, 36, A if i else GOLD, A2, 2, 3)
    lab(s, x0 - 10, y + 24, n, A2, 'end', 17, 'bold')
    lab(s, x0 + v * k + 10, y + 24, f'{v:.2f} %', A2, 'start', 17, 'bold')
s.ln(x0, 404, x0 + 3.5 * k, 404, INK, 2)
for m in range(4):
    s.ln(x0 + m * k, 404, x0 + m * k, 412, INK, 2); lab(s, x0 + m * k, 432, str(m), INK, 'middle', 17)
lab(s, x0 + 1.75 * k, 454, 'Zero error, % of span', INK, 'middle', 17)
s.box(25, 474, 750, 66, ['Both zero errors exceed a 0.5 % allowed limit', 'Re zeroing hides the drift, the trapped gas keeps growing'], L, A2, size=17)
fig(slug, 'hydrogen-permeation-zero-drift-calculation-infographic',
    'Zero drift calculation examples for hydrogen permeation: 2.00 and 3.00 percent of span errors',
    'Diagram by Instrumentation Blog of the drift examples: 4.32 mA after 6 months gives 2.00 percent and 4.48 mA after 10 months gives 3.00 percent of span.',
    'Drift Formula for a Suspect Transmitter', s.svg())

# ================= 3. Thermal overload relay =================
slug = 'thermal-overload-relay-explained'
A, A2, L = '#b91c1c', '#7f1d1d', '#fef2f2'

def no_c(s, x, y1, y2, c=INK):
    s.ln(x, y1, x - 16, y2 - 6, c, 2.5)
def nc_c(s, x, y1, y2, c=INK):
    s.ln(x, y1, x + 16, y2 + 4, c, 2.5); s.ln(x, y2, x + 20, y2, c, 2.5)

s = S(560, 'Thermal overload relay in a DOL starter: power circuit heaters and NC 95 to 96 contact in the contactor coil circuit')
s.head('Thermal Overload Relay Power and Control Circuit', A2)
PX = (110, 170, 230)
for i, x in enumerate(PX):
    lab(s, x, 70, f'L{i + 1}', A2, 'middle', 18, 'bold')
    s.ln(x, 78, x, 110, INK); rect(s, x - 8, 110, 16, 40, '#ffffff', INK, 2)
    s.ln(x, 150, x, 190, INK); no_c(s, x, 190, 230); s.ln(x, 230, x, 268, INK)
    s.pl([(x, 268), (x - 7, 276), (x + 7, 286), (x - 7, 296), (x + 7, 306), (x - 7, 316), (x, 324)], A, 2.5, False)
    s.ln(x, 324, x, 380 if x == 170 else 395, INK)
s.pl([(110, 395), (148, 395)], INK, 2.5, False); s.pl([(230, 395), (192, 395)], INK, 2.5, False)
circ(s, 170, 412, 36, L, A2, 2.5); lab(s, 170, 410, 'M', A2, 'middle', 20, 'bold'); lab(s, 170, 432, '3 ph', A2, 'middle', 17)
rect(s, 92, 260, 156, 74, 'none', A2, 2, 6, '6 4')
lab(s, 262, 136, 'Fuse or MCB', INK, 'start', 17)
lab(s, 262, 216, 'Contactor KM', INK, 'start', 17)
lab(s, 262, 296, 'OLR heaters', A2, 'start', 17, 'bold')
# control circuit
X = 600
lab(s, X, 70, 'L', A2, 'middle', 18, 'bold')
s.ln(X, 78, X, 120, INK); nc_c(s, X, 120, 156); s.ln(X, 156, X, 180, INK)
s.ln(X, 180, X, 196, INK); no_c(s, X, 196, 230); s.ln(X, 230, X, 250, INK)
s.pl([(X, 180), (520, 180), (520, 196)], INK, 2.5, False); no_c(s, 520, 196, 230); s.pl([(520, 230), (520, 250), (X, 250)], INK, 2.5, False)
s.ln(X, 250, X, 264, INK); nc_c(s, X, 264, 300, A); s.ln(X, 300, X, 340, INK)
circ(s, X, 362, 22, L, A2, 2.5); lab(s, X, 368, 'KM', A2, 'middle', 17, 'bold')
s.ln(X, 384, X, 420, INK); lab(s, X, 442, 'N', A2, 'middle', 18, 'bold')
lab(s, 628, 146, 'Stop, NC', INK, 'start', 17)
lab(s, 628, 220, 'Start, NO', INK, 'start', 17)
lab(s, 504, 220, 'KM', INK, 'end', 17)
lab(s, 628, 290, 'OLR NC 95 to 96', A, 'start', 17, 'bold')
lab(s, 634, 368, 'KM coil', INK, 'start', 17)
s.pl([(248, 330), (560, 330), (560, 284), (596, 284)], A, 2, False, '6 4')
lab(s, 404, 354, 'bimetal trip link', A, 'middle', 17)
s.box(40, 470, 720, 70, ['Bimetal heats with motor current and opens 95 to 96', 'Short circuit protection stays with the fuse or MCB'], L, A2, size=17)
fig(slug, 'thermal-overload-relay-dol-power-control-circuit-diagram',
    'Thermal overload relay wiring diagram with heaters in the motor circuit and NC 95 96 contact',
    'Diagram by Instrumentation Blog of a DOL starter with a thermal overload relay: heaters in each motor phase and the NC 95 to 96 contact in series with the contactor coil.',
    'What is a Thermal Overload Relay?', s.svg())

s = S(560, 'Thermal overload relay working flowchart: heater, bimetal strip, inverse time trip, contactor drop out')
s.head('Thermal Overload Relay Working Flowchart', A2)
s.box(180, 54, 440, 54, ['1. Motor current flows through the heater'], L, A2, size=17)
s.ar(400, 108, 400, 128)
s.box(180, 130, 440, 54, ['2. Heat warms the bimetallic strip'], L, A2, size=17)
s.ar(400, 184, 400, 206)
s.dia(400, 256, 400, 96, ['Current above setting', 'for long enough?'], '#fff7e6', A2, 17)
s.pl([(600, 256), (700, 256), (700, 316)], INK); lab(s, 650, 246, 'No', RED, 'middle', 17, 'bold')
s.box(610, 318, 180, 108, ['Start surge', '6 to 10 × FLC', 'is brief, strip', 'cools, no trip'], '#ffffff', A2, size=17)
s.ar(400, 304, 400, 330); lab(s, 412, 326, 'Yes', GREEN, 'start', 17, 'bold')
s.box(180, 332, 420, 54, ['3. Strip bends and moves the trip lever'], L, A2, size=17)
s.ar(390, 386, 390, 406)
s.box(180, 408, 420, 54, ['4. NC contact 95 to 96 opens'], L, A2, size=17)
s.ar(390, 462, 390, 482)
s.box(180, 484, 420, 54, ['5. Contactor drops out, motor stops'], A, A2, '#ffffff', 17)
fig(slug, 'thermal-overload-relay-bimetal-working-flowchart',
    'How a bimetallic thermal overload relay works, flowchart from heater to contactor trip',
    'Diagram by Instrumentation Blog of the inverse time trip sequence: motor current heats the bimetal strip, a sustained overload bends it, 95 to 96 opens and the contactor drops out.',
    'How a Bimetallic Thermal Overload Relay Works', s.svg())

s = S(560, 'Thermal overload relay trip class chart 10A, 10, 20, 30 at 7.2 times set current and star delta setting')
s.head('Thermal Overload Relay Trip Class and Setting Chart', A2)
table(s, 25, 54, [(150, 'Trip class'), (260, 'Max trip time at 7.2 ×'), (340, 'Typical use')],
      [['Class 10A', '2 to 10 s', 'Fast starting motors'], ['Class 10', '4 to 10 s', 'Standard motors'],
       ['Class 20', '6 to 20 s', 'Longer starting times'], ['Class 30', '9 to 30 s', 'High inertia loads']], A, A2, L, 46)
lab(s, 400, 312, 'Time at 7.2 × set current, IEC 60947 4 1', A2, 'middle', 17, 'bold')
card(s, 25, 330, 365, ['100 to 115 % of motor FLA', '*Line current sensing: FLA', '*Delta loop sensing: FLA ÷ √3'], A2, L, 18, 32, 'Relay setting')
card(s, 410, 330, 365, ['Motor FLA 30 A', '30 ÷ 1.732 = 17.3 A', '*Delta loop setting 17.3 A'], A2, L, 18, 32, 'Star delta example')
s.box(25, 488, 750, 52, ['Overload only: a fuse, MCB or MCCB clears short circuits'], A, A2, '#ffffff', 18)
fig(slug, 'thermal-overload-relay-trip-class-setting-infographic',
    'Thermal overload relay trip class chart with trip times and star delta current setting',
    'Diagram by Instrumentation Blog of trip classes 10A, 10, 20 and 30 at 7.2 times set current, and the FLA divided by root three setting inside a delta loop.',
    'Trip Class Explained', s.svg())

# ================= 4. OT vs IT security =================
slug = 'ot-vs-it-security-differences'
A, A2, L = '#4338ca', '#312e81', '#eef2ff'
ITF = '#dbeafe'

s = S(570, 'OT vs IT security zones on the Purdue model with enterprise IT, industrial DMZ and OT levels 0 to 3')
s.head('OT vs IT Security Zones on the Purdue Model', A2)
bands = [(60, ['Level 4 and 5: Enterprise IT', 'ERP, email, business servers'], ITF),
         (152, ['Level 3.5: Industrial DMZ', 'jump host, outbound data flows'], '#fef3c7'),
         (244, ['Level 3: Site operations', 'historian, MES, engineering station'], L),
         (312, ['Level 2: Supervisory control', 'HMI, SCADA, DCS operator stations'], L),
         (380, ['Level 1: Basic control', 'PLC, DCS controllers, SIS'], L),
         (448, ['Level 0: Process', 'field devices, sensors, valves'], L)]
for y, t, f in bands: s.box(160, y, 450, 62, t, f, A2, size=17)
for y in (128, 220):
    rect(s, 160, y, 450, 20, '#fecaca', RED, 2, 3)
    lab(s, 622, y + 16, 'Firewall', RED, 'start', 17, 'bold')
s.ln(140, 60, 140, 122, BLUE, 3); lab(s, 100, 98, 'IT', BLUE, 'middle', 22, 'bold')
s.ln(140, 244, 140, 510, A, 3); lab(s, 100, 384, 'OT', A, 'middle', 22, 'bold')
lab(s, 75, 176, 'IT and OT', RED, 'middle', 17, 'bold'); lab(s, 75, 200, 'boundary', RED, 'middle', 17, 'bold')
s.box(620, 62, 165, 60, ['ISO 27001', 'NIST CSF'], ITF, A2, size=17)
s.box(620, 330, 165, 60, ['IEC 62443', 'NIST SP 800 82'], L, A2, size=17)
s.box(40, 522, 720, 40, ['Data flows outward through the DMZ, never straight down to a PLC'], A, A2, '#ffffff', 17)
fig(slug, 'ot-vs-it-security-purdue-model-dmz-diagram',
    'OT vs IT security Purdue model diagram with industrial DMZ, firewalls and levels 0 to 5',
    'Diagram by Instrumentation Blog of the Purdue levels with the IT and OT boundary between Levels 3 and 4, an industrial DMZ and the standards used on each side.',
    'IT OT Convergence Risks', s.svg())

s = S(600, 'OT patch management flowchart: inventory, vendor approval, risk, offline test, backup, schedule and verify')
s.head('OT Patch Management Flowchart', A2)
s.box(200, 52, 400, 46, ['1. Inventory hosts and firmware'], L, A2, size=17)
s.ar(400, 98, 400, 114)
s.dia(400, 160, 380, 90, ['2. Vendor approved', 'for your release?'], '#fff7e6', A2, 17)
s.pl([(590, 160), (702, 160), (702, 212)], INK); lab(s, 646, 150, 'No', RED, 'middle', 17, 'bold')
s.box(615, 214, 175, 128, ['Compensating', 'controls:', 'tighter firewall,', 'USB off,', 'allowlisting'], '#ffffff', A2, size=17)
s.ar(400, 205, 400, 226); lab(s, 412, 222, 'Yes', GREEN, 'start', 17, 'bold')
steps = [(228, 46, ['3. Assess risk and exposure']), (294, 46, ['4. Test offline on spare or simulator']),
         (360, 46, ['5. Back up images and controllers']), (426, 64, ['6. Schedule: redundant node one', 'at a time or planned shutdown']),
         (510, 64, ['7. Verify loops, alarms, historian,', 'then update the asset register'])]
for i, (y, h, t) in enumerate(steps):
    last = i == len(steps) - 1
    s.box(200, y, 400, h, t, A if last else L, A2, '#ffffff' if last else A2, 17)
    if not last: s.ar(400, y + h, 400, steps[i + 1][0] - 2)
fig(slug, 'ot-vs-it-security-ot-patch-management-flowchart',
    'OT patch management flowchart with vendor approval, offline test and compensating controls',
    'Diagram by Instrumentation Blog of the seven step OT patching sequence, with compensating controls when the control system vendor has not approved a patch.',
    'Why OT Patching Is Slower Than IT Patching', s.svg())

s = S(540, 'OT vs IT security priorities: CIA order for IT, AIC order with safety for OT, lifetime and downtime cost')
s.head('OT vs IT Security Priorities and Downtime Cost', A2)
s.box(25, 54, 360, 44, ['IT security: CIA order'], BLUE, BLUE, '#ffffff', 18)
s.box(415, 54, 360, 44, ['OT security: AIC order'], A, A2, '#ffffff', 18)
for i, t in enumerate(['1. Confidentiality', '2. Integrity', '3. Availability']):
    s.box(25, 156 + i * 48, 360, 40, [t], ITF, A2, size=18)
s.box(415, 108, 360, 40, ['Safety above all'], '#fecaca', RED, RED, 18)
for i, t in enumerate(['1. Availability', '2. Integrity', '3. Confidentiality']):
    s.box(415, 156 + i * 48, 360, 40, [t], L, A2, size=18)
lab(s, 205, 330, 'Life 3 to 5 years', A2, 'middle', 17, 'bold')
lab(s, 205, 356, 'Monthly automatic patching', INK, 'middle', 17)
lab(s, 595, 330, 'Life 10 to 15 years or more', A2, 'middle', 17, 'bold')
lab(s, 595, 356, 'Vendor approved patch in shutdown', INK, 'middle', 17)
s.box(25, 380, 750, 140, ['Downtime = (100 minus A) ÷ 100 × 8760 h', '99.9 %: 0.1 ÷ 100 × 8760 = 8.76 h (525.6 min)', 'At Rs 5 lakh per hour: 8.76 × 5 = Rs 43.80 lakh a year', '99.99 %: about 53 min of downtime a year'], L, A2, size=18)
fig(slug, 'ot-vs-it-security-cia-aic-downtime-infographic',
    'OT vs IT security priorities: CIA vs AIC order, asset life and downtime cost example',
    'Diagram by Instrumentation Blog of CIA order in IT and AIC order with safety first in OT, plus the 99.9 percent availability example of 8.76 hours and 43.80 lakh rupees.',
    'CIA vs AIC Triad in OT and IT', s.svg())

# ================= 5. Triconex PLC =================
slug = 'what-are-the-features-of-triconex-plc'
A, A2, L = '#15803d', '#14532d', '#f0fdf4'

s = S(570, 'Triconex PLC triple modular redundancy: three input legs, three main processors and a 2oo3 output voter')
s.head('Triconex PLC Triple Modular Redundancy Architecture', A2)
s.box(20, 230, 120, 70, ['Field', 'sensor'], '#ffffff', A2, size=17)
s.ln(140, 265, 158, 265, INK); s.ln(158, 135, 158, 415, INK)
for i, c in enumerate('ABC'):
    y = 100 + i * 140
    s.ar(158, y + 35, 178, y + 35)
    s.box(180, y, 130, 70, ['Input', f'leg {c}'], L, A2, size=17)
    s.ar(310, y + 35, 348, y + 35)
    s.box(350, y, 140, 70, ['Main', f'Processor {c}'], A if i == 1 else L, A2, '#ffffff' if i == 1 else A2, 17)
    s.ar(490, y + 35, 548, 220 + i * 45)
s.box(550, 190, 110, 150, ['2oo3', 'output', 'voter'], '#fef3c7', A2, size=18)
s.ar(660, 265, 684, 265)
s.box(686, 225, 98, 80, ['Shutdown', 'valve'], '#ffffff', A2, size=17)
lab(s, 400, 490, 'Two of three must agree: a failed processor is outvoted', A2, 'middle', 18, 'bold')
lab(s, 400, 518, 'and isolated while the plant stays protected', A2, 'middle', 18, 'bold')
lab(s, 400, 550, 'Hot swap modules, continuous self diagnostics, 99.999 % uptime', INK, 'middle', 17)
fig(slug, 'triconex-plc-tmr-architecture-diagram',
    'Triconex PLC TMR architecture diagram with three main processors and 2oo3 output voting',
    'Diagram by Instrumentation Blog of triple modular redundancy: three input legs and three main processors run the same logic and a 2oo3 voter drives the shutdown valve.',
    'How Triconex Differs from Conventional PLCs', s.svg())

s = S(570, 'Triconex PLC shutdown voting flowchart for a gas compressor pressure rise on an offshore rig')
s.head('Triconex PLC Shutdown Voting Flowchart', A2)
s.box(200, 54, 400, 56, ['1. Gas compressor: pressure rise'], L, A2, size=17)
s.ar(400, 110, 400, 130)
s.box(200, 132, 400, 56, ['2. Three processors read the input'], L, A2, size=17)
s.ar(400, 188, 400, 210)
s.dia(400, 262, 380, 100, ['At least 2 of 3', 'vote to trip?'], '#fff7e6', A2, 17)
s.pl([(590, 262), (690, 262), (690, 328)], INK); lab(s, 640, 252, 'No', RED, 'middle', 17, 'bold')
s.box(598, 330, 184, 108, ['Single vote', 'outvoted, fault', 'flagged, plant', 'stays protected'], '#ffffff', A2, size=17)
s.ar(400, 312, 400, 334); lab(s, 412, 330, 'Yes', GREEN, 'start', 17, 'bold')
s.box(200, 336, 380, 52, ['3. Initiate shutdown'], L, A2, size=17)
s.ar(390, 388, 390, 408)
s.box(200, 410, 380, 64, ['4. Valves close and isolate', 'the section'], L, A2, size=17)
s.ar(390, 474, 390, 494)
s.box(200, 496, 380, 52, ['5. Escalation prevented'], A, A2, '#ffffff', 18)
fig(slug, 'triconex-plc-2oo3-shutdown-voting-flowchart',
    'Triconex PLC 2 out of 3 voting flowchart for an emergency shutdown on a gas compressor',
    'Diagram by Instrumentation Blog of the offshore case study: a pressure rise is read by three processors and two matching votes close the valves to isolate the section.',
    'Case Study Comparisons', s.svg())

s = S(510, 'Triconex PLC vs conventional PLC comparison table: architecture, purpose, SIL, availability, programming, cost')
s.head('Triconex PLC vs Conventional PLC Comparison', A2)
table(s, 25, 54, [(190, 'Feature'), (280, 'Triconex PLC'), (280, 'Conventional PLC')],
      [['Architecture', 'TMR, 3 processors vote', 'One CPU or a backup CPU'],
       ['Purpose', 'ESD, fire and gas, BMS', 'Process control'],
       ['SIL rating', 'Up to SIL 3, IEC 61508', 'SIL 1 or 2, if certified'],
       ['Availability', '99.999 %, under 6 min a year', 'High, lower than TMR'],
       ['Fault handling', 'Isolate fault, keep running', 'Switch to backup'],
       ['Programming', 'TriStation 1131', 'TIA Portal, Studio 5000'],
       ['Cost', 'Higher', 'Lower']], A, A2, L, 50)
lab(s, 400, 486, 'Five nines: 0.001 % of 525,600 min ≈ 5.3 min a year', A2, 'middle', 18, 'bold')
fig(slug, 'triconex-plc-vs-conventional-plc-comparison-infographic',
    'Triconex PLC vs conventional PLC comparison of TMR, SIL rating, availability and cost',
    'Diagram by Instrumentation Blog comparing a Triconex safety PLC with a conventional PLC on architecture, purpose, SIL rating, availability, programming tool and cost.',
    'Choosing the Right Tool for the Right Job', s.svg())

# ================= 6. Scotch yoke vs rack and pinion =================
slug = 'scotch-yoke-vs-rack-and-pinion-actuator'
A, A2, L = '#1d4ed8', '#1e3a8a', '#eff6ff'

s = S(520, 'Scotch yoke vs rack and pinion actuator mechanism: pistons, racks and pinion versus piston rod, slider and yoke')
s.head('Scotch Yoke vs Rack and Pinion Actuator Mechanism', A2)
# rack and pinion
rect(s, 30, 110, 350, 240, '#f8fafc', GREY, 2.5, 10)
rect(s, 44, 124, 30, 212, '#93c5fd', A2, 2, 3); rect(s, 336, 124, 30, 212, '#93c5fd', A2, 2, 3)
rect(s, 74, 168, 160, 20, '#bfdbfe', A2, 2, 2)
rect(s, 176, 272, 160, 20, '#bfdbfe', A2, 2, 2)
for x in range(170, 230, 12): poly(s, [(x, 188), (x + 6, 196), (x + 12, 188)], A2, A2, 1)
for x in range(180, 240, 12): poly(s, [(x, 272), (x + 6, 264), (x + 12, 272)], A2, A2, 1)
circ(s, 205, 230, 34, L, A2, 2.5)
lab(s, 205, 236, 'Pinion', A2, 'middle', 17, 'bold')
lab(s, 120, 160, 'Rack', A2, 'middle', 17, 'bold'); lab(s, 290, 314, 'Rack', A2, 'middle', 17, 'bold')
s.ar(40, 380, 16, 380, A2); s.ar(370, 380, 394, 380, A2)
lab(s, 205, 386, 'Air pushes both pistons outward', INK, 'middle', 17)
lab(s, 205, 430, 'Rack and pinion', A2, 'middle', 19, 'bold')
lab(s, 205, 458, 'Constant moment arm', INK, 'middle', 17)
lab(s, 205, 484, 'Flat torque curve', INK, 'middle', 17)
# scotch yoke
rect(s, 420, 180, 140, 80, '#f8fafc', GREY, 2.5, 6)
rect(s, 530, 186, 14, 68, '#93c5fd', A2, 2, 2)
lab(s, 482, 226, 'Cylinder', INK, 'middle', 17)
s.ln(544, 220, 690, 220, INK, 6)
px, py = 690, 300
s.raw(f'<rect x="{px - 10}" y="140" width="20" height="{py - 140}" rx="8" fill="#bfdbfe" stroke="{A2}" stroke-width="2.5"/>')
s.raw(f'<line x1="{px}" y1="{py}" x2="{px - 113}" y2="{py - 113}" stroke="{GREY}" stroke-width="3" stroke-dasharray="7 5"/>')
rect(s, px - 13, 208, 26, 24, A, A2, 2, 3)
circ(s, px, py, 14, L, A2, 2.5)
lab(s, 712, 216, 'Slider', A2, 'start', 17, 'bold')
lab(s, 712, 172, 'Yoke', A2, 'start', 17, 'bold')
lab(s, 690, 338, 'Output shaft', A2, 'middle', 17, 'bold')
lab(s, 560, 292, 'Yoke at end', GREY, 'middle', 17)
lab(s, 600, 430, 'Scotch yoke', A2, 'middle', 19, 'bold')
lab(s, 600, 458, 'Moment arm changes with angle', INK, 'middle', 17)
lab(s, 600, 484, 'U shaped torque curve', INK, 'middle', 17)
s.ln(400, 70, 400, 500, '#cbd5e1', 2)
fig(slug, 'scotch-yoke-vs-rack-and-pinion-mechanism-diagram',
    'Scotch yoke vs rack and pinion actuator diagram showing pistons, racks, pinion, slider and yoke',
    'Diagram by Instrumentation Blog of the two quarter turn mechanisms: two pistons with racks turning a pinion, and a piston rod with a slider driving a slotted yoke.',
    'Scotch Yoke vs Rack and Pinion Pneumatic Actuator: Introduction', s.svg())

s = S(560, 'Scotch yoke vs rack and pinion selection flowchart with duty, breakaway torque, 1000 Nm and safety factor')
s.head('Scotch Yoke vs Rack and Pinion Selection Flowchart', A2)
s.box(180, 52, 440, 60, ['1. Get the valve torque curve', 'at your supply pressure'], L, A2, size=17)
s.ar(400, 112, 400, 124)
s.dia(400, 170, 400, 92, ['Modulating, or more', 'than 10 cycles/min?'], '#fff7e6', A2, 17)
s.pl([(600, 170), (690, 170), (690, 232)], INK); lab(s, 645, 160, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(600, 234, 180, 84, ['Rack and', 'pinion', 'flat torque'], L, A2, size=17)
s.ar(400, 216, 400, 240); lab(s, 412, 236, 'No', RED, 'start', 17, 'bold')
s.dia(400, 290, 400, 96, ['Breakaway heavy valve', 'or above 1000 Nm?'], '#fff7e6', A2, 17)
s.pl([(200, 290), (105, 290), (105, 358)], INK); lab(s, 152, 280, 'No', RED, 'middle', 17, 'bold')
s.box(20, 360, 170, 70, ['Rack and', 'pinion'], L, A2, size=17)
s.ar(400, 338, 400, 358); lab(s, 412, 354, 'Yes', GREEN, 'start', 17, 'bold')
s.box(200, 360, 400, 70, ['Scotch yoke', 'symmetric for ball, canted for butterfly'], A, A2, '#ffffff', 17)
s.ar(400, 430, 400, 450)
s.pl([(105, 430), (105, 490), (198, 490)], INK)
s.pl([(690, 318), (690, 490), (602, 490)], INK)
s.box(200, 452, 400, 80, ['2. Apply a safety factor', '1.25 × clean, 2.00 × or more ESD', 'then overlay both torque curves'], '#ffffff', A2, size=17)
fig(slug, 'scotch-yoke-vs-rack-and-pinion-selection-flowchart',
    'Flowchart to choose a scotch yoke or rack and pinion actuator by duty and breakaway torque',
    'Diagram by Instrumentation Blog of actuator selection: rack and pinion for modulating or frequent cycling, scotch yoke for high breakaway torque or above 1000 Nm.',
    'Sizing With a Safety Factor', s.svg())

s = S(540, 'Scotch yoke vs rack and pinion torque curve over the 0 to 90 degree stroke, flat versus U shaped')
s.head('Scotch Yoke vs Rack and Pinion Torque Curve', A2)
x0, xw, yb, ky = 110, 580, 390, 200
s.ln(x0, yb, x0 + xw, yb, INK, 2); s.ln(x0, yb, x0, 90, INK, 2)
lab(s, x0, 78, 'Relative torque', INK, 'start', 17, 'bold')
for d in range(0, 91, 15):
    x = x0 + d / 90 * xw
    s.ln(x, yb, x, yb + 8, INK, 2); lab(s, x, yb + 28, str(d), INK, 'middle', 17)
lab(s, x0 + xw / 2, yb + 54, 'Stroke angle, degrees', INK, 'middle', 17)
s.ln(x0, yb - 1.0 * ky, x0 + xw, yb - 1.0 * ky, BLUE, 4)
pts = []
for d in range(0, 91, 3):
    th = math.radians(d - 45)
    pts.append((round(x0 + d / 90 * xw, 1), round(yb - 0.85 / math.cos(th) * ky, 1)))
s.pl(pts, '#ea580c', 4, False)
lab(s, 190, 140, 'Breakaway +20 %', '#ea580c', 'middle', 17, 'bold')
lab(s, 610, 140, 'Final seating', '#ea580c', 'middle', 17, 'bold')
lab(s, 400, 250, 'Mid stroke dip', '#ea580c', 'middle', 17, 'bold')
s.ln(110, 462, 150, 462, BLUE, 4); lab(s, 160, 468, 'Rack and pinion, constant', INK, 'start', 17)
s.ln(110, 496, 150, 496, '#ea580c', 4); lab(s, 160, 502, 'Scotch yoke, U shaped', INK, 'start', 17)
s.box(430, 448, 350, 70, ['Torque(θ) = P × A × R × eff ÷ cos θ', 'θ measured from mid stroke'], L, A2, size=17, bold_first=False)
fig(slug, 'scotch-yoke-vs-rack-and-pinion-torque-curve-chart',
    'Scotch yoke vs rack and pinion torque curve chart, flat line versus U shaped curve',
    'Diagram by Instrumentation Blog of torque across the 90 degree stroke: rack and pinion stays flat while the scotch yoke peaks at breakaway and seating and dips mid stroke.',
    'Torque Curve Comparison', s.svg())

# ================= 7. HART loop voltage budget =================
slug = 'hart-loop-voltage-budget-calculator'
A, A2, L = '#7e22ce', '#581c87', '#faf5ff'

s = S(530, 'HART loop voltage budget diagram: 24 V supply, 250 ohm input card, 200 m 18 AWG cable and transmitter')
s.head('HART Loop Voltage Budget Diagram, 24 V Loop', A2)
s.box(40, 200, 120, 110, ['24 VDC', 'supply'], L, A2, size=18)
s.pl([(160, 225), (200, 225), (200, 120), (260, 120)], INK, 2.5, False)
s.box(260, 80, 180, 80, ['Input card', '250 Ω'], L, A2, size=18)
s.ln(440, 120, 530, 120, INK); rect(s, 530, 110, 70, 20, '#ffffff', A2, 2, 3); s.pl([(600, 120), (690, 120), (690, 200)], INK, 2.5, False)
lab(s, 565, 100, 'Cable 200 m, 18 AWG', A2, 'middle', 17, 'bold')
s.box(620, 200, 150, 110, ['Transmitter', 'V min 12 V'], A, A2, '#ffffff', 18)
s.pl([(690, 310), (690, 400), (100, 400), (100, 310)], INK, 2.5, False)
lab(s, 350, 188, 'I × R = 0.020 × 250 = 5.00 V', A2, 'middle', 17)
lab(s, 565, 156, 'both conductors 8.52 Ω', A2, 'middle', 17)
lab(s, 565, 180, '0.020 × 8.52 = 0.17 V', A2, 'middle', 17)
s.box(240, 236, 330, 100, ['V device = 24 minus 5.17', '= 18.83 V', 'margin 18.83 minus 12 = 6.83 V'], '#ecfdf5', GREEN, A2, 17)
lab(s, 400, 386, '20 mA loop current', INK, 'middle', 17)
lab(s, 400, 440, 'HART FSK: 1200 Hz = 1, 2200 Hz = 0, needs at least 250 Ω', A2, 'middle', 17, 'bold')
lab(s, 400, 470, 'V device = V supply minus (I × R total) minus V barrier', INK, 'middle', 17)
lab(s, 400, 500, 'Max cable at zero margin 8216 m, practical 6573 m', INK, 'middle', 17)
fig(slug, 'hart-loop-voltage-budget-calculator-loop-diagram',
    'HART loop voltage budget diagram with 24 V supply, 250 ohm card, cable and transmitter',
    'Diagram by Instrumentation Blog of the standard HART loop example: 5.17 V dropped across the 250 ohm card and 200 m cable leaves 18.83 V and a 6.83 V margin.',
    'The HART Loop Voltage Budget Equation', s.svg())

s = S(570, 'HART communication troubleshooting flowchart: receiver resistance, transmitter terminal voltage and hot weather')
s.head('HART Communication Troubleshooting Flowchart', A2)
s.box(170, 52, 460, 60, ['HART fails, but the 4 to 20 mA', 'reading looks correct'], L, A2, size=17)
s.ar(400, 112, 400, 124)
s.dia(400, 170, 420, 90, ['Receiver resistance', 'below 230 Ω?'], '#fff7e6', A2, 17)
s.pl([(610, 170), (692, 170), (692, 226)], INK); lab(s, 650, 160, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(600, 228, 185, 104, ['Add 250 Ω', 'series resistor,', 'enable HART', 'mode on card'], '#ffffff', A2, size=17)
s.ar(400, 215, 400, 238); lab(s, 412, 234, 'No', RED, 'start', 17, 'bold')
s.dia(400, 288, 420, 96, ['V at transmitter at 20 mA', 'above V min + 2 V?'], '#fff7e6', A2, 17)
s.pl([(190, 288), (110, 288), (110, 350)], INK); lab(s, 150, 278, 'No', RED, 'middle', 17, 'bold')
s.box(15, 352, 260, 120, ['Raise the margin', 'shorter cable, larger', 'conductor, higher supply,', 'isolator not Zener'], '#ffffff', A2, size=17)
s.ar(400, 336, 400, 356); lab(s, 412, 352, 'Yes', GREEN, 'start', 17, 'bold')
s.box(300, 358, 300, 96, ['Check hot weather', 'cable R rises 0.393 %/°C,', 'use a 1.2 factor'], '#ffffff', A2, size=17)
s.ar(450, 454, 450, 496)
s.pl([(145, 472), (145, 524), (198, 524)], INK)
s.box(200, 498, 400, 54, ['Recheck: margin above 2 V = PASS'], A, A2, '#ffffff', 17)
fig(slug, 'hart-loop-voltage-budget-calculator-troubleshooting-flowchart',
    'HART communication troubleshooting flowchart for low receiver resistance and low loop voltage',
    'Diagram by Instrumentation Blog of HART troubleshooting: add a 250 ohm resistor below 230 ohms, then raise the voltage margin above 2 V at the transmitter terminals.',
    'HART Communication Troubleshooting: When the Loop Looks Fine but HART Fails', s.svg())

s = S(550, 'HART loop voltage budget worked examples: standard loop margin 6.83 V pass, Zener barrier loop minus 4.67 V fail')
s.head('HART Loop Voltage Budget Calculator Worked Examples', A2)
x0, k = 150, 25
def seg(x, y, w, h, fill, t, tc='#ffffff'):
    rect(s, x, y, w, h, fill, A2, 2, 2)
    if t: lab(s, x + w / 2, y + h / 2 + 6, t, tc, 'middle', 17, 'bold')
y1 = 90
seg(x0, y1, 5.17 * k, 50, '#a855f7', '5.17 V')
seg(x0 + 5.17 * k, y1, 12 * k, 50, '#d8b4fe', 'V min 12 V', A2)
seg(x0 + 17.17 * k, y1, 6.83 * k, 50, GREEN, 'Margin 6.83')
lab(s, 140, y1 + 31, 'Example 1', A2, 'end', 17, 'bold')
lab(s, 450, 166, 'Standard loop: margin 6.83 V, PASS', GREEN, 'middle', 17, 'bold')
y2 = 214
seg(x0, y2, 11.17 * k, 50, '#a855f7', 'R drop 11.17 V')
seg(x0 + 11.17 * k, y2, 5.5 * k, 50, '#f59e0b', '5.5 V', A2)
seg(x0 + 16.67 * k, y2, 7.33 * k, 50, '#fecaca', 'Device 7.33 V', RED)
rect(s, x0 + 12 * k, y2 - 8, 12 * k, 66, 'none', RED, 2.5, 4, '7 5')
lab(s, x0 + 18 * k, y2 - 14, 'V min 12 V needed', RED, 'middle', 17, 'bold')
lab(s, 140, y2 + 31, 'Example 2', A2, 'end', 17, 'bold')
lab(s, 450, 300, 'Zener IS loop: margin minus 4.67 V, FAIL', RED, 'middle', 17, 'bold')
card(s, 25, 318, 365, ['R total 8.52 + 250 = 258.52 Ω', 'Drop 0.020 × 258.52 = 5.17 V', '*V device 24 minus 5.17 = 18.83 V'], A2, L, 18, 32, 'Example 1, no barrier')
card(s, 410, 318, 365, ['R total 558.52 Ω, incl. 300 Ω', 'Drop 11.17 V plus barrier 5.5 V', '*V device 7.33 V, below 12 V'], A2, L, 18, 32, 'Example 2, Zener barrier')
s.box(25, 472, 750, 64, ['Margin = V device minus V min', 'below 0 V FAIL, 0 to 2 V marginal, above 2 V PASS'], '#ffffff', A2, size=17)
fig(slug, 'hart-loop-voltage-budget-calculator-worked-example-infographic',
    'HART loop voltage budget calculator worked examples: 6.83 V margin pass and Zener barrier fail',
    'Diagram by Instrumentation Blog of both worked examples on a 24 V loop: 18.83 V at the device passes, while a Zener barrier leaves only 7.33 V and fails.',
    'Worked Examples: Full Step-by-Step Calculations', s.svg())

# ================= 8. SCADA trending =================
slug = 'scada-trending-real-time-historical'
A, A2, L = '#0e7490', '#164e63', '#ecfeff'

s = S(520, 'SCADA trending data path from transmitter and RTU to live buffer real time trend and historian historical trend')
s.head('SCADA Trending Data Path: Real Time vs Historical', A2)
s.box(20, 230, 125, 70, ['Transmitter', '0 to 10 bar'], '#ffffff', A2, size=17)
s.ar(145, 265, 168, 265)
s.box(170, 230, 130, 70, ['PLC or', 'RTU'], L, A2, size=17)
lab(s, 235, 330, 'report by', INK, 'middle', 17); lab(s, 235, 354, 'exception', INK, 'middle', 17)
s.ar(300, 265, 328, 265)
s.box(330, 230, 150, 70, ['SCADA', 'server'], A, A2, '#ffffff', 18)
s.pl([(480, 265), (500, 265), (500, 125), (518, 125)], INK)
s.pl([(500, 265), (500, 355), (518, 355)], INK)
s.box(520, 90, 120, 70, ['Live', 'buffer'], L, A2, size=17)
s.ar(640, 125, 663, 125)
s.box(665, 90, 120, 70, ['Real time', 'trend'], '#ffffff', A2, size=17)
lab(s, 650, 76, 'every poll, minutes to hours', A2, 'middle', 17)
s.box(520, 320, 120, 70, ['Historian', 'archive'], L, A2, size=17)
s.ar(640, 355, 663, 355)
s.box(665, 320, 120, 70, ['Historical', 'trend'], '#ffffff', A2, size=17)
lab(s, 652, 420, 'after sample rate and deadband,', A2, 'middle', 17)
lab(s, 652, 444, 'hours to years', A2, 'middle', 17)
s.pl([(725, 162), (725, 318)], GREY, 2.5, True, '6 4')
lab(s, 715, 232, 'drag back', GREY, 'end', 17); lab(s, 715, 256, 'into history', GREY, 'end', 17)
s.box(25, 466, 750, 46, ['Deadband 0.5 % of 0 to 10 bar = 0.05 bar: smaller changes are not stored'], L, A2, size=17)
fig(slug, 'scada-trending-real-time-historical-data-path-diagram',
    'SCADA trending diagram of real time trend from live buffer and historical trend from historian',
    'Diagram by Instrumentation Blog of the SCADA data path: live polls feed the real time trend buffer while the historian stores values after sample rate and deadband.',
    'Real Time Versus Historical Trends', s.svg())

s = S(570, 'SCADA trending troubleshooting flowchart: communication gaps, sticking valve, poor tuning and failing transmitter')
s.head('SCADA Trending Troubleshooting Flowchart', A2)
s.box(200, 52, 400, 60, ['1. Confirm server and controller', 'clocks agree'], L, A2, size=17)
s.ar(400, 112, 400, 130)
s.box(200, 132, 400, 60, ['2. Trend related pens together', 'on fixed scales'], L, A2, size=17)
s.ar(400, 192, 400, 202)
s.dia(400, 250, 360, 96, ['Gaps on all tags', 'from one RTU?'], '#fff7e6', A2, 17)
s.ar(580, 250, 614, 250); lab(s, 597, 240, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(616, 206, 170, 88, ['Communication', 'fault, not the', 'process'], '#ffffff', A2, size=17)
s.ln(400, 298, 400, 330, INK); lab(s, 412, 320, 'No', RED, 'start', 17, 'bold')
s.ln(130, 330, 670, 330, INK)
for x in (130, 400, 670): s.ar(x, 330, x, 352)
s.box(20, 354, 220, 120, ['Sticking valve', 'output ramps,', 'flow flat, then', 'a step jump'], L, A2, size=17)
s.box(290, 354, 220, 120, ['Poor tuning', 'PV and output', 'oscillate at a', 'regular period'], L, A2, size=17)
s.box(560, 354, 220, 120, ['Failing', 'transmitter', 'frozen, noisy or', 'drifts from twin'], L, A2, size=17)
for x in (130, 400, 670): s.ln(x, 474, x, 488, INK)
s.ln(130, 488, 670, 488, INK); s.ar(400, 488, 400, 500)
s.box(150, 502, 500, 54, ['Fix the cause, then compare the trend again'], A, A2, '#ffffff', 17)
fig(slug, 'scada-trending-troubleshooting-flowchart',
    'SCADA trending troubleshooting flowchart for sticking valves, poor tuning and communication gaps',
    'Diagram by Instrumentation Blog of plant troubleshooting with trends: check clocks, look for gaps from one RTU, then read the valve, tuning or transmitter pattern.',
    'Troubleshooting a Plant With SCADA Trending', s.svg())

s = S(550, 'SCADA trending samples per pixel examples: 1 hour view 4.50 per pixel and 8 hour shift 36 per pixel at 800 pixels')
s.head('SCADA Trending Samples per Pixel Formula Examples', A2)
s.box(25, 52, 750, 72, ['Samples in view = span (s) ÷ sample interval (s)', 'Samples per pixel = samples in view ÷ trend width'], L, A2, size=18)
card(s, 25, 140, 365, ['3600 s ÷ 1 s = 3600 samples', '3600 ÷ 800 px', '*4.50 samples per pixel'], A2, L, 18, 32, '1 hour view')
card(s, 410, 140, 365, ['28800 s ÷ 1 s = 28800 samples', '28800 ÷ 800 px', '*36 samples per pixel'], A2, L, 18, 32, '8 hour shift view')
x0, k = 200, 15
for i, (n, v) in enumerate((('1 hour', 4.5), ('8 hour shift', 36))):
    y = 304 + i * 50
    rect(s, x0, y, v * k, 36, A if i else '#67e8f9', A2, 2, 3)
    lab(s, x0 - 10, y + 24, n, A2, 'end', 17, 'bold')
    if i: lab(s, x0 + v * k - 10, y + 24, '36 per pixel', '#ffffff', 'end', 17, 'bold')
    else: lab(s, x0 + v * k + 10, y + 24, '4.50 per pixel', A2, 'start', 17, 'bold')
s.box(25, 420, 750, 110, ['Use min and max reduction so spikes survive', '2000 tags at 1 s = 172.8 million values per day', 'One sample per pixel can hide a short spike'], '#ffffff', A2, size=18)
fig(slug, 'scada-trending-samples-per-pixel-infographic',
    'SCADA trending samples per pixel formula with 1 hour and 8 hour shift examples',
    'Diagram by Instrumentation Blog of the samples per pixel formula: a 1 hour view at 1 s gives 4.50 per pixel and an 8 hour shift gives 36 on 800 pixels.',
    'Samples per Pixel Formula', s.svg())

# ================= 9. Bypass level indicator =================
slug = 'how-bypass-level-indicators-work'
A, A2, L = '#be123c', '#881337', '#fff1f2'
LIQ = '#bfdbfe'

s = S(570, 'Bypass level indicator working diagram: tank, bypass chamber, float with magnet, roller display, transmitter and switch')
s.head('Bypass Level Indicator Working Diagram', A2)
rect(s, 60, 80, 250, 420, '#f3f4f6', GREY, 2.5, 10)
rect(s, 62, 260, 246, 238, LIQ, LIQ, 0, 0)
lab(s, 185, 120, 'Tank', A2, 'middle', 18, 'bold'); lab(s, 185, 390, 'Liquid', '#1e3a8a', 'middle', 18, 'bold')
for y in (130, 450):
    s.ln(310, y, 420, y, '#94a3b8', 12)
    hvalve(s, 365, y, A2)
rect(s, 420, 100, 50, 380, '#e5e7eb', GREY, 2.5, 6)
rect(s, 422, 260, 46, 218, LIQ, LIQ, 0, 0)
s.ln(310, 260, 420, 260, BLUE, 2, '6 4')
lab(s, 365, 250, 'Same level', BLUE, 'middle', 17, 'bold')
rect(s, 426, 236, 38, 48, A, A2, 2, 8)
lab(s, 365, 300, 'Float,', A2, 'middle', 17, 'bold'); lab(s, 365, 324, 'magnet', A2, 'middle', 17, 'bold')
s.ar(392, 300, 424, 272, A2, 2)
for y in range(100, 480, 20):
    rect(s, 482, y, 26, 20, '#ffffff' if y < 260 else '#ef4444', A2, 1.5, 2)
lab(s, 524, 300, 'Roller display', A2, 'start', 17, 'bold')
lab(s, 524, 326, 'red below level,', INK, 'start', 17)
lab(s, 524, 350, 'white above', INK, 'start', 17)
s.ln(510, 145, 600, 145, A2, 2, '6 4')
s.box(600, 110, 180, 70, ['Transmitter', '4 to 20 mA'], L, A2, size=17)
s.ln(510, 435, 600, 435, A2, 2)
s.box(600, 400, 180, 70, ['Level switch', 'alarm'], L, A2, size=17)
s.box(40, 512, 720, 46, ['Communicating vessels keep the chamber level equal to the tank'], A, A2, '#ffffff', 17)
fig(slug, 'bypass-level-indicator-working-diagram',
    'Bypass level indicator diagram with tank, bypass chamber, magnetic float, roller display and switch',
    'Diagram by Instrumentation Blog of a bypass level indicator: the chamber holds the tank level, and the float magnet flips red and white rollers outside the chamber.',
    'How Does Bypass Level Indicator Work?', s.svg())

s = S(590, 'Bypass level indicator selection flowchart: liquid check, roller or ball display, visual, reed chain or magnetostrictive')
s.head('Bypass Level Indicator Selection Flowchart', A2)
s.box(200, 52, 400, 52, ['1. Check the liquid'], L, A2, size=17)
s.ar(400, 104, 400, 114)
s.dia(400, 160, 380, 90, ['Dirty or sticky', 'liquid?'], '#fff7e6', A2, 17)
s.ar(590, 160, 620, 160); lab(s, 605, 148, 'Yes', RED, 'middle', 17, 'bold')
s.box(622, 118, 164, 84, ['Float may stick,', 'pick another', 'method'], '#ffffff', A2, size=17)
s.ar(400, 205, 400, 226); lab(s, 412, 222, 'No', GREEN, 'start', 17, 'bold')
s.dia(400, 272, 380, 88, ['Vibration or wide', 'viewing angle?'], '#fff7e6', A2, 17)
s.pl([(210, 272), (120, 272), (120, 330)], INK); lab(s, 165, 262, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(20, 332, 200, 64, ['Ball', 'display'], L, A2, size=17)
s.pl([(590, 272), (680, 272), (680, 330)], INK); lab(s, 635, 262, 'No', RED, 'middle', 17, 'bold')
s.box(580, 332, 200, 64, ['Roller', 'display'], L, A2, size=17)
s.pl([(120, 396), (120, 418), (400, 418)], INK, 2.5, False); s.pl([(680, 396), (680, 418), (400, 418)], INK, 2.5, False)
s.ar(400, 418, 400, 432)
s.box(200, 434, 400, 48, ['2. Choose the remote output'], A, A2, '#ffffff', 17)
s.ln(400, 482, 400, 496, INK); s.ln(140, 496, 660, 496, INK)
for x in (140, 400, 660): s.ar(x, 496, x, 510)
s.box(20, 512, 240, 64, ['Visual only', 'simple monitoring'], '#ffffff', A2, size=17)
s.box(280, 512, 240, 64, ['Reed chain', 'medium accuracy'], '#ffffff', A2, size=17)
s.box(540, 512, 240, 64, ['Magnetostrictive', 'precision, automation'], '#ffffff', A2, size=17)
fig(slug, 'bypass-level-indicator-selection-flowchart',
    'Bypass level indicator selection flowchart for roller or ball display and transmitter type',
    'Diagram by Instrumentation Blog of choosing a bypass level indicator: check the liquid, pick a roller or ball display, then visual only, reed chain or magnetostrictive output.',
    'Sensors and Transmitters', s.svg())

s = S(510, 'Types of bypass level indicator: standard, top mounted, mini, rope, plastic, economical, glass tube, reflex, and roller vs ball display')
s.head('Types of Bypass Level Indicator', A2)
types = [['Standard', 'magnetic bypass,', 'most common for', 'industrial tanks'], ['Top mounted', 'for tanks without', 'side access, like', 'underground'],
         ['Mini bypass', 'compact, for', 'small tanks', 'or labs'], ['Rope version', 'float and rope', 'for open tanks', 'and reservoirs'],
         ['Plastic bypass', 'plastic body', 'for corrosive', 'chemicals'], ['Economical', 'budget option', 'for basic level', 'monitoring'],
         ['Glass tube', 'see the liquid', 'directly through', 'glass'], ['Reflex gauge', 'light reflection', 'shows liquid', 'and gas']]
for i, t in enumerate(types):
    x = 20 + (i % 4) * 195; y = 58 + (i // 4) * 154
    s.box(x, y, 180, 140, t, L if i % 2 == 0 else '#ffffff', A2, size=17)
s.box(20, 380, 375, 110, ['Roller display', 'sharp continuous line,', 'cost effective, outdoor use'], A, A2, '#ffffff', 18)
s.box(405, 380, 375, 110, ['Ball display', 'easier to see from wide', 'angles, good with vibration'], '#fce7f3', A2, A2, 18)
fig(slug, 'bypass-level-indicator-types-infographic',
    'Types of bypass level indicator from standard magnetic to rope, plastic and glass tube designs',
    'Diagram by Instrumentation Blog of eight bypass level indicator types and the difference between roller displays and ball displays for magnetic level indication.',
    'Types of Bypass Level Indicators', s.svg())


main()
