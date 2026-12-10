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
def earth(s, x, y, c=INK):
    s.ln(x - 18, y, x + 18, y, c, 3); s.ln(x - 11, y + 7, x + 11, y + 7, c, 3); s.ln(x - 4, y + 14, x + 4, y + 14, c, 3)
def res_v(s, x, y1, y2, c=INK):
    n = 6; h = (y2 - y1) / n
    pts = [(x, y1)] + [(x + (12 if i % 2 == 0 else -12), y1 + h * (i + 0.5)) for i in range(n)] + [(x, y2)]
    s.pl(pts, c, 2.5, False)
def ind_v(s, x, y1, y2, c=INK, n=4):
    h = (y2 - y1) / n
    d = f'M{x} {y1} ' + ' '.join(f'a{h/2} {h/2} 0 0 1 0 {h}' for _ in range(n))
    s.raw(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="2.5"/>')
def rres(s, x, y, ang, fill='#ffffff', stroke=INK):
    s.raw(f'<rect x="-24" y="-9" width="48" height="18" transform="translate({x},{y}) rotate({ang})" fill="{fill}" stroke="{stroke}" stroke-width="2.5"/>')

# ================= 1. 480V data center =================
slug = '480v-three-phase-data-center-power-distribution'
A, A2, L = '#0f766e', '#134e4a', '#f0fdfa'

s = S(500, '480V three phase data center power distribution compared with the traditional path through a 208V PDU transformer')
s.head('480V Data Center Power Path vs Traditional Path', A2)
XS = [16 + i * 159 for i in range(5)]
lab(s, 16, 78, 'Traditional path', A2, 'start', 19, 'bold')
T1 = [['13 kV', 'Grid supply'], ['480 V', '3 phase', 'facility'], ['208 V', 'PDU', 'transformer'], ['48 V DC', 'Rack PSU', 'rectifier'], ['Under 1 V', 'Chip core', 'board POL']]
for i, t in enumerate(T1):
    if i == 2: s.box(XS[i], 90, 132, 96, t, '#fef2f2', RED, size=17)
    else: s.box(XS[i], 90, 132, 96, t, L, A2, size=17)
    if i < 4: s.ar(XS[i] + 132, 138, XS[i + 1] - 2, 138, A2)
lab(s, XS[2] + 66, 210, 'about 4% loss', RED, 'middle', 17, 'bold')
lab(s, 16, 256, '480V path', A2, 'start', 19, 'bold')
T2 = [['13 kV', 'Grid supply'], ['480 V', '3 phase', 'facility'], ['Removed', 'no 208 V', 'step down'], ['48 V DC', '3 phase PSU', 'rectifier'], ['Under 1 V', 'Chip core', 'board POL']]
for i, t in enumerate(T2):
    if i == 2:
        rect(s, XS[i], 268, 132, 96, '#f9fafb', GREY, 2, 10, '7 5')
        for k, ln in enumerate(t): lab(s, XS[i] + 66, 297 + k * 23, ln, GREY, 'middle', 17, 'bold' if k == 0 else 'normal')
    else: s.box(XS[i], 268, 132, 96, t, L, A2, size=17)
s.ar(XS[0] + 132, 316, XS[1] - 2, 316, A2); s.ar(XS[3] + 132, 316, XS[4] - 2, 316, A2)
s.pl([(XS[1] + 66, 364), (XS[1] + 66, 392), (XS[3] + 66, 392), (XS[3] + 66, 366)], A, 4)
lab(s, (XS[1] + XS[3]) / 2 + 66, 418, '480V 3 phase runs past the PDU straight to the rack PSU', A, 'middle', 17, 'bold')
s.box(16, 436, 768, 50, ['Result: one transformer stage and its roughly 4% loss disappear'], A, A2, '#ffffff', 18)
fig(slug, '480v-three-phase-data-center-power-distribution-pdu-bypass-diagram',
    '480V three phase data center power distribution diagram bypassing the 208V PDU transformer',
    'Diagram by Instrumentation Blog comparing the traditional data center power path through a 208V PDU transformer with 480V three phase fed straight to rack power supplies.',
    'Where the 480V Architecture Diverges', s.svg())

s = S(580, 'Five data center power conversion stages from the 13 kV grid down to under 1 V at the processor core')
s.head('Data Center Power Conversion Stages, Grid to Chip', A2)
ST = [('13 kV', 'Medium voltage grid supply', 'Utility 3 phase power enters the main transformer'),
      ('480 V', 'Step down to facility distribution', '480V 3 phase feeds large equipment and UPS'),
      ('208 V', 'PDU step down to rack voltage', 'Transformer PDU drops 480V to 208V, about 4% loss'),
      ('48 V DC', 'AC to DC rectification at the PSU', 'Rack PSUs rectify AC to a 48V or 54V DC bus'),
      ('Under 1 V', 'Point of load conversion', 'Board converters step 48V through 12V to the core')]
for i, (v, a, b) in enumerate(ST):
    y = 60 + i * 94
    red = i == 2
    rect(s, 20, y, 150, 70, RED if red else A, RED if red else A2, 2, 35)
    lab(s, 95, y + 42, v, '#ffffff', 'middle', 20, 'bold')
    s.box(196, y, 584, 70, [a, b], '#fef2f2' if red else L, RED if red else A2, size=17)
    s.ln(170, y + 35, 196, y + 35, A2, 2)
    if i < 4: s.ar(95, y + 70, 95, y + 92, A2)
lab(s, 400, 560, 'The 480V architecture removes stage 3, the PDU transformer', RED, 'middle', 18, 'bold')
fig(slug, '480v-three-phase-data-center-power-distribution-stages-flowchart',
    'Data center power conversion stages from 13 kV grid to under 1 V at chip level',
    'Diagram by Instrumentation Blog of the five conversion stages in traditional data center power, from 13 kV grid supply through 480V, 208V and 48V DC to the processor core.',
    'The 5 Conversion Stages From Grid to Chip', s.svg())

s = S(540, 'Rack current for a 100 kW rack at 208V, 415V and 480V three phase using I = P divided by root 3 times V times PF')
s.head('100 kW Rack Current at 208V, 415V and 480V', A2)
s.box(150, 54, 500, 62, ['I = P ÷ (√3 × V × PF)', '100 kW rack, unity power factor'], L, A2, size=18)
k = 1.75
for i, (v, amps, c) in enumerate([('208V', 277.6, GREY), ('415V', 139.1, '#5eead4'), ('480V', 120.3, A)]):
    y = 146 + i * 62
    lab(s, 140, y + 29, v + ' 3 phase', INK, 'end', 18, 'bold')
    rect(s, 150, y, amps * k, 42, c, A2, 2, 4)
    lab(s, 150 + amps * k + 12, y + 29, f'≈ {amps:.0f} A', A2, 'start', 18, 'bold')
card(s, 20, 346, 370, ['100,000 ÷ (1.732 × 480)', '*≈ 120 A per conductor', 'handled by 4/0 AWG'], A2, L, 18, 32, '480V example')
card(s, 410, 346, 370, ['Current 125 A to 42 A', 'Copper 96 lbs to 20 lbs', 'Cost $330 to $70'], A2, L, 18, 32, '15 kW, 100 ft: 1 phase to 3 phase')
lab(s, 400, 524, 'Higher voltage delivers the same power at proportionally less current', A2, 'middle', 17, 'bold')
fig(slug, '480v-three-phase-data-center-power-distribution-current-infographic',
    'Data center rack current at 208V, 415V and 480V three phase for a 100 kW rack',
    'Diagram by Instrumentation Blog of the three phase current formula applied to a 100 kW rack, about 120 A at 480V, plus the 15 kW copper weight and cost comparison.',
    'The Current Reduction Math', s.svg())

# ================= 2. PID tuning =================
slug = 'pid-controller-tuning-parameters'
A, A2, L = '#4338ca', '#312e81', '#eef2ff'

s = S(470, 'PID controller block diagram with proportional, integral and derivative terms, control valve, process and transmitter feedback')
s.head('PID Controller Block Diagram in a Control Loop', A2)
lab(s, 52, 206, 'SP', A2, 'middle', 20, 'bold')
s.ar(72, 200, 128, 200, A2)
circ(s, 150, 200, 22, L, A2)
lab(s, 150, 207, 'Σ', A2, 'middle', 20, 'bold')
lab(s, 120, 186, '+', A2, 'middle', 20, 'bold')
s.ln(160, 240, 170, 240, A2, 3)
s.ln(172, 200, 200, 200, A2)
lab(s, 186, 190, 'e', A2, 'middle', 18, 'bold')
s.ln(200, 105, 200, 295, A2)
for y, t in [(70, ['Proportional', 'Kp × error now']), (165, ['Integral', 'sum of error, Ti']), (260, ['Derivative', 'rate of change, Td'])]:
    s.ar(200, y + 35, 218, y + 35, A2)
    s.box(220, y, 190, 70, t, L, A2, size=17)
s.pl([(410, 105), (450, 105), (450, 176)], A2)
s.ar(410, 200, 426, 200, A2)
s.pl([(410, 295), (450, 295), (450, 224)], A2)
circ(s, 450, 200, 22, L, A2)
lab(s, 450, 207, 'Σ', A2, 'middle', 20, 'bold')
s.ar(472, 200, 498, 200, A2)
s.box(500, 170, 130, 60, ['Control', 'valve'], A, A2, '#ffffff', 17)
s.ar(630, 200, 658, 200, A2)
s.box(660, 170, 120, 60, ['Process'], '#ffffff', A2, size=17)
s.pl([(720, 230), (720, 390), (582, 390)], A2)
s.box(400, 360, 180, 60, ['Transmitter'], '#ffffff', A2, size=17)
s.pl([(400, 390), (150, 390), (150, 224)], A2)
lab(s, 162, 320, 'PV', A2, 'start', 18, 'bold')
lab(s, 400, 455, 'Tuning sets Kp, Ti and Td, the PID controller tuning parameters', A2, 'middle', 17, 'bold')
fig(slug, 'pid-controller-tuning-parameters-pid-loop-block-diagram',
    'PID controller block diagram with proportional, integral and derivative terms in a control loop',
    'Diagram by Instrumentation Blog of a PID control loop where the error feeds proportional, integral and derivative terms that drive a control valve, with transmitter feedback.',
    'What Each PID Term Actually Does', s.svg())

s = S(600, 'Ziegler Nichols closed loop tuning flowchart with ultimate gain Ku 4.0 and ultimate period Tu 12 s example')
s.head('Ziegler Nichols Closed Loop Tuning Flowchart', A2)
s.box(150, 56, 500, 56, ['1. Proportional only: Ti at maximum, Td = 0'], L, A2, size=17)
s.ar(400, 112, 400, 138)
s.box(150, 140, 500, 56, ['2. Small setpoint change, raise Kp gradually'], L, A2, size=17)
s.ar(400, 196, 400, 208)
s.dia(400, 255, 340, 90, ['Constant amplitude', 'oscillation?'], '#fff7e6', A2, 17)
s.pl([(230, 255), (110, 255), (110, 168), (148, 168)], A2)
lab(s, 170, 245, 'No', RED, 'middle', 17, 'bold')
s.ar(400, 300, 400, 326)
lab(s, 412, 318, 'Yes', GREEN, 'start', 17, 'bold')
s.box(150, 328, 500, 56, ['3. Record Ku = 4.0 and Tu = 12 s'], L, A2, size=17)
s.ar(400, 384, 400, 404)
s.box(110, 406, 580, 92, ['4. Apply classic PID formulas', 'Kp = 0.6 × 4.0 = 2.4,  Ti = 0.5 × 12 = 6.0 s', 'Td = 0.125 × 12 = 1.5 s'], A, A2, '#ffffff', 17)
s.ar(400, 498, 400, 518)
s.box(150, 520, 500, 56, ['5. Fine tune on the real response'], L, A2, size=17)
fig(slug, 'pid-controller-tuning-parameters-ziegler-nichols-flowchart',
    'Ziegler Nichols closed loop tuning flowchart for PID controller tuning parameters',
    'Diagram by Instrumentation Blog of the four step Ziegler Nichols closed loop method, from proportional only control to Ku 4.0 and Tu 12 s giving Kp 2.4.',
    'How to Calculate PID Controller Tuning Parameters: 4 Steps', s.svg())

s = S(520, 'Ziegler Nichols tuning table for P, PI, classic PID and no overshoot PID with values for Ku 4.0 and Tu 12 s')
s.head('Ziegler Nichols Table for P, PI and PID Types', A2)
s.box(120, 54, 560, 50, ['Example from the article: Ku = 4.0, Tu = 12 s'], L, A2, size=18)
table(s, 20, 122, [(170, 'Type'), (196, 'Kp'), (198, 'Ti'), (196, 'Td')],
      [('P only', '0.5 Ku = 2.0', 'N/A', 'N/A'),
       ('PI', '0.45 Ku = 1.8', '0.833 Tu = 10.0 s', 'N/A'),
       ('Classic PID', '0.6 Ku = 2.4', '0.5 Tu = 6.0 s', '0.125 Tu = 1.5 s'),
       ('No overshoot', '0.2 Ku = 0.8', '0.5 Tu = 6.0 s', '0.333 Tu = 4.0 s')], A, A2, L, 54)
s.box(20, 414, 760, 82, ['Classic PID gives a fast quarter wave decay with some overshoot', 'Use the no overshoot row when overshoot is unacceptable'], A, A2, '#ffffff', 17)
fig(slug, 'pid-controller-tuning-parameters-ziegler-nichols-table-infographic',
    'PID controller types tuning table for P, PI and PID with Ziegler Nichols values',
    'Diagram by Instrumentation Blog of the Ziegler Nichols reference table for P, PI, classic PID and no overshoot PID, worked out for Ku 4.0 and Tu 12 s.',
    'Ziegler Nichols Reference Table', s.svg())

# ================= 3. Grounding techniques =================
slug = 'grounding-techniques-explained'
A, A2, L = '#b45309', '#78350f', '#fffbeb'

s = S(500, 'Equipment grounding diagram with fault current flowing from a live motor frame through the ground conductor back to the grounded transformer neutral')
s.head('Equipment Grounding: Fault Current Path to Earth', A2)
s.box(40, 120, 130, 110, ['Transformer', 'secondary'], L, A2, size=17)
s.ln(170, 145, 300, 145, INK, 3)
lab(s, 235, 135, 'Phase', INK, 'middle', 17, 'bold')
s.box(300, 120, 110, 50, ['Breaker'], '#ffffff', A2, size=17)
rect(s, 560, 100, 180, 160, '#f3f4f6', GREY, 3, 8)
s.pl([(410, 145), (580, 145), (580, 180), (606, 180)], INK, 3, False)
circ(s, 650, 180, 44, '#ffffff', INK)
lab(s, 650, 186, 'Motor', INK, 'middle', 17, 'bold')
s.pl([(694, 180), (704, 170), (714, 190), (724, 170), (740, 180)], RED, 3, False)
lab(s, 650, 88, 'Insulation fault, frame live', RED, 'middle', 17, 'bold')
s.ln(650, 260, 650, 380, GREEN, 4)
lab(s, 664, 320, 'Ground', GREEN, 'start', 17, 'bold')
lab(s, 664, 343, 'conductor', GREEN, 'start', 17, 'bold')
s.ln(105, 230, 105, 380, GREEN, 4)
lab(s, 118, 300, 'Neutral', GREEN, 'start', 17, 'bold')
lab(s, 118, 323, 'grounded', GREEN, 'start', 17, 'bold')
s.ln(105, 380, 650, 380, GREEN, 4)
earth(s, 240, 392, GREEN); s.ln(240, 380, 240, 392, GREEN, 3)
lab(s, 450, 408, 'Ground grid and earth', GREEN, 'middle', 17, 'bold')
s.ar(190, 156, 280, 156, RED, 3)
s.ar(636, 270, 636, 366, RED, 3)
s.ar(560, 368, 300, 368, RED, 3)
s.ar(92, 368, 92, 244, RED, 3)
lab(s, 430, 358, 'Fault current', RED, 'middle', 17, 'bold')
s.box(20, 430, 760, 54, ['Low impedance path lets enough fault current flow, so the breaker trips fast'], A, A2, '#ffffff', 17)
fig(slug, 'grounding-techniques-equipment-fault-path-diagram',
    'Equipment grounding diagram showing fault current path from a motor frame to earth',
    'Diagram by Instrumentation Blog of equipment grounding: an insulation fault makes the motor frame live and fault current returns through the ground conductor so the breaker trips.',
    'How Grounding Works', s.svg())

s = S(550, 'How to select grounding techniques flowchart from system voltage and fault current to solid, resistance or resonant grounding')
s.head('How to Select Grounding Techniques', A2)
STP = [('1. Determine system voltage', 'Low, medium or high voltage'),
       ('2. Estimate fault current', 'Expected earth fault magnitude'),
       ('3. Evaluate process criticality', 'Can the process stop on a fault?'),
       ('4. Select grounding method', 'Sensitivity, staff, IEEE and IEC')]
for i, (a, b) in enumerate(STP):
    y = 60 + i * 86
    s.box(60, y, 360, 56, [a], L, A2, size=17)
    rect(s, 450, y, 330, 56, '#ffffff', A, 2, 10, '6 4')
    lab(s, 615, y + 34, b, A2, 'middle', 17)
    s.ln(420, y + 28, 450, y + 28, A, 2, '4 3')
    if i < 3: s.ar(240, y + 56, 240, y + 84, A2)
s.ln(240, 374, 240, 402, A2); s.ln(140, 402, 660, 402, A2)
for cx, t in [(140, ['Solid', 'LV panels, MCC,', 'buildings']), (400, ['Resistance', 'MV plants, mining,', 'petrochemical']), (660, ['Resonant', 'utility networks,', 'Petersen coil'])]:
    s.ar(cx, 402, cx, 428, A2)
    s.box(cx - 120, 430, 240, 96, t, A if cx == 400 else L, A2, '#ffffff' if cx == 400 else A2, 17)
fig(slug, 'grounding-techniques-selection-flowchart',
    'Grounding techniques selection flowchart from system voltage to solid, resistance or resonant method',
    'Diagram by Instrumentation Blog of how to select grounding techniques: system voltage, fault current and process criticality lead to solid, resistance or resonant grounding.',
    'How to Select the Right Grounding Technique', s.svg())

s = S(580, 'Comparison of grounding techniques: solid, resistance, reactance, resonant and ungrounded neutral with fault current level, plus equipment and instrumentation grounding')
s.head('Grounding Techniques Compared by Fault Current', A2)
COLS = [('Solid', 'High', '#fecaca', ['General LV', 'systems']), ('Resistance', 'Medium', '#fed7aa', ['Industrial', 'plants']),
        ('Reactance', 'Controlled', '#fde68a', ['High', 'voltage']), ('Resonant', 'Very low', '#bbf7d0', ['Utility', 'networks']),
        ('Ungrounded', 'Very low', '#bbf7d0', ['Special', 'applications'])]
for i, (nm, fc, col, use) in enumerate(COLS):
    x = 10 + i * 156; cx = x + 75
    rect(s, x, 56, 150, 340, L, A2, 2, 10)
    dot(s, cx, 82, A2, 6); lab(s, cx + 12, 88, 'N', A2, 'start', 17, 'bold')
    if i == 0: s.ln(cx, 82, cx, 186, INK, 3)
    elif i == 1: s.ln(cx, 82, cx, 106, INK, 3); res_v(s, cx, 106, 160); s.ln(cx, 160, cx, 186, INK, 3)
    elif i in (2, 3): s.ln(cx, 82, cx, 106, INK, 3); ind_v(s, cx, 106, 162, INK, 4); s.ln(cx, 162, cx, 186, INK, 3)
    else:
        s.ln(cx, 82, cx, 112, INK, 3); s.ln(cx, 160, cx, 186, INK, 3)
        lab(s, cx, 142, 'no link', RED, 'middle', 17, 'bold')
    earth(s, cx, 186)
    lab(s, cx, 238, nm, A2, 'middle', 18, 'bold')
    rect(s, x + 10, 254, 130, 44, col, A2, 1.5, 8)
    lab(s, cx, 282, fc, INK, 'middle', 17, 'bold')
    lab(s, cx, 340, use[0], INK, 'middle', 17); lab(s, cx, 364, use[1], INK, 'middle', 17)
s.box(10, 416, 383, 140, ['Equipment grounding', 'Fault current: high', 'Frames to ground grid', 'Protects personnel'], '#ffffff', A2, size=17)
s.box(407, 416, 383, 140, ['Instrumentation grounding', 'Fault current: very small', 'Clean single point ground', 'Cuts noise in PLC and DCS'], '#ffffff', A2, size=17)
fig(slug, 'grounding-techniques-comparison-infographic',
    'Comparison of grounding methods: solid, resistance, reactance, resonant and ungrounded fault current',
    'Diagram by Instrumentation Blog comparing seven grounding techniques by neutral connection, fault current level and main use, from solid grounding to instrumentation grounding.',
    'Comparison of Grounding Techniques', s.svg())

# ================= 4. Thermal effect on sensors =================
slug = 'thermal-effect-on-sensors-zero-span-shift'
A, A2, L = '#be123c', '#881337', '#fff1f2'
A3 = '#0369a1'

s = S(520, 'Thermal effect on sensors: Wheatstone bridge with a zero compensation resistor in one arm and a span compensation resistor in series')
s.head('Thermal Effect on Sensors: Bridge Compensation', A2)
TOP, LEFT, RIGHT, BOT = (330, 100), (190, 240), (470, 240), (330, 380)
for p, q in [(LEFT, TOP), (TOP, RIGHT), (LEFT, BOT), (BOT, RIGHT)]: s.ln(p[0], p[1], q[0], q[1], INK, 2.5)
s.ln(80, 100, 150, 100, INK, 2.5); s.ln(220, 100, 330, 100, INK, 2.5)
rect(s, 150, 88, 70, 24, '#e0f2fe', A3, 2.5, 2)
lab(s, 185, 78, 'Rs', A3, 'middle', 18, 'bold')
s.ln(80, 100, 80, 226, INK, 2.5); s.ln(58, 226, 102, 226, INK, 3); s.ln(68, 238, 92, 238, INK, 5); s.ln(80, 238, 80, 380, INK, 2.5)
s.ln(80, 380, 330, 380, INK, 2.5)
lab(s, 112, 238, 'Vex', INK, 'start', 17, 'bold')
for p in (TOP, LEFT, RIGHT, BOT): dot(s, *p)
rres(s, 277, 153, -45); lab(s, 249, 128, 'R1', INK, 'middle', 17, 'bold')
rres(s, 229, 201, -45, L, A); lab(s, 201, 176, 'Rz', A, 'middle', 18, 'bold')
rres(s, 400, 170, 45); lab(s, 430, 150, 'R2', INK, 'middle', 17, 'bold')
rres(s, 260, 310, 45); lab(s, 230, 340, 'R3', INK, 'middle', 17, 'bold')
rres(s, 400, 310, -45); lab(s, 430, 340, 'R4', INK, 'middle', 17, 'bold')
s.ln(190, 240, 304, 240, INK, 2); s.ln(356, 240, 470, 240, INK, 2)
circ(s, 330, 240, 26, '#ffffff', INK)
lab(s, 330, 247, 'V', INK, 'middle', 19, 'bold')
lab(s, 330, 296, 'Vout', INK, 'middle', 17, 'bold')
s.box(510, 70, 270, 120, ['Rz: zero compensation', 'Temperature sensitive', 'resistor in one arm', 'corrects baseline drift'], L, A, size=17)
s.box(510, 206, 270, 120, ['Rs: span compensation', 'Temperature sensitive', 'resistor in series', 'corrects slope error'], '#e0f2fe', A3, size=17)
s.box(510, 342, 270, 96, ['R1 to R4: bridge', 'as in strain gauge', 'sensors and load cells'], '#ffffff', A2, size=17)
lab(s, 400, 486, 'Resistor values are set by testing across the rated temperature range', A2, 'middle', 17, 'bold')
fig(slug, 'thermal-effect-on-sensors-bridge-compensation-diagram',
    'Thermal effect on sensors bridge circuit with zero and span compensation resistors',
    'Diagram by Instrumentation Blog of a sensor bridge where a temperature sensitive resistor in one arm corrects thermal zero shift and a series resistor corrects span shift.',
    'How Manufacturers Compensate for Thermal Effects', s.svg())

s = S(600, 'Field diagnosis flowchart to tell sensor thermal zero shift from span shift with a two point check')
s.head('Field Diagnosis: Thermal Zero Shift or Span Shift?', A2)
s.box(150, 56, 500, 56, ['Let the whole sensor reach thermal equilibrium'], L, A2, size=17)
s.ar(400, 112, 400, 134)
s.box(150, 136, 500, 56, ['1. Apply a known low input, note the error'], L, A2, size=17)
s.ar(400, 192, 400, 214)
s.box(150, 216, 500, 56, ['2. Apply a known high input, note the error'], L, A2, size=17)
s.ar(400, 272, 400, 288)
s.dia(400, 340, 360, 100, ['3. Similar error at', 'both ends?'], '#fff7e6', A2, 17)
s.pl([(220, 340), (175, 340), (175, 418)], A2)
lab(s, 200, 330, 'Yes', GREEN, 'middle', 17, 'bold')
s.pl([(580, 340), (625, 340), (625, 418)], A2)
lab(s, 602, 330, 'No', RED, 'middle', 17, 'bold')
s.box(20, 420, 310, 92, ['Zero shift', 'Whole curve moved,', 'error constant'], L, A, size=17)
s.box(470, 420, 310, 92, ['Span shift', 'Larger error at the', 'high end, slope moved'], '#e0f2fe', A3, size=17)
s.box(20, 530, 760, 50, ['A one point recalibration leaves a span error only partly fixed'], A, A2, '#ffffff', 17)
fig(slug, 'thermal-effect-on-sensors-zero-or-span-flowchart',
    'Zero shift or span shift field diagnosis flowchart for a sensor two point check',
    'Diagram by Instrumentation Blog of the two point field check: compare errors at a low and a high input to tell thermal zero shift from span shift.',
    'Field Diagnosis: Is It Zero or Span?', s.svg())

s = S(540, 'Sensor output curve showing thermal zero shift as a parallel move and span shift as a slope change, with a 0.3 bar example')
s.head('Thermal Zero Shift vs Span Shift on the Output', A2)
X0, Y0 = 70, 420
s.ln(X0, Y0, 450, Y0, INK, 2.5); s.ln(X0, Y0, X0, 60, INK, 2.5)
s.ln(X0, Y0, 430, 140, GREY, 3, '8 5')
s.ln(X0, 370, 430, 90, A, 4)
s.ln(X0, Y0, 430, 220, A3, 4)
lab(s, 440, 96, 'Zero shift', A, 'start', 17, 'bold')
lab(s, 440, 146, 'Ideal', GREY, 'start', 17, 'bold')
lab(s, 440, 226, 'Span shift', A3, 'start', 17, 'bold')
lab(s, 260, 450, 'Measured input', INK, 'middle', 17)
lab(s, 82, 70, 'Output', INK, 'start', 17)
card(s, 560, 60, 220, ['0.01% FS per °C', '× 30 °C swing', '× 100 bar range', '*= ± 0.3 bar'], A2, L, 18, 34, 'Datasheet example')
lab(s, 670, 296, 'Outdoor 40 °C swing', A2, 'middle', 17)
lab(s, 670, 320, 'gives a larger error', A2, 'middle', 17)
s.box(20, 470, 760, 54, ['Zero shift: error constant over the range.  Span shift: error grows with signal.'], A, A2, '#ffffff', 17)
fig(slug, 'thermal-effect-on-sensors-zero-span-shift-infographic',
    'Sensor zero shift vs span shift output curve with a 0.3 bar thermal error example',
    'Diagram by Instrumentation Blog of a sensor output curve: thermal zero shift moves the whole line up, span shift changes the slope, with a 0.3 bar datasheet example.',
    '2 Types of Thermal Effects on Sensors', s.svg())

#@@MORE@@
# ================= 5. Generator size =================
slug = 'how-to-calculate-generator-size-industrial-load'
A, A2, L = '#15803d', '#14532d', '#f0fdf4'

s = S(510, 'Generator motor starting diagram: diesel engine, alternator, AVR and largest DOL motor start causing voltage dip')
s.head('Generator Motor Starting: Why Undersized Sets Stall', A2)
s.box(20, 90, 150, 80, ['Diesel', 'engine'], L, A2, size=17)
s.ln(170, 124, 210, 124, INK, 3); s.ln(170, 136, 210, 136, INK, 3)
s.box(210, 90, 150, 80, ['Alternator', 'kVA rating'], L, A2, size=17)
s.ln(360, 130, 420, 130, INK, 3)
s.ln(420, 70, 420, 300, INK, 8)
lab(s, 420, 322, 'Bus', INK, 'middle', 17, 'bold')
s.ln(420, 115, 470, 115, INK, 3)
s.box(470, 75, 310, 80, ['Running loads', 'steady, thermal limit'], '#ffffff', A2, size=17)
s.ln(420, 245, 470, 245, RED, 3)
s.box(470, 190, 310, 110, ['Largest motor, DOL start', '5 to 7 × running current', 'at a very low power factor'], '#fef2f2', RED, size=17)
s.box(210, 220, 150, 80, ['AVR and', 'excitation'], '#ffffff', A2, size=17)
s.ar(420, 280, 362, 280, A2)
s.ar(285, 220, 285, 172, A2)
for i, t in enumerate([['1. Motor starts', 'current surges,', 'voltage sags'], ['2. Excitation draws', 'more field current', 'to recover voltage'], ['3. If it cannot,', 'voltage collapses,', 'engine stalls']]):
    x = 20 + i * 260
    s.box(x, 346, 240, 96, t, A if i == 2 else L, A2, '#ffffff' if i == 2 else A2, 17)
    if i < 2: s.ar(x + 240, 394, x + 258, 394, A2)
lab(s, 400, 482, 'Keep voltage dip during the largest motor start below 15 to 20%', RED, 'middle', 18, 'bold')
fig(slug, 'calculate-generator-size-motor-starting-voltage-dip-diagram',
    'Generator motor starting diagram showing current surge, voltage dip and excitation recovery',
    'Diagram by Instrumentation Blog of why undersized generators stall: a DOL motor start draws 5 to 7 times running current, the voltage sags and the excitation struggles to recover.',
    'Why Undersized Generators Stall', s.svg())

s = S(630, 'Calculate generator size flowchart with 350 kW MCC, 0.6 diversity, 262.5 kVA running, 720 kVA starting and 875 kVA selected')
s.head('Calculate Generator Size: 5 Steps, Worked Example', A2)
s.box(120, 56, 560, 60, ['1. List every load', '350 kW MCC, largest motor 100 kW'], L, A2, size=17)
s.ar(400, 116, 400, 138)
s.box(120, 140, 560, 60, ['2. Apply diversity and power factor', '350 × 0.6 = 210 kW, ÷ 0.8 = 262.5 kVA'], L, A2, size=17)
s.ar(400, 200, 400, 222)
s.box(120, 224, 560, 60, ['3. Starting kVA of the largest motor', '100 kW × SCR 6 × 1.2 = 720 kVA'], L, A2, size=17)
s.ar(400, 284, 400, 296)
s.dia(400, 344, 360, 92, ['4. Starting kVA larger', 'than running kVA?'], '#fff7e6', A2, 17)
s.ar(580, 344, 618, 344, A2); lab(s, 598, 334, 'No', RED, 'middle', 17, 'bold')
s.box(620, 314, 160, 60, ['Running', 'kVA governs'], '#ffffff', A2, size=17)
s.ar(400, 390, 400, 414); lab(s, 412, 408, 'Yes', GREEN, 'start', 17, 'bold')
s.box(200, 416, 400, 52, ['Starting governs: 720 kVA'], '#fef2f2', RED, size=17)
s.ar(400, 468, 400, 494)
s.pl([(700, 374), (700, 526), (682, 526)], A2)
s.box(120, 496, 560, 60, ['5. Derate for site, add spare capacity', 'select 875 kVA with margin'], A, A2, '#ffffff', 17)
lab(s, 400, 600, 'Altitude: about 3 to 4% per 1000 ft for naturally aspirated diesel', A2, 'middle', 17, 'bold')
fig(slug, 'calculate-generator-size-5-steps-flowchart',
    'Calculate generator size flowchart with 350 kW MCC, 720 kVA starting and 875 kVA result',
    'Diagram by Instrumentation Blog of the five generator sizing steps worked through for a 350 kW MCC: 262.5 kVA running, 720 kVA starting, 875 kVA selected.',
    'The 5 Steps to Calculate Generator Size', s.svg())

s = S(516, 'Generator starting multiplier by motor starting method: DOL 2 to 3 times, soft starter 1.2 to 1.3 times, VFD 1.1 to 1.15 times motor kW')
s.head('Generator Starting Multiplier by Starting Method', A2)
k, X0 = 150, 240
for i, (nm, lo, hi, txt, c) in enumerate([('DOL start', 2.0, 3.0, '2 to 3 ×', RED), ('Soft starter', 1.2, 1.3, '1.2 to 1.3 ×', '#f59e0b'), ('VFD', 1.1, 1.15, '1.1 to 1.15 ×', A)]):
    y = 72 + i * 66
    lab(s, X0 - 12, y + 29, nm, INK, 'end', 18, 'bold')
    rect(s, X0, y, lo * k, 44, c, A2, 2, 4)
    rect(s, X0 + lo * k, y, (hi - lo) * k, 44, '#ffffff', c, 2, 0, '6 4')
    lab(s, X0 + hi * k + 10, y + 29, txt, A2, 'start', 18, 'bold')
s.ln(X0, 280, X0 + 3 * k, 280, INK, 2)
for m in range(4):
    s.ln(X0 + m * k, 280, X0 + m * k, 288, INK, 2); lab(s, X0 + m * k, 308, str(m), INK, 'middle', 17)
lab(s, X0 + 1.5 * k, 334, 'Starting demand as a multiple of motor kW', INK, 'middle', 17)
card(s, 20, 356, 370, ['DOL: 0.15 to 0.30 lagging', 'Soft starter: improved', 'VFD: best of the three'], A2, L, 18, 32, 'Starting power factor')
card(s, 410, 356, 370, ['Naturally aspirated: 3 to 4%', 'Turbocharged: 1 to 2%', 'Hot site: maker curve'], A2, L, 18, 32, 'Derating per 1000 ft')
fig(slug, 'calculate-generator-size-starting-method-infographic',
    'Generator sizing multiplier for DOL, soft starter and VFD motor starting methods',
    'Diagram by Instrumentation Blog of starting multipliers for generator sizing: DOL 2 to 3 times motor kW, soft starter 1.2 to 1.3 and VFD 1.1 to 1.15, plus altitude derating.',
    'Starting Multiplier by Motor Starting Method', s.svg())

# ================= 6. Thermowell types =================
slug = 'thermowell-types-explained'
A, A2, L = '#a21caf', '#701a75', '#fdf4ff'
STEEL = '#e5e7eb'

def stem(s, c, kind):
    rect(s, c - 50, 70, 100, 30, '#d1d5db', A2, 2.5, 3)
    if kind == 'straight':
        d = f'M{c-22} 100 L{c-22} 370 Q{c-22} 386 {c} 386 Q{c+22} 386 {c+22} 370 L{c+22} 100 Z'
    elif kind == 'tapered':
        d = f'M{c-28} 100 L{c-14} 372 Q{c-14} 386 {c} 386 Q{c+14} 386 {c+14} 372 L{c+28} 100 Z'
    else:
        d = f'M{c-28} 100 L{c-28} 250 L{c-14} 264 L{c-14} 372 Q{c-14} 386 {c} 386 Q{c+14} 386 {c+14} 372 L{c+14} 264 L{c+28} 250 L{c+28} 100 Z'
    s.raw(f'<path d="{d}" fill="{STEEL}" stroke="{A2}" stroke-width="2.5"/>')
    rect(s, c - 5, 100, 10, 262, '#ffffff', GREY, 1.5, 3)

s = S(560, 'Thermowell types: straight, tapered and stepped stem profiles with bore, root and tip compared')
s.head('Thermowell Types: Straight, Tapered and Stepped', A2)
for c, kind in [(140, 'straight'), (400, 'tapered'), (660, 'stepped')]: stem(s, c, kind)
s.ln(145, 200, 186, 190, GREY, 1.5); lab(s, 190, 196, 'Bore', GREY, 'start', 17, 'bold')
s.ln(196, 85, 220, 85, GREY, 1.5); lab(s, 224, 91, 'Connection', GREY, 'start', 17, 'bold')
s.ln(428, 130, 452, 130, GREY, 1.5); lab(s, 456, 136, 'Wide root', GREY, 'start', 17, 'bold')
s.ln(414, 370, 452, 370, GREY, 1.5); lab(s, 456, 376, 'Small tip', GREY, 'start', 17, 'bold')
s.ln(688, 252, 712, 252, GREY, 1.5); lab(s, 716, 258, 'Step', GREY, 'start', 17, 'bold')
for c, nm, ls in [(140, 'Straight', ['Slowest response', 'Highest strength', 'Highest drag']),
                  (400, 'Tapered', ['Good response', 'Most widely used', 'Moderate drag']),
                  (660, 'Stepped', ['Fastest response', 'Weakest at step', 'Lowest drag'])]:
    lab(s, c, 420, nm, A2, 'middle', 20, 'bold')
    for j, t in enumerate(ls): lab(s, c, 448 + j * 24, t, INK, 'middle', 17)
s.box(20, 512, 760, 40, ['Twisted square stem breaks up vortices for longer insertion'], A, A2, '#ffffff', 17)
fig(slug, 'thermowell-types-straight-tapered-stepped-diagram',
    'Thermowell types diagram of straight, tapered and stepped stem profiles with bore',
    'Diagram by Instrumentation Blog of the three thermowell stem profiles, straight, tapered and stepped, compared for thermal response, strength and drag force.',
    'The Three Thermowell Stem Profiles', s.svg())

s = S(600, 'Thermowell wake frequency check flowchart with Strouhal equation fw = St x V / d and ASME PTC 19.3 TW frequency ratio below 0.80')
s.head('Thermowell Wake Frequency Check Flowchart', A2)
s.box(120, 56, 560, 60, ['1. Get fluid velocity V and tip diameter d', 'from process data and the thermowell'], L, A2, size=17)
s.ar(400, 116, 400, 138)
s.box(120, 140, 560, 60, ['2. Wake frequency fw = St × V ÷ d', 'St about 0.22 for a cylinder'], L, A2, size=17)
s.ar(400, 200, 400, 222)
s.box(120, 224, 560, 60, ['3. Natural frequency fn from material,', 'dimensions and insertion length'], L, A2, size=17)
s.ar(400, 284, 400, 296)
s.dia(400, 348, 400, 100, ['fw ÷ fn below 0.80 and', 'stress within limit?'], '#fff7e6', A2, 17)
s.pl([(200, 348), (165, 348), (165, 430)], A2); lab(s, 184, 338, 'Yes', GREEN, 'middle', 17, 'bold')
s.pl([(600, 348), (625, 348), (625, 430)], A2); lab(s, 612, 338, 'No', RED, 'middle', 17, 'bold')
s.box(20, 432, 290, 96, ['Pass', 'Install to', 'ASME PTC 19.3 TW'], '#ecfdf5', GREEN, size=17)
s.box(470, 432, 310, 140, ['Fail: change design', 'Shorter U length', 'Larger root diameter', 'Twisted square stem', 'then recheck'], '#fef2f2', RED, size=17)
fig(slug, 'thermowell-types-wake-frequency-check-flowchart',
    'Thermowell wake frequency check flowchart using the Strouhal formula and ASME PTC 19.3 TW ratio',
    'Diagram by Instrumentation Blog of the thermowell wake frequency check: Strouhal wake frequency against natural frequency, with a ratio below 0.80 to pass ASME PTC 19.3 TW.',
    'Von Karman Vortex Shedding: Why It Can Destroy a Thermowell', s.svg())

s = S(500, 'Thermowell process connection types compared: threaded, flanged, weld in and Van Stone with pressure ratings')
s.head('Thermowell Process Connection Types Compared', A2)
CONN = [('Threaded, NPT or BSP', ['Up to Class 600, 100 bar typical', 'Pro: easiest to install, remove', 'Con: thread can corrode, seize']),
        ('Flanged', ['Class 150 to 2500, up to 420 bar', 'Pro: highest pressure, toxic duty', 'Con: costly, needs mating flange']),
        ('Socket weld or weld in', ['All pressures, pipe rating limit', 'Pro: no gasket, no leak path', 'Con: cut out, hot work to replace']),
        ('Van Stone, lap joint', ['Up to Class 600 typical', 'Pro: exotic stem, carbon steel ring', 'Con: stem to ring joint is weak'])]
for i, (nm, ls) in enumerate(CONN):
    x = 15 + (i % 2) * 395; y = 56 + (i // 2) * 220
    rect(s, x, y, 375, 204, L, A2, 2.5, 12)
    lab(s, x + 20, y + 40, nm, A2, 'start', 19, 'bold')
    for j, t in enumerate(ls):
        if len(t) * 0.55 * 17 > 345: WARN.append(f'conn overflow {t}')
        lab(s, x + 20, y + 112 + j * 34, t, INK if j == 0 else (GREEN if j == 1 else RED), 'start', 17, 'bold' if j == 0 else 'normal')
    ix, iy = x + 315, y + 20
    s.ln(ix - 30, iy + 44, ix + 30, iy + 44, GREY, 4)
    rect(s, ix - 8, iy + 4, 16, 58, STEEL, A2, 2, 2)
    if i == 0:
        for k2 in range(4): s.ln(ix - 11, iy + 12 + k2 * 8, ix + 11, iy + 16 + k2 * 8, A2, 1.5)
    elif i == 1: rect(s, ix - 26, iy + 28, 52, 10, '#d1d5db', A2, 2, 1)
    elif i == 2:
        poly(s, [(ix - 8, iy + 44), (ix - 18, iy + 44), (ix - 8, iy + 34)], A, A2, 1.5)
        poly(s, [(ix + 8, iy + 44), (ix + 18, iy + 44), (ix + 8, iy + 34)], A, A2, 1.5)
    else:
        rect(s, ix - 26, iy + 28, 18, 10, '#d1d5db', A2, 2, 1); rect(s, ix + 8, iy + 28, 18, 10, '#d1d5db', A2, 2, 1)
fig(slug, 'thermowell-types-process-connections-infographic',
    'Thermowell process connection types: threaded, flanged, weld in and Van Stone pressure ratings',
    'Diagram by Instrumentation Blog comparing the four thermowell process connections, threaded, flanged, weld in and Van Stone, by pressure rating, advantage and limitation.',
    'The Four Process Connection Types', s.svg())

# ================= 7. Thermocouple drift =================
slug = 'thermocouple-drift-causes-prevention'
A, A2, L = '#0e7490', '#164e63', '#ecfeff'
ORG = '#ea580c'

s = S(540, 'Thermocouple drift diagram: aged inhomogeneous wire in the temperature gradient zone through a furnace wall generates the EMF error')
s.head('Thermocouple Drift: Aged Wire in the Gradient Zone', A2)
rect(s, 20, 90, 280, 200, '#fee2e2', '#fecaca', 1, 0)
lab(s, 150, 130, 'Hot zone, furnace', RED, 'middle', 17, 'bold')
rect(s, 270, 86, 200, 370, '#cffafe', A, 2, 0, '8 5')
lab(s, 370, 80, 'Gradient zone: EMF made here', A2, 'middle', 17, 'bold')
rect(s, 300, 100, 60, 180, '#d1d5db', GREY, 2, 0)
lab(s, 330, 300, 'Wall', GREY, 'middle', 17, 'bold')
lab(s, 560, 130, 'Ambient side', A2, 'middle', 17, 'bold')
rect(s, 60, 182, 560, 36, '#f3f4f6', GREY, 2.5, 18)
s.ln(78, 193, 620, 193, RED, 3); s.ln(78, 207, 620, 207, BLUE, 3)
s.ln(290, 193, 420, 193, ORG, 7); s.ln(290, 207, 420, 207, ORG, 7)
dot(s, 76, 200, INK, 8)
lab(s, 76, 172, 'Junction', INK, 'middle', 17, 'bold')
s.box(620, 176, 90, 48, ['Head'], L, A2, size=17)
lab(s, 415, 246, 'Aged wire', ORG, 'middle', 17, 'bold')
s.pl([(60, 330), (270, 330), (470, 430), (620, 430)], RED, 3, False)
lab(s, 165, 320, 'Temperature', RED, 'middle', 17, 'bold')
lab(s, 545, 420, 'Low', RED, 'middle', 17, 'bold')
s.box(20, 470, 760, 54, ['Changing immersion depth moves the aged wire, so the reading shifts'], A, A2, '#ffffff', 17)
fig(slug, 'thermocouple-drift-temperature-gradient-diagram',
    'Thermocouple drift diagram showing aged wire in the temperature gradient zone of a furnace',
    'Diagram by Instrumentation Blog of why thermocouple drift lives in the wire, not the tip: aged wire inside the temperature gradient zone through the furnace wall changes the EMF.',
    'What Is Thermocouple Drift?', s.svg())

s = S(620, 'Thermocouple recalibration interval flowchart: drift 0.8 C after 6 months, rate 0.13 C per month, 18.8 months to 2.5 C limit, check every 9.4 months')
s.head('Thermocouple Drift Recalibration Interval Flowchart', A2)
s.box(180, 56, 440, 60, ['1. Record drift at each check', '0.8 °C found after 6 months'], L, A2, size=17)
s.ar(400, 116, 400, 126)
s.dia(400, 170, 340, 84, ['Drift ≥ allowed', 'error of 2.5 °C?'], '#fff7e6', A2, 17)
s.ar(570, 170, 618, 170, A2); lab(s, 594, 160, 'Yes', RED, 'middle', 17, 'bold')
s.box(620, 140, 160, 60, ['Replace or', 'recalibrate now'], '#fef2f2', RED, size=17)
s.ar(400, 212, 400, 238); lab(s, 412, 232, 'No', GREEN, 'start', 17, 'bold')
s.box(180, 240, 440, 60, ['2. Drift rate = 0.8 ÷ 6', '= 0.13 °C per month'], L, A2, size=17)
s.ar(400, 300, 400, 322)
s.box(180, 324, 440, 60, ['3. Months to limit = 2.5 ÷ 0.1333', '= 18.8 months'], L, A2, size=17)
s.ar(400, 384, 400, 406)
s.box(180, 408, 440, 60, ['4. Check interval = 18.8 ÷ 2', '= 9.4 months'], A, A2, '#ffffff', 17)
s.ar(400, 468, 400, 490)
s.box(180, 492, 440, 60, ['5. Record each check and', 'update the drift history'], L, A2, size=17)
lab(s, 400, 590, 'Halving the time gives margin, since drift often speeds up with age', A2, 'middle', 17, 'bold')
fig(slug, 'thermocouple-drift-recalibration-interval-flowchart',
    'Thermocouple recalibration interval flowchart from drift rate with a 9.4 month example',
    'Diagram by Instrumentation Blog of estimating a thermocouple check interval from recorded drift: 0.8 °C in 6 months reaches the 2.5 °C limit in 18.8 months.',
    'Estimating Recalibration Interval From Drift', s.svg())

s = S(600, 'Type K vs Type N thermocouple drift: short range ordering band 200 to 600 C and NPL 1200 C 500 hour study results')
s.head('Thermocouple Drift: Type K vs Type N Stability', A2)
X0, k = 60, 680 / 1200
rect(s, X0 + 200 * k, 80, 400 * k, 46, '#fed7aa', ORG, 2, 6)
lab(s, X0 + 400 * k, 109, 'K ordering, up to 5 °C', '#7c2d12', 'middle', 17, 'bold')
rect(s, X0 + 800 * k, 80, 400 * k, 46, '#fecaca', RED, 2, 6)
lab(s, X0 + 1000 * k, 109, 'Oxidation in air', '#7f1d1d', 'middle', 17, 'bold')
s.ln(X0, 146, X0 + 680, 146, INK, 2)
for t in range(0, 1201, 200):
    s.ln(X0 + t * k, 146, X0 + t * k, 154, INK, 2); lab(s, X0 + t * k, 174, str(t), INK, 'middle', 17)
lab(s, 400, 200, 'Temperature, °C', INK, 'middle', 17)
lab(s, 400, 240, 'NPL study, 500 hours at 1200 °C, average drift', A2, 'middle', 18, 'bold')
s.ln(80, 262, 720, 262, INK, 2)
lab(s, 76, 268, '0', INK, 'end', 17)
for x, nm, v, c in [(150, 'Type K', 2.3, ORG), (340, 'Conventional N', 2.7, '#f59e0b'), (530, 'Dual wall N', 0.9, A)]:
    rect(s, x, 262, 120, v * 50, c, A2, 2, 2)
    lab(s, x + 60, 262 + v * 50 + 24, f'minus {v} °C', A2, 'middle', 17, 'bold')
    lab(s, x + 60, 458, nm, INK, 'middle', 17, 'bold')
for i, t in enumerate([['± 0.5 °C', 'Type N cycling'], ['10 to 15%', 'Type N premium'], ['Up to 300%', 'longer than K']]):
    s.box(20 + i * 257, 486, 245, 86, t, L if i != 1 else '#ffffff', A2, size=18)
fig(slug, 'thermocouple-drift-type-k-vs-type-n-infographic',
    'Type K vs Type N thermocouple stability at 1200 °C with short range ordering band',
    'Diagram by Instrumentation Blog of thermocouple drift data: the Type K ordering band from 200 to 600 °C and NPL drift results after 500 hours at 1200 °C.',
    'How Fast Does a Thermocouple Drift?', s.svg())

# ================= 8. Magnetostrictive level transmitter =================
slug = 'magnetostrictive-level-transmitter-working'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'

def badge(s, x, y, n, c): circ(s, x, y, 14, c, c, 1); lab(s, x, y + 6, str(n), '#ffffff', 'middle', 17, 'bold')

s = S(560, 'Magnetostrictive level transmitter diagram with head, waveguide probe, float with ring magnet, damping element, current pulse and torsional wave')
s.head('Magnetostrictive Level Transmitter: How It Measures', A2)
rect(s, 40, 300, 220, 240, '#ddd6fe', '#ddd6fe', 0, 0)
rect(s, 40, 150, 220, 390, 'none', A2, 3, 4)
rect(s, 100, 136, 100, 14, '#d1d5db', A2, 2, 1)
s.box(110, 72, 80, 64, ['Head'], L, A2, size=17)
rect(s, 143, 150, 14, 370, '#e5e7eb', A2, 2, 2)
rect(s, 143, 504, 14, 16, INK, INK, 1, 1)
rect(s, 116, 286, 68, 28, A, A2, 2, 6)
rect(s, 143, 286, 14, 28, '#e5e7eb', A2, 1.5, 0)
s.ar(126, 160, 126, 278, BLUE, 3)
s.ar(174, 280, 174, 160, RED, 3)
badge(s, 222, 104, 1, A2); badge(s, 95, 220, 2, A2); badge(s, 216, 300, 3, A2); badge(s, 190, 512, 4, A2)
s.ar(290, 156, 290, 296, INK, 2); s.ar(290, 296, 290, 156, INK, 2)
s.ar(290, 304, 290, 538, INK, 2); s.ar(290, 538, 290, 304, INK, 2)
s.ar(350, 156, 350, 538, INK, 2); s.ar(350, 538, 350, 156, INK, 2)
lab(s, 302, 232, 'd', INK, 'start', 20, 'bold'); lab(s, 302, 426, 'L', INK, 'start', 20, 'bold'); lab(s, 362, 350, 'H', INK, 'start', 20, 'bold')
for i, t in enumerate(['Head: pulse, pickup, timing', 'Waveguide in the probe tube', 'Float with ring magnet', 'Damping element at the end']):
    badge(s, 420, 84 + i * 36, i + 1, A2); lab(s, 444, 90 + i * 36, t, INK, 'start', 17)
s.ln(410, 236, 450, 236, BLUE, 3); lab(s, 460, 242, 'Current pulse, down', BLUE, 'start', 17, 'bold')
s.ln(410, 268, 450, 268, RED, 3); lab(s, 460, 274, 'Torsional wave, up', RED, 'start', 17, 'bold')
s.box(400, 300, 380, 170, ['Example from the article', 'd = v × t = 2800 m/s × 1000 µs', 'd = 2800 mm, H = 4000 mm', 'L = H minus d = 1200 mm', '4 + 16 × 1200 ÷ 3500 = 9.49 mA'], L, A2, size=17)
lab(s, 590, 510, 'Twist forms only at the float', A2, 'middle', 17, 'bold')
fig(slug, 'magnetostrictive-level-transmitter-float-waveguide-diagram',
    'Magnetostrictive level transmitter diagram with float, waveguide, pickup and current pulse',
    'Diagram by Instrumentation Blog of a magnetostrictive level transmitter: a current pulse meets the float magnet field, the waveguide twists and the wave returns to the head.',
    'What Is a Magnetostrictive Level Transmitter?', s.svg())

s = S(640, 'Magnetostrictive level working principle flowchart from current pulse to torsional wave, pickup and 4 to 20 mA output')
s.head('How a Magnetostrictive Level Transmitter Works', A2)
STP = [['1. Current pulse', 'Head sends a short pulse down the waveguide'],
       ['2. Magnetic interaction', 'Pulse field meets float field, wire twists'],
       ['3. Torsional wave', 'Twist travels to the head at about 2800 m/s'],
       ['4. Pickup sensor', 'Piezo ceramic or coil turns wave into signal'],
       ['5. Time to level', 'd = v × t, L = H minus d, 4 to 20 mA output']]
for i, t in enumerate(STP):
    y = 56 + i * 88
    s.box(120, y, 560, 64, t, L, A2, size=17)
    if i < 4: s.ar(400, y + 64, 400, y + 86, A2)
s.ar(400, 472, 400, 494, A2)
s.box(60, 496, 680, 110, ['Example: t = 1000 µs, v = 2800 m/s', 'd = 2800 mm, L = 4000 minus 2800 = 1200 mm', 'Output = 4 + 16 × 1200 ÷ 3500 = 9.49 mA'], A, A2, '#ffffff', 18)
fig(slug, 'magnetostrictive-level-transmitter-working-steps-flowchart',
    'Magnetostrictive level working principle flowchart from current pulse to 4 to 20 mA output',
    'Diagram by Instrumentation Blog of the five working steps of a magnetostrictive level transmitter, ending with the 1000 µs example that gives 1200 mm and 9.49 mA.',
    'How It Works in 5 Simple Steps', s.svg())

s = S(590, 'Two float interface level measurement example: 700 and 1100 microsecond returns give 2040 mm total level, 920 mm interface and 1120 mm oil layer')
s.head('Two Float Interface Level Measurement Example', A2)
TOP, BOT = 110, 560
sc = (BOT - TOP) / 4000
yl = TOP + 1960 * sc; yi = TOP + 3080 * sc
rect(s, 40, yl, 200, yi - yl, '#fde68a', '#fde68a', 0, 0)
rect(s, 40, yi, 200, BOT - yi, '#bfdbfe', '#bfdbfe', 0, 0)
rect(s, 40, TOP, 200, BOT - TOP, 'none', A2, 3, 4)
rect(s, 133, TOP, 14, BOT - TOP - 10, '#e5e7eb', A2, 2, 2)
rect(s, 108, yl - 14, 64, 28, A, A2, 2, 6); rect(s, 133, yl - 14, 14, 28, '#e5e7eb', A2, 1.5, 0)
rect(s, 108, yi - 14, 64, 28, '#1d4ed8', A2, 2, 6); rect(s, 133, yi - 14, 14, 28, '#e5e7eb', A2, 1.5, 0)
badge(s, 205, yl, 1, A); badge(s, 205, yi, 2, '#1d4ed8')
lab(s, 75, (yl + yi) / 2 + 6, 'Oil', '#92400e', 'middle', 18, 'bold')
lab(s, 80, (yi + BOT) / 2 + 6, 'Water', '#1e3a8a', 'middle', 18, 'bold')
lab(s, 140, 96, 'H = 4000 mm', INK, 'middle', 17, 'bold')
card(s, 290, 64, 490, ['d = 2800 × 700 ÷ 1000 = 1960 mm', '*Total level = 4000 minus 1960 = 2040 mm'], A2, L, 18, 32, '1. Top float, return after 700 µs')
card(s, 290, 200, 490, ['d = 2800 × 1100 ÷ 1000 = 3080 mm', '*Interface = 4000 minus 3080 = 920 mm'], '#1e3a8a', '#eff6ff', 18, 32, '2. Interface float, after 1100 µs')
s.box(290, 340, 490, 70, ['Oil layer = 2040 minus 920', '= 1120 mm for draw off control'], A, A2, '#ffffff', 18)
s.box(290, 428, 490, 70, ['Interface float sits between densities,', 'SG difference as low as 0.03'], '#ffffff', A2, size=17)
fig(slug, 'magnetostrictive-level-transmitter-interface-infographic',
    'Two float interface level measurement example with 2040 mm level and 920 mm interface',
    'Diagram by Instrumentation Blog of the separator interface example: returns at 700 and 1100 µs give 2040 mm total level, 920 mm interface and a 1120 mm oil layer.',
    'Second Worked Example: Separator Interface', s.svg())

# ================= 9. Orifice flowmeter rangeability =================
slug = 'orifice-flowmeter-rangeability'
A, A2, L = '#1d4ed8', '#1e3a8a', '#eff6ff'

s = S(520, 'Orifice flowmeter rangeability diagram: orifice plate in a pipe, HP and LP taps to a DP transmitter, square root extraction and flow equation')
s.head('Orifice Flowmeter Rangeability: DP Flow Setup', A2)
lab(s, 400, 72, 'Range: 0 to 10 MMscfd = 0 to 100 inH2O', A2, 'middle', 17, 'bold')
rect(s, 20, 140, 760, 80, '#dbeafe', A2, 0, 0)
s.ln(20, 140, 780, 140, A2, 4); s.ln(20, 220, 780, 220, A2, 4)
rect(s, 352, 120, 16, 34, INK, INK, 1, 0); rect(s, 352, 206, 16, 34, INK, INK, 1, 0)
lab(s, 120, 172, 'Flow Q', A2, 'middle', 17, 'bold')
s.ar(60, 192, 200, 192, A2, 3)
lab(s, 360, 112, 'Orifice plate', INK, 'middle', 17, 'bold')
s.ln(320, 222, 320, 300, RED, 3); s.ln(400, 222, 400, 300, GREEN, 3)
lab(s, 308, 266, 'HP', RED, 'end', 17, 'bold'); lab(s, 412, 266, 'LP', GREEN, 'start', 17, 'bold')
s.box(290, 300, 140, 60, ['DP', 'transmitter'], L, A2, size=17)
s.ar(430, 330, 478, 330, A2)
s.box(480, 300, 170, 60, ['Square root', 'extraction'], '#ffffff', A2, size=17)
s.ar(650, 330, 688, 330, A2)
lab(s, 735, 336, 'Flow', A2, 'middle', 18, 'bold')
s.box(20, 390, 760, 110, ['Q = Cf × Ao × √(dP ÷ ρ)', 'Flow follows the square root of DP,', 'so DP falls with the square of flow'], A, A2, '#ffffff', 18)
fig(slug, 'orifice-flowmeter-rangeability-dp-orifice-diagram',
    'Orifice flowmeter rangeability diagram: orifice plate, DP transmitter and square root flow equation',
    'Diagram by Instrumentation Blog of an orifice plate with HP and LP taps to a DP transmitter and square root extraction, the setup that limits rangeability to 3:1.',
    'The Orifice Flow Equation', s.svg())

s = S(600, 'Orifice turndown check flowchart: 10 MMscfd maximum, 3.3 MMscfd minimum at 3:1, DP about 11 percent, options to extend to 10:1')
s.head('Orifice Turndown Check and How to Extend It', A2)
s.box(120, 56, 560, 60, ['1. Meter sized for maximum flow', '10 MMscfd at 100 inH2O'], L, A2, size=17)
s.ar(400, 116, 400, 138)
s.box(120, 140, 560, 60, ['2. Minimum reliable flow at 3:1', '10 ÷ 3 = about 3.3 MMscfd'], L, A2, size=17)
s.ar(400, 200, 400, 222)
s.box(120, 224, 560, 60, ['3. DP at minimum flow', '(1 ÷ 3)² = about 11% of DP span'], L, A2, size=17)
s.ar(400, 284, 400, 296)
s.dia(400, 346, 400, 96, ['Must the meter read', 'below 3.3 MMscfd?'], '#fff7e6', A2, 17)
s.pl([(200, 346), (140, 346), (140, 428)], A2); lab(s, 172, 336, 'No', GREEN, 'middle', 17, 'bold')
s.pl([(600, 346), (600, 346), (640, 346), (640, 428)], A2); lab(s, 620, 336, 'Yes', RED, 'middle', 17, 'bold')
s.box(20, 430, 240, 90, ['Keep orifice and', 'DP transmitter'], '#ecfdf5', GREEN, size=17)
s.box(440, 430, 340, 150, ['Extend rangeability', 'Multivariable transmitter,', 'about 10:1', 'Higher resolution transmitter', 'Resize the orifice plate'], A, A2, '#ffffff', 17)
fig(slug, 'orifice-flowmeter-rangeability-turndown-flowchart',
    'Flowchart to check orifice turndown at 10 MMscfd and extend it to 10:1',
    'Diagram by Instrumentation Blog of the orifice turndown check: 10 MMscfd maximum gives 3.3 MMscfd minimum at 11 percent DP, and three ways to extend it.',
    'Extending Rangeability Beyond 3:1', s.svg())

s = S(540, 'Orifice DP versus flow square law curve: 33 percent flow gives about 11 percent DP, 10 percent flow gives 1 percent DP')
s.head('Orifice DP vs Flow: The Square Law Curve', A2)
GX, GY, GW, GH = 90, 460, 420, 380
fx = lambda f: GX + GW * f / 100
fy = lambda d: GY - GH * d / 100
rect(s, GX, GY - GH, fx(33.3) - GX, GH, '#fee2e2', '#fee2e2', 0, 0)
lab(s, (GX + fx(33.3)) / 2, 120, 'Below', RED, 'middle', 17, 'bold')
lab(s, (GX + fx(33.3)) / 2, 144, '3:1 limit', RED, 'middle', 17, 'bold')
s.ln(GX, GY, GX + GW, GY, INK, 2); s.ln(GX, GY, GX, GY - GH, INK, 2)
for v in range(0, 101, 25):
    s.ln(fx(v), GY, fx(v), GY + 7, INK, 2); lab(s, fx(v), GY + 26, str(v), INK, 'middle', 17)
    s.ln(GX - 7, fy(v), GX, fy(v), INK, 2); lab(s, GX - 12, fy(v) + 6, str(v), INK, 'end', 17)
s.pl([(fx(f), fy(f * f / 100)) for f in range(0, 101, 2)], A, 4, False)
s.ln(fx(33.3), GY, fx(33.3), GY - GH, RED, 2, '6 4')
for f in (100, 75, 50, 33.3, 25, 10): dot(s, fx(f), fy(f * f / 100), A2, 6)
lab(s, fx(33.3) + 12, fy(11.1) + 28, 'DP 11%', RED, 'start', 17, 'bold')
lab(s, GX + GW / 2, GY + 52, 'Flow, % of maximum', INK, 'middle', 17)
lab(s, GX, GY - GH - 14, 'DP, % of span', INK, 'start', 17)
table(s, 560, 60, [(110, 'Flow'), (110, 'DP')], [('100%', '100%'), ('75%', '56.3%'), ('50%', '25%'), ('33%', 'about 11%'), ('25%', '6.25%'), ('10%', '1%')], A, A2, L, 42)
s.box(560, 370, 220, 120, ['Near max flow', '10 to 9.9 MMscfd', 'DP 100 to', '98.01 inH2O'], '#ffffff', A2, size=17)
fig(slug, 'orifice-flowmeter-rangeability-square-law-infographic',
    'Orifice DP versus flow square law curve showing 11 percent DP at 3:1 turndown',
    'Diagram by Instrumentation Blog of the orifice square law: DP falls to about 11 percent of span at one third of maximum flow and 1 percent at 10 percent flow.',
    'Why Sensitivity Degrades at Low Flow', s.svg())

# ================= 10. Generator synchronizing =================
slug = 'generator-synchronizing-procedure'
A, A2, L = '#9a3412', '#7c2d12', '#fff7ed'

def dial(s, cx, cy, r, ang, col=A2, ticks=True):
    circ(s, cx, cy, r, '#ffffff', col, 3)
    if ticks:
        for a in range(0, 360, 30):
            ra = math.radians(a)
            s.ln(cx + (r - 12) * math.sin(ra), cy - (r - 12) * math.cos(ra), cx + r * math.sin(ra), cy - r * math.cos(ra), col, 2)
    ra = math.radians(ang)
    s.ln(cx, cy, cx + (r - 18) * math.sin(ra), cy - (r - 18) * math.cos(ra), RED, 4)
    dot(s, cx, cy, INK, 6)

s = S(540, 'Generator synchronizing diagram: incoming generator, open breaker, live bus, synchroscope, AVR and governor')
s.head('Generator Synchronizing to a Live Bus', A2)
lab(s, 400, 74, 'Live bus, grid or running generator', A2, 'middle', 17, 'bold')
s.ln(40, 100, 760, 100, INK, 8)
s.ln(400, 100, 400, 170, INK, 3)
rect(s, 378, 170, 44, 60, '#ffffff', INK, 2.5, 3)
s.ln(400, 178, 400, 192, INK, 3); s.ln(400, 210, 400, 222, INK, 3); s.ln(400, 192, 412, 206, INK, 3)
lab(s, 432, 206, 'Breaker, open', INK, 'start', 17, 'bold')
s.ln(400, 230, 400, 280, INK, 3)
circ(s, 400, 330, 50, L, A2, 3)
lab(s, 400, 338, 'G', A2, 'middle', 24, 'bold')
s.ln(400, 380, 400, 420, INK, 5)
s.box(330, 420, 140, 56, ['Prime mover'], '#ffffff', A2, size=17)
s.box(40, 300, 220, 60, ['AVR, excitation', 'matches voltage'], L, A2, size=17)
s.ar(260, 330, 348, 330, A2)
s.box(40, 420, 220, 56, ['Governor, speed', 'matches frequency'], L, A2, size=17)
s.ar(260, 448, 328, 448, A2)
s.ln(620, 100, 620, 150, GREY, 2, '6 4')
s.pl([(400, 258), (620, 258), (620, 242)], GREY, 2, False, '6 4')
dial(s, 620, 196, 46, -60, A2)
lab(s, 620, 172, '12', A2, 'middle', 17, 'bold')
lab(s, 676, 202, 'Synchroscope', A2, 'start', 17, 'bold')
s.box(520, 290, 260, 136, ['Match before closing', 'Voltage magnitude', 'Frequency', 'Phase sequence', 'Phase angle'], '#ffffff', A, size=17)
lab(s, 400, 516, 'Close the breaker as the needle crosses twelve', RED, 'middle', 18, 'bold')
fig(slug, 'generator-synchronizing-breaker-synchroscope-diagram',
    'Generator synchronizing diagram with synchroscope, breaker, AVR and governor on a live bus',
    'Diagram by Instrumentation Blog of an incoming generator ready to parallel with a live bus: AVR matches voltage, the governor matches frequency and the synchroscope shows phase angle.',
    'Generator Synchronizing', s.svg())

s = S(660, 'Generator synchronizing flowchart: match voltage, match frequency, confirm phase sequence, wait for a slow needle, close at twelve')
s.head('Generator Synchronizing: 5 Checks Flowchart', A2)
s.box(140, 56, 480, 56, ['1. Adjust excitation: match bus voltage'], L, A2, size=17)
s.ar(380, 112, 380, 134)
s.box(140, 136, 480, 56, ['2. Adjust speed: match bus frequency'], L, A2, size=17)
s.ar(380, 192, 380, 214)
s.box(140, 216, 480, 56, ['3. Phase sequence confirmed at commissioning'], L, A2, size=17)
s.ar(380, 272, 380, 284)
s.dia(380, 336, 400, 100, ['4. Needle slow, fast', 'direction, near 12?'], '#fff7e6', A2, 17)
s.ar(580, 336, 628, 336, A2); lab(s, 604, 326, 'No', RED, 'middle', 17, 'bold')
s.box(630, 306, 150, 60, ['Wait, trim', 'speed'], '#fef2f2', RED, size=17)
s.pl([(705, 306), (705, 164), (622, 164)], RED, 2.5)
s.ar(380, 386, 380, 412); lab(s, 392, 406, 'Yes', GREEN, 'start', 17, 'bold')
s.box(140, 414, 480, 56, ['5. Close the breaker as the needle crosses 12'], A, A2, '#ffffff', 17)
s.ar(380, 470, 380, 492)
s.box(140, 494, 480, 56, ['Load transfers onto the new machine'], '#ecfdf5', GREEN, size=17)
s.box(20, 576, 760, 60, ['Never close on a fast spinning needle: violent inrush current'], '#fef2f2', RED, size=18)
fig(slug, 'generator-synchronizing-5-checks-flowchart',
    'Generator paralleling flowchart: voltage, frequency, phase sequence and phase angle checks before breaker close',
    'Diagram by Instrumentation Blog of the five generator synchronizing checks: match voltage and frequency, confirm phase sequence, wait for a slow needle and close at twelve.',
    '5 Checks Before Closing the Breaker', s.svg())

s = S(560, 'Synchroscope beat frequency example: generator 50.2 Hz and bus 50.0 Hz give 0.2 Hz beat and 5 seconds per needle rotation')
s.head('Synchroscope Beat Frequency: 0.2 Hz, 5 s per Turn', A2)
cx, cy, r = 220, 290, 150
s.raw(f'<path d="M{cx + (r + 18) * math.sin(math.radians(-10)):.1f} {cy - (r + 18) * math.cos(math.radians(-10)):.1f} A{r + 18} {r + 18} 0 0 1 {cx + (r + 18) * math.sin(math.radians(10)):.1f} {cy - (r + 18) * math.cos(math.radians(10)):.1f}" fill="none" stroke="{GREEN}" stroke-width="8"/>')
dial(s, cx, cy, r, -25, A2)
lab(s, cx, cy - r + 42, '12', A2, 'middle', 20, 'bold')
s.raw(f'<path d="M{cx + (r + 22) * math.sin(math.radians(40)):.1f} {cy - (r + 22) * math.cos(math.radians(40)):.1f} A{r + 22} {r + 22} 0 0 1 {cx + (r + 22) * math.sin(math.radians(80)):.1f} {cy - (r + 22) * math.cos(math.radians(80)):.1f}" fill="none" stroke="{A}" stroke-width="3" marker-end="url(#ah)"/>')
s.raw(f'<path d="M{cx + (r + 22) * math.sin(math.radians(-40)):.1f} {cy - (r + 22) * math.cos(math.radians(-40)):.1f} A{r + 22} {r + 22} 0 0 0 {cx + (r + 22) * math.sin(math.radians(-80)):.1f} {cy - (r + 22) * math.cos(math.radians(-80)):.1f}" fill="none" stroke="{GREY}" stroke-width="3" marker-end="url(#ah)"/>')
lab(s, 410, 150, 'FAST', A, 'end', 19, 'bold')
lab(s, 30, 150, 'SLOW', GREY, 'start', 19, 'bold')
card(s, 430, 60, 350, ['Generator 50.2 Hz', 'Bus 50.0 Hz', 'Beat = 50.2 minus 50.0', '*= 0.2 Hz', '*1 ÷ 0.2 = 5 s per turn'], A2, L, 18, 32, 'Beat frequency example')
s.box(430, 290, 350, 110, ['Clockwise: generator fast,', 'picks up load, preferred', 'Anticlockwise: generator slow'], '#ffffff', A2, size=17)
s.box(20, 474, 760, 60, ['Slower needle, closer to 0 Hz, gives more time to close at 12'], A, A2, '#ffffff', 18)
fig(slug, 'generator-synchronizing-synchroscope-beat-frequency-infographic',
    'Synchroscope needle and beat frequency example, 50.2 Hz vs 50.0 Hz gives 5 seconds',
    'Diagram by Instrumentation Blog of a synchroscope dial with the beat frequency example: 50.2 Hz against a 50.0 Hz bus gives 0.2 Hz, one needle turn every 5 seconds.',
    'Understanding Beat Frequency', s.svg())


main()
