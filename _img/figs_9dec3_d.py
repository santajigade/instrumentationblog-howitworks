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
def path(s, d, fill='none', stroke=INK, sw=2.5, dash=None):
    dd = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{dd}/>')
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
    s.ln(x - 14, y, x + 14, y, c, 2.5); s.ln(x - 9, y + 7, x + 9, y + 7, c, 2.5); s.ln(x - 4, y + 14, x + 4, y + 14, c, 2.5)
def chk(text, w, size=17):
    if len(text) * 0.55 * size > w: WARN.append(f'label long {text!r}')

# ================= 1. Elbow flow meter =================
slug = 'elbow-flow-meter-working-principle'
A, A2, L = '#c2410c', '#7c2d12', '#fff7ed'

s = S(460, 'Elbow flow meter diagram with outer and inner pressure taps at 45 degrees feeding a DP transmitter')
s.head('Elbow Flow Meter Tap Location on a Long Radius Bend', A2)
lab(s, 400, 70, 'Bend radius R = 1.5 D, both taps at 45° from the inlet', GREY, 'middle', 18)
s.raw('<g transform="translate(0,-120)">')
cx, cy = 230, 480
path(s, f'M40,280 L230,280 A200,200 0 0 1 430,480 L430,520 L330,520 L330,480 A100,100 0 0 0 230,380 L40,380 Z', '#dbeafe', A2, 3)
path(s, f'M40,330 L230,330 A150,150 0 0 1 380,480 L380,520', 'none', GREY, 1.5, '8 6')
s.ar(80, 305, 200, 305, BLUE, 3); lab(s, 140, 298, 'Flow', BLUE, 'middle', 17, 'bold')
s.ar(380, 470, 380, 512, BLUE, 3)
# D dimension
s.ln(56, 286, 56, 374, INK, 2); s.ln(48, 284, 64, 284, INK, 2); s.ln(48, 376, 64, 376, INK, 2)
lab(s, 68, 362, 'D = 100 mm', INK, 'start', 17, 'bold')
# radius line
dot(s, cx, cy, INK, 5)
s.ln(cx, cy, cx, 330, GREY, 2, '5 4')
lab(s, 222, 466, 'R = 150 mm', INK, 'end', 17, 'bold')
# taps
ox, oy = cx + 200 * 0.7071, cy - 200 * 0.7071
ix, iy = cx + 100 * 0.7071, cy - 100 * 0.7071
dot(s, ox, oy, RED, 6); dot(s, ix, iy, GREEN, 6)
s.pl([(ox, oy), (ox + 19, oy - 19), (560, oy - 19)], RED, 3, False)
s.pl([(ix, iy), (272, 438), (272, 560), (535, 560), (535, 352), (560, 352)], GREEN, 3, False)
lab(s, 400, 352, 'Outer tap,', RED, 'start', 17, 'bold')
lab(s, 402, 374, 'high pressure', RED, 'start', 17)
lab(s, 170, 405, 'Inner tap,', GREEN, 'middle', 17, 'bold')
lab(s, 170, 427, 'low pressure', GREEN, 'middle', 17)
rect(s, 560, 290, 220, 100, L, A2, 2.5, 10)
lab(s, 575, 325, 'H', RED, 'start', 18, 'bold'); lab(s, 575, 358, 'L', GREEN, 'start', 18, 'bold')
lab(s, 685, 330, 'DP', A2, 'middle', 19, 'bold'); lab(s, 685, 354, 'transmitter', A2, 'middle', 17)
s.ar(670, 390, 670, 428, A2)
s.box(560, 430, 220, 100, ['4 to 20 mA', 'square root in the', 'transmitter or DCS'], '#ffffff', A2, size=17)
s.raw('</g>')
fig(slug, 'elbow-flow-meter-tap-location-diagram',
    'Elbow flow meter diagram with outer and inner taps at 45 degrees and DP transmitter',
    'Diagram by Instrumentation Blog of a long radius elbow flow meter with R of 150 mm and D of 100 mm, showing the outer high pressure tap and inner low pressure tap at 45 degrees.',
    'Elbow Geometry and Tap Location', s.svg())

s = S(540, 'Seven steps to install an elbow flow meter from choosing the bend to verifying the reading')
s.head('7 Steps to Install an Elbow Flow Meter', A2)
steps = [('Pick the elbow', 'Long radius bend, 25D upstream'), ('Measure geometry', 'Record actual bore D and radius R'),
         ('Drill the taps', 'Burr free, 45° on outer and inner'), ('Route impulse lines', 'Slope lines to avoid trapped air'),
         ('Fit a manifold', '3 or 5 valve for zero checks'), ('Configure transmitter', 'Low DP range, square root once'),
         ('Verify the reading', 'Clamp on ultrasonic or drawdown')]
pos = [(45, 70), (45, 180), (45, 290), (45, 400), (440, 70), (440, 180), (440, 290)]
for i, ((t1, t2), (x, y)) in enumerate(zip(steps, pos)):
    s.box(x, y, 340, 80, [t1, t2], L if i % 2 == 0 else '#ffffff', A2, size=17)
    num(s, x, y, i + 1, A)
for i in (0, 1, 2, 4, 5):
    x, y = pos[i]
    s.ar(x + 170, y + 80, x + 170, y + 108, A2)
s.pl([(385, 440), (412, 440), (412, 110), (436, 110)], A2)
s.ar(610, 370, 610, 398, A2)
s.box(440, 400, 340, 110, ['Two point check', 'at low and high flow reveals', 'a wrong R, D or coefficient'], A, A2, '#ffffff', size=17)
fig(slug, 'elbow-flow-meter-installation-steps-flowchart',
    'Elbow flow meter installation flowchart in seven steps from bend choice to verification',
    'Diagram by Instrumentation Blog of the seven installation steps for an elbow flow meter: pick the bend, measure D and R, drill 45 degree taps, route lines, fit a manifold, configure and verify.',
    '7 Smart Steps to Install an Elbow Flow Meter', s.svg())

s = S(560, 'Elbow flow meter formula with worked example giving 2.68 m/s and 75.88 cubic metres per hour plus accuracy figures')
s.head('Elbow Flow Meter Formula and Worked Example', A2)
card(s, 25, 60, 420, ['*V = C × √(R ÷ 2D) × √(2ΔP ÷ ρ)', 'D = 100 mm, R = 150 mm, R/D = 1.5', 'ΔP = 5 kPa, ρ = 1000 kg/m³, C = 0.98',
                      '√(R ÷ 2D) = √0.75 = 0.866', '√(2 × 5000 ÷ 1000) = 3.162', 'V = 0.98 × 0.866 × 3.162', '*V = 2.68 m/s',
                      'Q = V × π D² ÷ 4 × 3600', '*Q = 75.88 m³/h'], A2, L, 17, 34)
s.box(25, 410, 420, 120, ['Square law signal', 'Doubling the flow multiplies', 'the differential pressure by four'], '#ffffff', A2, size=17)
tiles = [('±4 %', 'Uncalibrated, ASME based'), ('±0.25 %', 'Calibrated elbow meter'), ('±0.20 %', 'Repeatability'), ('50,000', 'Minimum pipe Reynolds no.')]
for i, (big, small) in enumerate(tiles):
    y = 60 + i * 120
    rect(s, 470, y, 305, 105, A if i == 0 else '#ffffff', A2, 2.5, 12)
    lab(s, 622, y + 48, big, '#ffffff' if i == 0 else A2, 'middle', 28, 'bold')
    lab(s, 622, y + 82, small, '#ffffff' if i == 0 else INK, 'middle', 17)
    chk(small, 290)
fig(slug, 'elbow-flow-meter-formula-worked-example-infographic',
    'Elbow flow meter formula worked example with 5 kPa giving 75.88 m3/h and accuracy figures',
    'Diagram by Instrumentation Blog of the elbow flow meter velocity formula worked for a 100 mm pipe and 5 kPa, giving 2.68 m/s and 75.88 m³/h, with typical accuracy figures.',
    'Elbow Flow Meter Formula and Flow Coefficient', s.svg())

# ================= 2. Voltage unbalance =================
slug = 'voltage-unbalance-calculation-motors'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'

s = S(560, 'Block diagram of how voltage unbalance splits into positive and negative sequence and heats an induction motor')
s.head('How Voltage Unbalance Heats an Induction Motor', A2)
s.box(25, 215, 200, 110, ['Unbalanced supply', '415, 408 and', '400 V line voltages'], L, A2, size=17)
s.box(275, 95, 225, 80, ['Positive sequence V1', 'normal 3 phase set'], '#ffffff', A2, size=17)
s.box(275, 365, 225, 80, ['Negative sequence V2', 'reverse phase order'], '#fff1f2', RED, size=17)
s.pl([(225, 250), (250, 250), (250, 135), (271, 135)], A2)
s.pl([(225, 290), (250, 290), (250, 405), (271, 405)], RED)
lab(s, 388, 258, 'IEC VUF = V2 ÷ V1', A2, 'middle', 17, 'bold')
lab(s, 388, 282, '= 2.13 %', A2, 'middle', 17, 'bold')
s.box(545, 90, 235, 90, ['Forward field', 'turns with the rotor,', 'gives useful torque'], '#ffffff', A2, size=17)
s.ar(500, 135, 541, 135, A2)
s.box(545, 300, 235, 90, ['Reverse field', 'rotor sees about 2 ×', 'supply frequency'], '#fff1f2', RED, size=17)
s.pl([(500, 405), (520, 405), (520, 345), (541, 345)], RED)
s.box(545, 425, 235, 110, ['Low impedance,', 'near locked rotor:', 'large current heats', 'the rotor bars'], '#fff1f2', RED, size=17)
s.ar(662, 390, 662, 421, RED)
s.box(25, 465, 470, 70, ['Heating rise ≈ 2 × 1.88² = 7.07 %', '+10 °C roughly halves insulation life'], A, A2, '#ffffff', size=17)
s.ar(545, 500, 499, 500, RED)
fig(slug, 'voltage-unbalance-negative-sequence-motor-heating-diagram',
    'Voltage unbalance block diagram with positive and negative sequence fields heating motor rotor',
    'Diagram by Instrumentation Blog of how a 415, 408 and 400 V supply splits into positive and negative sequence parts, with the reverse field driving large rotor current and heating.',
    'How Unbalanced Voltage Hurts an Induction Motor', s.svg())

s = S(580, 'Flowchart of the NEMA voltage unbalance calculation for 415 408 and 400 V with limit bands')
s.head('Voltage Unbalance Calculation Flowchart, NEMA Method', A2)
st = [['1. Measure at motor terminals', 'Vry 415, Vyb 408, Vbr 400 V'], ['2. Average voltage', '(415 + 408 + 400) ÷ 3 = 407.67 V'],
      ['3. Maximum deviation', '407.67 minus 400 = 7.67 V'], ['4. NEMA unbalance', '100 × 7.67 ÷ 407.67 = 1.88 %'],
      ['5. Heating rise', '2 × 1.88² = 7.07 %']]
for i, ln in enumerate(st):
    y = 65 + i * 100
    s.box(30, y, 370, 74, ln, L if i != 3 else A, A2, INK if i != 3 else '#ffffff', size=17)
    if i < 4: s.ar(215, y + 74, 215, y + 96, A2)
bands = [('Below 1 %', 'NEMA ideal level', '#ecfdf5', GREEN), ('1 % to 2 %: example 1.88 %', 'find cause, check derating', '#fef9c3', '#a16207'),
         ('Above 2 %', 'unacceptable, fix supply', '#fff1f2', RED), ('5 % or more', 'do not run the motor', RED, RED)]
for i, (a, b, f, c) in enumerate(bands):
    y = 65 + i * 100
    s.box(470, y, 310, 74, [a, b], f, c, '#ffffff' if i == 3 else INK, size=17)
rect(s, 462, 157, 326, 90, 'none', A, 4, 12)
s.pl([(400, 402), (430, 402), (430, 202), (458, 202)], A, 3)
lab(s, 625, 525, 'Limits as given by NEMA', GREY, 'middle', 17)
lab(s, 625, 548, 'and Power Monitors', GREY, 'middle', 17)
fig(slug, 'voltage-unbalance-calculation-nema-flowchart',
    'Voltage unbalance calculation flowchart for 415, 408 and 400 V giving 1.88 percent',
    'Diagram by Instrumentation Blog of the NEMA voltage unbalance steps: average 407.67 V, maximum deviation 7.67 V, 1.88 percent unbalance and 7.07 percent heating, with the limit bands.',
    'Voltage Unbalance Formula With Worked Example', s.svg())

s = S(540, 'NEMA MG1 motor derating factor chart against percent voltage unbalance with 30 kW example')
s.head('NEMA MG1 Motor Derating for Voltage Unbalance', A2)
rows = [('0 to 1 %', 1.00), ('2 %', 0.95), ('3 %', 0.88), ('4 %', 0.82), ('5 %', 0.75)]
lab(s, 40, 80, 'Unbalance', A2, 'start', 17, 'bold'); lab(s, 170, 80, 'Derating factor, bar from 0 to 1.00', A2, 'start', 17, 'bold')
for i, (n, f) in enumerate(rows):
    y = 100 + i * 62
    lab(s, 40, y + 30, n, INK, 'start', 18, 'bold')
    rect(s, 170, y + 6, 420, 38, '#f3f4f6', '#d1d5db', 1, 4)
    c = A if f > 0.8 else RED
    rect(s, 170, y + 6, 420 * f, 38, c, c, 1, 4)
    lab(s, 170 + 420 * f + 12, y + 32, f'{f:.2f}', A2, 'start', 19, 'bold')
s.box(25, 425, 370, 100, ['Example', '30 kW motor on a 3 % supply', '30 × 0.88 = 26.4 kW'], L, A2, size=17)
s.box(410, 425, 365, 100, ['IEC 60034 1', 'V2 up to 1 % continuously,', '1.5 % for a few minutes'], '#ffffff', A2, size=17)
fig(slug, 'voltage-unbalance-nema-mg1-derating-chart',
    'Motor derating factor chart for 0 to 5 percent voltage unbalance per NEMA MG1',
    'Diagram by Instrumentation Blog of the NEMA MG1 derating factors from 1.00 at 1 percent to 0.75 at 5 percent unbalance, with a 30 kW motor derated to 26.4 kW.',
    'NEMA MG1 Motor Derating Table', s.svg())

# ================= 3. Temperature sensor failure =================
slug = 'temperature-sensor-failure-warning-signs'
A, A2, L = '#b91c1c', '#7f1d1d', '#fef2f2'

s = S(560, 'Damaged thermocouple junction in a thermowell forming a new junction farther from the hot process')
s.head('Temperature Sensor Failure: Damaged Thermocouple Junction', A2)
rect(s, 30, 400, 330, 110, '#fde68a', GREY, 2.5, 0)
lab(s, 275, 488, 'Hot process', '#92400e', 'middle', 17, 'bold')
rect(s, 135, 95, 80, 50, '#e5e7eb', INK, 2.5, 6)
path(s, 'M150,145 L150,455 Q175,485 200,455 L200,145', '#f9fafb', INK, 2.5)
s.ln(167, 145, 167, 455, RED, 3); s.ln(183, 145, 183, 455, BLUE, 3)
s.ln(167, 455, 175, 466, RED, 3); s.ln(183, 455, 175, 466, BLUE, 3)
dot(s, 175, 466, INK, 6)
s.ln(167, 290, 183, 290, '#f59e0b', 4); circ(s, 175, 290, 13, 'none', RED, 3)
s.ln(190, 466, 380, 466, GREY, 1.5, '5 4')
s.ln(190, 290, 380, 290, GREY, 1.5, '5 4')
lab(s, 390, 460, 'Original junction at the tip', INK, 'start', 17, 'bold')
lab(s, 390, 484, 'measures the hot process', INK, 'start', 17)
lab(s, 390, 276, 'Insulation breaks, wires touch:', RED, 'start', 17, 'bold')
lab(s, 390, 300, 'a new junction forms farther', INK, 'start', 17)
lab(s, 390, 324, 'from the hot process', INK, 'start', 17)
lab(s, 100, 125, 'Head', GREY, 'end', 17)
lab(s, 120, 220, 'Well', GREY, 'end', 17)
s.box(390, 75, 185, 110, ['Hydrocarbon', 'service reads', 'LOWER than true'], L, A, size=17)
s.box(595, 75, 185, 110, ['Cryogenic', 'service tends to', 'read HIGHER'], '#eff6ff', BLUE, size=17)
lab(s, 400, 540, 'A low reading can hide real overheating until it is too late', A2, 'middle', 17, 'bold')
fig(slug, 'temperature-sensor-failure-damaged-thermocouple-junction-diagram',
    'Temperature sensor failure diagram of a thermocouple with broken insulation forming a new junction',
    'Diagram by Instrumentation Blog of a thermocouple in a thermowell where broken insulation lets the wires touch, forming a new junction farther from the process that reads low in hydrocarbon service.',
    'How a Damaged Thermocouple Junction Behaves', s.svg())

s = S(610, 'Smart temperature transmitter diagnostic flowchart for open circuit, short circuit, corrosion, drift and spikes')
s.head('Smart Transmitter Sensor Diagnostics Flowchart', A2)
s.box(40, 52, 340, 48, ['Transmitter checks sensor circuit'], L, A2, size=17)
qs = [('Infinite resistance?', 'Open circuit alarm'), ('Sudden resistance drop?', 'Short circuit alarm'),
      ('Slowly rising resistance?', 'Corrosion warning'), ('Gradual accuracy drift?', 'Drift logged, plan replacement'),
      ('Instant full scale jump?', 'Spike held at last valid value')]
s.ar(210, 100, 210, 113, A2)
for i, (q, a) in enumerate(qs):
    cy = 150 + i * 88
    s.dia(210, cy, 340, 72, [q], '#fff7e6', A2, 17)
    s.ar(380, cy, 436, cy, RED); lab(s, 408, cy - 12, 'Yes', RED, 'middle', 17, 'bold')
    s.box(440, cy - 28, 340, 56, [a], '#fff1f2', RED, size=17)
    s.ar(210, cy + 36, 210, cy + 50 if i < 4 else cy + 54, A2)
    lab(s, 222, cy + 52, 'No', GREEN, 'start', 17, 'bold') if i < 4 else None
lab(s, 222, 556, 'No', GREEN, 'start', 17, 'bold')
s.box(40, 560, 340, 44, ['Healthy reading passed on'], '#ecfdf5', GREEN, size=17)
fig(slug, 'temperature-sensor-failure-smart-transmitter-diagnostics-flowchart',
    'Smart transmitter flowchart detecting open circuit, short, corrosion, drift and spikes',
    'Diagram by Instrumentation Blog of how a smart temperature transmitter checks for open and short circuits, slowly rising resistance, gradual drift and instant spikes before passing the reading.',
    '5 Ways Smart Transmitters Catch Temperature Sensor Failure Early', s.svg())

s = S(540, 'Six common causes of temperature sensor failure in thermocouples and RTDs')
s.head('6 Common Causes of Temperature Sensor Failure', A2)
cz = [('Vibration and shock', 'cracks insulation,', 'shifts the junction'), ('Loose terminations', 'add resistance and', 'noisy readings'),
      ('Corroding joints', 'moisture at the head', 'skews the reading'), ('Chemical attack', 'eats a damaged sheath', 'from the outside in'),
      ('Electrical noise', 'motors, radios and', 'lightning cause spikes'), ('Broken insulation', 'creates an unintended', 'new junction')]
for i, (t1, t2, t3) in enumerate(cz):
    x = 30 + (i % 3) * 252; y = 75 + (i // 3) * 210
    rect(s, x, y, 235, 185, L if (i % 2 == 0) else '#ffffff', A2, 2.5, 12)
    num(s, x + 30, y + 32, i + 1, A, 18)
    lab(s, x + 117, y + 85, t1, A2, 'middle', 18, 'bold'); chk(t1, 225, 18)
    lab(s, x + 117, y + 120, t2, INK, 'middle', 17); chk(t2, 225)
    lab(s, x + 117, y + 146, t3, INK, 'middle', 17); chk(t3, 225)
lab(s, 400, 520, 'A transmitter with open, short and drift diagnostics catches many early', A2, 'middle', 17, 'bold')
fig(slug, 'temperature-sensor-failure-six-causes-infographic',
    'Temperature sensor failure causes: vibration, loose terminals, corrosion, chemicals, noise, broken insulation',
    'Diagram by Instrumentation Blog of the six common causes of thermocouple and RTD failure, from vibration and loose terminations to electrical noise and broken junction insulation.',
    '6 Common Causes of Temperature Sensor Failure', s.svg())

# ================= 4. Isolation transformer =================
slug = 'isolation-transformer-working-uses'
A, A2, L = '#0f766e', '#134e4a', '#f0fdfa'

s = S(570, 'Isolation transformer diagram with separate windings, core, earthed electrostatic shield and bonded secondary neutral')
s.head('Isolation Transformer Diagram With Earthed Shield', A2)
def coil(s, x, y0, n, d, right, c):
    p = f'M{x},{y0}'
    for i in range(n):
        p += f' A{d/2},{d/2} 0 0 {1 if right else 0} {x},{y0 + d * (i + 1)}'
    path(s, p, 'none', c, 3)
coil(s, 270, 160, 4, 45, True, A2)
coil(s, 410, 160, 4, 45, False, A2)
s.pl([(60, 150), (270, 150), (270, 160)], A2, 3, False)
s.pl([(60, 350), (270, 350), (270, 340)], A2, 3, False)
s.pl([(410, 160), (410, 150), (600, 150)], A, 3, False)
s.pl([(410, 340), (410, 350), (600, 350)], A, 3, False)
lab(s, 48, 156, 'L', A2, 'end', 18, 'bold'); lab(s, 48, 356, 'N', A2, 'end', 18, 'bold')
lab(s, 150, 138, '230 V mains', A2, 'middle', 17)
lab(s, 505, 138, 'Clean local supply', A, 'middle', 17)
s.ln(344, 130, 344, 370, INK, 4); s.ln(356, 130, 356, 370, INK, 4)
s.ln(320, 125, 320, 380, '#f59e0b', 3, '8 5')
s.pl([(320, 380), (320, 440)], '#f59e0b', 3, False); earth(s, 320, 440, INK)
lab(s, 280, 118, 'Primary', A2, 'middle', 17, 'bold'); lab(s, 410, 118, 'Secondary', A, 'middle', 17, 'bold')
lab(s, 350, 396, 'Core', INK, 'middle', 17)
lab(s, 300, 478, 'Earthed shield', '#b45309', 'end', 17, 'bold'); lab(s, 300, 500, 'diverts noise', '#b45309', 'end', 17)
dot(s, 520, 350, A); s.ln(520, 350, 520, 440, A, 3); earth(s, 520, 440, INK)
lab(s, 545, 470, 'Secondary neutral', A, 'start', 17, 'bold'); lab(s, 545, 492, 'bonded to earth', A, 'start', 17)
s.box(600, 190, 180, 120, ['Sensitive load', 'PLC, DCS and', 'instruments'], L, A2, size=17)
s.ln(600, 150, 690, 150, A, 3); s.ln(690, 150, 690, 190, A, 3)
s.ln(600, 350, 690, 350, A, 3); s.ln(690, 350, 690, 310, A, 3)
lab(s, 400, 548, 'Power passes only through the core flux, no copper path from input to output', A2, 'middle', 17, 'bold')
fig(slug, 'isolation-transformer-shielded-windings-diagram',
    'Isolation transformer diagram with separate windings, earthed shield and bonded neutral',
    'Diagram by Instrumentation Blog of an isolation transformer with separate primary and secondary windings on one core, an earthed electrostatic shield and the secondary neutral bonded to earth.',
    'How Galvanic Isolation Works', s.svg())

s = S(540, 'Isolation transformer kVA sizing flowchart for a 4 kW control panel giving a 7.5 kVA unit and 32.6 A')
s.head('Isolation Transformer kVA Sizing Steps', A2)
L1 = [['1. Panel load', '4 kW at power factor 0.8'], ['2. Apparent power', '4 ÷ 0.8 = 5 kVA'], ['3. Add 25 % margin', '5 × 1.25 = 6.25 kVA']]
R1 = [['4. Next standard size', '7.5 kVA chosen'], ['5. Secondary current', '7500 ÷ 230 = 32.6 A'], ['6. Breaker and cable', 'allow for inrush current']]
for i, ln in enumerate(L1):
    y = 65 + i * 120
    s.box(50, y, 310, 84, ln, L, A2, size=17)
    if i < 2: s.ar(205, y + 84, 205, y + 116, A2)
for i, ln in enumerate(R1):
    y = 305 - i * 120
    s.box(440, y, 310, 84, ln, A if i == 0 else '#ffffff', A2, '#ffffff' if i == 0 else INK, size=17)
    if i < 2: s.ar(595, y, 595, y - 32, A2)
s.ar(360, 347, 436, 347, A2)
s.box(50, 435, 700, 80, ['Checklist rule', 'size kVA from real load plus 20 to 25 percent margin'], '#ffffff', A2, size=17)
fig(slug, 'isolation-transformer-kva-sizing-flowchart',
    'Isolation transformer kVA sizing flowchart from 4 kW load to 7.5 kVA and 32.6 A',
    'Diagram by Instrumentation Blog of sizing an isolation transformer for a 4 kW panel at 0.8 power factor: 5 kVA, plus 25 percent margin, a 7.5 kVA unit and 32.6 A secondary current.',
    'Second Worked Example: Sizing the kVA', s.svg())

s = S(560, 'Isolation transformer K factor calculation table for harmonics giving K 2.25 and a K 4 rating')
s.head('Isolation Transformer K Factor Calculation', A2)
lab(s, 285, 90, 'K = Σ (Ih ÷ Irms)² × h²', A2, 'middle', 22, 'bold')
table(s, 25, 115, [(110, 'Order h'), (100, 'Ih %'), (150, '(Ih ÷ I1)²'), (150, '× h²')],
      [('1', '100', '1', '1'), ('3', '20', '0.04', '0.36'), ('5', '15', '0.0225', '0.5625'), ('7', '10', '0.01', '0.49'), ('Sum', '', '1.0725', '2.4125')],
      A, A2, L, 52, 18)
card(s, 560, 115, 215, ['K = 2.4125', '÷ 1.0725', '*K = 2.25', '*Select K 4'], A2, L, 19, 38, 'Result')
s.box(560, 360, 215, 112, ['Ratings', 'K 4, K 9, K 13,', 'K 20: round up'], '#ffffff', A2, size=17)
s.box(25, 470, 510, 72, ['Harmonic eddy losses grow with h²,', 'so a K rated unit adds thermal margin'], '#ffffff', A2, size=17)
fig(slug, 'isolation-transformer-k-factor-calculation-infographic',
    'Isolation transformer K factor table for 3rd, 5th and 7th harmonics giving K 2.25',
    'Diagram by Instrumentation Blog of the K factor calculation with 20, 15 and 10 percent harmonics, giving sums of 1.0725 and 2.4125, a K of 2.25 and a K 4 rated transformer.',
    'K Factor Rating Formula', s.svg())

# ================= 5. Darlington pair =================
slug = 'darlington-pair-working-applications'
A, A2, L = '#1d4ed8', '#1e3a8a', '#eff6ff'

def npn(s, x, y, c=A2):
    circ(s, x + 16, y, 40, '#ffffff', c, 2.5)
    s.ln(x, y - 26, x, y + 26, c, 4)
    s.ln(x, y - 10, x + 32, y - 34, c, 2.5)
    s.raw(f'<line x1="{x}" y1="{y + 10}" x2="{x + 30}" y2="{y + 33}" stroke="{c}" stroke-width="2.5" marker-end="url(#ah)"/>')
s = S(560, 'Darlington pair circuit with two NPN transistors, joined collectors and Q1 emitter feeding Q2 base')
s.head('Darlington Pair Circuit Diagram', A2)
npn(s, 220, 230); npn(s, 360, 340)
s.pl([(252, 196), (252, 150)], A2, 2.5, False)
s.pl([(392, 306), (392, 150)], A2, 2.5, False)
s.ln(252, 150, 600, 150, A2, 2.5)
dot(s, 392, 150, A2)
s.pl([(252, 263), (252, 340), (360, 340)], A2, 2.5, False)
s.pl([(392, 373), (392, 470)], A2, 2.5, False); earth(s, 392, 470, A2)
s.pl([(80, 230), (220, 230)], A2, 2.5, False)
s.ar(90, 215, 160, 215, RED, 2)
lab(s, 125, 205, 'IB, tiny', RED, 'middle', 17, 'bold')
lab(s, 70, 260, 'Base input', INK, 'start', 17)
lab(s, 282, 236, 'Q1, β1', A2, 'start', 18, 'bold')
lab(s, 422, 346, 'Q2, β2', A2, 'start', 18, 'bold')
lab(s, 240, 300, 'Q1 emitter', INK, 'end', 17); lab(s, 240, 322, 'feeds Q2 base', INK, 'end', 17)
s.pl([(600, 150), (600, 140)], A2, 2.5, False)
s.pl([(600, 140), (610, 133), (590, 121), (610, 109), (590, 97), (600, 90), (600, 72)], A2, 2.5, False)
lab(s, 600, 62, '+V', A2, 'middle', 18, 'bold')
lab(s, 622, 110, 'Load: relay,', INK, 'start', 17); lab(s, 622, 132, 'motor or lamp', INK, 'start', 17)
lab(s, 420, 140, 'Collectors joined', INK, 'start', 17)
card(s, 500, 210, 280, ['*β = β1 × β2', '100 × 100 = 10,000', '*VBE ≈ 1.2 to 1.4 V', 'two junctions in series', 'slower turn off'], A2, L, 17, 34)
lab(s, 392, 520, 'Ground', INK, 'middle', 17)
fig(slug, 'darlington-pair-circuit-diagram',
    'Darlington pair circuit diagram with two NPN transistors and joined collectors driving a load',
    'Diagram by Instrumentation Blog of a Darlington pair where the Q1 emitter feeds the Q2 base and both collectors join, giving a gain of β1 times β2 and about 1.2 to 1.4 V base drop.',
    '5 Powerful Facts About How a Darlington Pair Works', s.svg())

s = S(560, 'Darlington pair current gain cascade flowchart from 10 microamp base current to about 100 mA output')
s.head('Darlington Pair Current Gain Cascade', A2)
cas = [['Base current into Q1', 'IB1 = 10 µA (example input)'], ['Q1 amplifies by β1 = 100', 'IE1 ≈ 1 mA'], ['Q1 emitter current', 'becomes Q2 base current IB2 ≈ 1 mA'],
       ['Q2 amplifies by β2 = 100', 'IC2 ≈ 100 mA'], ['Output load current ≈ 100 mA', 'total gain β1 × β2 = 10,000']]
for i, ln in enumerate(cas):
    y = 62 + i * 96
    s.box(150, y, 500, 72, ln, A if i == 4 else (L if i % 2 == 0 else '#ffffff'), A2, '#ffffff' if i == 4 else INK, size=17)
    if i < 4: s.ar(400, y + 72, 400, y + 92, A2)
lab(s, 75, 210, 'Stage 1', A2, 'middle', 18, 'bold'); lab(s, 725, 402, 'Stage 2', A2, 'middle', 18, 'bold')
fig(slug, 'darlington-pair-current-gain-cascade-flowchart',
    'Darlington pair current gain flowchart from 10 µA input to about 100 mA output',
    'Diagram by Instrumentation Blog of how a Darlington pair cascades gain: Q1 multiplies a 10 µA base current by 100, then Q2 multiplies it again for a total gain near 10,000.',
    'How the Current Amplification Cascades', s.svg())

s = S(500, 'Comparison of single transistor, Darlington pair and Sziklai pair gain, voltage drop, speed and polarity')
s.head('Darlington Pair vs Sziklai vs Single Transistor', A2)
table(s, 10, 70, [(170, 'Parameter'), (170, 'Single'), (200, 'Darlington'), (240, 'Sziklai')],
      [('Current gain', '50 to 300', '2,500 to 50,000+', '2,500 to 50,000+'), ('VBE drop', '0.6 to 0.7 V', '1.2 to 1.4 V', '0.6 to 0.7 V'),
       ('Switching', 'Fast', 'Slower', 'Faster than Darlington'), ('Polarity', 'Single type', 'Same polarity', 'NPN + PNP')], A, A2, L, 56, 17)
s.box(15, 375, 375, 105, ['Choose a Darlington', 'for the highest gain, simple', 'parts like TIP120, ULN2003A'], L, A2, size=17)
s.box(410, 375, 375, 105, ['Choose a Sziklai', 'for a lower, steadier', 'voltage drop, 0.6 to 0.7 V'], '#ffffff', A2, size=17)
fig(slug, 'darlington-pair-vs-sziklai-comparison-infographic',
    'Darlington pair vs Sziklai pair vs single transistor gain and voltage drop comparison',
    'Diagram by Instrumentation Blog comparing a single transistor, a Darlington pair and a Sziklai pair by current gain, base emitter drop, switching speed and transistor polarity.',
    'Darlington vs Sziklai vs Single Transistor', s.svg())

# ================= 6. Magnetic level gauge =================
slug = 'magnetic-level-gauge-working-principle'
A, A2, L = '#b45309', '#78350f', '#fffbeb'

def valve_h(s, x, y, c=INK):
    s.raw(f'<polygon points="{x-11},{y-9} {x-11},{y+9} {x},{y}" fill="#ffffff" stroke="{c}" stroke-width="2"/>')
    s.raw(f'<polygon points="{x+11},{y-9} {x+11},{y+9} {x},{y}" fill="#ffffff" stroke="{c}" stroke-width="2"/>')
s = S(600, 'Magnetic level gauge diagram with vessel, chamber, magnetic float and red and white indicator flags')
s.head('Magnetic Level Gauge Working Principle Diagram', A2)
LV = 300
rect(s, 40, 70, 200, 480, '#ffffff', GREY, 3, 14)
rect(s, 42, LV, 196, 248, '#dbeafe', '#dbeafe', 0, 0)
rect(s, 40, 70, 200, 480, 'none', GREY, 3, 14)
lab(s, 140, 120, 'Vessel', GREY, 'middle', 18, 'bold')
for y in (120, 500):
    s.ln(240, y - 7, 330, y - 7, GREY, 2.5); s.ln(240, y + 7, 330, y + 7, GREY, 2.5)
    valve_h(s, 285, y, INK)
rect(s, 330, 95, 40, 435, '#ffffff', A2, 2.5, 4)
rect(s, 332, LV, 36, 228, '#dbeafe', '#dbeafe', 0, 0)
rect(s, 330, 95, 40, 435, 'none', A2, 2.5, 4)
rect(s, 336, 268, 28, 64, '#9ca3af', INK, 2, 8)
rect(s, 336, 292, 28, 16, INK, INK, 1, 0)
s.ln(42, LV, 238, LV, BLUE, 2, '6 4')
rect(s, 386, 110, 30, 405, '#f3f4f6', INK, 2, 4)
for y in range(116, 506, 15):
    red = y + 5 >= LV
    rect(s, 390, y, 22, 11, RED if red else '#ffffff', RED if red else GREY, 1.2, 2)
lab(s, 350, 86, 'Non magnetic chamber', A2, 'middle', 17, 'bold')
lab(s, 140, 350, 'Float with', INK, 'middle', 17, 'bold'); lab(s, 140, 372, 'permanent magnet', INK, 'middle', 17)
s.ln(215, 352, 334, 304, INK, 1.5)
lab(s, 140, 280, 'Liquid level', BLUE, 'middle', 17, 'bold')
s.ln(416, 200, 460, 200, GREY, 1.5); lab(s, 468, 206, 'White flags: above the level', INK, 'start', 17)
s.ln(416, LV, 460, LV, GREY, 1.5); lab(s, 468, LV + 6, 'Level at the colour change', A2, 'start', 17, 'bold')
s.ln(416, 380, 460, 380, GREY, 1.5); lab(s, 468, 386, 'Red flags: below the level', RED, 'start', 17)
lab(s, 285, 580, 'Isolation valves', INK, 'middle', 17)
s.ln(285, 512, 285, 560, GREY, 1.5)
s.box(468, 70, 310, 90, ['No glass, no power', 'for the local display,', 'up to 210 bar and 370 °C'], L, A2, size=17)
s.box(468, 425, 310, 110, ['Clamp on accessories', 'reed switch 4 to 20 mA or', 'alarms, no extra nozzle'], '#ffffff', A2, size=17)
fig(slug, 'magnetic-level-gauge-working-principle-diagram',
    'Magnetic level gauge working principle diagram with float magnet and red and white flags',
    'Diagram by Instrumentation Blog of a magnetic level gauge: a float with a permanent magnet in a non magnetic chamber turns red and white flags so the colour change shows the level.',
    'Magnetic Level Gauge Working Principle', s.svg())

s = S(580, 'Magnetic level gauge float selection flowchart by specific gravity, corrosion, temperature and cryogenic service')
s.head('Magnetic Level Gauge Float Selection Flowchart', A2)
s.box(40, 52, 340, 50, ['State fluid, temperature, pressure'], L, A2, size=17)
s.ar(210, 102, 210, 114, A2)
qs = [('Float SG below liquid SG?', ['Larger or lower', 'density float'], 'No'), ('Corrosive acid service?', ['PTFE lined or', 'Hastelloy C276 float'], 'Yes'),
      ('Above 200 °C?', ['Avoid PTFE: use', '316 SS or Hastelloy'], 'Yes'), ('Cryogenic service?', ['316L or duplex float,', 'samarium cobalt magnet'], 'Yes')]
for i, (q, a, br) in enumerate(qs):
    cy = 152 + i * 98
    s.dia(210, cy, 340, 76, [q], '#fff7e6', A2, 17)
    c = RED if br == 'No' else A
    s.ar(380, cy, 436, cy, c); lab(s, 408, cy - 12, br, c, 'middle', 17, 'bold')
    s.box(440, cy - 34, 340, 68, a, '#fff1f2' if br == 'No' else L, c, size=17)
    s.ar(210, cy + 38, 210, cy + 58, A2)
    lab(s, 222, cy + 54, 'Yes' if br == 'No' else 'No', GREEN, 'start', 17, 'bold')
s.box(40, 506, 340, 56, ['Standard 316 SS float,', 'neodymium magnet'], '#ecfdf5', GREEN, size=17)
s.box(440, 506, 340, 56, ['Minimum liquid SG for a', 'standard float is about 0.5'], '#ffffff', A2, size=17)
fig(slug, 'magnetic-level-gauge-float-selection-flowchart',
    'Magnetic level gauge float selection flowchart by liquid SG, acids, high temperature and cryogenic use',
    'Diagram by Instrumentation Blog of choosing a magnetic level gauge float: check buoyancy against liquid SG, then pick materials and magnets for acids, service above 200 °C and cryogenic duty.',
    'Float Selection: Specific Gravity and Material', s.svg())

s = S(500, 'Magnetic level gauge key numbers and comparison with sight glass and DP transmitter')
s.head('Magnetic Level Gauge vs Sight Glass vs DP Transmitter', A2)
tiles = [('210 bar', 'max pressure'), ('370 °C', 'max temperature'), ('0 W', 'for the display'), ('0.5 SG', 'minimum liquid')]
for i, (b, sm) in enumerate(tiles):
    x = 15 + i * 195
    rect(s, x, 60, 180, 90, A if i == 0 else L, A2, 2.5, 12)
    lab(s, x + 90, 100, b, '#ffffff' if i == 0 else A2, 'middle', 26, 'bold')
    lab(s, x + 90, 130, sm, '#ffffff' if i == 0 else INK, 'middle', 17)
table(s, 15, 175, [(150, 'Parameter'), (200, 'Magnetic'), (200, 'Sight glass'), (220, 'DP transmitter')],
      [('Pressure', 'Up to 210 bar', 'Below 100 bar', 'Up to 420 bar'), ('Display', 'Colour flags', 'Through glass', 'DCS screen'),
       ('Hazard', 'No glass', 'Glass can fail', 'Impulse line leak'), ('Power', 'None for display', 'None', '24 V DC loop'),
       ('Upkeep', 'Low', 'Cleaning, glass', 'Purge, calibrate')], A, A2, L, 50, 17)
fig(slug, 'magnetic-level-gauge-vs-sight-glass-comparison-infographic',
    'Magnetic level gauge vs sight glass vs DP transmitter pressure, display, hazard and power',
    'Diagram by Instrumentation Blog of the key magnetic level gauge figures, 210 bar, 370 °C, no power and SG 0.5, compared with a sight glass and a DP level transmitter.',
    'Gauge vs Sight Glass and DP Transmitter vs DP Transmitter', s.svg())

# ================= 7. Decibel in electronics =================
slug = 'decibel-in-electronics-db-dbm'
A, A2, L = '#0369a1', '#0c4a6e', '#f0f9ff'

s = S(500, 'Decibel signal chain with minus 10 dBm source, 20 dB amplifier and 3 dB cable loss giving 7 dBm')
s.head('Decibel in Electronics Signal Chain: Gains Add', A2)
blk = [('Source', 'minus 10 dBm'), ('Amplifier', 'gain 20 dB'), ('Cable', 'loss 3 dB'), ('Load', '7 dBm')]
cxs = []
for i, (a, b) in enumerate(blk):
    x = 30 + i * 195
    s.box(x, 70, 155, 80, [a, b], A if i == 3 else L, A2, '#ffffff' if i == 3 else INK, size=17)
    cxs.append(x + 77)
    if i < 3: s.ar(x + 155, 110, x + 191, 110, A2)
def yv(d): return 330 - d * 6.67
s.ln(60, 225, 60, 435, GREY, 2); lab(s, 40, 215, 'dBm', GREY, 'start', 17, 'bold')
s.ln(60, yv(0), 770, yv(0), GREY, 1.5, '6 5'); lab(s, 770, yv(0) - 8, '0 dBm = 1 mW', GREY, 'end', 17)
pts = [(cxs[0], yv(-10)), (cxs[1], yv(10)), (cxs[2], yv(7)), (cxs[3], yv(7))]
s.pl(pts, A, 3.5, False)
for x, y in pts: circ(s, x, y, 7, A, '#ffffff', 2)
lab(s, cxs[0] + 14, yv(-10) + 28, 'minus 10 dBm, 0.1 mW', A2, 'start', 17, 'bold')
lab(s, cxs[1], yv(10) - 16, 'plus 10 dBm', A2, 'middle', 17, 'bold')
lab(s, cxs[2] + 20, yv(7) + 32, '7 dBm', A2, 'middle', 17, 'bold')
lab(s, cxs[3] - 10, yv(7) - 16, '≈ 5.01 mW', A2, 'middle', 17, 'bold')
lab(s, 400, 478, 'Net gain = 20 minus 3 = 17 dB, output = minus 10 + 17 = 7 dBm', A2, 'middle', 18, 'bold')
fig(slug, 'decibel-in-electronics-signal-chain-diagram',
    'Decibel in electronics signal chain from minus 10 dBm through 20 dB gain to 7 dBm',
    'Diagram by Instrumentation Blog of a signal chain in decibels: a minus 10 dBm source, a 20 dB amplifier and a 3 dB cable loss add up to 7 dBm, about 5.01 mW.',
    'Decibel in Electronics Signal Chains', s.svg())

s = S(540, 'Flowchart for choosing the 10 log or 20 log decibel formula and the dBm, dBV or dBu reference')
s.head('Decibel Formula Choice: dB, dBm, dBV or dBu', A2)
s.box(250, 55, 300, 46, ['Compare two levels'], L, A2, size=17)
s.ar(400, 101, 400, 113, A2)
s.dia(400, 150, 300, 70, ['Power or voltage?'], '#fff7e6', A2, 17)
s.pl([(250, 150), (150, 150), (150, 196)], A2); lab(s, 200, 140, 'Power', A2, 'middle', 17, 'bold')
s.pl([(550, 150), (650, 150), (650, 196)], A2); lab(s, 600, 140, 'Voltage', A2, 'middle', 17, 'bold')
s.box(25, 200, 250, 80, ['Power', 'dB = 10 × log10(P2 ÷ P1)'], L, A2, size=17)
s.box(525, 200, 250, 80, ['Voltage or current', 'dB = 20 × log10(V2 ÷ V1)'], L, A2, size=17)
s.pl([(150, 280), (150, 350), (236, 350)], A2)
s.pl([(650, 280), (650, 350), (564, 350)], A2)
s.dia(400, 350, 320, 70, ['Fixed reference level?'], '#fff7e6', A2, 17)
s.ln(400, 385, 400, 415, A2); s.ln(107, 415, 692, 415, A2)
outs = [['No: plain dB', 'gain or loss'], ['1 mW', 'dBm'], ['1 V RMS', 'dBV'], ['0.775 V RMS', 'dBu']]
for i, o in enumerate(outs):
    x = 30 + i * 195
    s.ar(x + 77, 415, x + 77, 436, A2)
    s.box(x, 440, 155, 76, o, A if i == 1 else '#ffffff', A2, '#ffffff' if i == 1 else INK, size=17)
fig(slug, 'decibel-in-electronics-formula-choice-flowchart',
    'Decibel formula flowchart: 10 log for power, 20 log for voltage, then dBm, dBV or dBu',
    'Diagram by Instrumentation Blog of choosing a decibel formula: 10 log of the power ratio or 20 log of the voltage ratio, then a 1 mW, 1 V or 0.775 V reference.',
    'Power and Voltage Decibel Formulas', s.svg())

s = S(500, 'Six decibel rules of thumb: 3 dB, 10 dB, 6 dB, 20 dB, adding in cascade and 0 dBm')
s.head('6 Easy Decibel Rules for dB, dBm and dBV', A2)
rules = [('3 dB', '2 × power'), ('10 dB', '10 × power'), ('6 dB', '2 × voltage'), ('20 dB', '10 × voltage'), ('Cascade', 'stage gains add'), ('0 dBm', 'exactly 1 mW')]
for i, (b, sm) in enumerate(rules):
    x = 30 + (i % 3) * 252; y = 65 + (i // 3) * 170
    rect(s, x, y, 235, 150, A if i in (0, 5) else L, A2, 2.5, 14)
    tc = '#ffffff' if i in (0, 5) else A2
    lab(s, x + 117, y + 70, b, tc, 'middle', 34, 'bold')
    lab(s, x + 117, y + 112, sm, '#ffffff' if i in (0, 5) else INK, 'middle', 19)
s.box(30, 418, 739, 66, ['Quick estimate', '23 dB = 20 dB + 3 dB, so 100 × 2 = 200 times the power'], '#ffffff', A2, size=17)
fig(slug, 'decibel-in-electronics-rules-of-thumb-infographic',
    'Decibel rules: 3 dB doubles power, 6 dB doubles voltage, 0 dBm equals 1 mW',
    'Diagram by Instrumentation Blog of six decibel rules: 3 dB doubles power, 10 dB is ten times power, 6 dB doubles voltage, 20 dB is ten times voltage and gains add.',
    '6 Easy Rules for the Decibel in Electronics', s.svg())

# ================= 8. Orifice beta ratio =================
slug = 'orifice-beta-ratio-calculation'
A, A2, L = '#15803d', '#14532d', '#f0fdf4'

s = S(530, 'Orifice beta ratio diagram with pipe ID 102.26 mm, bore 65.00 mm, vena contracta and straight run')
s.head('Orifice Beta Ratio β = d ÷ D on a 4 Inch Line', A2)
rect(s, 40, 160, 720, 200, '#eff6ff', '#eff6ff', 0, 0)
s.ln(40, 160, 760, 160, INK, 3); s.ln(40, 360, 760, 360, INK, 3)
PX = 470; hb = 0.6356 * 100
rect(s, PX - 5, 160, 10, 100 - hb, A2, A2, 1, 0); rect(s, PX - 5, 260 + hb, 10, 100 - hb, A2, A2, 1, 0)
s.ar(150, 192, 280, 192, BLUE, 3); lab(s, 215, 184, 'Flow', BLUE, 'middle', 17, 'bold')
s.ln(100, 164, 100, 356, INK, 2); s.ln(92, 164, 108, 164, INK, 2); s.ln(92, 356, 108, 356, INK, 2)
lab(s, 112, 266, 'D = 102.26 mm', INK, 'start', 17, 'bold')
s.ln(440, 197, 440, 323, A2, 2); s.ln(432, 197, 448, 197, A2, 2); s.ln(432, 323, 448, 323, A2, 2)
lab(s, 430, 266, 'd = 65.00 mm', A2, 'end', 17, 'bold')
path(s, f'M360,176 Q440,180 {PX},{260 - hb + 4} Q520,{260 - 40} 560,228 Q640,215 750,176', 'none', GREY, 2, '7 5')
path(s, f'M360,344 Q440,340 {PX},{260 + hb - 4} Q520,{260 + 40} 560,292 Q640,305 750,344', 'none', GREY, 2, '7 5')
lab(s, 600, 266, 'Vena contracta', GREY, 'middle', 17)
s.ln(445, 160, 445, 128, INK, 3); s.ln(495, 160, 495, 128, INK, 3)
lab(s, 445, 120, 'H', RED, 'middle', 18, 'bold'); lab(s, 495, 120, 'L', GREEN, 'middle', 18, 'bold')
lab(s, 600, 120, 'Flange taps', INK, 'middle', 17)
s.pl([(44, 395), (462, 395)], A2, 2, False); s.ar(250, 395, 44, 395, A2, 2); s.ar(250, 395, 462, 395, A2, 2)
s.ar(615, 395, 478, 395, A2, 2); s.ar(615, 395, 756, 395, A2, 2)
lab(s, 252, 422, 'Upstream 15D to 44D', A2, 'middle', 17, 'bold')
lab(s, 617, 422, 'Downstream 5D to 8D', A2, 'middle', 17, 'bold')
s.box(70, 448, 660, 66, ['β = 65.00 ÷ 102.26 = 0.6356', 'area ratio β² = 0.404, so about 40 % of the pipe area is open'], L, A2, size=17)
fig(slug, 'orifice-beta-ratio-d-over-d-diagram',
    'Orifice beta ratio diagram with 65 mm bore in a 102.26 mm pipe and straight run',
    'Diagram by Instrumentation Blog of an orifice plate with a 65.00 mm bore in a 102.26 mm pipe, giving a beta ratio of 0.6356, with flange taps, vena contracta and straight run.',
    'What Is Orifice Beta Ratio?', s.svg())

s = S(540, 'Orifice beta ratio calculation flowchart with solved example values from pipe ID to E factor and loss')
s.head('How to Calculate Orifice Beta Ratio Step by Step', A2)
st = [['1. Get the real pipe ID', '4 inch Sch 40: D = 102.26 mm'], ['2. Measure the bore', 'plate tab: d = 65.00 mm'], ['3. Divide d by D', 'β = 0.6356']]
for i, ln in enumerate(st):
    y = 58 + i * 92
    s.box(60, y, 360, 66, ln, L if i != 2 else A, A2, '#ffffff' if i == 2 else INK, size=17)
    s.ar(240, y + 66, 240, y + 88 if i < 2 else y + 90, A2)
s.dia(240, 380, 360, 80, ['β within 0.20 to 0.75?'], '#fff7e6', A2, 17)
s.ar(420, 380, 476, 380, RED); lab(s, 448, 367, 'No', RED, 'middle', 17, 'bold')
s.box(480, 345, 300, 70, ['Standard C not valid,', 'resize the bore'], '#fff1f2', RED, size=17)
s.ar(240, 420, 240, 444, A2); lab(s, 252, 438, 'Yes', GREEN, 'start', 17, 'bold')
s.box(60, 448, 360, 72, ['5. Find E and loss', 'E = 1.0932, loss ≈ 59 % of DP'], L, A2, size=17)
s.box(480, 58, 300, 110, ['Use measured values,', 'never the nominal size:', 'it shifts the flow reading'], '#ffffff', A2, size=17)
s.box(480, 190, 300, 120, ['Preferred band', 'about 0.3 to 0.7, so', '0.6356 sits inside it'], '#ecfdf5', GREEN, size=17)
fig(slug, 'orifice-beta-ratio-calculation-steps-flowchart',
    'Orifice beta ratio calculation flowchart from real pipe ID to E factor with 0.6356 example',
    'Diagram by Instrumentation Blog of the five steps to calculate orifice beta ratio: real pipe ID, measured bore, d divided by D, the 0.20 to 0.75 check and the E factor and loss.',
    'How to Calculate Orifice Beta Ratio Step by Step', s.svg())

s = S(540, 'Chart of orifice permanent pressure loss in percent of DP against beta ratio from 0.20 to 0.75')
s.head('Orifice Beta Ratio vs Permanent Pressure Loss', A2)
def bx(b): return 100 + (b - 0.2) * 763.6
def ly(p): return 460 - (p - 40) * 5.667
rect(s, bx(0.3), ly(100), bx(0.7) - bx(0.3), ly(40) - ly(100), '#ecfdf5', '#ecfdf5', 0, 0)
lab(s, bx(0.5), ly(100) + 24, 'Preferred band 0.3 to 0.7', GREEN, 'middle', 17, 'bold')
s.ln(100, 460, 530, 460, GREY, 2); s.ln(100, 460, 100, ly(100) - 5, GREY, 2)
for b in (0.2, 0.3, 0.4, 0.5, 0.6, 0.7):
    s.ln(bx(b), 460, bx(b), 466, GREY, 2); lab(s, bx(b), 486, f'{b:.1f}', INK, 'middle', 17)
for p in (40, 60, 80, 100):
    s.ln(94, ly(p), 100, ly(p), GREY, 2); lab(s, 88, ly(p) + 6, str(p), INK, 'end', 17)
data = [(0.2, 95.3), (0.3, 89.7), (0.4, 82.3), (0.5, 73.4), (0.6, 63.2), (0.65, 57.6), (0.7, 51.6), (0.75, 45.1)]
s.pl([(bx(b), ly(p)) for b, p in data], A, 3.5, False)
for b, p in data: circ(s, bx(b), ly(p), 5, A, A, 1)
circ(s, bx(0.6356), ly(58.9), 9, 'none', RED, 3)
lab(s, bx(0.2) + 10, ly(95.3) - 12, '95.3 %', A2, 'start', 17, 'bold')
lab(s, bx(0.75) - 12, 452, '45.1 %', A2, 'end', 17, 'bold')
lab(s, bx(0.6356) + 16, ly(58.9) - 12, '58.9 %', RED, 'start', 17, 'bold')
lab(s, 315, 520, 'Orifice beta ratio β', INK, 'middle', 17, 'bold')
lab(s, 30, 70, 'Permanent loss, % of DP', INK, 'start', 17, 'bold')
card(s, 560, 70, 220, ['*Solved example', 'β = 0.6356', 'E = 1.0932', 'Loss = 0.589 × 25 kPa', '*= 14.73 kPa', 'Flow = 56.02 m³/h'], A2, L, 17, 36)
s.box(560, 330, 220, 150, ['Rule of thumb', 'Higher β: lower DP', 'and loss, but longer', 'straight pipe'], '#ffffff', A2, size=17)
fig(slug, 'orifice-beta-ratio-pressure-loss-chart',
    'Orifice beta ratio vs permanent pressure loss chart from 95.3 to 45.1 percent of DP',
    'Diagram by Instrumentation Blog of permanent pressure loss against orifice beta ratio, falling from 95.3 percent of DP at 0.20 to 45.1 percent at 0.75, with the 0.6356 solved example.',
    'Orifice Beta Ratio Effect on DP and Pressure Loss', s.svg())

# ================= 9. Air filter regulator =================
slug = 'air-filter-regulator-instrument'
A, A2, L = '#4d7c0f', '#365314', '#f7fee7'

s = S(570, 'Air filter regulator cutaway with deflector vanes, filter element, bowl drain, diaphragm, spring, valve plug and relief vent')
s.head('Air Filter Regulator Cutaway Diagram', A2)
rect(s, 200, 190, 400, 80, '#f3f4f6', INK, 2.5, 6)
rect(s, 40, 215, 160, 30, '#ffffff', INK, 2, 0)
rect(s, 600, 215, 160, 30, '#ffffff', INK, 2, 0)
s.ar(50, 230, 196, 230, BLUE, 3); lab(s, 110, 205, 'Inlet 5 to 7 bar', INK, 'middle', 17, 'bold')
s.ar(604, 230, 755, 230, BLUE, 3)
lab(s, 680, 280, 'Outlet to positioner', INK, 'middle', 17, 'bold')
path(s, 'M230,270 L230,450 Q230,490 300,490 Q370,490 370,450 L370,270', '#ffffff', INK, 2.5)
path(s, 'M232,445 L368,445 L368,450 Q368,488 300,488 Q232,488 232,450 Z', '#bfdbfe', '#bfdbfe', 0)
path(s, 'M230,270 L230,450 Q230,490 300,490 Q370,490 370,450 L370,270', 'none', INK, 2.5)
rect(s, 275, 300, 50, 125, '#e5e7eb', GREY, 2, 4)
for x in range(283, 322, 9): s.ln(x, 302, x, 423, GREY, 1.2)
for x in (245, 340): s.ln(x, 278, x + 12, 290, INK, 2.5)
s.ln(300, 490, 300, 508, INK, 3); rect(s, 288, 508, 24, 14, '#ffffff', INK, 2, 2)
s.ar(250, 245, 250, 330, BLUE, 2.5)
s.ar(300, 400, 300, 255, BLUE, 2.5)
s.ar(320, 230, 450, 230, BLUE, 2.5)
s.ln(470, 190, 470, 220, INK, 4); s.ln(470, 240, 470, 270, INK, 4)
rect(s, 478, 220, 22, 20, '#9ca3af', INK, 2, 2)
rect(s, 410, 100, 160, 80, '#ffffff', INK, 2.5, 6)
s.ln(410, 175, 570, 175, A, 4)
s.ln(489, 175, 489, 220, INK, 2.5)
s.pl([(489, 170), (502, 162), (476, 150), (502, 138), (476, 126), (489, 118)], INK, 2.5, False)
rect(s, 474, 70, 30, 30, A, A2, 2, 4)
s.ar(410, 140, 372, 140, RED, 2.5); lab(s, 362, 146, 'Relief vent', RED, 'end', 17, 'bold')
lab(s, 515, 88, 'Adjusting knob', INK, 'start', 17)
lab(s, 580, 140, 'Spring', INK, 'start', 17)
lab(s, 580, 182, 'Diaphragm', A2, 'start', 17, 'bold')
s.ln(720, 215, 720, 192, INK, 2.5); circ(s, 720, 162, 30, '#ffffff', INK, 2.5); s.ln(720, 162, 735, 147, RED, 2.5)
lab(s, 488, 305, 'Valve plug and seat', INK, 'middle', 17)
s.ln(488, 288, 489, 244, GREY, 1.5)
lab(s, 215, 296, 'Deflector vanes', INK, 'end', 17); s.ln(218, 290, 244, 282, GREY, 1.5)
lab(s, 215, 360, 'Filter element,', INK, 'end', 17, 'bold'); lab(s, 215, 382, '5 or 40 micron', INK, 'end', 17)
s.ln(218, 365, 273, 365, GREY, 1.5)
lab(s, 215, 470, 'Collected water', BLUE, 'end', 17); s.ln(218, 465, 240, 465, GREY, 1.5)
lab(s, 300, 548, 'Manual or auto drain', INK, 'middle', 17)
s.box(420, 410, 360, 120, ['Regulator action', 'Outlet falls: spring opens plug', 'Outlet rises: plug closes and', 'excess vents at relief seat'], L, A2, size=17)
fig(slug, 'air-filter-regulator-cutaway-diagram',
    'Air filter regulator cutaway diagram with bowl, filter element, diaphragm, spring and relief vent',
    'Diagram by Instrumentation Blog of an instrument air filter regulator: deflector vanes and element clean the air, then a spring loaded diaphragm and valve plug hold the outlet pressure.',
    'Inside the Unit: Filter Bowl, Diaphragm and Relief Seat', s.svg())

s = S(610, 'Seven steps to set up an instrument air filter regulator supply from blow down to leak test')
s.head('Air Filter Regulator Setup in 7 Steps', A2)
st = [('Isolate and blow down', 'Blow supply tubing clean'), ('Check flow direction', 'Arrow on the body matches flow'),
      ('Mount vertically', 'Bowl down so liquid drains'), ('Fit the gauge', 'Suitable range on outlet port'),
      ('Back off the knob', 'Fully out before opening air'), ('Set the pressure', 'Raise slowly to datasheet value'),
      ('Leak test', 'Soap solution, record setting')]
for i, (a, b) in enumerate(st):
    y = 85 + i * 70
    if i < 6: s.ar(400, y + 16, 400, y + 54, A2)
    num(s, 400, y, i + 1, A, 16)
    x = 40 if i % 2 == 0 else 440
    s.box(x, y - 29, 320, 58, [a, b], L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i % 2 == 0: s.ln(360, y, 384, y, GREY, 1.5)
    else: s.ln(416, y, 440, y, GREY, 1.5)
s.box(60, 545, 680, 54, ['Set while air flows slightly, then lock the knob'], A, A2, '#ffffff', size=17)
fig(slug, 'air-filter-regulator-setup-steps-flowchart',
    'Air filter regulator setup flowchart in seven steps from blow down to leak test',
    'Diagram by Instrumentation Blog of the seven steps to set up an instrument air filter regulator: blow down, flow direction, vertical mounting, gauge, knob, pressure setting and leak test.',
    '7 Practical Steps to Set Up the Supply', s.svg())

s = S(520, 'Air filter regulator Cv sizing worked example giving Cv 0.648 compared with rated Cv of two port sizes')
s.head('Air Filter Regulator Sizing by Cv, Worked Example', A2)
card(s, 20, 60, 430, ['*Cv = Q ÷ (22.48 × √(ΔP × P2 ÷ (T + 460)))', 'Q = 10 scfm, ΔP = 5 psi', 'P2 = 35 + 14.7 = 49.7 psia, T = 68 °F',
                      '5 × 49.7 ÷ 528 = 0.4706', '√0.4706 = 0.6860', '22.48 × 0.6860 = 15.42', '*Cv = 10 ÷ 15.42 = 0.648'], A2, L, 17, 40)
lab(s, 625, 82, 'Required vs rated Cv', A2, 'middle', 19, 'bold')
bars = [('Required for this duty', 0.648, '0.648', A), ('Type 330, quarter inch', 0.5, '0.5, too small', RED), ('Type 330, half inch', 2.5, '2.5, OK', GREEN)]
for i, (n, v, t, c) in enumerate(bars):
    y = 115 + i * 100
    lab(s, 475, y, n, INK, 'start', 17, 'bold')
    rect(s, 475, y + 12, 250, 32, '#f3f4f6', '#d1d5db', 1, 4)
    rect(s, 475, y + 12, 250 * v / 2.5, 32, c, c, 1, 4)
    tx = 475 + 250 * v / 2.5 + 10
    lab(s, tx if v < 2 else 715, y + 35, t, c if v < 2 else '#ffffff', 'start' if v < 2 else 'end', 17, 'bold')
s.box(20, 420, 760, 80, ['Size for peak demand', 'a full stroke of a large actuator, not steady control'], '#ffffff', A2, size=17)
fig(slug, 'air-filter-regulator-cv-sizing-infographic',
    'Air filter regulator Cv sizing for 10 scfm and 5 psi drop giving Cv 0.648',
    'Diagram by Instrumentation Blog of sizing an air filter regulator by Cv for 10 scfm at 35 psig with a 5 psi drop, giving 0.648, so the half inch Type 330 is needed.',
    'Air Filter Regulator Sizing by Cv', s.svg())

# ================= 10. Capacitor bank kVAR =================
slug = 'how-to-calculate-capacitor-bank-kvar-formula'
A, A2, L = '#a21caf', '#701a75', '#fdf4ff'

s = S(580, 'Power triangle before and after correcting 500 kW from power factor 0.75 to 0.95 with a 276.5 kVAR capacitor bank')
s.head('Capacitor Bank kVAR on the Power Triangle', A2)
O = (90, 470); K = 0.8
Bx = 90 + 500 * K; Y1 = 470 - 441 * K; Y2 = 470 - 164.5 * K
s.ln(O[0], O[1], Bx, O[1], INK, 4)
s.ln(Bx, O[1], Bx, Y2, A, 4)
s.ln(Bx, Y2, Bx, Y1, GREY, 4, '8 5')
s.ln(O[0], O[1], Bx, Y1, GREY, 3)
s.ln(O[0], O[1], Bx, Y2, A, 3.5)
s.ar(520, Y1 + 8, 520, Y2 - 8, RED, 3)
lab(s, 535, 210, 'Capacitor', RED, 'start', 17, 'bold'); lab(s, 535, 232, 'bank cancels', RED, 'start', 17); lab(s, 535, 254, '276.5 kVAR', RED, 'start', 17, 'bold')
lab(s, Bx, Y1 - 14, 'Before: 441 kVAR', GREY, 'middle', 17, 'bold')
lab(s, 505, 410, 'After: 164.5 kVAR', A, 'start', 17, 'bold')
lab(s, 250, 250, 'kVA 666.7 before', GREY, 'end', 17, 'bold')
lab(s, 330, 436, 'kVA 526.3 after', A, 'middle', 17, 'bold')
a1 = math.radians(41.4); a2 = math.radians(18.2)
path(s, f'M{90 + 50},{470} A50,50 0 0 0 {90 + 50 * math.cos(a1):.1f},{470 - 50 * math.sin(a1):.1f}', 'none', GREY, 2)
path(s, f'M{90 + 110},{470} A110,110 0 0 0 {90 + 110 * math.cos(a2):.1f},{470 - 110 * math.sin(a2):.1f}', 'none', A, 2)
lab(s, 110, 370, 'θ1 41.4°', GREY, 'middle', 17, 'bold')
lab(s, 212, 461, 'θ2 18.2°', A, 'start', 17, 'bold')
lab(s, 290, 500, '500 kW real power, unchanged', INK, 'middle', 17, 'bold')
s.box(60, 515, 680, 52, ['kVAR = 500 × (0.882 minus 0.329) = 276.5, round up to 300 kVAR'], L, A2, size=17)
fig(slug, 'calculate-capacitor-bank-power-triangle-diagram',
    'Power triangle for 500 kW corrected from 0.75 to 0.95 power factor with capacitor kVAR',
    'Diagram by Instrumentation Blog of the power triangle for a 500 kW plant: 441 kVAR at 0.75 power factor falls to 164.5 kVAR at 0.95 when the bank supplies 276.5 kVAR.',
    'The Power Triangle: Why kVAR Correction Works', s.svg())

s = S(580, 'Flowchart to calculate capacitor bank kVAR in four steps with the 500 kW example and a harmonic check')
s.head('How to Calculate Capacitor Bank kVAR, Step by Step', A2)
rows = [(['1. Existing PF angle', 'θ1 = arccos(PF1)'], 'PF1 0.75: θ1 = 41.4°, tan 0.882'),
        (['2. Target PF angle', 'θ2 = arccos(PF2)'], 'PF2 0.95: θ2 = 18.2°, tan 0.329'),
        (['3. Reactive power difference', 'kW × (tanθ1 minus tanθ2)'], '500 × 0.553 = 276.5 kVAR'),
        (['4. Round up to a step', '25, 50 or 100 kVAR steps'], 'Standard 300 kVAR bank')]
for i, (l, r) in enumerate(rows):
    y = 62 + i * 98
    s.box(30, y, 370, 72, l, L, A2, size=17)
    s.box(450, y + 8, 320, 56, [r], A if i == 3 else '#ffffff', A2, '#ffffff' if i == 3 else INK, size=17)
    s.ar(400, y + 36, 446, y + 36, A2, 2, '6 4')
    s.ar(215, y + 72, 215, y + 94 if i < 3 else y + 96, A2)
s.dia(215, 500, 370, 80, ['VFD or UPS load on site?'], '#fff7e6', A2, 17)
s.ar(400, 500, 446, 500, RED); lab(s, 423, 487, 'Yes', RED, 'middle', 17, 'bold')
s.box(450, 466, 320, 68, ['Add detuned reactor,', 'about 189 Hz at 50 Hz'], '#fff1f2', RED, size=17)
fig(slug, 'calculate-capacitor-bank-kvar-steps-flowchart',
    'How to calculate capacitor bank kVAR flowchart for 500 kW from 0.75 to 0.95 power factor',
    'Diagram by Instrumentation Blog of the four kVAR sizing steps for a 500 kW plant at 0.75 power factor: angles, tangent difference, 276.5 kVAR and a 300 kVAR bank, then a harmonic check.',
    'The kVAR Sizing Formula, Step by Step', s.svg())

s = S(520, 'Fixed, automatic and hybrid capacitor banks compared by how they work and best fit')
s.head('Fixed vs Automatic vs Hybrid Capacitor Banks', A2)
cols = [('Fixed bank', ['Set kVAR always', 'connected', '*Best fit', 'steady demand,', 'a running motor']),
        ('Automatic bank', ['Steps switched in', 'by a PF controller', '*Best fit', 'load that changes', 'across shifts']),
        ('Hybrid bank', ['Fixed base plus', 'automatic steps', '*Best fit', 'large plants, fewer', 'contactor cycles'])]
for i, (t, ls) in enumerate(cols):
    x = 25 + i * 255
    rect(s, x, 65, 240, 270, L if i != 1 else '#ffffff', A2, 2.5, 14)
    rect(s, x, 65, 240, 52, A, A2, 2.5, 14)
    lab(s, x + 120, 98, t, '#ffffff', 'middle', 19, 'bold')
    for j, ln in enumerate(ls):
        b = ln.startswith('*'); ln = ln.lstrip('*')
        lab(s, x + 120, 155 + j * 36 + (8 if j >= 2 else 0), ln, A2 if b else INK, 'middle', 17, 'bold' if b else 'normal'); chk(ln, 225)
s.box(25, 355, 750, 64, ['Oversized fixed bank', 'pushes the plant into a penalized leading power factor'], '#fff1f2', RED, size=17)
s.box(25, 435, 750, 64, ['Harmonic rich site', 'detuned reactors near 189 Hz, the 3.78th harmonic on 50 Hz'], '#ffffff', A2, size=17)
fig(slug, 'calculate-capacitor-bank-fixed-vs-automatic-infographic',
    'Fixed vs automatic vs hybrid capacitor bank comparison with leading PF and harmonic warnings',
    'Diagram by Instrumentation Blog comparing fixed, automatic and hybrid capacitor banks, with the risk of an oversized fixed bank and detuned reactors near 189 Hz on harmonic rich sites.',
    'Fixed vs Automatic Capacitor Banks', s.svg())

main()
