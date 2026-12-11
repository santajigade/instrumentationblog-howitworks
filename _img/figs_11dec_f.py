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

def dar(s, x1, y1, x2, y2, c=INK, w=2):
    s.raw(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" marker-start="url(#ah)" marker-end="url(#ah)"/>')
HR = '<defs><marker id="hr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="#dc2626"/></marker></defs>'
def har(s, x1, y1, x2, y2, w=2.5):
    s.raw(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#dc2626" stroke-width="{w}" marker-end="url(#hr)"/>')

# ================= 1. Water vapor in instrument air =================
slug = 'water-vapor-in-instrument-air-lines'
A, A2, L = '#0e7490', '#164e63', '#ecfeff'

s = S(540, 'Instrument air system diagram with compressor, drain valve, dryer, moisture trap and air users')
s.head('Instrument Air System: Where Moisture Is Removed', A2)
s.box(20, 80, 130, 70, ['Humid air', 'intake'], '#ffffff', A2, size=17)
s.ar(150, 115, 188, 115, A2)
s.box(190, 80, 150, 70, ['Compressor'], L, A2, size=18)
s.ar(340, 115, 388, 115, A2)
s.box(390, 80, 190, 70, ['Air dryer', 'Refrigerated or', 'desiccant'], A, A2, '#ffffff', 17)
s.pl([(580, 115), (700, 115), (700, 300), (95, 300)], A2, 3, False)
s.ar(660, 300, 610, 300, A2, 3)
lab(s, 330, 288, 'Instrument air header', A2, 'middle', 18, 'bold')
s.ln(265, 150, 265, 171, A2, 2.5); valve_v(s, 265, 182, A2); s.ln(265, 193, 265, 200, A2, 2.5)
s.box(185, 200, 160, 52, ['Manual drain', 'at base'], '#ffffff', A, size=17)
s.ln(650, 300, 650, 328, A2, 2.5)
s.box(570, 330, 160, 60, ['Automatic', 'moisture trap'], '#ffffff', A, size=17)
users = [['Positioner'], ['Pneumatic', 'actuator'], ['Solenoid', 'valve'], ['Purge', 'system']]
for i, u in enumerate(users):
    cx = 95 + i * 145
    s.ar(cx, 300, cx, 408, A2)
    s.box(cx - 65, 410, 130, 64, u, L, A2, size=17)
s.box(20, 494, 760, 36, ['Dew point at least 10 °C below the lowest ambient temperature'], '#ffffff', A2, A2, 17, False, 6)
fig(slug, 'water-vapor-in-instrument-air-lines-system-diagram',
    'Instrument air system diagram with compressor, dryer, drain valve, moisture trap and air users',
    'Diagram by Instrumentation Blog of an instrument air system where the drain valve, dryer and automatic moisture trap remove water before air reaches positioners and actuators.',
    'Practical Ways to Keep Instrument Air Lines Dry', s.svg())

s = S(560, 'Flowchart to choose an instrument air drying method')
s.head('Choosing an Instrument Air Drying Method', A2)
qs = [(110, ['Small system with', 'light moisture?'], ['Manual drain', 'valve']),
      (250, ['Busy header needing', 'continuous drainage?'], ['Automatic', 'moisture trap']),
      (390, ['Cold climate or strict', 'dew point target?'], ['Desiccant', 'dryer'])]
for cy, q, r in qs:
    s.dia(360, cy, 360, 104, q, L, A2, 17)
    s.ar(540, cy, 588, cy, A2); lab(s, 564, cy - 10, 'Yes', GREEN, 'middle', 17, 'bold')
    s.box(590, cy - 34, 190, 68, r, A, A2, '#ffffff', 17)
for cy in (110, 250):
    s.ar(360, cy + 52, 360, cy + 86, A2); lab(s, 372, cy + 76, 'No', RED, 'start', 17, 'bold')
s.ar(360, 442, 360, 470, A2); lab(s, 372, 462, 'No', RED, 'start', 17, 'bold')
s.box(190, 472, 340, 70, ['Refrigerated dryer', 'Moderate need, lower cost'], A, A2, '#ffffff', 17)
fig(slug, 'water-vapor-in-instrument-air-lines-dryer-selection-flowchart',
    'Flowchart to choose instrument air drying: drain valve, moisture trap, refrigerated or desiccant dryer',
    'Diagram by Instrumentation Blog of how the best fit column of the comparison table picks a manual drain, automatic trap, refrigerated dryer or desiccant dryer.',
    'Comparing Instrument Air Drying Methods', s.svg())

s = S(580, 'Causes and effects of water vapor in instrument air lines with the ISA 7.0.01 dew point rule')
s.head('Water Vapor in Instrument Air: Causes and Effects', A2)
lab(s, 160, 68, 'Causes', A2, 'middle', 20, 'bold'); lab(s, 640, 68, 'Effects', A2, 'middle', 20, 'bold')
causes = ['Compressor in humid area', 'Deferred maintenance', 'No air dryer fitted', 'Undersized compressor', 'High ambient temperature']
for i, c in enumerate(causes):
    y = 82 + i * 62
    s.box(20, y, 280, 50, [c], L, A2, size=17, bold_first=False)
    s.ar(300, y + 25, 333, y + 25, A2)
s.box(335, 82, 130, 298, ['Moisture', 'in the', 'air header'], A, A2, '#ffffff', 18)
eff = [['Rust and corrosion', 'Pitted trim and fittings'], ['Water and dust sludge', 'Blocks small tubing'],
       ['Oil contamination', 'Positioner lube lost'], ['Pressure drop', 'Less air at instruments']]
for i, e in enumerate(eff):
    y = 82 + i * 78
    s.ar(465, y + 33, 498, y + 33, A2)
    s.box(500, y, 280, 66, e, '#ffffff', A, size=17)
s.box(20, 400, 760, 64, ['ISA 7.0.01 dew point rule', 'Pressure dew point at least 10 °C below lowest ambient'], A2, A2, '#ffffff', 17)
s.box(20, 482, 370, 76, ['Lowest ambient 5 °C', 'Dew point minus 5 °C or lower'], L, A2, size=17)
s.box(410, 482, 370, 76, ['Lowest ambient minus 10 °C', 'Dew point minus 20 °C or lower'], L, A2, size=17)
fig(slug, 'water-vapor-in-instrument-air-lines-causes-effects-infographic',
    'Water vapor in instrument air lines causes, effects and ISA 7.0.01 dew point rule',
    'Diagram by Instrumentation Blog of the five causes of wet instrument air, the four kinds of damage they create and the ISA 7.0.01 dew point target.',
    'What Causes Water Vapor in Instrument Air Lines?', s.svg())

# ================= 2. Thermal vias =================
slug = 'thermal-vias-pcb-heat-dissipation'
A, A2, L = '#c2410c', '#7c2d12', '#fff7ed'
CU, FR = '#d97706', '#bbf7d0'

s = S(540, 'Thermal vias PCB cross section with exposed pad, plated barrels, inner planes and heat flow')
s.raw(HR)
s.head('Thermal Vias PCB Cross Section and Heat Path', A2)
rect(s, 270, 62, 260, 54, A2, A2, 2, 4)
lab(s, 400, 85, 'QFN power IC', '#ffffff', 'middle', 18, 'bold'); lab(s, 400, 108, 'Die heat', '#ffffff', 'middle', 17)
rect(s, 290, 116, 220, 16, '#9ca3af', INK, 1.5)
lab(s, 262, 130, 'Exposed pad', INK, 'end', 17, 'bold')
rect(s, 80, 142, 560, 196, FR, '#166534', 1.5)
for y, h in ((132, 10), (202, 8), (270, 8), (338, 10)):
    rect(s, 80, y, 560, h, CU, '#92400e', 1)
for x in (325, 375, 425, 475):
    rect(s, x - 9, 132, 18, 216, '#ffffff', '#ffffff', 0)
    rect(s, x - 9, 132, 5, 216, CU, '#92400e', 1); rect(s, x + 4, 132, 5, 216, CU, '#92400e', 1)
    har(s, x, 140, x, 334, 2)
for y in (206, 274):
    har(s, 312, y, 110, y, 3); har(s, 488, y, 620, y, 3)
labels = [(144, 'Top copper'), (182, 'FR4 core'), (212, 'Inner plane'), (248, 'FR4'), (280, 'Inner plane'), (348, 'Bottom copper')]
for y, t in labels: lab(s, 650, y, t, INK, 'start', 17)
dar(s, 62, 132, 62, 348); lab(s, 52, 246, '1.6', INK, 'end', 17, 'bold'); lab(s, 52, 268, 'mm', INK, 'end', 17, 'bold')
for x in (150, 400, 600): har(s, x, 352, x, 386, 3)
lab(s, 400, 410, 'Heat spreads in planes, then leaves to air or heatsink', '#dc2626', 'middle', 18, 'bold')
lab(s, 400, 440, 'Worked example via', A2, 'middle', 18, 'bold')
for i, t in enumerate(['Drill 0.3 mm', 'Plating 25 µm', 'Pitch 1.0 to 1.2 mm']):
    s.box(30 + i * 250, 456, 240, 56, [t], L, A2, size=18)
fig(slug, 'thermal-vias-pcb-cross-section-diagram',
    'Thermal vias PCB cross section showing exposed pad, plated barrels, inner planes and heat flow',
    'Diagram by Instrumentation Blog of a 1.6 mm board where plated via barrels carry heat from the exposed pad down to inner planes and bottom copper.',
    'How Heat Flows Through the Board', s.svg())

s = S(570, 'Thermal via resistance calculation steps for a 0.3 mm drill in a 1.6 mm board')
s.head('Thermal Via Resistance Calculation, Step by Step', A2)
steps = [['Inputs', 'Board 1.6 mm, drill 0.3 mm, plating 25 µm'],
         ['Barrel area A = π × (r outer² minus r inner²)', 'π × (0.150² minus 0.125²) = 0.0216 mm²'],
         ['One via: R via = L ÷ (k × A)', '0.0016 ÷ (385 × 0.0000000216) ≈ 192 °C per W'],
         ['Array: R total = R via ÷ N', '192 ÷ 16 vias ≈ 12.0 °C per W'],
         ['Temperature rise = P × R total', '2 W × 12.0 °C per W ≈ 24.1 °C']]
for i, st in enumerate(steps):
    y = 62 + i * 100
    s.box(120, y, 600, 72, st, L if i % 2 == 0 else '#ffffff', A2, size=18)
    num(s, 84, y + 36, i + 1, A)
    if i < 4: s.ar(420, y + 72, 420, y + 98, A2)
fig(slug, 'thermal-vias-resistance-calculation-flowchart',
    'Thermal via resistance calculation steps for a 0.3 mm drill in a 1.6 mm board',
    'Diagram by Instrumentation Blog of the article worked example: barrel area 0.0216 mm², about 192 °C per W per via and 12 °C per W for 16 vias.',
    'Via Thermal Resistance Formula', s.svg())

s = S(510, 'Chart of thermal via count against array thermal resistance from 1 to 16 vias')
s.head('Thermal Vias Count vs Thermal Resistance', A2)
vals = [(1, 192), (2, 96), (4, 48), (8, 24), (16, 12)]
s.ln(70, 400, 750, 400, INK, 2)
for i, (n, r) in enumerate(vals):
    cx = 140 + i * 130; h = r * 300 / 192
    rect(s, cx - 40, 400 - h, 80, h, A if i < 4 else GREEN, A2, 1.5, 3)
    lab(s, cx, 392 - h, f'{r}', A2, 'middle', 18, 'bold')
    lab(s, cx, 426, f'{n} via' if n == 1 else f'{n} vias', INK, 'middle', 17)
lab(s, 70, 64, 'Array resistance, °C per W', INK, 'start', 17, 'bold')
s.box(430, 70, 350, 80, ['Doubling vias halves R total', 'Spreading resistance limits', 'real gains'], L, A2, size=17)
s.box(120, 446, 560, 48, ['16 vias at 2 W: rise about 24 °C'], A2, A2, '#ffffff', 18)
fig(slug, 'thermal-vias-count-vs-resistance-chart',
    'Chart of thermal via count vs thermal resistance from 1 to 16 vias',
    'Diagram by Instrumentation Blog of the simple model where array resistance falls from 192 to 12 °C per W as vias rise from 1 to 16.',
    'Via Array Calculator', s.svg())

# ================= 3. Process safety vs functional safety =================
slug = 'process-safety-vs-functional-safety'
A, A2, L = '#be123c', '#881337', '#fff1f2'

s = S(560, 'Process safety program containing functional safety, the SIS and its SIFs')
s.head('Process Safety vs Functional Safety: The Layers', A2)
rect(s, 20, 54, 760, 490, L, A2, 2.5, 14)
lab(s, 400, 84, 'Process safety program', A2, 'middle', 20, 'bold')
acts = [['HAZOP', 'study'], ['Risk', 'assessment'], ['LOPA', 'layers check'], ['Mechanical', 'integrity'],
        ['Management', 'of change'], ['Operating', 'procedures'], ['Emergency', 'response'], ['Incident', 'investigation']]
for i, a in enumerate(acts):
    x = 40 + (i % 4) * 185; y = 98 + (i // 4) * 66
    s.box(x, y, 175, 56, a, '#ffffff', A, size=17, bold_first=False)
rect(s, 50, 240, 700, 290, '#ffffff', A, 2.5, 12)
lab(s, 400, 268, 'Functional safety (IEC 61508, IEC 61511)', A, 'middle', 19, 'bold')
rect(s, 80, 282, 640, 236, '#fef2f2', A2, 2, 10)
lab(s, 400, 308, 'Safety Instrumented System (SIS)', A2, 'middle', 18, 'bold')
for i, t in enumerate([['SIF 1', 'High pressure'], ['SIF 2', 'Loss of cooling'], ['SIF 3', 'Low drum level']]):
    s.box(110 + i * 200, 322, 180, 60, t, A, A2, '#ffffff', 17)
lab(s, 400, 410, 'Every SIF has three components', A2, 'middle', 17, 'bold')
for i, t in enumerate(['Sensor', 'Logic solver', 'Final element']):
    s.box(110 + i * 200, 426, 180, 56, [t], '#ffffff', A2, size=17)
    if i < 2: s.ar(290 + i * 200, 454, 308 + i * 200, 454, A2)
fig(slug, 'process-safety-vs-functional-safety-layers-diagram',
    'Process safety vs functional safety diagram showing the SIS and SIFs inside the safety program',
    'Diagram by Instrumentation Blog of process safety as the whole program, with functional safety, the SIS and each SIF as one layer inside it.',
    'Process Safety vs Functional Safety: Side by Side', s.svg())

s = S(600, 'Functional safety lifecycle flowchart from hazard identification to proof testing')
s.head('Functional Safety Lifecycle: 8 Steps', A2)
st = [['1. Hazard identification', 'Find what could go wrong'], ['2. Risk assessment', 'Severity and likelihood'],
      ['3. LOPA', 'Are existing layers enough?'], ['4. SIL assignment', 'Target SIL for each new SIF'],
      ['5. SIF design', 'Pick sensor, logic, final element'], ['6. Verification', 'Design meets requirements'],
      ['7. Validation', 'Works in real plant conditions'], ['8. Operation and proof testing', 'Find hidden faults early']]
ys = [64, 174, 284, 394]
for i in range(4):
    s.box(25, ys[i], 340, 80, st[i], L, A2, size=17)
    if i < 3: s.ar(195, ys[i] + 80, 195, ys[i + 1] - 2, A2)
for j, i in enumerate(range(4, 8)):
    y = ys[3 - j]
    s.box(435, y, 340, 80, st[i], A if i == 7 else '#ffffff', A2, '#ffffff' if i == 7 else A2, 17)
    if j < 3: s.ar(605, y, 605, ys[2 - j] + 82, A2)
s.ar(365, 434, 433, 434, A2)
s.box(120, 506, 560, 60, ['Lifecycle runs until decommissioning'], '#ffffff', A2, size=18)
fig(slug, 'process-safety-vs-functional-safety-lifecycle-flowchart',
    'Functional safety lifecycle flowchart from hazard identification and LOPA to proof testing',
    'Diagram by Instrumentation Blog of the eight safety lifecycle steps, from hazard identification and LOPA through SIF design, verification, validation and proof testing.',
    'The Safety Lifecycle: It Starts Long Before Installation', s.svg())

s = S(550, 'Safety instrumented function components with example and SIL levels 1 to 4')
s.head('SIF Components and Safety Integrity Levels', A2)
comp = [['Sensor', 'Detects the hazard', 'Pressure transmitter', 'high reactor pressure'],
        ['Logic solver', 'Makes the decision', 'Safety PLC checks', 'the trip setpoint'],
        ['Final element', 'Sets the safe state', 'Shutdown valve closes', 'the fuel gas supply']]
for i, c in enumerate(comp):
    s.box(30 + i * 260, 60, 220, 122, c, L if i != 1 else '#ffffff', A2, size=17)
    if i < 2: s.ar(250 + i * 260, 121, 288 + i * 260, 121, A2)
table(s, 40, 210, [(140, 'SIL'), (220, 'Risk reduction'), (360, 'Typical application')],
      [('SIL 1', 'Lowest', 'General process protection'), ('SIL 2', 'Moderate', 'Refinery and chemical'),
       ('SIL 3', 'High', 'High consequence hazards'), ('SIL 4', 'Very high', 'Extremely rare in process')], A, A2, L, 48, 17)
lab(s, 400, 486, 'Required SIL comes from LOPA, not preference', A2, 'middle', 18, 'bold')
lab(s, 400, 518, 'SIL measures one SIF, not the whole plant', INK, 'middle', 17)
fig(slug, 'process-safety-vs-functional-safety-sif-sil-infographic',
    'Safety instrumented function components sensor, logic solver, final element with SIL levels',
    'Diagram by Instrumentation Blog of the three SIF components with the article reactor pressure example and the SIL 1 to SIL 4 risk reduction levels.',
    'SIS, SIF: Explained', s.svg())


main()
