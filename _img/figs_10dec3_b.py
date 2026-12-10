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

def arc(s, d, c=INK, w=2): s.raw(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"/>')


# ================= 1. SOLAR PV SIZING =================
slug = 'solar-pv-system-sizing-calculation'
A, A2, L = '#d97706', '#92400e', '#fffbeb'

s = S(520, 'Off grid solar PV system block diagram with array, MPPT charge controller, 48 V battery, inverter and AC loads')
s.head('Off Grid Solar PV System Block Diagram', A2)
s.box(30, 70, 220, 92, ['PV array 2.67 kWp', '5 panels of 540 Wp'], L, A2, size=17)
s.box(300, 70, 200, 92, ['DC isolator', 'and DC SPD'], '#ffffff', A2, size=17)
s.box(550, 70, 220, 92, ['MPPT charge', 'controller'], L, A2, size=17)
s.ar(250, 116, 298, 116, A2); s.ar(500, 116, 548, 116, A2)
s.box(550, 236, 220, 92, ['Battery bank', '48 V, 260 Ah'], L, A2, size=17)
s.ar(660, 162, 660, 234, A2)
lab(s, 672, 204, 'DC charge', A2, 'start', 17)
s.box(300, 236, 200, 92, ['Inverter', '25 % margin'], L, A2, size=17)
s.ar(548, 282, 502, 282, A2)
s.box(30, 236, 220, 92, ['AC loads', '10 kWh per day'], '#ffffff', A2, size=17)
s.ar(300, 282, 252, 282, A2)
lab(s, 276, 346, 'AC', A2, 'middle', 17, 'bold'); lab(s, 524, 346, 'DC', A2, 'middle', 17, 'bold')
rect(s, 30, 380, 740, 116, '#ffffff', A, 2, 12)
lab(s, 400, 412, 'Sizing results for the Pune example', A2, 'middle', 18, 'bold')
lab(s, 400, 444, 'Load 10 kWh per day, PSH 5, derating 0.75', INK, 'middle', 17)
lab(s, 400, 474, 'Array 2.67 kWp, battery 260 Ah at 48 V and 80 % DoD', INK, 'middle', 17)
fig(slug, 'solar-pv-system-sizing-off-grid-block-diagram',
    'Off grid solar PV system sizing block diagram with array, MPPT controller, battery and inverter',
    'Diagram by Instrumentation Blog of an off grid solar system for a 10 kWh per day load, sized to a 2.67 kWp array and a 260 Ah, 48 V battery.',
    'What Is Solar PV System Sizing?', s.svg())

s = S(560, '7 step solar PV sizing flowchart from load list to string voltage check')
s.head('7 Steps of Solar PV Sizing', A2)
steps = [('List the loads', 'watts × hours = kWh per day'), ('Find peak sun hours', 'worst month for off grid'),
         ('Apply derating', 'heat, dust, inverter, cables'), ('Size the array', 'kWp = kWh ÷ (PSH × derating)'),
         ('Size the battery', 'Ah = kWh × days ÷ (V × DoD)'), ('Size the inverter', 'peak, surge and DC to AC ratio'),
         ('Check the strings', 'cold Voc below inverter limit')]
for i, (a, b) in enumerate(steps):
    col = i // 4; row = i % 4
    x = 40 + col * 380; y = 64 + row * 130
    s.box(x, y, 330, 76, [a, b], L if i % 2 == 0 else '#ffffff', A2, size=17)
    num(s, x + 4, y + 4, i + 1, A)
    if (col == 0 and row < 3) or (col == 1 and row < 2):
        s.ar(x + 165, y + 76, x + 165, y + 128, A2)
s.pl([(370, 492), (395, 492), (395, 102), (418, 102)], A2, 2.5)
fig(slug, 'solar-pv-system-sizing-steps-flowchart',
    'Solar PV system sizing steps flowchart from daily load to string voltage check',
    'Diagram by Instrumentation Blog of the seven sizing steps: loads, peak sun hours, derating, array, battery, inverter and the cold weather string voltage check.',
    '7 Proven Solar PV System Sizing Steps', s.svg())

s = S(560, 'Solar PV sizing formula card with Pune example: 2.67 kWp, 5 panels, 260.4 Ah')
s.head('Solar Panel and Battery Sizing Formula', A2)
s.box(40, 56, 720, 50, ['Array kWp = daily kWh ÷ (PSH × derating)'], A, A2, '#ffffff', 19)
s.box(40, 116, 720, 50, ['Battery Ah = kWh × days × 1000 ÷ (V × DoD)'], A, A2, '#ffffff', 19)
table(s, 40, 190, [(250, 'Step'), (470, 'Pune example, 10 kWh per day')],
      [('Array', '10 ÷ (5 × 0.75) = 2.67 kWp'), ('Panels', '2667 ÷ 540 = 4.94, use 5'),
       ('Battery 80 % DoD', '10 × 1 × 1000 ÷ (48 × 0.8) = 260.4 Ah'),
       ('Battery 50 % DoD', 'lead acid needs about 417 Ah'),
       ('String Voc at 5 °C', '49.5 × 1.054 = 52.17 V, 19 per string')], A, A2, L, 54, 17)
fig(slug, 'solar-pv-system-sizing-formula-example-infographic',
    'Solar PV system sizing formula with worked example for array kWp, panels and battery Ah',
    'Diagram by Instrumentation Blog of the array and battery sizing formulas worked for a 10 kWh per day home: 2.67 kWp, five 540 Wp panels and 260 Ah.',
    'Solar PV System Sizing Formulas', s.svg())

# ================= 2. TARGET FLOW METER =================
slug = 'target-flow-meter-working-principle'
A, A2, L = '#0369a1', '#0c4a6e', '#f0f9ff'

s = S(450, 'Target flow meter cross section with drag disc, sensing beam, strain gauges and transmitter')
s.head('Target Flow Meter Construction', A2)
s.raw('<g transform="translate(0,-70)">')
rect(s, 60, 230, 680, 180, '#e0f2fe', A2, 3, 0)
s.ln(60, 230, 740, 230, A2, 6); s.ln(60, 410, 740, 410, A2, 6)
rect(s, 340, 140, 120, 60, L, A2, 2.5, 8)
lab(s, 400, 177, 'Transmitter', A2, 'middle', 17, 'bold')
rect(s, 385, 200, 30, 30, '#ffffff', A2, 2, 0)
rect(s, 393, 230, 14, 70, '#94a3b8', A2, 2, 0)
rect(s, 384, 290, 16, 90, A, A2, 2, 3)
rect(s, 386, 244, 4, 30, RED, RED, 1, 0); rect(s, 410, 244, 4, 30, RED, RED, 1, 0)
for y in (270, 320, 370):
    s.ar(110, y, 340, y, A2)
s.ln(420, 280, 540, 280, A2, 1.5)
lab(s, 548, 286, 'Strain gauges', RED, 'start', 17, 'bold')
s.ln(402, 335, 540, 335, A2, 1.5)
lab(s, 548, 341, 'Target disc', A2, 'start', 17, 'bold')
s.ar(470, 380, 560, 380, A2)
lab(s, 576, 386, 'Flow passes edge', A2, 'start', 17)
lab(s, 120, 258, 'Flow', A2, 'start', 17, 'bold')
lab(s, 240, 400, 'Drag force F', RED, 'middle', 17, 'bold')
lab(s, 230, 205, 'Sensing beam bends', A2, 'middle', 17)
s.ln(330, 200, 392, 245, A2, 1.5)
s.raw('</g>')
lab(s, 400, 384, 'F = Cd × A × ρ × v² ÷ 2', A2, 'middle', 20, 'bold')
lab(s, 400, 420, 'No bearings or rotors, so steam and dirty fluids pass', INK, 'middle', 17)
fig(slug, 'target-flow-meter-drag-disc-construction-diagram',
    'Target flow meter construction diagram with drag disc, sensing beam and strain gauges',
    'Diagram by Instrumentation Blog of a target flow meter: the fluid pushes a disc held on a beam and strain gauges sense the bending.',
    'What Is a Target Flow Meter?', s.svg())

s = S(580, 'Target flow meter working principle flowchart from drag force to 4 to 20 mA output')
s.head('How a Drag Disc Flow Meter Works', A2)
chain = [('Fluid hits disc', 'momentum transferred to target'), ('Drag force', 'F grows with velocity squared'),
         ('Beam bends', 'tiny elastic strain on the rod'), ('Strain bridge', '4 active arms, resistance to voltage'),
         ('Transmitter', 'square root, 4 to 20 mA output')]
for i, (a, b) in enumerate(chain):
    y = 60 + i * 100
    s.box(60, y, 380, 74, [a, b], L if i % 2 == 0 else '#ffffff', A2, size=17)
    num(s, 64, y + 4, i + 1, A)
    if i < 4: s.ar(250, y + 74, 250, y + 98, A2)
s.box(500, 160, 270, 150, ['Square law', 'Force rises with v²', 'Flow = k × √F', 'Half force = 71 % flow'], '#ffffff', A, size=17)
s.box(500, 340, 270, 112, ['Bridge benefit', 'Doubles sensitivity,', 'cancels temp drift'], '#ffffff', A, size=17)
s.ar(498, 400, 442, 400, A, 2, '5,4')
fig(slug, 'target-flow-meter-working-principle-flowchart',
    'Target flow meter working principle flowchart from disc drag force to transmitter output',
    'Diagram by Instrumentation Blog of the drag disc signal chain: fluid force, beam bending, four arm strain bridge and square root extraction to 4 to 20 mA.',
    'Working Principle of the Drag Disc', s.svg())

s = S(540, 'Target flow meter drag force worked example: 20 N on 60 mm disc gives 3.43 m/s and 97.1 m3/h')
s.head('Target Flow Meter Drag Force Example', A2)
s.box(40, 54, 720, 52, ['v = √(2F ÷ (Cd × A × ρ))'], A, A2, '#ffffff', 20)
table(s, 40, 126, [(300, 'Quantity'), (420, 'Water in a 100 mm line')],
      [('Force F', '20 N'), ('Target 60 mm, Cd', 'A = 0.002827 m², Cd = 1.2'), ('Velocity v', '√(40 ÷ 3.393) = 3.43 m/s'),
       ('Pipe area', 'π × 0.05² = 0.007854 m²'), ('Flow Q', '3.43 × 0.007854 × 3600 = 97.1 m³/h')], A, A2, L, 52, 17)
s.box(40, 450, 350, 70, ['Turndown', 'about 15 to 1'], L, A2, size=17)
s.box(410, 450, 350, 70, ['At 10 % flow', 'only 1 % of full force'], L, A2, size=17)
fig(slug, 'target-flow-meter-drag-force-formula-infographic',
    'Target flow meter drag force formula worked example giving 3.43 m/s and 97.1 m3/h',
    'Diagram by Instrumentation Blog of the drag force example: 20 N on a 60 mm disc in water gives 3.43 m/s and 97.1 m³/h in a 100 mm pipe.',
    'Drag Force Formula With a Worked Example', s.svg())

# ================= 3. CERAMIC PRESSURE SENSOR =================
slug = 'ceramic-vs-metal-diaphragm-pressure-sensor'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'

s = S(500, 'Capacitive ceramic pressure sensor cross section with Al2O3 diaphragm, base, measuring and reference electrodes')
s.head('Capacitive Ceramic Pressure Cell Cross Section', A2)
rect(s, 160, 110, 480, 90, '#e5e7eb', A2, 2.5, 4)
lab(s, 560, 162, 'Ceramic base', A2, 'middle', 18, 'bold')
rect(s, 160, 200, 22, 22, '#fde68a', A2, 1.5, 0); rect(s, 618, 200, 22, 22, '#fde68a', A2, 1.5, 0)
rect(s, 160, 222, 480, 30, '#ddd6fe', A2, 2.5, 4)
lab(s, 400, 243, 'Al2O3 ceramic diaphragm', A2, 'middle', 17, 'bold')
rect(s, 340, 202, 120, 6, A, A, 1, 0); rect(s, 340, 214, 120, 6, A, A, 1, 0)
rect(s, 220, 202, 60, 6, GREEN, GREEN, 1, 0); rect(s, 520, 202, 60, 6, GREEN, GREEN, 1, 0)
for x in (250, 330, 400, 470, 550):
    s.ar(x, 330, x, 258, RED)
lab(s, 400, 356, 'Process pressure', RED, 'middle', 18, 'bold')
s.ln(440, 205, 440, 84, A2, 1.5); lab(s, 410, 76, 'Measuring electrodes, gap 0.01 mm', A, 'start', 17, 'bold')
s.ln(250, 205, 120, 90, A2, 1.5); lab(s, 40, 80, 'Reference ring', GREEN, 'start', 17, 'bold')
s.ln(171, 211, 100, 262, A2, 1.5); lab(s, 30, 288, 'Glass solder', A2, 'start', 17)
rect(s, 60, 380, 680, 100, L, A2, 2, 12)
lab(s, 400, 412, 'C = ε0 × A ÷ d', A2, 'middle', 20, 'bold')
lab(s, 400, 442, '10 mm electrode, 10 µm gap: 69.54 pF', INK, 'middle', 17)
lab(s, 400, 468, 'Gap reduced 2 µm: 86.92 pF, a 25 % rise', INK, 'middle', 17)
fig(slug, 'ceramic-pressure-sensor-capacitive-cell-diagram',
    'Ceramic pressure sensor capacitive cell cross section with diaphragm, base and electrodes',
    'Diagram by Instrumentation Blog of a capacitive ceramic cell where pressure deflects the Al2O3 diaphragm, cutting the 10 µm electrode gap and raising capacitance.',
    'How the Capacitive Ceramic Cell Works', s.svg())

s = S(580, 'Flowchart to choose a ceramic or metal diaphragm pressure sensor by range, spikes, abrasion, vacuum and temperature')
s.head('Choosing Ceramic or Metal Pressure Sensor', A2)
qs = [('Range above', 'about 100 bar?', 'Metal thin film cell'),
      ('Frequent spikes', 'or water hammer?', 'Capacitive ceramic cell'),
      ('Slurry, sand', 'or grit?', 'Ceramic cell'),
      ('Vacuum or', 'hydrogen duty?', 'Dry ceramic cell'),
      ('Hot or', 'hygienic duty?', 'Metal or hybrid cell')]
for i, (a, b, r) in enumerate(qs):
    cy = 92 + i * 98
    s.dia(230, cy, 300, 80, [a, b], '#fff7e6', A2, 17)
    s.ar(380, cy, 478, cy, A2); lab(s, 428, cy - 10, 'Yes', GREEN, 'middle', 17, 'bold')
    s.box(480, cy - 28, 290, 56, [r], L, A2, size=17)
    if i < 4:
        s.ar(230, cy + 40, 230, cy + 56, A2); lab(s, 244, cy + 56, 'No', RED, 'start', 17, 'bold')
s.ar(230, 524, 230, 532, A2)
s.box(80, 534, 300, 40, ['No: check seal and chemistry'], '#ffffff', A2, size=17, bold_first=False)
fig(slug, 'ceramic-pressure-sensor-vs-metal-selection-flowchart',
    'Ceramic vs metal diaphragm pressure sensor selection flowchart for range, spikes, abrasion and vacuum',
    'Diagram by Instrumentation Blog of the selection rules: metal above about 100 bar, ceramic for spikes, abrasion and vacuum, metal or hybrid for hot hygienic duty.',
    '6 Smart Rules for Choosing Ceramic or Metal', s.svg())

s = S(520, 'Ceramic vs metal diaphragm pressure sensor comparison of overload, abrasion, vacuum, seal and range')
s.head('Ceramic vs Metal Diaphragm Comparison', A2)
table(s, 30, 54, [(200, 'Property'), (260, 'Ceramic Al2O3'), (280, 'Metal 316L')],
      [('Overload', 'up to 200 ×', '1.5 to 3 ×'), ('Abrasion', 'excellent, very hard', 'thin foil wears'),
       ('Vacuum', 'dry, absolute vacuum', 'oil can outgas'), ('Process seal', 'O ring needed', 'fully welded'),
       ('Max range', 'about 100 bar', 'thousands of bar'), ('Impact', 'brittle', 'ductile, tolerates')], A, A2, L, 50, 17)
s.box(30, 418, 740, 84, ['Spike check: 0 to 10 bar sensor, 40 bar water hammer', 'Metal at 2 × survives 20 bar only, ceramic rated 60 bar keeps margin'], '#ffffff', A2, size=17)
fig(slug, 'ceramic-pressure-sensor-vs-metal-diaphragm-comparison-chart',
    'Ceramic vs metal diaphragm pressure sensor comparison chart for overload, abrasion and vacuum',
    'Diagram by Instrumentation Blog comparing ceramic and 316L metal diaphragm cells on overload, abrasion, vacuum, sealing, range and impact, with the 40 bar spike check.',
    'How Metal Diaphragm Sensors Differ', s.svg())

# ================= 4. PARTIAL STROKE TESTING =================
slug = 'partial-stroke-testing-esd-valves'
A, A2, L = '#b91c1c', '#7f1d1d', '#fef2f2'

s = S(520, 'Partial stroke testing setup on ESD valve with logic solver, solenoid, smart positioner and actuator')
s.head('Partial Stroke Testing Setup on an ESD Valve', A2)
s.box(40, 60, 230, 70, ['SIS logic solver', 'initiates the test'], L, A2, size=17)
s.box(40, 200, 230, 70, ['Solenoid valve', 'pulsed or tested'], '#ffffff', A2, size=17)
s.box(300, 60, 230, 70, ['Smart positioner', 'travel signature'], L, A2, size=17)
s.ar(155, 130, 155, 198, A2)
s.ar(270, 95, 298, 95, A2)
s.box(560, 60, 210, 70, ['Asset software', 'via HART'], '#ffffff', A2, size=17)
s.ar(530, 95, 558, 95, A2, 2, '5,4')
rect(s, 330, 190, 170, 90, '#e5e7eb', A2, 2.5, 10)
lab(s, 415, 230, 'Spring return', A2, 'middle', 17, 'bold'); lab(s, 415, 256, 'actuator', A2, 'middle', 17, 'bold')
s.pl([(415, 130), (415, 188)], A2, 2.5)
lab(s, 425, 165, 'air', A2, 'start', 17)
s.pl([(270, 235), (328, 235)], A2, 2.5)
s.ln(415, 280, 415, 340, INK, 5)
s.ln(80, 380, 364, 380, A2, 8); s.ln(466, 380, 740, 380, A2, 8)
circ(s, 415, 380, 52, '#ffffff', A2, 3)
s.raw('<ellipse cx="415" cy="380" rx="16" ry="44" fill="#fecaca" stroke="#7f1d1d" stroke-width="2"/>')
lab(s, 120, 370, 'Process line', A2, 'start', 17)
lab(s, 480, 416, 'PST: ball turns 10 to 20 %', RED, 'start', 17, 'bold')
rect(s, 40, 450, 720, 56, L, A2, 2, 10)
lab(s, 400, 484, 'A real demand during the test still drives the valve to fail safe', A2, 'middle', 17, 'bold')
fig(slug, 'partial-stroke-testing-esd-valve-setup-diagram',
    'Partial stroke testing setup on an ESD ball valve with solenoid, positioner and logic solver',
    'Diagram by Instrumentation Blog of an ESD valve partial stroke test: the logic solver starts it, the solenoid or positioner moves the valve 10 to 20 percent.',
    'What Is Partial Stroke Testing?', s.svg())

s = S(580, 'Partial stroke test sequence flowchart for an ESD valve with pass and fail paths')
s.head('Partial Stroke Test Sequence Flowchart', A2)
s.box(220, 52, 360, 52, ['Start PST, monthly or quarterly'], L, A2, size=17, bold_first=False)
s.ar(400, 104, 400, 124, A2)
s.box(250, 126, 300, 66, ['Move valve 10 to 20 %', 'via solenoid or positioner'], '#ffffff', A2, size=17)
s.ar(400, 192, 400, 214, A2)
s.dia(400, 262, 340, 92, ['Travel reached', 'in time?'], '#fff7e6', A2, 17)
s.ar(570, 262, 618, 262, A2); lab(s, 594, 252, 'No', RED, 'middle', 17, 'bold')
s.box(620, 222, 160, 80, ['Alarm', 'stuck valve,', 'repair now'], '#ffffff', RED, size=17)
s.ar(400, 308, 400, 334, A2); lab(s, 412, 328, 'Yes', GREEN, 'start', 17, 'bold')
s.box(250, 336, 300, 52, ['Return valve to full open'], '#ffffff', A2, size=17, bold_first=False)
s.ar(400, 388, 400, 408, A2)
s.box(250, 410, 300, 66, ['Record signature', 'friction and timing trend'], L, A2, size=17)
s.ar(400, 476, 400, 496, A2)
s.box(170, 498, 460, 66, ['Full proof test at turnaround', 'checks seat leakage and closed end'], '#ffffff', A, size=17)
s.box(20, 322, 180, 80, ['Remove any', 'mechanical', 'limiter'], '#ffffff', A2, size=17)
s.ln(200, 362, 248, 362, A2, 2, '5,4')
fig(slug, 'partial-stroke-testing-sequence-flowchart',
    'Partial stroke test sequence flowchart with travel check, alarm and signature recording',
    'Diagram by Instrumentation Blog of a partial stroke test: move the valve 10 to 20 percent, check travel in time, alarm if stuck, then record the signature.',
    'Test Methods', s.svg())

s = S(540, 'PFDavg with partial stroke testing: 0.0657 without PST falls to 0.0205 with monthly PST')
s.head('PFDavg With and Without Partial Stroke Test', A2)
s.box(30, 52, 740, 52, ['PFDavg = PTC × λDU × T_PST ÷ 2 + (1 minus PTC) × λDU × T_FULL ÷ 2'], A, A2, '#ffffff', 17)
card(s, 30, 124, 360, ['λDU = 3 per million hours', 'PTC = 0.7', 'T_PST = 730 h, monthly', 'T_FULL = 43800 h, 5 years'], A2, L, 17, 32, 'Example inputs')
bx = 470; base = 470
for i, (v, lbl, c) in enumerate([(0.0657, 'Without PST', '#9ca3af'), (0.0205, 'With PST', A)]):
    h = v / 0.0657 * 280
    x = bx + i * 150
    rect(s, x, base - h, 100, h, c, A2, 2, 0)
    lab(s, x + 50, base - h - 12, f'{v}', A2, 'middle', 18, 'bold')
    lab(s, x + 50, base + 26, lbl, INK, 'middle', 17)
s.ln(450, base, 760, base, INK, 2)
card(s, 30, 330, 360, ['0.00077 + 0.01971 = 0.0205', '*About 3.2 times better'], A2, L, 18, 34, 'Result')
fig(slug, 'partial-stroke-testing-pfdavg-calculation-infographic',
    'PFDavg calculation with partial stroke testing showing 0.0657 falling to 0.0205',
    'Diagram by Instrumentation Blog of the PFDavg example with 70 percent PST coverage, monthly tests and a 5 year full test: 0.0657 falls to 0.0205.',
    'PFDavg With PST', s.svg())

# ================= 5. COMPLEMENTARY SPLIT RANGE CONTROL =================
slug = 'complementary-split-range-control'
A, A2, L = '#0891b2', '#155e75', '#ecfeff'

s = S(540, 'Complementary split range control loop: one temperature controller output driving hot and cold water valves in opposite directions')
s.head('Complementary Split Range Temperature Loop', A2)
# pipes
s.ln(40, 140, 300, 140, RED, 5); lab(s, 40, 128, 'Hot water', RED, 'start', 17, 'bold')
s.ln(40, 240, 300, 240, BLUE, 5); lab(s, 40, 228, 'Cold water', BLUE, 'start', 17, 'bold')
valve_v_h = None
for (y, c) in ((140, RED), (240, BLUE)):
    poly(s, [(150, y - 14), (150, y + 14), (180, y)], '#ffffff', c)
    poly(s, [(210, y - 14), (210, y + 14), (180, y)], '#ffffff', c)
    s.ln(180, y, 180, y - 30, c, 2.5)
    rect(s, 164, y - 46, 32, 16, '#ffffff', c, 2, 3)
s.pl([(300, 140), (360, 140), (360, 200)], RED, 5, False)
s.pl([(300, 240), (360, 240), (360, 232)], BLUE, 5, False)
rect(s, 340, 200, 240, 220, L, A2, 3, 6)
lab(s, 460, 400, 'Mixing tank', A2, 'middle', 18, 'bold')
circ(s, 650, 300, 32, '#ffffff', A2)
lab(s, 650, 306, 'TT', A2, 'middle', 17, 'bold')
s.ln(580, 300, 618, 300, A2, 2)
circ(s, 650, 150, 32, '#ffffff', A2)
lab(s, 650, 156, 'TIC', A2, 'middle', 17, 'bold')
s.ln(650, 268, 650, 182, A2, 2, '6,4')
s.pl([(618, 150), (520, 150), (520, 80), (180, 80), (180, 92)], A2, 2, True, '6,4')
s.pl([(520, 80), (270, 80), (270, 202), (198, 202)], A2, 2, True, '6,4')
lab(s, 282, 116, 'Hot opens', RED, 'start', 17, 'bold')
lab(s, 180, 282, 'Cold closes', BLUE, 'middle', 17, 'bold')
lab(s, 540, 72, 'One PID output', A2, 'start', 17, 'bold')
rect(s, 40, 450, 720, 70, '#ffffff', A2, 2, 10)
lab(s, 400, 478, 'Output rises: hot valve opens and cold valve closes', INK, 'middle', 17)
lab(s, 400, 504, 'by a matching amount, so total flow stays steady', INK, 'middle', 17)
fig(slug, 'complementary-split-range-control-hot-cold-valve-diagram',
    'Complementary split range control diagram with one TIC driving hot and cold water valves',
    'Diagram by Instrumentation Blog of a mixing tank where one temperature controller output opens the hot water valve while closing the cold water valve.',
    'How Does Complementary Split Range Control Work?', s.svg())

s = S(560, 'Complementary split range control action flowchart for heating, cooling and at setpoint')
s.head('How CSRC Responds to Temperature Error', A2)
s.box(230, 52, 340, 56, ['TT measures tank temperature'], L, A2, size=17, bold_first=False)
s.ar(400, 108, 400, 128, A2)
s.box(230, 130, 340, 56, ['PID compares with setpoint'], L, A2, size=17, bold_first=False)
s.ar(400, 186, 400, 206, A2)
s.dia(400, 254, 300, 92, ['Temperature', 'vs setpoint?'], '#fff7e6', A2, 17)
s.pl([(250, 254), (150, 254), (150, 336)], A2)
s.pl([(550, 254), (650, 254), (650, 336)], A2)
s.ar(400, 300, 400, 336, A2)
lab(s, 200, 244, 'Too cold', BLUE, 'middle', 17, 'bold')
lab(s, 600, 244, 'Too hot', RED, 'middle', 17, 'bold')
lab(s, 412, 324, 'At setpoint', GREEN, 'start', 17, 'bold')
s.box(40, 338, 220, 96, ['Output rises', 'hot valve opens', 'cold valve closes'], '#fff1f2', RED, size=17)
s.box(290, 338, 220, 96, ['Output holds', 'both valves keep', 'the mix ratio'], '#ecfdf5', GREEN, size=17)
s.box(540, 338, 220, 96, ['Output falls', 'cold valve opens', 'hot valve closes'], '#eff6ff', BLUE, size=17)
s.box(40, 470, 720, 66, ['Both valves move at the same time', 'so temperature swings stay small'], '#ffffff', A2, size=17)
for x in (150, 400, 650): s.ar(x, 434, x, 468, A2)
fig(slug, 'complementary-split-range-control-action-flowchart',
    'Complementary split range control flowchart showing valve action when tank is too cold or too hot',
    'Diagram by Instrumentation Blog of complementary split range logic: too cold opens the hot valve and closes the cold valve, too hot does the reverse.',
    'Understanding Complementary Split Range Control', s.svg())

s = S(590, 'Split range vs complementary split range valve opening against controller output')
s.head('Split Range vs Complementary Split Range', A2)
# CSRC graph
gx, gy, gw, gh = 90, 90, 280, 260
s.ln(gx, gy + gh, gx + gw, gy + gh, INK, 2); s.ln(gx, gy, gx, gy + gh, INK, 2)
s.ln(gx, gy, gx + gw, gy + gh, BLUE, 4); s.ln(gx, gy + gh, gx + gw, gy, RED, 4)
lab(s, gx + gw / 2, 76, 'Complementary (CSRC)', A2, 'middle', 18, 'bold')
for v, t in ((0, '0'), (0.5, '50'), (1, '100')):
    lab(s, gx + v * gw, gy + gh + 24, t, INK, 'middle', 17)
    lab(s, gx - 8, gy + gh - v * gh + 6, t, INK, 'end', 17)
lab(s, gx + 60, gy + 40, 'Cold', BLUE, 'start', 17, 'bold')
lab(s, gx + gw - 60, gy + 40, 'Hot', RED, 'end', 17, 'bold')
lab(s, gx + gw / 2, gy + gh + 46, 'Controller output %', INK, 'middle', 17)
# normal split range bands
bx = 470
lab(s, 610, 76, 'Normal split range', A2, 'middle', 18, 'bold')
rect(s, bx, 110, 280, 2, INK, INK, 1)
rect(s, bx, 130, 140, 60, '#fde68a', A2, 2, 6); lab(s, bx + 70, 166, 'Valve A', A2, 'middle', 17, 'bold')
rect(s, bx + 140, 210, 140, 60, '#bae6fd', A2, 2, 6); lab(s, bx + 210, 246, 'Valve B', A2, 'middle', 17, 'bold')
for v, t in ((0, '0'), (0.5, '50'), (1, '100')):
    s.ln(bx + v * 280, 104, bx + v * 280, 116, INK, 2)
    lab(s, bx + v * 280, 96, t, INK, 'middle', 17)
lab(s, 610, 304, 'One valve at a time', INK, 'middle', 17)
table(s, 40, 414, [(240, 'Output'), (240, 'Cold valve'), (240, 'Hot valve')],
      [('0 %', '100 % open', '0 % open'), ('50 %', '50 % open', '50 % open')], A, A2, L, 44, 17)
lab(s, 400, 572, 'At 100 % output: cold 0 % open, hot 100 % open', A2, 'middle', 17, 'bold')
fig(slug, 'complementary-split-range-control-vs-split-range-chart',
    'Split range vs complementary split range chart of valve opening against controller output',
    'Diagram by Instrumentation Blog comparing complementary split range, where hot and cold valves move together inversely, with normal split range using 0 to 50 and 50 to 100 percent.',
    'Difference Between Normal Split Range Control and Complementary Split Range Control', s.svg())

# ================= 6. PADDLE TYPE LEVEL SWITCH =================
slug = 'paddle-type-level-switch'
A, A2, L = '#65a30d', '#3f6212', '#f7fee7'

s = S(560, 'Paddle type level switch installed in a silo with motor housing, shaft, rotating paddle and bulk material')
s.head('Paddle Level Switch in a Silo', A2)
s.pl([(80, 90), (80, 380), (200, 500), (260, 500), (380, 380), (380, 90)], A2, 4, False)
s.ln(80, 90, 380, 90, A2, 4)
poly(s, [(84, 300), (376, 300), (376, 380), (258, 496), (202, 496), (84, 380)], '#fde68a', '#fde68a', 1)
for x in range(100, 370, 22):
    for y in range(316, 380, 20): dot(s, x, y, '#ca8a04', 3)
lab(s, 230, 440, 'Grain or powder', A2, 'middle', 17, 'bold')
for y, tag in ((150, 'High level'), (340, 'Low level')):
    rect(s, 380, y - 22, 60, 44, '#e5e7eb', A2, 2.5, 4)
    s.ln(380, y, 300, y, INK, 4)
    rect(s, 286, y - 26, 14, 52, A, A2, 2, 2)
    lab(s, 452, y + 6, tag, A2, 'start', 17, 'bold')
s.ar(140, 60, 140, 120, A2); lab(s, 152, 70, 'Fill', A2, 'start', 17)
# enlarged view
rect(s, 560, 80, 210, 300, L, A2, 2, 12)
lab(s, 665, 108, 'Inside the switch', A2, 'middle', 18, 'bold')
s.box(580, 124, 170, 44, ['Small motor'], '#ffffff', A2, size=17)
s.box(580, 178, 170, 44, ['Internal switch'], '#ffffff', A2, size=17)
s.box(580, 232, 170, 44, ['Torque setting'], '#ffffff', A2, size=17)
s.ln(665, 276, 665, 330, INK, 4)
rect(s, 630, 330, 70, 36, A, A2, 2, 3)
s.ar(752, 200, 790, 200, A2)
lab(s, 665, 400, 'Signal to control panel', A2, 'middle', 17, 'bold')
s.ln(542, 150, 558, 150, A2, 1.5, '5,4')
lab(s, 120, 540, 'Point level only: material is here or not here', INK, 'start', 17)
fig(slug, 'paddle-type-level-switch-silo-installation-diagram',
    'Paddle type level switch diagram in a silo with high and low level paddles',
    'Diagram by Instrumentation Blog of paddle switches at high and low points of a grain silo, with the motor, internal switch and torque setting inside the head.',
    'What Is Paddle Type Level Switch?', s.svg())

s = S(540, 'Paddle level switch working cycle flowchart: rotate, stop, signal, rotate again')
s.head('Paddle Level Switch Working Cycle', A2)
steps = [('Free to turn', 'motor rotates the paddle'), ('Material arrives', 'level surrounds the paddle'),
         ('Stop moment', 'material blocks rotation'), ('Signal', 'internal switch changes state'),
         ('Back to normal', 'level drops, paddle turns')]
pos = [(60, 70), (460, 70), (460, 230), (460, 390), (60, 390)]
for i, ((a, b), (x, y)) in enumerate(zip(steps, pos)):
    s.box(x, y, 300, 80, [a, b], L if i % 2 == 0 else '#ffffff', A2, size=17)
    num(s, x + 4, y + 4, i + 1, A)
s.ar(360, 110, 458, 110, A2); s.ar(610, 150, 610, 228, A2); s.ar(610, 310, 610, 388, A2)
s.ar(458, 430, 362, 430, A2); s.ar(210, 388, 210, 152, A2)
circ(s, 210, 270, 56, '#ffffff', A, 2.5)
lab(s, 210, 264, 'Rotate', A2, 'middle', 17, 'bold'); lab(s, 210, 286, 'Stop, Signal', A2, 'middle', 17, 'bold')
s.box(60, 490, 700, 40, ['Signal used to stop filling or raise a high level alarm'], '#ffffff', A2, size=17, bold_first=False)
fig(slug, 'paddle-type-level-switch-working-flowchart',
    'Paddle level switch working flowchart from free rotation to stop and signal',
    'Diagram by Instrumentation Blog of the paddle switch cycle: the paddle turns freely, rising material stops it, the switch signals, then rotation resumes as level drops.',
    'How Does It Really Work?', s.svg())

s = S(520, 'Paddle level switch selection checklist with density, flow, mounting, hazardous area, temperature and pressure')
s.head('Paddle Level Switch Selection Checklist', A2)
items = [('Material density', 'light pellets or heavy cement'), ('Flow behaviour', 'free flowing or forms lumps'),
         ('Mounting point', 'top, middle or bottom'), ('Hazardous area', 'dusty or explosive approvals'),
         ('Tank conditions', 'temperature and pressure')]
for i, (a, b) in enumerate(items):
    y = 60 + i * 74
    s.box(40, y, 400, 62, [a, b], L if i % 2 == 0 else '#ffffff', A2, size=17)
    num(s, 44, y + 4, i + 1, A)
card(s, 470, 60, 290, ['Sticky or wet material', 'Point signal only', 'Torque must suit density', 'Ex version for', 'explosive areas'], RED, '#fef2f2', 17, 32, 'Limitations')
s.box(40, 440, 720, 60, ['Wrong torque setting gives false alarms'], '#ffffff', RED, size=18)
fig(slug, 'paddle-type-level-switch-selection-checklist-infographic',
    'Paddle type level switch selection checklist for density, mounting and hazardous areas',
    'Diagram by Instrumentation Blog of five checks before choosing a paddle level switch, with its limits on sticky material, torque setting and explosive areas.',
    'What Should You Check Before Choosing Paddle Type Level Switch?', s.svg())

# ================= 7. WHAT IS INSULATION =================
slug = 'what-is-insulation-electrical'
A, A2, L = '#ea580c', '#9a3412', '#fff7ed'

s = S(500, 'Electrical insulation around a conductor keeping current in its path, with leakage current measured by a megger')
s.head('What Insulation Does Around a Conductor', A2)
rect(s, 60, 110, 520, 150, '#9ca3af', INK, 2.5, 0)
lab(s, 320, 100, 'Grounded frame or slot', INK, 'middle', 17, 'bold')
rect(s, 90, 140, 460, 90, '#fed7aa', A2, 2.5, 40)
rect(s, 120, 165, 400, 40, '#d97706', A2, 2, 20)
lab(s, 320, 192, 'Copper conductor', '#ffffff', 'middle', 17, 'bold')
lab(s, 320, 160, 'Insulation', A2, 'middle', 17, 'bold')
for x in (220, 320, 420):
    s.ar(x, 206, x, 258, RED, 2, '4,3')
lab(s, 320, 284, 'Tiny leakage current through insulation', RED, 'middle', 17, 'bold')
s.box(610, 120, 160, 90, ['Megger', 'DC test', 'voltage'], L, A2, size=17)
s.pl([(610, 150), (560, 150), (560, 185), (522, 185)], A2, 2, False)
s.pl([(690, 210), (690, 250), (582, 250)], A2, 2, False)
dot(s, 522, 185, A2); dot(s, 582, 250, A2)
lab(s, 690, 232, 'to frame', A2, 'start', 17)
rect(s, 60, 320, 330, 150, L, A2, 2, 12)
lab(s, 225, 352, 'Dielectric strength', A2, 'middle', 18, 'bold')
lab(s, 225, 384, 'breakdown field in kV per mm', INK, 'middle', 17)
lab(s, 225, 412, 'how much voltage before', INK, 'middle', 17)
lab(s, 225, 438, 'it fails outright', INK, 'middle', 17)
rect(s, 410, 320, 360, 150, L, A2, 2, 12)
lab(s, 590, 352, 'Insulation resistance', A2, 'middle', 18, 'bold')
lab(s, 590, 384, 'megger result in megohms', INK, 'middle', 17)
lab(s, 590, 412, 'trends down with age,', INK, 'middle', 17)
lab(s, 590, 438, 'moisture and contamination', INK, 'middle', 17)
fig(slug, 'what-is-insulation-conductor-leakage-diagram',
    'What is insulation diagram showing conductor, insulation layer, leakage current and megger test',
    'Diagram by Instrumentation Blog of insulation keeping current inside a conductor, with the small leakage current to the frame that a megger DC test measures.',
    'What Insulation Actually Does', s.svg())

s = S(600, 'Insulation resistance test flowchart with temperature correction, IEEE 43 minimum and polarization index check')
s.head('Insulation Resistance and PI Test Flowchart', A2)
s.box(200, 52, 400, 64, ['Megger test at the right DC voltage', 'read 1 min and 10 min values'], L, A2, size=17)
s.ar(400, 116, 400, 134, A2)
s.box(200, 136, 400, 64, ['Correct to 40 °C', '500 × 0.354 = 177 MΩ'], '#ffffff', A2, size=17)
s.ar(400, 200, 400, 222, A2)
s.dia(400, 268, 340, 88, ['IR above', 'kV + 1 MΩ?'], '#fff7e6', A2, 17)
s.ar(570, 268, 618, 268, A2); lab(s, 594, 258, 'No', RED, 'middle', 17, 'bold')
s.box(620, 228, 160, 80, ['Investigate,', 'no high voltage', 'test'], '#ffffff', RED, size=17)
s.ar(400, 312, 400, 340, A2); lab(s, 412, 334, 'Yes', GREEN, 'start', 17, 'bold')
s.dia(400, 390, 340, 92, ['PI = IR10 ÷ IR1', 'below 2.0?'], '#fff7e6', A2, 17)
s.ar(230, 390, 182, 390, A2); lab(s, 206, 380, 'Yes', RED, 'middle', 17, 'bold')
s.box(20, 350, 160, 80, ['Suspect', 'moisture or', 'contamination'], '#ffffff', RED, size=17)
s.ar(570, 390, 618, 390, A2); lab(s, 594, 380, 'No', GREEN, 'middle', 17, 'bold')
s.box(620, 350, 160, 80, ['Above 8?', 'may be dry', 'and brittle'], '#ffffff', A2, size=17)
s.ar(400, 436, 400, 464, A2)
s.box(150, 466, 500, 50, ['Log the result and compare the trend'], L, A2, size=17, bold_first=False)
s.box(80, 534, 640, 52, ['Example: 4.16 kV motor, PI = 620 ÷ 350 = 1.77'], '#ffffff', A, size=17, bold_first=False)
fig(slug, 'what-is-insulation-resistance-pi-test-flowchart',
    'Insulation resistance and polarization index test flowchart with temperature correction steps',
    'Diagram by Instrumentation Blog of the megger test flow: correct the reading to 40 °C, check the kV plus 1 minimum, then judge the polarization index.',
    'Testing and Interpreting Insulation Correctly', s.svg())

s = S(500, 'Electrical insulation classes A, B, F and H maximum temperature bar chart: 105, 130, 155 and 180 degrees C')
s.head('Electrical Insulation Classes by Temperature', A2)
base = 400
s.ln(100, base, 740, base, INK, 2)
for i, (cl, t, use) in enumerate([('A', 105, 'older motors'), ('B', 130, 'standard motors'), ('F', 155, 'modern motors'), ('H', 180, 'severe duty')]):
    x = 130 + i * 155
    h = t / 180 * 290
    shade = ['#fed7aa', '#fdba74', '#fb923c', A][i]
    rect(s, x, base - h, 100, h, shade, A2, 2, 0)
    lab(s, x + 50, base - h - 12, f'{t} °C', A2, 'middle', 18, 'bold')
    lab(s, x + 50, base + 28, f'Class {cl}', A2, 'middle', 18, 'bold')
    lab(s, x + 50, base + 54, use, INK, 'middle', 17)
lab(s, 400, 486, 'Each 10 °C rise can cut insulation life significantly', RED, 'middle', 17, 'bold')
fig(slug, 'what-is-insulation-classes-temperature-chart',
    'Electrical insulation classes chart with A 105, B 130, F 155 and H 180 degrees',
    'Diagram by Instrumentation Blog of the four common insulation classes and their maximum continuous temperatures, from Class A at 105 °C to Class H at 180 °C.',
    'Insulation Classes by Maximum Temperature', s.svg())

# ================= 8. REMOTE IO FAILURE MODES =================
slug = 'remote-io-failure-modes'
A, A2, L = '#4f46e5', '#312e81', '#eef2ff'

s = S(540, 'Remote IO architecture showing controller, network switch, remote rack and where the four failure modes occur')
s.head('Where Remote IO Failure Modes Occur', A2)
s.box(30, 70, 200, 90, ['Controller', 'dual power supply'], L, A2, size=17)
s.box(300, 80, 160, 70, ['Network', 'switch'], '#ffffff', A2, size=17)
s.ln(230, 115, 300, 115, A2, 4)
s.ln(460, 115, 520, 115, A2, 4)
rect(s, 520, 60, 250, 260, '#f8fafc', A2, 2.5, 8, '8,5')
lab(s, 645, 86, 'Field junction box', A2, 'middle', 17, 'bold')
s.box(540, 100, 210, 60, ['Remote adapter', 'status bits'], L, A2, size=17)
s.box(540, 170, 210, 50, ['IO modules'], '#ffffff', A2, size=17)
s.box(540, 230, 210, 70, ['Single power', 'supply'], '#ffffff', RED, size=17)
s.ln(645, 320, 645, 360, A2, 2.5)
s.box(560, 360, 170, 50, ['Field devices'], '#ffffff', A2, size=17)
num(s, 490, 140, 1, RED); num(s, 380, 172, 1, RED); num(s, 510, 266, 2, RED); num(s, 784, 330, 3, RED); num(s, 530, 100, 4, RED)
rect(s, 30, 200, 440, 300, '#ffffff', A2, 2, 12)
rows = [('1', 'Communication loss', 'cable, connector, switch reboot'), ('2', 'Power supply weakness', 'one supply, no redundancy'),
        ('3', 'Environmental stress', 'heat, vibration, moisture'), ('4', 'Ignored diagnostics', 'status bits not in logic')]
for i, (n, a, b) in enumerate(rows):
    y = 240 + i * 66
    num(s, 60, y, n, RED)
    lab(s, 90, y + 2, a, A2, 'start', 18, 'bold'); lab(s, 90, y + 26, b, INK, 'start', 17)
lab(s, 645, 450, 'One link lost =', A2, 'middle', 17, 'bold')
lab(s, 645, 476, 'whole rack lost', A2, 'middle', 17, 'bold')
fig(slug, 'remote-io-failure-modes-architecture-diagram',
    'Remote IO failure modes diagram marking communication, power, environment and diagnostic weak points',
    'Diagram by Instrumentation Blog of a remote IO station linked to its controller, marking the four failure mode groups: link, power, environment and ignored diagnostics.',
    '4 Categories Behind Remote IO Failure Modes', s.svg())

s = S(600, 'Remote IO communication watchdog flowchart from missed heartbeats to safe state or hold last value')
s.head('Communication Watchdog Logic Flowchart', A2)
s.box(230, 52, 340, 52, ['Heartbeat from remote rack'], L, A2, size=17, bold_first=False)
s.ar(400, 104, 400, 124, A2)
s.dia(400, 170, 300, 88, ['Message', 'missed?'], '#fff7e6', A2, 17)
s.pl([(250, 170), (150, 170), (150, 78), (228, 78)], A2); lab(s, 196, 160, 'No', GREEN, 'middle', 17, 'bold')
s.ar(400, 214, 400, 240, A2); lab(s, 412, 234, 'Yes', RED, 'start', 17, 'bold')
s.dia(400, 290, 340, 96, ['2 to 3 misses', 'in a row?'], '#fff7e6', A2, 17)
s.pl([(570, 290), (680, 290), (680, 78), (572, 78)], A2); lab(s, 626, 280, 'No', GREEN, 'middle', 17, 'bold')
s.ar(400, 338, 400, 362, A2); lab(s, 412, 356, 'Yes', RED, 'start', 17, 'bold')
s.box(220, 364, 360, 56, ['Link down after 2 to 10 s timeout'], '#ffffff', RED, size=17, bold_first=False)
s.ar(400, 420, 400, 440, A2)
s.dia(400, 482, 300, 80, ['Safety loop?'], '#fff7e6', A2, 17)
s.ar(250, 482, 202, 482, A2); lab(s, 226, 472, 'Yes', A2, 'middle', 17, 'bold')
s.box(20, 446, 180, 72, ['Predetermined', 'safe state'], '#ecfdf5', GREEN, size=17)
s.ar(550, 482, 598, 482, A2); lab(s, 574, 472, 'No', A2, 'middle', 17, 'bold')
s.box(600, 446, 180, 72, ['Hold last value', 'plus alarm'], '#fff7ed', '#c2410c', size=17)
s.box(150, 540, 500, 48, ['Trust link again after several good messages'], L, A2, size=17, bold_first=False)
fig(slug, 'remote-io-failure-modes-watchdog-flowchart',
    'Remote IO communication watchdog flowchart with missed heartbeats, timeout and safe state',
    'Diagram by Instrumentation Blog of a communication watchdog that waits for two or three missed heartbeats, then sends safety loops to a predetermined safe state.',
    'Watchdog Timers That Catch the Failure', s.svg())

s = S(560, 'Remote IO redundancy levels: cold, warm, hot and triple redundancy compared')
s.head('Remote IO Redundancy Levels', A2)
lv = [('Cold', 'standby needs manual action', '#e0e7ff'), ('Warm', 'shadows primary, may bump', '#c7d2fe'),
      ('Hot', 'synchronized, bumpless transfer', '#a5b4fc'), ('Triple', '2 out of 3 voting for safety', '#818cf8')]
for i, (a, b, c) in enumerate(lv):
    y = 400 - i * 84
    w = 300 + i * 120
    rect(s, 400 - w / 2, y, w, 70, c, A2, 2, 8)
    lab(s, 400, y + 30, f'{a} redundancy', A2, 'middle', 18, 'bold')
    lab(s, 400, y + 56, b, INK, 'middle', 17)
lab(s, 30, 128, 'More availability', A2, 'start', 17, 'bold')
s.ar(48, 460, 48, 140, A2)
rect(s, 40, 484, 720, 62, L, A2, 2, 10)
lab(s, 400, 510, 'Ring or parallel network paths remove', A2, 'middle', 17, 'bold')
lab(s, 400, 534, 'the single communication link weakness', A2, 'middle', 17, 'bold')
fig(slug, 'remote-io-failure-modes-redundancy-levels-infographic',
    'Remote IO redundancy levels infographic for cold, warm, hot and triple redundant stations',
    'Diagram by Instrumentation Blog of the four redundancy levels for remote IO, from manual cold standby to triple two out of three voting, plus ring networks.',
    'Redundancy Levels Worth Understanding', s.svg())

# ================= 9. PFDavg CALCULATION =================
slug = 'pfdavg-calculation-formula'
A, A2, L = '#be123c', '#881337', '#fff1f2'

s = S(560, 'PFDavg formulas for 1oo1, 1oo2 and 2oo3 voting architectures with sensor channels and logic solver')
s.head('PFDavg Formulas for 1oo1, 1oo2 and 2oo3', A2)
cols = [('1oo1', 1, 'λDU × TI ÷ 2', 'any failure fails'), ('1oo2', 2, '(λDU × TI)² ÷ 3', 'either channel trips'), ('2oo3', 3, '(λDU × TI)²', 'two of three agree')]
for i, (nm, n, f, note) in enumerate(cols):
    x0 = 30 + i * 255
    rect(s, x0, 56, 230, 420, L if i % 2 == 0 else '#ffffff', A2, 2, 12)
    lab(s, x0 + 115, 88, nm, A2, 'middle', 22, 'bold')
    for k in range(n):
        y = 110 + k * 56
        s.box(x0 + 20, y, 100, 44, ['PT ' + 'ABC'[k]], '#ffffff', A2, size=17)
        s.pl([(x0 + 120, y + 22), (x0 + 150, y + 22), (x0 + 150, 300)], A2, 2, False)
    s.ar(x0 + 150, 300, x0 + 150, 318, A2)
    s.box(x0 + 60, 320, 140, 50, ['Logic ' + nm], '#ffffff', A, size=17)
    lab(s, x0 + 115, 404, f, A2, 'middle', 17, 'bold')
    if i: lab(s, x0 + 115, 430, '+ β × λDU × TI ÷ 2', A2, 'middle', 17, 'bold')
    lab(s, x0 + 115, 458, note, INK, 'middle', 17)
rect(s, 30, 494, 740, 52, '#ffffff', A2, 2, 10)
lab(s, 400, 527, 'λDU = dangerous undetected rate per hour, TI = proof test interval', INK, 'middle', 17)
fig(slug, 'pfdavg-calculation-voting-architecture-diagram',
    'PFDavg calculation formulas for 1oo1, 1oo2 and 2oo3 voting architectures diagram',
    'Diagram by Instrumentation Blog of 1oo1, 1oo2 and 2oo3 sensor voting with the simplified PFDavg formula and common cause beta term for each.',
    'PFDavg Formula for 1oo1, 1oo2 and 2oo3', s.svg())

s = S(520, 'Step by step PFDavg calculation flowchart from defining the SIF to checking the SIL band')
s.head('Step by Step PFDavg Calculation', A2)
steps = [('Define the SIF', 'sensor, logic, final element'), ('Collect failure data', 'λDU, β, coverage from FMEDA'),
         ('Fix the intervals', 'proof test, mission, repair time'), ('Calculate each subsystem', 'right voting formula each'),
         ('Add the subsystems', 'total PFDavg of the function'), ('Check the band', 'RRF = 1 ÷ PFDavg vs target SIL')]
for i, (a, b) in enumerate(steps):
    col, row = i // 3, i % 3
    x = 40 + col * 390; y = 64 + row * 130
    s.box(x, y, 330, 80, [a, b], L if i % 2 == 0 else '#ffffff', A2, size=17)
    num(s, x + 4, y + 4, i + 1, A)
    if row < 2: s.ar(x + 165, y + 80, x + 165, y + 128, A2)
s.pl([(370, 404), (400, 404), (400, 104), (428, 104)], A2)
s.box(40, 432, 720, 70, ['Final element usually carries the largest share', 'of the total PFDavg, so check valve data closely'], '#ffffff', A, size=17)
fig(slug, 'pfdavg-calculation-steps-flowchart',
    'PFDavg calculation steps flowchart from failure data to SIL band check',
    'Diagram by Instrumentation Blog of the six PFDavg calculation steps: define the SIF, collect failure data, fix intervals, calculate, add subsystems and check the SIL band.',
    'Step by Step PFDavg Calculation Method', s.svg())

s = S(580, 'PFDavg solved example for a pressure trip: 1oo1 0.00876, 1oo2 0.000978 and 2oo3 0.00118 against SIL bands')
s.head('PFDavg Solved Example: Pressure Trip', A2)
lab(s, 400, 66, 'λDU = 2 per million hours, TI = 8760 h, β = 10 %', INK, 'middle', 17)
lab(s, 400, 92, 'λDU × TI = 0.01752', A2, 'middle', 18, 'bold')
# log scale 1e-4 .. 1e-1 vertical
import math as _m
X0, X1, YT, YB = 160, 740, 120, 420
def ly(v): return YB - (_m.log10(v) + 4) / 3 * (YB - YT)
for lo, hi, nm, c in ((0.01, 0.1, 'SIL 1', '#fee2e2'), (0.001, 0.01, 'SIL 2', '#fef9c3'), (0.0001, 0.001, 'SIL 3', '#dcfce7')):
    rect(s, X0, ly(hi), X1 - X0, ly(lo) - ly(hi), c, '#d1d5db', 1, 0)
    lab(s, X1 - 10, ly(hi) + 28, nm, A2, 'end', 17, 'bold')
for v, t in ((0.1, '0.1'), (0.01, '0.01'), (0.001, '0.001'), (0.0001, '0.0001')):
    lab(s, X0 - 10, ly(v) + 6, t, INK, 'end', 17)
s.ln(X0, YT, X0, YB, INK, 2); s.ln(X0, YB, X1, YB, INK, 2)
for i, (nm, v, rrf) in enumerate((('1oo1', 0.00876, '114'), ('1oo2', 0.000978, '1022'), ('2oo3', 0.00118, '845'))):
    cx = 250 + i * 150
    rect(s, cx - 40, ly(v), 80, YB - ly(v), A, A2, 2, 0)
    lab(s, cx, ly(v) - 10, f'{v}', A2, 'middle', 17, 'bold')
    lab(s, cx, YB + 26, nm, A2, 'middle', 18, 'bold')
    lab(s, cx, YB + 50, 'RRF ' + rrf, INK, 'middle', 17)
s.box(40, 494, 720, 70, ['β term 0.000876 is about 90 % of the 1oo2 result,', 'so halving β helps more than a better transmitter'], L, A2, size=17)
fig(slug, 'pfdavg-calculation-solved-example-sil-chart',
    'PFDavg calculation solved example chart comparing 1oo1, 1oo2 and 2oo3 with SIL bands',
    'Diagram by Instrumentation Blog of the solved pressure trip: 1oo1 gives 0.00876 in SIL 2, 1oo2 gives 0.000978 in SIL 3 and 2oo3 gives 0.00118.',
    'Solved Example: PFDavg Calculation for a Pressure Trip', s.svg())

# ================= 10. LATCHES =================
slug = 'latches-in-digital-logic-explained'
A, A2, L = '#0d9488', '#134e4a', '#f0fdfa'

def nor(s, x, y, c):
    s.raw(f'<path d="M {x} {y} Q {x+30} {y+30} {x} {y+60} Q {x+60} {y+60} {x+90} {y+30} Q {x+60} {y} {x} {y} Z" fill="{L}" stroke="{c}" stroke-width="2.5"/>')
    circ(s, x + 97, y + 30, 7, '#ffffff', c, 2.5)

s = S(480, 'SR latch circuit with two cross coupled NOR gates, Set and Reset inputs and Q and Q bar outputs')
s.head('SR Latch With Two Cross Coupled NOR Gates', A2)
nor(s, 340, 100, A2); nor(s, 340, 280, A2)
lab(s, 385, 136, 'NOR', A2, 'middle', 17, 'bold'); lab(s, 385, 316, 'NOR', A2, 'middle', 17, 'bold')
s.ln(120, 115, 350, 115, INK, 2.5); lab(s, 110, 121, 'R (Reset)', RED, 'end', 18, 'bold')
s.ln(120, 325, 350, 325, INK, 2.5); lab(s, 110, 331, 'S (Set)', GREEN, 'end', 18, 'bold')
s.ln(444, 130, 640, 130, INK, 2.5); lab(s, 652, 137, 'Q', A2, 'start', 20, 'bold')
s.ln(444, 310, 640, 310, INK, 2.5); lab(s, 652, 317, "Q'", A2, 'start', 20, 'bold')
s.pl([(520, 130), (520, 200), (290, 260), (290, 295), (350, 295)], A, 2.5, False)
s.pl([(520, 310), (520, 240), (290, 180), (290, 145), (350, 145)], A, 2.5, False)
dot(s, 520, 130); dot(s, 520, 310)
lab(s, 560, 226, 'Feedback', A, 'start', 17, 'bold')
lab(s, 560, 250, 'locks the state', A, 'start', 17)
rect(s, 40, 380, 720, 80, L, A2, 2, 10)
lab(s, 400, 412, 'S = 1 sets Q = 1, R = 1 resets Q = 0', A2, 'middle', 18, 'bold')
lab(s, 400, 440, 'S = R = 0 holds, S = R = 1 is forbidden', INK, 'middle', 17)
fig(slug, 'latches-in-digital-logic-sr-latch-nor-diagram',
    'Latches in digital logic: SR latch circuit with cross coupled NOR gates and feedback',
    'Diagram by Instrumentation Blog of an SR latch built from two cross coupled NOR gates, where each output feeds the other gate to hold one stored bit.',
    'How a Latch Holds Its State', s.svg())

s = S(560, 'SR latch truth table flowchart for set, reset, hold and forbidden input cases')
s.head('SR Latch Four Cases Flowchart', A2)
s.box(250, 52, 300, 50, ['Read S and R levels'], L, A2, size=17, bold_first=False)
s.ar(400, 102, 400, 122, A2)
s.dia(400, 164, 280, 80, ['S = 1 and', 'R = 1?'], '#fff7e6', A2, 17)
s.ar(540, 164, 588, 164, A2); lab(s, 564, 154, 'Yes', RED, 'middle', 17, 'bold')
s.box(590, 128, 190, 72, ['Forbidden', 'Q = Q\' = 0'], '#ffffff', RED, size=17)
s.ar(400, 204, 400, 228, A2); lab(s, 412, 222, 'No', A2, 'start', 17, 'bold')
s.dia(400, 270, 280, 80, ['S = 1?'], '#fff7e6', A2, 17)
s.ar(540, 270, 588, 270, A2); lab(s, 564, 260, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(590, 234, 190, 72, ['Set', 'Q = 1, Q\' = 0'], '#ecfdf5', GREEN, size=17)
s.ar(400, 310, 400, 334, A2); lab(s, 412, 328, 'No', A2, 'start', 17, 'bold')
s.dia(400, 376, 280, 80, ['R = 1?'], '#fff7e6', A2, 17)
s.ar(540, 376, 588, 376, A2); lab(s, 564, 366, 'Yes', BLUE, 'middle', 17, 'bold')
s.box(590, 340, 190, 72, ['Reset', 'Q = 0, Q\' = 1'], '#eff6ff', BLUE, size=17)
s.ar(400, 416, 400, 440, A2); lab(s, 412, 434, 'No', A2, 'start', 17, 'bold')
s.box(260, 442, 280, 72, ['Hold', 'Q keeps old value'], L, A2, size=17)
s.pl([(110, 230), (110, 164), (258, 164)], A2, 2, False, '5,4')
s.box(20, 230, 180, 120, ['Avoid S = R = 1:', 'releasing both', 'can leave the', 'latch metastable'], '#ffffff', A2, size=17)
fig(slug, 'latches-in-digital-logic-sr-latch-cases-flowchart',
    'SR latch truth table flowchart for set, reset, hold and forbidden states',
    'Diagram by Instrumentation Blog of the four SR latch cases: S and R both high is forbidden, S high sets, R high resets, and both low holds.',
    'SR Latch Truth Table and Its Four Cases', s.svg())

s = S(540, 'Six latch types compared: SR, gated SR, D, gated D, JK and T latch inputs and behaviour')
s.head('6 Latch Types Compared', A2)
types = [('SR latch', 'S, R', 'set, reset, hold'), ('Gated SR', 'S, R, EN', 'acts only while EN = 1'),
         ('D latch', 'D, EN', 'Q follows D while enabled'), ('Gated D', 'D, EN', 'Qn+1 = EN.D + EN\'.Qn'),
         ('JK latch', 'J, K', 'J = K = 1 toggles'), ('T latch', 'T', 'T = 1 toggles')]
for i, (a, b, c) in enumerate(types):
    col, row = i % 2, i // 2
    x = 30 + col * 380; y = 60 + row * 124
    rect(s, x, y, 360, 108, L if (row + col) % 2 == 0 else '#ffffff', A2, 2, 12)
    num(s, x + 26, y + 30, i + 1, A)
    lab(s, x + 54, y + 36, a, A2, 'start', 19, 'bold')
    lab(s, x + 20, y + 68, 'Inputs: ' + b, INK, 'start', 17)
    lab(s, x + 20, y + 94, c, INK, 'start', 17)
rect(s, 30, 440, 740, 76, '#ffffff', A, 2, 10)
lab(s, 400, 470, 'Latch: level sensitive, follows inputs while enabled', A2, 'middle', 17, 'bold')
lab(s, 400, 498, 'Flip flop: edge sensitive, updates on a clock transition', INK, 'middle', 17)
fig(slug, 'latches-in-digital-logic-types-comparison-infographic',
    'Six latch types compared: SR, gated SR, D, gated D, JK and T latch behaviour',
    'Diagram by Instrumentation Blog of the six latch types with their inputs and behaviour, from the basic SR latch to the toggling JK and T latches.',
    'D Latch, JK Latch, and T Latch Compared', s.svg())


main()
