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
def ell(s, x, y, rx, ry, fill='#ffffff', stroke=INK, sw=2.5, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def poly(s, pts, fill, stroke, sw=2.5):
    s.raw(f'<polygon points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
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

# ================= 1. Hall effect current sensor =================
slug = 'hall-effect-current-sensor-acs712'
A, A2, L = '#0e7490', '#164e63', '#ecfeff'

s = S(520, 'Open loop versus closed loop Hall effect current sensor construction with core, air gap, Hall element and compensation coil')
s.head('Open Loop vs Closed Loop Hall Effect Current Sensor', A2)
for ox, title in ((20, 'Open loop'), (410, 'Closed loop')):
    rect(s, ox, 56, 370, 444, L, A2, 2, 14)
    lab(s, ox + 185, 86, title, A2, 'middle', 20, 'bold')
    cx, cy = ox + 120, 260
    # C shaped core with gap on the right
    path(s, f'M{cx+70},{cy-30} L{cx+70},{cy-90} L{cx-90},{cy-90} L{cx-90},{cy+90} L{cx+70},{cy+90} L{cx+70},{cy+30}', 'none', GREY, 22)
    rect(s, cx + 58, cy - 16, 24, 32, A, A2, 2, 3)
    # conductor through core window
    circ(s, cx - 10, cy, 26, '#fde68a', '#b45309', 2.5)
    lab(s, cx - 10, cy + 7, 'Ip', '#7c2d12', 'middle', 18, 'bold')
    lab(s, cx - 10, cy + 54, 'Conductor', '#7c2d12', 'middle', 17)
    lab(s, cx - 10, cy + 126, 'Ferrite core', GREY, 'middle', 17, 'bold')
    lab(s, cx + 98, cy - 24, 'Hall', A2, 'start', 17, 'bold')
    lab(s, cx + 98, cy - 4, 'element', A2, 'start', 17, 'bold')
    poly(s, [(ox + 290, cy + 12), (ox + 290, cy + 72), (ox + 340, cy + 42)], '#ffffff', A2)
    s.pl([(cx + 82, cy + 8), (cx + 120, cy + 8), (cx + 120, cy + 42), (ox + 290, cy + 42)], A2, 2.5, False)
    lab(s, ox + 305, cy + 100, 'Amplifier', A2, 'middle', 17)
s.ar(350, 302, 382, 302, A2)
lab(s, 205, 444, 'Output = Vout, amplified', A2, 'middle', 17, 'bold')
lab(s, 205, 472, 'Hall voltage directly', A2, 'middle', 17)
# closed loop: secondary coil on core top leg
for k in range(6):
    ell(s, 492 + k * 16, 170, 7, 20, 'none', '#b45309', 3)
s.pl([(750, 302), (770, 302), (770, 118), (572, 118), (572, 150)], A2, 2.5, False)
lab(s, 680, 110, 'Coil current Is', A2, 'middle', 17)
s.pl([(492, 150), (492, 118), (474, 118)], A2, 2.5, False)
rect(s, 434, 106, 40, 24, '#ffffff', A2, 2.5)
lab(s, 454, 152, 'Rm', A2, 'middle', 17, 'bold')
s.pl([(434, 118), (426, 118), (426, 140)], A2, 2.5, False); s.ln(416, 140, 436, 140, A2, 2.5); s.ln(420, 146, 432, 146, A2, 2)
lab(s, 595, 444, 'Output = Is through Rm,', A2, 'middle', 17, 'bold')
lab(s, 595, 472, 'coil cancels core flux', A2, 'middle', 17)
fig(slug, 'hall-effect-current-sensor-open-vs-closed-loop-diagram',
    'Hall effect current sensor open loop vs closed loop diagram with core, gap and coil',
    'Diagram by Instrumentation Blog of open loop and closed loop Hall effect current sensors: a Hall element in the core gap, and a secondary coil that cancels the core flux.',
    'Open Loop vs Closed Loop', s.svg())

s = S(560, 'Flowchart for reading an ACS712 Hall current sensor with a microcontroller ADC: sample, remove offset, scale and filter')
s.head('Reading a Hall Current Sensor With a Microcontroller', A2)
steps = [('1. Sensor output', 'Voltage centred at half supply'), ('2. ADC sample', '10 bit, 5 V: 4.88 mV per count'),
         ('3. Remove offset', 'Subtract zero current value 2.5 V'), ('4. Scale', 'Divide by 100 mV per A'),
         ('5. Filter', 'Average for DC, RMS for AC')]
y = 58
for i, (t1, t2) in enumerate(steps):
    s.box(40, y, 400, 74, [t1, t2], L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 4: s.ar(240, y + 74, 240, y + 96, A2)
    y += 96
card(s, 470, 58, 310, ['Vout = 3.1 V', 'Offset = 2.5 V', '3.1 minus 2.5 = 0.6 V', '0.6 ÷ 0.1 V per A', '*Current = 6.0 A'], A2, L, 18, 34, 'Worked example')
card(s, 470, 330, 310, ['4.88 mV ÷ 100 mV per A', '*about 49 mA per count', 'Oversample for finer steps'], A2, '#ffffff', 17, 32, 'ADC resolution')
fig(slug, 'hall-effect-current-sensor-microcontroller-reading-flowchart',
    'ACS712 Hall sensor to microcontroller ADC flowchart: sample, remove offset, scale, filter',
    'Diagram by Instrumentation Blog of the steps to read a Hall current sensor with an ADC, with the 3.1 V to 6.0 A example and 49 mA per count resolution.',
    'Reading the Output With a Microcontroller', s.svg())

s = S(520, 'ACS712 20 A output voltage versus current graph: 2.5 V at zero, 100 mV per A, 3.1 V at 6 A')
s.head('ACS712 Output Voltage vs Current (20 A, 5 V)', A2)
gx0, gy0, gw, gh = 90, 70, 400, 380
rect(s, gx0, gy0, gw, gh, '#ffffff', GREY, 1.5)
def X(i): return gx0 + (i + 20) / 40 * gw
def Y(v): return gy0 + gh - (v - 0.5) / 4.0 * gh
for i in (-20, -10, 0, 10, 20):
    s.ln(X(i), gy0, X(i), gy0 + gh, '#e5e7eb', 1); lab(s, X(i), gy0 + gh + 24, str(i).replace('-', '−'), INK, 'middle', 17)
for v in (0.5, 1.5, 2.5, 3.5, 4.5):
    s.ln(gx0, Y(v), gx0 + gw, Y(v), '#e5e7eb', 1); lab(s, gx0 - 8, Y(v) + 6, f'{v}', INK, 'end', 17)
lab(s, gx0 + gw / 2, gy0 + gh + 50, 'Current, A', INK, 'middle', 17, 'bold')
lab(s, 24, gy0 - 14, 'Vout, V', INK, 'start', 17, 'bold')
s.ln(X(-20), Y(0.5), X(20), Y(4.5), A, 4)
s.ln(X(6), Y(3.1), X(6), gy0 + gh, A2, 2, '6 4'); s.ln(gx0, Y(3.1), X(6), Y(3.1), A2, 2, '6 4')
dot(s, X(6), Y(3.1), RED, 7); dot(s, X(0), Y(2.5), A2, 7)
lab(s, X(6) + 12, Y(3.1) + 22, '6 A, 3.1 V', RED, 'start', 17, 'bold')
lab(s, X(0) - 14, Y(2.5) - 12, '0 A, 2.5 V', A2, 'end', 17, 'bold')
lab(s, X(-4), Y(0.85), 'Negative current', GREY, 'middle', 17)
card(s, 520, 64, 260, ['5 A: 185 mV per A', '20 A: 100 mV per A', '30 A: 66 mV per A'], A2, L, 17, 32, 'ACS712 sensitivity')
card(s, 520, 250, 260, ['I = (Vout minus Voff)', '÷ Sensitivity', 'Isolation 2.4 kV RMS', 'or more (datasheet)'], A2, '#ffffff', 17, 32, 'Formula')
fig(slug, 'hall-effect-current-sensor-acs712-output-graph-infographic',
    'ACS712 output voltage vs current graph, 2.5 V offset and 100 mV per A',
    'Diagram by Instrumentation Blog of the ACS712 20 A transfer line: 2.5 V at zero current, 100 mV per ampere, so 3.1 V means 6.0 A.',
    'Hall Voltage Formula', s.svg())

# ================= 2. Electronic cooling fans =================
slug = 'electronic-cooling-fans-thermal-efficiency'
A, A2, L = '#ea580c', '#7c2d12', '#fff7ed'

s = S(500, 'Forced air cooling path in an electronics enclosure: heat source, heatsink, cooling fan and exhaust air')
s.head('How Electronic Cooling Fans Remove Heat', A2)
rect(s, 40, 70, 720, 300, '#f9fafb', GREY, 3, 10)
lab(s, 400, 96, 'Electronics enclosure', GREY, 'middle', 17, 'bold')
# fan at left inlet
rect(s, 28, 160, 24, 120, '#ffffff', A2, 2.5, 4)
ell(s, 40, 190, 8, 26, L, A, 2.5); ell(s, 40, 250, 8, 26, L, A, 2.5); dot(s, 40, 220, A2, 6)
lab(s, 40, 304, 'Fan', A2, 'middle', 17, 'bold')
for yy in (180, 220, 260):
    s.ar(70, yy, 200, yy, BLUE, 3)
lab(s, 135, 160, 'Cool air', BLUE, 'middle', 17, 'bold')
# PCB, chip, heatsink
rect(s, 230, 320, 360, 16, '#bbf7d0', GREEN, 2)
lab(s, 410, 358, 'PCB', GREEN, 'middle', 17, 'bold')
rect(s, 340, 290, 140, 30, A, A2, 2, 3)
lab(s, 410, 312, 'Chip', '#ffffff', 'middle', 17, 'bold')
rect(s, 320, 270, 180, 20, '#d1d5db', GREY, 2)
for k in range(8):
    rect(s, 326 + k * 22, 150, 10, 120, '#d1d5db', GREY, 1.5)
lab(s, 410, 136, 'Heatsink fins', GREY, 'middle', 17, 'bold')
for yy in (180, 220, 260):
    s.ar(610, yy, 740, yy, RED, 3)
lab(s, 680, 160, 'Warm air out', RED, 'middle', 17, 'bold')
X4 = [(40, '1', 'Heat generated', 'at the source'), (230, '2', 'Conduction into', 'the heatsink'), (420, '3', 'Fan moves air', 'across fins'), (610, '4', 'Convection', 'carries heat out')]
for x, n, a, b in X4:
    s.box(x, 392, 170, 76, [a, b], L, A2, size=17)
    num(s, x + 14, 396, n, A)
fig(slug, 'electronic-cooling-fans-forced-air-heat-path-diagram',
    'Electronic cooling fans forced air diagram: chip, heatsink, cool air in and warm air out',
    'Diagram by Instrumentation Blog of the four stage forced air cooling path: heat from the chip conducts into the heatsink and the fan air carries it out.',
    'How Forced-Air Cooling Removes Heat', s.svg())

s = S(600, 'Cooling fan sizing and selection flowchart: airflow formula, 20 percent margin, axial or centrifugal blower, ball or sleeve bearing')
s.head('Cooling Fan Sizing and Selection Flowchart', A2)
s.box(170, 56, 460, 56, ['1. Find heat dissipated P (W) and', 'allowable temperature rise ΔT (°C)'], L, A2, size=17)
s.ar(400, 112, 400, 130, A2)
s.box(170, 132, 460, 56, ['2. CFM = 3.16 × P ÷ ΔT', '200 W, 10 °C: 63.2 CFM'], '#ffffff', A2, size=17)
s.ar(400, 188, 400, 206, A2)
s.box(170, 208, 460, 56, ['3. Add about 20 % margin', '63.2 × 1.2 = 75.8 CFM'], L, A2, size=17)
s.ar(400, 264, 400, 284, A2)
s.dia(400, 328, 360, 84, ['Ducts, filters or', 'high resistance?'], '#fff7e6', A2, 17)
s.pl([(220, 328), (130, 328), (130, 380)], A2); lab(s, 175, 318, 'No', GREEN, 'middle', 17, 'bold')
s.pl([(580, 328), (670, 328), (670, 380)], A2); lab(s, 625, 318, 'Yes', RED, 'middle', 17, 'bold')
s.box(20, 382, 230, 70, ['Axial fan', 'high flow, low pressure'], '#ffffff', A2, size=17)
s.box(560, 382, 220, 70, ['Centrifugal blower', 'high static pressure'], '#ffffff', A2, size=17)
s.pl([(130, 452), (130, 480), (380, 480)], A2, 2.5, False); s.pl([(670, 452), (670, 480), (420, 480)], A2, 2.5, False)
s.ar(400, 480, 400, 498, A2)
s.box(120, 500, 560, 80, ['4. Bearing: ambient above 40 °C or dense,', 'industrial duty: ball bearing, any orientation', 'cool, low duty: sleeve bearing, mount vertically'], A, A2, '#ffffff', 17)
fig(slug, 'electronic-cooling-fans-sizing-selection-flowchart',
    'Cooling fan sizing flowchart: CFM formula, margin, axial or blower, bearing choice',
    'Diagram by Instrumentation Blog of cooling fan selection: 200 W at 10 °C rise needs 63.2 CFM, 75.8 CFM with margin, then fan type and bearing choice.',
    'Cooling Fan Types Compared', s.svg())

s = S(560, 'Ball versus sleeve bearing cooling fan L10 life in thousand hours at 25, 40, 50, 60 and 70 degrees C')
s.head('Cooling Fan Bearing Life: Ball vs Sleeve (L10)', A2)
gx0, gy0, gw, gh = 90, 80, 520, 340
def Yh(v): return gy0 + gh - v / 100 * gh
for v in (0, 25, 50, 75, 100):
    s.ln(gx0, Yh(v), gx0 + gw, Yh(v), '#e5e7eb', 1); lab(s, gx0 - 8, Yh(v) + 6, str(v), INK, 'end', 17)
s.ln(gx0, gy0 + gh, gx0 + gw, gy0 + gh, INK, 2)
lab(s, 20, 62, 'Thousand hours', INK, 'start', 17, 'bold')
data = [('25 °C', 95, 80), ('40 °C', 75, 52), ('50 °C', 63, 40), ('60 °C', 54, 30), ('70 °C', 45, 0)]
for i, (t, b, sl) in enumerate(data):
    x = gx0 + 20 + i * 102
    rect(s, x, Yh(b), 36, gh - (Yh(b) - gy0), A, A2, 1.5)
    lab(s, x + 18, Yh(b) - 8, str(b), A2, 'middle', 17, 'bold')
    if sl:
        rect(s, x + 40, Yh(sl), 36, gh - (Yh(sl) - gy0), '#d1d5db', GREY, 1.5)
        lab(s, x + 58, Yh(sl) - 8, str(sl), GREY, 'middle', 17, 'bold')
    else:
        lab(s, x + 58, Yh(0) - 10, 'Fails', RED, 'middle', 17, 'bold')
    lab(s, x + 38, gy0 + gh + 26, t, INK, 'middle', 17)
rect(s, 640, 90, 22, 22, A, A2, 1.5); lab(s, 670, 107, 'Ball', A2, 'start', 17, 'bold')
rect(s, 640, 124, 22, 22, '#d1d5db', GREY, 1.5); lab(s, 670, 141, 'Sleeve', GREY, 'start', 17, 'bold')
card(s, 630, 170, 160, ['Base 100 %', '+10 °C: 50 %', '+20 °C: 25 %', '+30 °C: 12 %'], A2, L, 17, 32, '10 °C rule')
lab(s, 400, 490, 'L10 life: hours until 10 % of a fan population fails', A2, 'middle', 17, 'bold')
lab(s, 400, 520, 'Data: NMB Technologies bearing test results', GREY, 'middle', 17)
fig(slug, 'electronic-cooling-fans-ball-vs-sleeve-bearing-life-infographic',
    'Cooling fan ball vs sleeve bearing life chart from 25 to 70 °C',
    'Diagram by Instrumentation Blog of L10 cooling fan life: ball bearings fall from 95K to 45K hours by 70 °C, while sleeve bearings fail at 70 °C.',
    'Real Bearing Life Data: Ball vs Sleeve', s.svg())

# ================= 3. Viscosity measurement =================
slug = 'viscosity-measurement-explained'
A, A2, L = '#a16207', '#713f12', '#fefce8'
LIQ = '#fde68a'

s = S(580, 'Four viscometer types: capillary tube, falling ball, rotational spindle and vibrational probe working principles')
s.head('Viscosity Measurement: 4 Types of Viscometers', A2)
P = [(20, 56), (410, 56), (20, 316), (410, 316)]
for (px, py), t in zip(P, ['Capillary', 'Falling ball', 'Rotational', 'Vibrational']):
    rect(s, px, py, 370, 248, '#ffffff', A2, 2, 12)
    lab(s, px + 20, py + 30, t, A2, 'start', 20, 'bold')
# capillary: bulb and narrow tube
px, py = P[0]
ell(s, px + 90, py + 100, 26, 34, LIQ, A2, 2.5)
rect(s, px + 85, py + 134, 10, 90, LIQ, A2, 2)
rect(s, px + 85, py + 40, 10, 26, '#ffffff', A2, 2)
s.ln(px + 56, py + 66, px + 124, py + 66, RED, 2); s.ln(px + 56, py + 134, px + 124, py + 134, RED, 2)
s.ar(px + 108, py + 160, px + 108, py + 214, A2, 2.5)
lab(s, px + 150, py + 80, 'Time t for fixed', INK, 'start', 17)
lab(s, px + 150, py + 104, 'volume to pass', INK, 'start', 17)
lab(s, px + 150, py + 128, 'narrow tube', INK, 'start', 17)
lab(s, px + 150, py + 176, "Poiseuille's law", A2, 'start', 17, 'bold')
lab(s, px + 150, py + 200, 'Newtonian, clear', GREY, 'start', 17)
# falling ball
px, py = P[1]
rect(s, px + 60, py + 50, 70, 180, LIQ, A2, 2.5, 4)
circ(s, px + 95, py + 110, 14, GREY, INK, 2)
s.ar(px + 95, py + 128, px + 95, py + 170, RED, 3)
s.ln(px + 60, py + 90, px + 130, py + 90, A2, 1.5, '5 4'); s.ln(px + 60, py + 200, px + 130, py + 200, A2, 1.5, '5 4')
lab(s, px + 150, py + 80, 'Time the ball', INK, 'start', 17)
lab(s, px + 150, py + 104, 'between two', INK, 'start', 17)
lab(s, px + 150, py + 128, 'marks', INK, 'start', 17)
lab(s, px + 150, py + 176, "Stokes' law", A2, 'start', 17, 'bold')
lab(s, px + 150, py + 200, 'Not for opaque fluid', GREY, 'start', 17)
# rotational
px, py = P[2]
rect(s, px + 60, py + 44, 70, 34, A, A2, 2, 4); lab(s, px + 95, py + 67, 'M', '#ffffff', 'middle', 18, 'bold')
s.ln(px + 95, py + 78, px + 95, py + 160, INK, 4)
rect(s, px + 45, py + 120, 100, 110, LIQ, A2, 2.5, 4)
rect(s, px + 80, py + 160, 30, 46, GREY, INK, 2, 4)
path(s, f'M{px+65},{py+104} A30 10 0 1 0 {px+125},{py+104}', 'none', RED, 3)
lab(s, px + 160, py + 80, 'Torque to turn', INK, 'start', 17)
lab(s, px + 160, py + 104, 'a spindle at set', INK, 'start', 17)
lab(s, px + 160, py + 128, 'speed', INK, 'start', 17)
lab(s, px + 160, py + 176, 'Wide range,', A2, 'start', 17, 'bold')
lab(s, px + 160, py + 200, 'non Newtonian too', A2, 'start', 17, 'bold')
# vibrational
px, py = P[3]
rect(s, px + 30, py + 140, 130, 60, LIQ, A2, 2.5)
lab(s, px + 95, py + 230, 'Process pipe', GREY, 'middle', 17)
rect(s, px + 80, py + 60, 30, 40, '#ffffff', A2, 2, 3)
s.ln(px + 87, py + 100, px + 87, py + 180, A2, 4); s.ln(px + 103, py + 100, px + 103, py + 180, A2, 4)
path(s, f'M{px+70},{py+160} q-8 8 0 16', 'none', RED, 2.5); path(s, f'M{px+120},{py+160} q8 8 0 16', 'none', RED, 2.5)
lab(s, px + 180, py + 80, 'Damping of a', INK, 'start', 17)
lab(s, px + 180, py + 104, 'vibrating probe', INK, 'start', 17)
lab(s, px + 180, py + 128, 'or tuning fork', INK, 'start', 17)
lab(s, px + 180, py + 176, 'In line, no', A2, 'start', 17, 'bold')
lab(s, px + 180, py + 200, 'moving parts', A2, 'start', 17, 'bold')
fig(slug, 'viscosity-measurement-viscometer-types-diagram',
    'Viscosity measurement viscometer types: capillary, falling ball, rotational and vibrational',
    'Diagram by Instrumentation Blog of the four viscometer principles: flow time in a capillary, falling ball time, spindle torque and damping of a vibrating probe.',
    'Types of Viscometers', s.svg())

s = S(560, 'Viscometer selection flowchart: vibrational for in line, rotational for non Newtonian, capillary or falling ball for lab')
s.head('Viscometer Selection Flowchart', A2)
s.box(110, 52, 300, 46, ['Fluid sample or process line'], L, A2, size=17)
s.ar(260, 98, 260, 114, A2)
s.dia(260, 160, 300, 90, ['Continuous', 'in line monitoring?'], '#fff7e6', A2, 17)
s.ar(410, 160, 530, 160, A2); lab(s, 470, 150, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(532, 120, 248, 80, ['Vibrational', 'no consumables, weaker', 'at very high viscosity'], '#ffffff', A2, size=17)
s.ar(260, 205, 260, 232, A2); lab(s, 272, 226, 'No', RED, 'start', 17, 'bold')
s.dia(260, 284, 340, 100, ['Non Newtonian, opaque', 'or very viscous?'], '#fff7e6', A2, 17)
s.ar(430, 284, 530, 284, A2); lab(s, 480, 274, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(532, 244, 248, 80, ['Rotational', 'wide range, needs', 'regular calibration'], '#ffffff', A2, size=17)
s.ar(260, 334, 260, 360, A2); lab(s, 272, 354, 'No', RED, 'start', 17, 'bold')
s.dia(260, 404, 300, 84, ['Highest lab', 'precision needed?'], '#fff7e6', A2, 17)
s.ar(410, 404, 530, 404, A2); lab(s, 470, 394, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(532, 364, 248, 80, ['Capillary', 'transparent Newtonian,', 'hard to clean'], '#ffffff', A2, size=17)
s.ar(260, 446, 260, 470, A2); lab(s, 272, 464, 'No', RED, 'start', 17, 'bold')
s.box(110, 472, 300, 70, ['Falling ball', 'simple, low cost lab test'], A, A2, '#ffffff', 17)
fig(slug, 'viscosity-measurement-viscometer-selection-flowchart',
    'Viscometer selection flowchart: vibrational, rotational, capillary or falling ball by fluid',
    'Diagram by Instrumentation Blog of choosing a viscometer from the comparison table: in line, non Newtonian or opaque, lab precision or simple low cost checks.',
    'Comparison Table', s.svg())

s = S(500, 'Dynamic vs kinematic viscosity formula nu equals mu divided by rho with worked example 88 cP and 0.88 giving 100 cSt')
s.head('Dynamic vs Kinematic Viscosity Formula', A2)
rect(s, 200, 60, 400, 80, L, A2, 2.5, 14)
lab(s, 400, 114, 'ν = μ ÷ ρ', A2, 'middle', 36, 'bold')
card(s, 25, 166, 360, ['μ, force to shear the fluid', 'Units: Pa·s or cP', '1 cP = 1 mPa·s', 'Independent of density'], A2, '#ffffff', 17, 32, 'Dynamic viscosity μ')
card(s, 415, 166, 360, ['ν, flow under gravity alone', 'Units: m²/s, St or cSt', '1 cSt = 1 mm²/s', 'Engine oil grading'], A2, '#ffffff', 17, 32, 'Kinematic viscosity ν')
s.box(25, 380, 750, 96, ['Worked example: oil', 'μ = 88 cP, ρ = 0.88 g/cm³', 'ν = 88 ÷ 0.88 = 100 cSt'], A, A2, '#ffffff', 19)
fig(slug, 'viscosity-measurement-dynamic-kinematic-formula-infographic',
    'Dynamic vs kinematic viscosity formula example: 88 cP oil at 0.88 gives 100 cSt',
    'Diagram by Instrumentation Blog of the kinematic viscosity formula with units and the oil example: 88 cP divided by density 0.88 g/cm³ equals 100 cSt.',
    'Dynamic vs Kinematic Viscosity', s.svg())

# ================= 4. Flow switch =================
slug = 'flow-switch-working-principle-paddle-dp-thermal'
A, A2, L = '#2563eb', '#1e3a8a', '#eff6ff'
WAT = '#bfdbfe'

s = S(500, 'Flow switch types: paddle vane with microswitch, differential pressure across orifice, thermal heated and reference probes')
s.head('Flow Switch Types: Paddle, DP and Thermal', A2)
for i, t in enumerate(['Paddle (vane)', 'Differential pressure', 'Thermal']):
    px = 15 + i * 262
    rect(s, px, 54, 250, 430, '#ffffff', A2, 2, 12)
    lab(s, px + 125, 82, t, A2, 'middle', 19, 'bold')
    rect(s, px + 10, 260, 230, 70, WAT, A2, 2.5)
    s.ar(px + 20, 314, px + 60, 314, A2, 2.5)
    lab(s, px + 125, 358, 'Flow', GREY, 'middle', 17)
# paddle
px = 15
rect(s, px + 95, 150, 60, 50, L, A2, 2.5, 4); lab(s, px + 125, 181, 'SPDT', A2, 'middle', 17, 'bold')
s.ln(px + 125, 200, px + 125, 262, INK, 3)
poly(s, [(px + 125, 262), (px + 150, 318), (px + 162, 314), (px + 133, 260)], A, A2, 2)
lab(s, px + 125, 398, 'Drag deflects vane,', INK, 'middle', 17)
lab(s, px + 125, 422, 'lever trips switch,', INK, 'middle', 17)
lab(s, px + 125, 446, 'spring sets point', INK, 'middle', 17)
lab(s, px + 125, 132, 'Microswitch', A2, 'middle', 17)
# dp
px = 277
s.ln(px + 125, 260, px + 125, 284, INK, 5); s.ln(px + 125, 306, px + 125, 330, INK, 5)
s.pl([(px + 85, 260), (px + 85, 200), (px + 100, 200)], A2, 2.5, False)
s.pl([(px + 165, 260), (px + 165, 200), (px + 150, 200)], A2, 2.5, False)
rect(s, px + 100, 160, 50, 70, L, A2, 2.5, 4); s.ln(px + 125, 166, px + 125, 224, A, 3)
lab(s, px + 70, 192, 'H', A2, 'middle', 17, 'bold'); lab(s, px + 180, 192, 'L', A2, 'middle', 17, 'bold')
lab(s, px + 125, 132, 'Diaphragm switch', A2, 'middle', 17)
lab(s, px + 125, 398, 'Orifice makes DP,', INK, 'middle', 17)
lab(s, px + 125, 422, 'DP above setpoint', INK, 'middle', 17)
lab(s, px + 125, 446, 'trips the switch', INK, 'middle', 17)
# thermal
px = 539
rect(s, px + 70, 160, 110, 50, L, A2, 2.5, 4); lab(s, px + 125, 191, 'Compare', A2, 'middle', 17, 'bold')
rect(s, px + 92, 210, 12, 80, RED, '#7f1d1d', 2, 4); rect(s, px + 146, 210, 12, 80, GREY, INK, 2, 4)
lab(s, px + 84, 244, 'Heated', RED, 'end', 17, 'bold'); lab(s, px + 166, 244, 'Ref', GREY, 'start', 17, 'bold')
lab(s, px + 125, 132, 'Electronics', A2, 'middle', 17)
lab(s, px + 125, 398, 'Flow carries heat,', INK, 'middle', 17)
lab(s, px + 125, 422, 'ΔT falls below', INK, 'middle', 17)
lab(s, px + 125, 446, 'setpoint: trips', INK, 'middle', 17)
fig(slug, 'flow-switch-paddle-dp-thermal-types-diagram',
    'Flow switch types diagram: paddle vane, differential pressure orifice and thermal probes',
    'Diagram by Instrumentation Blog of the three flow switch types: a paddle deflected by drag, a DP switch across an orifice and heated plus reference thermal probes.',
    'Flow Switch Types Explained', s.svg())

s = S(600, 'Flow switch type selector flowchart by fluid, trip velocity and application: paddle, DP or thermal')
s.head('Flow Switch Type Selector Flowchart', A2)
s.box(110, 50, 300, 44, ['Fluid and trip velocity known'], L, A2, size=17)
s.ar(260, 94, 260, 109, A2)
Q = [(156, ['Steam or hot gas, or', 'filter DP monitoring?'], ['DP switch', 'orifice, 316 SS wetted']),
     (284, ['Clean gas, air or', 'trip below 0.05 m/s?'], ['Thermal switch', 'clean, low viscosity']),
     (412, ['Slurry, dirty or', 'above 100 cP?'], ['DP switch', 'no paddle in the flow'])]
for i, (cy, q, r) in enumerate(Q):
    s.dia(260, cy, 340, 92, q, '#fff7e6', A2, 17)
    s.ar(430, cy, 520, cy, A2); lab(s, 475, cy - 10, 'Yes', GREEN, 'middle', 17, 'bold')
    s.box(522, cy - 38, 258, 76, r, '#ffffff', A2, size=17)
    s.ar(260, cy + 46, 260, cy + 82, A2); lab(s, 272, cy + 72, 'No', RED, 'start', 17, 'bold')
s.box(80, 494, 360, 78, ['Paddle switch', 'clean liquid, normal velocity,', 'pump seal protection'], A, A2, '#ffffff', 17)
lab(s, 610, 520, 'Paddle needs about', A2, 'middle', 17, 'bold')
lab(s, 610, 544, '0.1 to 0.3 m/s in liquid', A2, 'middle', 17)
fig(slug, 'flow-switch-type-selection-flowchart',
    'Flow switch selection flowchart: DP for steam, thermal for low flow, paddle for clean liquid',
    'Diagram by Instrumentation Blog of choosing a flow switch: DP for steam, filters and dirty or viscous fluids, thermal for gas and very low flow, paddle otherwise.',
    'Flow Switch Type Selector', s.svg())

s = S(530, 'Flow switch minimum detectable velocity ranges on a log scale and DP square root trip point 50 percent DP equals 70.7 percent velocity')
s.head('Flow Switch Minimum Detectable Velocity', A2)
gx0, gw = 230, 520
def Xv(v): return gx0 + (math.log10(v) + 3) / 3 * gw
for v, t in ((0.001, '0.001'), (0.01, '0.01'), (0.1, '0.1'), (1, '1')):
    s.ln(Xv(v), 70, Xv(v), 300, '#e5e7eb', 1.5); lab(s, Xv(v), 324, t, INK, 'middle', 17)
lab(s, 490, 350, 'Minimum velocity, m/s (log scale)', INK, 'middle', 17, 'bold')
rows = [('Paddle', 0.1, 0.3, A), ('DP', 0.05, 0.5, '#0891b2'), ('Thermal liquid', 0.001, 0.05, RED), ('Thermal gas', 0.01, 0.3, '#f97316')]
for i, (t, a, b, c) in enumerate(rows):
    y = 84 + i * 54
    lab(s, gx0 - 12, y + 24, t, A2, 'end', 17, 'bold')
    rect(s, Xv(a), y + 4, Xv(b) - Xv(a), 30, c, A2, 1.5, 6)
s.box(25, 376, 360, 130, ['DP trip is square root', 'Setpoint at 50 % of max DP', 'trips at √0.5 = 70.7 %', 'of max velocity, not 50 %'], L, A2, size=17)
s.box(415, 376, 360, 130, ['Response time', 'Paddle: under 1 s', 'DP: under 1 s', 'Thermal: 2 to 30 s'], '#ffffff', A2, size=17)
fig(slug, 'flow-switch-minimum-velocity-comparison-infographic',
    'Flow switch minimum velocity chart for paddle, DP and thermal types with response time',
    'Diagram by Instrumentation Blog of minimum detectable velocities for paddle, DP and thermal flow switches, plus the DP square root rule and response times.',
    'switch types: full comparison', s.svg())

# ================= 5. Turbine flow meter =================
slug = 'turbine-flow-meter-working'
A, A2, L = '#059669', '#064e3b', '#ecfdf5'
WAT = '#dbeafe'

s = S(520, 'Turbine flow meter cross section: flow straightener, rotor blades on bearings, magnetic pickup, pulse output and 4 to 20 mA transmitter')
s.head('Turbine Flow Meter Construction and Pulse Output', A2)
rect(s, 60, 196, 520, 130, WAT, GREY, 3)
rect(s, 44, 176, 16, 170, '#d1d5db', GREY, 2); rect(s, 580, 176, 16, 170, '#d1d5db', GREY, 2)
for yy in (216, 240, 262, 284, 306):
    s.ln(110, yy, 200, yy, GREY, 3)
lab(s, 155, 372, 'Flow straightener', GREY, 'middle', 17, 'bold')
s.ar(70, 168, 150, 168, BLUE, 3)
lab(s, 110, 156, 'Flow', BLUE, 'middle', 17, 'bold')
s.ln(220, 261, 500, 261, INK, 6)
rect(s, 226, 244, 20, 34, '#9ca3af', INK, 2); rect(s, 474, 244, 20, 34, '#9ca3af', INK, 2)
s.ln(236, 244, 236, 200, GREY, 3); s.ln(484, 244, 484, 200, GREY, 3)
lab(s, 484, 372, 'Bearing support', GREY, 'middle', 17, 'bold')
s.ln(484, 352, 484, 282, GREY, 1.5, '4 3')
ell(s, 360, 261, 44, 16, '#d1d5db', INK, 2)
for k in range(4):
    bx = 322 + k * 22
    poly(s, [(bx, 204), (bx + 14, 204), (bx + 26, 318), (bx + 12, 318)], A, A2, 1.5)
lab(s, 360, 372, 'Rotor blades', A2, 'middle', 17, 'bold')
rect(s, 340, 132, 40, 64, L, A2, 2.5, 4)
for k in range(4): s.ln(344, 144 + k * 12, 376, 150 + k * 12, A2, 2)
lab(s, 280, 150, 'Magnetic', A2, 'end', 17, 'bold'); lab(s, 280, 172, 'pickup coil', A2, 'end', 17, 'bold')
s.pl([(360, 132), (360, 96), (600, 96)], A2, 2.5, False)
pp = [(410, 96)]
for k in range(5):
    x = 420 + k * 30
    pp += [(x, 96), (x, 72), (x + 14, 72), (x + 14, 96)]
s.pl(pp, RED, 2.5, False)
lab(s, 480, 126, 'One pulse per blade', RED, 'middle', 17)
rect(s, 600, 66, 180, 64, L, A2, 2.5, 8)
lab(s, 690, 94, 'Transmitter', A2, 'middle', 17, 'bold'); lab(s, 690, 118, 'Q = f ÷ K', A2, 'middle', 17)
s.ar(690, 130, 690, 196, A2)
s.box(610, 198, 160, 90, ['Outputs', 'Pulse: totalise', '4 to 20 mA: DCS'], '#ffffff', A2, size=17)
s.box(60, 420, 680, 74, ['Rotor speed is proportional to flow velocity:', 'double the velocity, double the pulse frequency'], A, A2, '#ffffff', 18)
fig(slug, 'turbine-flow-meter-construction-pulse-pickup-diagram',
    'Turbine flow meter diagram: straightener, rotor blades, bearings, magnetic pickup and outputs',
    'Diagram by Instrumentation Blog of a turbine flow meter: the rotor spins with flow, the magnetic pickup gives one pulse per blade and the transmitter divides by K.',
    'How Turbine Flow Meter Converts Pulses to Flow Rate', s.svg())

s = S(560, 'Turbine flow meter working principle flowchart in five steps from fluid on rotor blades to pulse and 4 to 20 mA output')
s.head('Turbine Flow Meter Working Step by Step', A2)
steps = [('Fluid strikes angled blades', 'tangential force spins the rotor'), ('Rotor speed proportional to', 'flow velocity, in calibrated range'),
         ('Pickup gives one pulse per blade', 'reluctance coil or Hall sensor'), ('Flow = frequency ÷ K factor', 'K from factory calibration'),
         ('Output pulse or 4 to 20 mA', 'pulse for custody transfer')]
for i, (a, b) in enumerate(steps):
    y = 56 + i * 98
    x = 40 if i % 2 == 0 else 250
    s.box(x, y, 500, 76, [a, b], L if i % 2 == 0 else '#ffffff', A2, size=18)
    num(s, x + 22, y + 38, i + 1, A, 18)
    if i < 4:
        s.ar(395, y + 76, 395, y + 98, A2)
fig(slug, 'turbine-flow-meter-working-principle-flowchart',
    'Turbine flow meter working principle flowchart from rotor blades to pulse and mA output',
    'Diagram by Instrumentation Blog of the five turbine flow meter working steps: blades spin the rotor, the pickup counts blades and the K factor converts to flow.',
    'How a Turbine Flow Meter Works: Step by Step', s.svg())

s = S(540, 'Turbine flow meter K factor formula and worked example 25 Hz with 150 pulses per litre gives 10.0 L/min')
s.head('Turbine Flow Meter K Factor Formula Example', A2)
card(s, 25, 58, 370, ['Q (L/min) = f ÷ K × 60', 'Q (m³/h) = f ÷ K × 3600', 'K in pulses/L or pulses/m³', 'Total = pulse count ÷ K'], A2, L, 18, 34, 'K factor formulas')
card(s, 405, 58, 370, ['K = 150 pulses per litre', 'f = 25 Hz', 'Q = 25 ÷ 150 × 60', '*Q = 10.0 L/min'], A2, L, 18, 34, 'Worked example')
lab(s, 400, 284, 'One second of pickup output at 25 Hz: 25 pulses', A2, 'middle', 18, 'bold')
pp = [(40, 360)]
for k in range(25):
    x = 50 + k * 28.8
    pp += [(x, 360), (x, 316), (x + 14, 316), (x + 14, 360)]
pp.append((770, 360))
s.pl(pp, A, 2.5, False)
s.ln(50, 384, 770, 384, INK, 2); s.ln(50, 376, 50, 392, INK, 2); s.ln(770, 376, 770, 392, INK, 2)
lab(s, 410, 410, '1 s', INK, 'middle', 17, 'bold')
s.box(25, 432, 750, 88, ['K factor is unique to each meter', 'Read it from the nameplate; it shifts with viscosity', 'Accuracy ±0.25 to 1 % of reading, turndown about 10:1'], '#ffffff', A2, size=17)
fig(slug, 'turbine-flow-meter-k-factor-formula-infographic',
    'Turbine flow meter K factor example: 25 Hz at 150 pulses per litre is 10.0 L/min',
    'Diagram by Instrumentation Blog of the K factor formulas with the worked example: 25 Hz divided by 150 pulses per litre, times 60, gives 10.0 L/min.',
    'K-Factor Formula: How Turbine Flow Meter Converts Pulses to Flow Rate', s.svg())

# ================= 6. NAMUR output sensor =================
slug = 'namur-output-sensor'
A, A2, L = '#dc2626', '#7f1d1d', '#fef2f2'

s = S(506, 'NAMUR output sensor intrinsically safe loop: two wire sensor in hazardous area, isolating switching amplifier 8.2 V and 1 kOhm, output to PLC')
s.head('NAMUR Sensor Intrinsically Safe Loop Wiring', A2)
rect(s, 20, 56, 330, 330, '#fff7ed', '#ea580c', 2, 10, '8 6')
lab(s, 185, 86, 'Hazardous area', '#c2410c', 'middle', 19, 'bold')
lab(s, 185, 112, 'Zone 0, 1, 2 or Division 1, 2', '#c2410c', 'middle', 17)
rect(s, 450, 56, 330, 330, '#f0fdf4', GREEN, 2, 10)
lab(s, 615, 86, 'Safe area', GREEN, 'middle', 19, 'bold')
# sensor
rect(s, 60, 170, 130, 130, L, A2, 2.5, 10)
lab(s, 125, 198, 'NAMUR', A2, 'middle', 18, 'bold'); lab(s, 125, 220, 'sensor', A2, 'middle', 17)
rect(s, 112, 236, 26, 50, '#ffffff', A2, 2); s.ar(100, 286, 152, 236, A2, 2)
circ(s, 125, 146, 15, '#d1d5db', INK, 2); lab(s, 150, 152, 'Target', GREY, 'start', 17)
lab(s, 125, 336, 'Two wire', A2, 'middle', 17, 'bold')
lab(s, 125, 360, 'resistor network', A2, 'middle', 17)
s.pl([(190, 200), (480, 200)], INK, 3, False); s.pl([(190, 270), (480, 270)], INK, 3, False)
lab(s, 265, 192, 'L+', INK, 'middle', 17, 'bold'); lab(s, 265, 296, 'L minus', INK, 'middle', 17, 'bold')
lab(s, 400, 240, 'Standard', GREY, 'middle', 17); lab(s, 400, 262, 'cable', GREY, 'middle', 17)
rect(s, 480, 150, 160, 170, L, A2, 2.5, 10)
lab(s, 560, 180, 'IS isolating', A2, 'middle', 17, 'bold'); lab(s, 560, 202, 'amplifier', A2, 'middle', 17, 'bold')
lab(s, 560, 240, '8.2 V DC', INK, 'middle', 17); lab(s, 560, 264, 'via 1 kΩ', INK, 'middle', 17)
lab(s, 560, 296, 'reads current', INK, 'middle', 17)
s.ar(640, 235, 690, 235, A2)
rect(s, 690, 200, 80, 70, '#ffffff', A2, 2.5, 8); lab(s, 730, 242, 'PLC', A2, 'middle', 18, 'bold')
s.box(20, 400, 760, 90, ['Current never stops and stays limited, so no spark', 'Detected: less than 1 mA', 'Undetected: more than 2.2 mA'], A, A2, '#ffffff', 18)
fig(slug, 'namur-output-sensor-intrinsically-safe-loop-diagram',
    'NAMUR output sensor intrinsically safe wiring diagram with isolating amplifier and PLC',
    'Diagram by Instrumentation Blog of a NAMUR sensor loop: a two wire sensor in the hazardous area fed with 8.2 V through 1 kΩ by an IS isolating amplifier.',
    'Why NAMUR Output Is Intrinsically Safe', s.svg())

s = S(600, 'NAMUR interface logic flowchart: read loop current, flag open or short cable, less than 1 mA detected, more than 2.2 mA undetected')
s.head('How a NAMUR Interface Reads the Sensor Current', A2)
s.box(200, 52, 400, 56, ['Interface applies 8.2 V via 1 kΩ', 'sensor shifts its internal resistance'], L, A2, size=17)
s.ar(400, 108, 400, 126, A2)
s.dia(300, 170, 300, 84, ['Current near zero?'], '#fff7e6', A2, 17)
s.ar(450, 170, 540, 170, A2); lab(s, 495, 160, 'Yes', RED, 'middle', 17, 'bold')
s.box(542, 136, 238, 68, ['Fault', 'open cable'], '#ffffff', A, size=17)
s.ar(300, 212, 300, 240, A2); lab(s, 312, 234, 'No', GREEN, 'start', 17, 'bold')
s.dia(300, 284, 300, 84, ['Current near the', 'short circuit limit?'], '#fff7e6', A2, 17)
s.ar(450, 284, 540, 284, A2); lab(s, 495, 274, 'Yes', RED, 'middle', 17, 'bold')
s.box(542, 250, 238, 68, ['Fault', 'shorted cable'], '#ffffff', A, size=17)
s.ar(300, 326, 300, 354, A2); lab(s, 312, 348, 'No', GREEN, 'start', 17, 'bold')
s.dia(300, 398, 300, 84, ['Less than 1 mA?'], '#fff7e6', A2, 17)
s.ar(450, 398, 540, 398, A2); lab(s, 495, 388, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(542, 364, 238, 68, ['Target detected', 'output ON'], L, A2, size=17)
s.ar(300, 440, 300, 468, A2); lab(s, 312, 462, 'No', GREEN, 'start', 17, 'bold')
s.box(150, 470, 300, 68, ['More than 2.2 mA', 'not detected, output OFF'], L, A2, size=17)
lab(s, 400, 576, 'Values for a normally closed NAMUR sensor; match NO or NC on replacement', A2, 'middle', 17, 'bold')
fig(slug, 'namur-output-sensor-current-logic-flowchart',
    'NAMUR output flowchart: current below 1 mA detected, above 2.2 mA undetected, cable faults',
    'Diagram by Instrumentation Blog of how a NAMUR interface reads two current levels, below 1 mA and above 2.2 mA, and flags open or shorted cables separately.',
    'How a NAMUR Output Sensor Actually Works', s.svg())

s = S(566, 'NAMUR output current bands from 0 to 8.2 mA with open cable, detected less than 1 mA, gap, undetected more than 2.2 mA and short circuit')
s.head('NAMUR Output Current Levels and Specifications', A2)
gx0, gw = 50, 700
def Xm(m): return gx0 + m / 8.2 * gw
rect(s, gx0, 90, gw, 70, '#f3f4f6', GREY, 2)
rect(s, Xm(0), 90, Xm(1.0) - Xm(0), 70, A, A2, 1.5)
rect(s, Xm(2.2), 90, Xm(8.2) - Xm(2.2), 70, '#fca5a5', A2, 1.5)
for m in (0, 1, 2.2, 4, 6, 8.2):
    s.ln(Xm(m), 160, Xm(m), 172, INK, 2); lab(s, Xm(m), 194, f'{m:g}', INK, 'middle', 17)
lab(s, 400, 222, 'Loop current, mA', INK, 'middle', 17, 'bold')
lab(s, Xm(0.5), 74, 'Detected', A2, 'middle', 17, 'bold')
lab(s, Xm(1.6), 74, 'Gap', GREY, 'middle', 17, 'bold')
lab(s, Xm(5.2), 74, 'Undetected', A2, 'middle', 17, 'bold')
lab(s, Xm(5.2), 132, 'more than 2.2 mA', A2, 'middle', 17, 'bold')
table(s, 50, 254, [(330, 'Parameter'), (370, 'Typical value')],
      [('Nominal supply', '8.2 V DC across 1 kΩ'), ('Detected (NC)', 'less than 1 mA'), ('Undetected (NC)', 'more than 2.2 mA'),
       ('Operating range', '7 to 12 V DC, some 5 to 25 V'), ('Short circuit limit', '8.2 V ÷ 1 kΩ = 8.2 mA')], A, A2, L, 44, 17)
lab(s, 400, 548, 'Interface standard EN 60947 5 6 (IEC 60947 5 6)', A2, 'middle', 17, 'bold')
fig(slug, 'namur-output-sensor-current-levels-infographic',
    'NAMUR output current levels chart: below 1 mA detected, above 2.2 mA undetected',
    'Diagram by Instrumentation Blog of NAMUR output current bands and specifications: 8.2 V through 1 kΩ, detected below 1 mA and undetected above 2.2 mA.',
    'NAMUR Output Sensor Electrical Specifications', s.svg())

# ================= 7. ISA100 Wireless =================
slug = 'isa100-wireless-isa100-11a'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'

s = S(520, 'ISA100 Wireless network architecture: field devices, field routers, backbone routers, gateway with system and security manager, DCS host')
s.head('ISA100 Wireless Network Architecture', A2)
rect(s, 20, 56, 430, 390, '#fafafa', GREY, 1.5, 12, '6 5')
lab(s, 235, 82, 'IEEE 802.15.4 mesh, 2.4 GHz', GREY, 'middle', 17, 'bold')
FD = [(70, 150), (170, 120), (90, 260), (200, 220), (130, 370), (250, 330)]
FR = [(320, 160), (330, 300)]
links = [(0, 1), (0, 3), (1, 3), (2, 3), (2, 4), (4, 5), (3, 5), (1, 6), (3, 6), (5, 7), (3, 7), (6, 7)]
pts = FD + FR
for a, b in links:
    s.ln(pts[a][0], pts[a][1], pts[b][0], pts[b][1], A, 2, '6 5')
for x, y in FD:
    circ(s, x, y, 22, L, A2, 2.5); lab(s, x, y + 6, 'FD', A2, 'middle', 17, 'bold')
for x, y in FR:
    rect(s, x - 26, y - 20, 52, 40, '#ddd6fe', A2, 2.5, 6); lab(s, x, y + 6, 'FR', A2, 'middle', 17, 'bold')
BB = [(400, 200), (400, 330)]
for (x, y), (fx, fy) in zip(BB, FR):
    s.ln(fx + 26, fy, x - 28, y, A, 2, '6 5')
    rect(s, x - 28, y - 20, 56, 40, A, A2, 2.5, 6); lab(s, x, y + 6, 'BBR', '#ffffff', 'middle', 17, 'bold')
    s.ln(x + 28, y, 480, y, INK, 4)
s.ln(480, 200, 480, 330, INK, 4)
s.ln(480, 265, 520, 265, INK, 4)
rect(s, 520, 160, 250, 210, L, A2, 2.5, 10)
lab(s, 645, 190, 'Gateway', A2, 'middle', 19, 'bold')
s.box(540, 206, 210, 56, ['System manager', 'slots and routes'], '#ffffff', A2, size=17)
s.box(540, 274, 210, 56, ['Security manager', 'join and AES keys'], '#ffffff', A2, size=17)
lab(s, 495, 386, 'Backbone', INK, 'middle', 17, 'bold')
s.ar(645, 370, 645, 404, A2)
s.box(520, 406, 250, 62, ['DCS or SCADA host', 'Modbus, OPC or HART IP'], A, A2, '#ffffff', 17)
lab(s, 235, 480, 'FD: battery field device, FR: field router', A2, 'middle', 17)
lab(s, 235, 504, 'BBR: backbone router', A2, 'middle', 17)
fig(slug, 'isa100-wireless-network-architecture-diagram',
    'ISA100 Wireless network diagram: field devices, routers, backbone routers, gateway and host',
    'Diagram by Instrumentation Blog of an ISA100 Wireless network: battery devices and routers form the mesh, backbone routers feed a gateway with system and security managers.',
    '6 Essential Parts of the Network', s.svg())

s = S(540, 'ISA100 Wireless timing flowchart: join, TDMA schedule, transmit on hopping channel, route through mesh, deliver to host')
s.head('ISA100 Wireless Data Path: Join to Delivery', A2)
steps = [('Join', 'device authenticates with', 'the security manager'), ('Schedule', 'system manager assigns', 'TDMA time slots'),
         ('Transmit', 'device sends in its slot', 'on a hopping channel'), ('Route', 'neighbours forward data', 'through the mesh'),
         ('Deliver', 'gateway passes values', 'to the host system')]
for i, (a, b, c) in enumerate(steps):
    y = 56 + i * 94
    s.box(40, y, 380, 76, [f'{i + 1}. {a}', b, c], L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 4: s.ar(230, y + 76, 230, y + 94, A2)
card(s, 450, 56, 330, ['Configurable 10 to 14 ms', 'WirelessHART: fixed 10 ms'], A2, L, 17, 32, 'TDMA time slot')
card(s, 450, 206, 330, ['Slotted, slow and hybrid', 'Spreads across 2.4 GHz', 'channels; plant Wi Fi', 'channels can be blacklisted'], A2, '#ffffff', 17, 32, 'Channel hopping')
s.box(450, 418, 330, 90, ['IPv6 via 6LoWPAN', 'every device addressable,', 'tunnels HART and Modbus'], A, A2, '#ffffff', 17)
fig(slug, 'isa100-wireless-tdma-channel-hopping-flowchart',
    'ISA100 Wireless flowchart of join, TDMA slot scheduling, channel hopping and routing',
    'Diagram by Instrumentation Blog of how an ISA100 device joins, gets TDMA slots of 10 to 14 ms, sends on hopping channels and reaches the host.',
    'How Timing and Hopping Work', s.svg())

s = S(540, 'ISA100 wireless transmitter battery life estimate: 19 Ah 3.6 V, 20 mJ every 10 s gives 3.9 years')
s.head('ISA100 Wireless Battery Life Estimate', A2)
card(s, 25, 58, 380, ['19 Ah × 3.6 V × 3600', '= 246240 J', '31536000 ÷ 10 s × 20 mJ', '= 63072 J per year', '*246240 ÷ 63072 = 3.9 years'], A2, L, 18, 34, 'Worked example')
lab(s, 595, 84, 'Update interval effect', A2, 'middle', 19, 'bold')
bars = [('5 s', 1.952), ('10 s', 3.90), ('20 s', 7.81)]
for i, (t, v) in enumerate(bars):
    y = 112 + i * 64
    lab(s, 470, y + 28, t, A2, 'end', 17, 'bold')
    rect(s, 480, y + 4, v * 26, 36, A if t == '10 s' else '#c4b5fd', A2, 1.5, 4)
    lab(s, 480 + v * 26 + 8, y + 28, f'{v:.1f} yr', A2, 'start', 17, 'bold')
lab(s, 595, 316, 'Doubling the interval', A2, 'middle', 17)
lab(s, 595, 340, 'roughly doubles life', A2, 'middle', 17)
s.box(25, 370, 750, 140, ['Battery life = battery energy ÷ energy per year', 'Energy per year = (31536000 ÷ interval) × energy per update',
                         'Ignores sleep current, routing load and cold derating;', 'use vendor tools for the final design'], '#ffffff', A2, size=17)
fig(slug, 'isa100-wireless-battery-life-infographic',
    'ISA100 Wireless battery life example: 19 Ah at 3.6 V lasts 3.9 years',
    'Diagram by Instrumentation Blog of the ISA100 battery life estimate: 246240 J of battery energy over 63072 J per year gives 3.9 years at 10 s updates.',
    'Battery Life Estimate', s.svg())

# ================= 8. Orifice flow meter flange =================
slug = 'orifice-flow-meter-flange-rating'
A, A2, L = '#475569', '#1e293b', '#f1f5f9'
ST = '#cbd5e1'

s = S(520, 'Orifice flow meter flange assembly: weld neck orifice flanges, orifice plate, gaskets, pressure tapping holes, jacking screw and DP transmitter')
s.head('Orifice Flow Meter Flange Assembly', A2)
FL = '#dbeafe'
rect(s, 30, 250, 220, 120, FL, A2, 2.5); rect(s, 470, 250, 300, 120, FL, A2, 2.5)
rect(s, 250, 250, 220, 120, FL, FL, 0)
poly(s, [(250, 250), (290, 236), (290, 200), (350, 200), (350, 250)], ST, A2, 2)
poly(s, [(250, 370), (290, 384), (290, 420), (350, 420), (350, 370)], ST, A2, 2)
poly(s, [(470, 250), (430, 236), (430, 200), (370, 200), (370, 250)], ST, A2, 2)
poly(s, [(470, 370), (430, 384), (430, 420), (370, 420), (370, 370)], ST, A2, 2)
for gx in (350, 365):
    rect(s, gx, 204, 5, 46, '#fde68a', '#b45309', 1); rect(s, gx, 370, 5, 46, '#fde68a', '#b45309', 1)
rect(s, 355, 214, 10, 74, '#334155', A2, 1); rect(s, 355, 332, 10, 74, '#334155', A2, 1)
for yy in (212, 408):
    s.ln(280, yy, 440, yy, '#64748b', 5)
rect(s, 328, 150, 12, 100, '#ffffff', A2, 2); rect(s, 380, 150, 12, 100, '#ffffff', A2, 2)
s.pl([(334, 150), (334, 96), (580, 96)], A2, 2.5, False); s.pl([(386, 150), (386, 124), (580, 124)], A2, 2.5, False)
rect(s, 580, 76, 100, 70, L, A2, 2.5, 8); lab(s, 630, 117, 'DP TX', A2, 'middle', 17, 'bold')
lab(s, 566, 90, 'H', A2, 'middle', 17, 'bold'); lab(s, 566, 144, 'L', A2, 'middle', 17, 'bold')
lab(s, 150, 132, 'Pressure tapping', A2, 'middle', 17, 'bold'); lab(s, 150, 154, 'holes, ½ in', A2, 'middle', 17, 'bold')
s.ln(220, 160, 324, 186, A2, 1.5)
lab(s, 600, 236, 'Orifice plate', A2, 'start', 17, 'bold')
s.ln(596, 240, 368, 270, A2, 1.5)
s.ar(60, 310, 150, 310, BLUE, 3); lab(s, 105, 296, 'Flow', BLUE, 'middle', 17, 'bold')
lab(s, 160, 404, 'Weld neck', A2, 'middle', 17, 'bold'); lab(s, 160, 426, 'orifice flange', A2, 'middle', 17, 'bold')
s.box(30, 450, 740, 50, ['Jacking screws spread the flanges to remove the plate'], L, A2, size=17)
rect(s, 520, 400, 22, 22, '#fde68a', '#b45309', 1.5); lab(s, 552, 417, 'Gaskets', '#b45309', 'start', 17, 'bold')
s.ln(640, 411, 670, 411, '#64748b', 5); lab(s, 680, 417, 'Bolts', GREY, 'start', 17, 'bold')
fig(slug, 'orifice-flow-meter-flange-assembly-taps-diagram',
    'Orifice flow meter flange diagram with orifice plate, pressure taps, gaskets and jacking screw',
    'Diagram by Instrumentation Blog of an orifice flange assembly: two flanges with drilled pressure tapping holes, the orifice plate, gaskets, bolts and a jacking screw.',
    'What is an Orifice Flange or Flow Meter Flange?', s.svg())

s = S(580, 'Orifice flange rating selection flowchart: ASME B16.36 class 300 to 2500, restriction orifice 150 class to B16.5, large line exception')
s.head('Orifice Flange Rating Selection Flowchart', A2)
s.dia(400, 100, 340, 84, ['Flange needs', 'pressure taps?'], '#fff7e6', A2, 17)
s.pl([(570, 100), (680, 100), (680, 140)], A2); lab(s, 625, 90, 'No', INK, 'middle', 17, 'bold')
s.box(570, 142, 220, 84, ['Restriction orifice', 'ASME B16.5,', '150# acceptable'], '#ffffff', A2, size=17)
s.ar(400, 142, 400, 168, A2); lab(s, 412, 162, 'Yes', INK, 'start', 17, 'bold')
s.box(220, 170, 320, 60, ['Orifice flange, ASME B16.36', 'Class 300 up to 2500'], L, A2, size=17)
s.ar(380, 230, 380, 256, A2)
s.dia(380, 304, 360, 92, ['150# wanted on a', 'large line (10 to 20 in)?'], '#fff7e6', A2, 17)
s.pl([(200, 304), (110, 304), (110, 470)], A2); lab(s, 155, 294, 'No', INK, 'middle', 17, 'bold')
s.ar(380, 350, 380, 376, A2); lab(s, 392, 370, 'Yes', INK, 'start', 17, 'bold')
s.dia(380, 420, 360, 88, ['Stress analysis or', 'vendor certification?'], '#fff7e6', A2, 17)
s.pl([(200, 420), (110, 420)], A2, 2.5, False)
lab(s, 160, 410, 'No', INK, 'middle', 17, 'bold')
s.box(20, 472, 260, 84, ['Use Class 300', 'or higher to', 'ASME B16.36'], A, A2, '#ffffff', 17)
s.pl([(560, 420), (650, 420), (650, 470)], A2); lab(s, 605, 410, 'Yes', INK, 'middle', 17, 'bold')
s.box(510, 472, 280, 84, ['Rare exception,', 'non standard design,', 'outside B16.36 scope'], '#ffffff', RED, size=17)
fig(slug, 'orifice-flow-meter-flange-rating-selection-flowchart',
    'Orifice flange rating flowchart: B16.36 class 300 and up, 150# only for restriction orifice',
    'Diagram by Instrumentation Blog of choosing an orifice flange rating: tapped flanges follow ASME B16.36 from Class 300, and a 150# exception needs stress analysis.',
    'Are There Any Exceptions?', s.svg())

s = S(540, 'ASME B16.5 versus ASME B16.36 flange classes 150 to 2500 and four reasons a 150 class orifice flange is not recommended')
s.head('Why No 150# Orifice Flow Meter Flange', A2)
cls = ['150#', '300#', '600#', '900#', '1500#', '2500#']
lab(s, 140, 98, 'Standard', A2, 'middle', 18, 'bold')
for j, c in enumerate(cls):
    lab(s, 300 + j * 90, 98, c, A2, 'middle', 18, 'bold')
for i, (t, row) in enumerate((('B16.5 pipe', [1] * 6), ('B16.36 orifice', [0, 1, 1, 1, 1, 1]))):
    y = 114 + i * 60
    lab(s, 140, y + 34, t, A2, 'middle', 18, 'bold')
    for j, ok in enumerate(row):
        rect(s, 300 + j * 90 - 38, y + 6, 76, 44, '#dcfce7' if ok else '#fee2e2', GREEN if ok else RED, 2, 8)
        lab(s, 300 + j * 90, y + 34, 'Yes' if ok else 'None', GREEN if ok else RED, 'middle', 17, 'bold')
R = [('Taps remove metal', 'from a high stress zone'), ('Class 150 is thin', 'thin wall vs higher classes'),
     ('No defined rating', 'B16.36 lists no 150#'), ('Field experience', 'leaks and distortion')]
for i, (a, b) in enumerate(R):
    x = 25 + (i % 2) * 380; y = 260 + (i // 2) * 96
    s.box(x, y, 370, 80, [a, b], L if i % 3 == 0 else '#ffffff', A2, size=17)
    num(s, x + 22, y + 40, i + 1, A, 16)
s.box(25, 460, 750, 62, ['Restriction orifice without taps: ASME B16.5, 150# is fine'], A, A2, '#ffffff', 18)
fig(slug, 'orifice-flow-meter-flange-class-150-vs-300-infographic',
    'ASME B16.5 vs B16.36 flange classes chart: why orifice flanges start at Class 300',
    'Diagram by Instrumentation Blog comparing ASME B16.5 and B16.36 classes, with four reasons a 150# orifice flange is not recommended for flow measurement.',
    'Why Is the 150# Orifice Flange Not Recommended?', s.svg())

# ================= 9. Microwave barrier level switch =================
slug = 'microwave-barrier-level-switch'
A, A2, L = '#db2777', '#831843', '#fdf2f8'

s = S(540, 'Microwave barrier level switch on a chute: transmitter and receiver behind windows, 24 GHz beam, Fresnel zone, controller relay to PLC')
s.head('Microwave Barrier Level Switch System Diagram', A2)
rect(s, 300, 56, 24, 360, '#9ca3af', GREY, 2); rect(s, 476, 56, 24, 360, '#9ca3af', GREY, 2)
rect(s, 300, 180, 24, 60, '#e0f2fe', '#0369a1', 2); rect(s, 476, 180, 24, 60, '#e0f2fe', '#0369a1', 2)
poly(s, [(324, 416), (476, 416), (476, 324), (440, 334), (400, 318), (360, 336), (324, 326)], '#d6d3d1', '#78716c', 2)
for x, y in ((360, 110), (452, 126), (390, 80), (440, 92)):
    circ(s, x, y, 7, '#a8a29e', '#78716c', 1.5)
lab(s, 400, 380, 'Bulk solids', '#57534e', 'middle', 17, 'bold')
ell(s, 400, 210, 150, 34, 'none', A, 2, '7 5')
s.ar(256, 210, 540, 210, A, 4)
rect(s, 190, 180, 66, 60, L, A2, 2.5, 6); lab(s, 223, 216, 'Tx', A2, 'middle', 18, 'bold')
rect(s, 544, 180, 66, 60, L, A2, 2.5, 6); lab(s, 577, 216, 'Rx', A2, 'middle', 18, 'bold')
lab(s, 150, 150, 'Transmitter', A2, 'middle', 17, 'bold'); lab(s, 150, 172, '24 GHz beam', A2, 'middle', 17)
lab(s, 660, 150, 'Receiver', A2, 'middle', 17, 'bold'); lab(s, 660, 172, 'measures signal', A2, 'middle', 17)
lab(s, 400, 160, 'Fresnel zone', A, 'middle', 17, 'bold')
lab(s, 400, 268, 'Non metallic', '#0369a1', 'middle', 17, 'bold'); lab(s, 400, 290, 'windows', '#0369a1', 'middle', 17, 'bold')
lab(s, 290, 76, 'Steel chute', GREY, 'end', 17, 'bold')
s.pl([(577, 240), (577, 452), (520, 452)], A2, 2.5, False)
rect(s, 330, 430, 190, 66, L, A2, 2.5, 8)
lab(s, 425, 458, 'Controller', A2, 'middle', 17, 'bold'); lab(s, 425, 482, 'threshold, delay', A2, 'middle', 17)
s.ar(330, 463, 250, 463, A2)
rect(s, 150, 430, 100, 66, '#ffffff', A2, 2.5, 8); lab(s, 200, 470, 'PLC', A2, 'middle', 18, 'bold')
lab(s, 290, 520, 'Relay or PNP output', A2, 'middle', 17)
lab(s, 690, 300, 'Material in', INK, 'middle', 17); lab(s, 690, 322, 'beam: signal', INK, 'middle', 17)
lab(s, 690, 344, 'falls, relay', INK, 'middle', 17); lab(s, 690, 366, 'changes state', INK, 'middle', 17)
fig(slug, 'microwave-barrier-level-switch-chute-system-diagram',
    'Microwave barrier level switch diagram: transmitter, receiver, windows, beam and controller',
    'Diagram by Instrumentation Blog of a microwave barrier on a chute: transmitter and receiver face each other through windows, and the controller relay signals the PLC.',
    'Main Components of the System', s.svg())

s = S(600, 'Microwave barrier switch installation and commissioning flowchart: height, windows, alignment, clear path, threshold, prove alarm')
s.head('Microwave Barrier Switch Installation Steps', A2)
st = [('Choose the height', 'alarm level or chute choke point'), ('Fit windows or nozzles', 'PTFE, PE, PP, ceramic or glass'),
      ('Mount on one axis', 'Tx and Rx face each other'), ('Check the clear path', 'Fresnel zone free of ledges')]
for i, (a, b) in enumerate(st):
    x = 30 + (i % 2) * 390; y = 56 + (i // 2) * 104
    s.box(x, y, 350, 76, [f'{i + 1}. {a}', b], L if i in (0, 3) else '#ffffff', A2, size=17)
s.ar(380, 94, 420, 94, A2); s.pl([(595, 132), (595, 146), (205, 146), (205, 158)], A2); s.ar(380, 198, 420, 198, A2)
s.pl([(595, 236), (595, 252), (400, 252), (400, 262)], A2)
s.box(150, 264, 500, 76, ['5. Set sensitivity', 'threshold midway: empty vs covered signal'], L, A2, size=17)
s.ar(400, 340, 400, 362, A2)
s.dia(400, 408, 340, 88, ['Clear margin with', 'real product?'], '#fff7e6', A2, 17)
s.pl([(230, 408), (140, 408), (140, 480)], A2); lab(s, 185, 398, 'No', RED, 'middle', 17, 'bold')
s.box(20, 482, 250, 96, ['Shorter path, clean', 'windows or other', 'technology'], '#ffffff', RED, size=17)
s.pl([(570, 408), (650, 408), (650, 480)], A2); lab(s, 610, 398, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(500, 482, 280, 96, ['6. Prove the alarm', 'block beam, confirm PLC;', 'record empty signal'], A, A2, '#ffffff', 17)
fig(slug, 'microwave-barrier-level-switch-installation-flowchart',
    'Microwave barrier switch installation flowchart from mounting and alignment to alarm proof test',
    'Diagram by Instrumentation Blog of the six installation steps for a microwave barrier switch, with the threshold set midway between empty and covered signals.',
    '6 Proven Steps to Install a Microwave Barrier Switch', s.svg())

s = S(496, 'Microwave barrier Fresnel zone calculation: 24.15 GHz wavelength 12.41 mm, 5 m path gives 124.6 mm radius, 600 mm chute gives 43 mm')
s.head('Microwave Barrier Fresnel Zone Calculation', A2)
rect(s, 30, 110, 60, 60, L, A2, 2.5, 6); lab(s, 60, 146, 'Tx', A2, 'middle', 18, 'bold')
rect(s, 710, 110, 60, 60, L, A2, 2.5, 6); lab(s, 740, 146, 'Rx', A2, 'middle', 18, 'bold')
ell(s, 400, 140, 310, 58, '#fce7f3', A, 2.5)
s.ln(90, 140, 710, 140, A2, 2.5, '8 5')
s.ar(400, 140, 400, 86, RED, 2.5)
lab(s, 412, 112, 'r = 124.6 mm', RED, 'start', 17, 'bold')
s.ln(90, 216, 710, 216, INK, 2); s.ln(90, 208, 90, 224, INK, 2); s.ln(710, 208, 710, 224, INK, 2)
lab(s, 400, 242, 'L = 5 m between units', INK, 'middle', 17, 'bold')
card(s, 25, 266, 370, ['λ = c ÷ f', 'r = 0.5 × √(λ × L)', '24.15 GHz: λ = 12.41 mm', '0.5 × √(0.01241 × 5)', '*r = 0.1246 m = 124.6 mm'], A2, L, 17, 32, 'Formula and example')
card(s, 405, 266, 370, ['5 m bin: keep about 250 mm', 'diameter clear at centre', '600 mm chute: r about 43 mm', 'Short paths: easy setup', '*Band 24.05 to 24.25 GHz'], A2, '#ffffff', 17, 32, 'What it means')
fig(slug, 'microwave-barrier-level-switch-fresnel-zone-infographic',
    'Microwave barrier Fresnel zone example: 24.15 GHz over 5 m gives 124.6 mm radius',
    'Diagram by Instrumentation Blog of the first Fresnel zone for a microwave barrier: 12.41 mm wavelength at 24.15 GHz and a 124.6 mm radius over 5 m.',
    'Range, Wavelength and Fresnel Zone', s.svg())

# ================= 10. Control valve actuator sizing =================
slug = 'control-valve-actuator-sizing'
A, A2, L = '#4d7c0f', '#365314', '#f7fee7'

s = S(560, 'Control valve actuator sizing forces on a sliding stem globe valve: actuator thrust, packing friction, unbalance force and seat load')
s.head('Actuator Sizing: Forces on a Sliding Stem Valve', A2)
rect(s, 280, 56, 240, 96, L, A2, 2.5, 22)
s.ln(282, 92, 518, 92, A, 5)
for k in range(4): s.ln(372 + (k % 2) * 56, 102 + k * 11, 428 - (k % 2) * 56, 108 + k * 11, '#6b7280', 3)
lab(s, 400, 80, 'Air', A2, 'middle', 17, 'bold')
lab(s, 270, 88, 'Diaphragm', A2, 'end', 17, 'bold'); lab(s, 270, 132, 'Spring', '#6b7280', 'end', 17, 'bold')
s.ln(330, 152, 330, 232, GREY, 4); s.ln(470, 152, 470, 232, GREY, 4)
lab(s, 290, 190, 'Yoke', GREY, 'end', 17, 'bold')
s.ln(400, 92, 400, 400, INK, 6)
rect(s, 370, 232, 60, 48, '#e5e7eb', INK, 2)
for k in range(3): s.ln(374, 242 + k * 12, 426, 242 + k * 12, '#9ca3af', 3)
path(s, 'M250,290 L550,290 L550,470 L250,470 Z', '#e0f2fe', GREY, 3)
s.ln(250, 380, 340, 380, GREY, 3); s.ln(460, 380, 550, 380, GREY, 3)
s.ln(340, 380, 340, 420, GREY, 3); s.ln(460, 380, 460, 420, GREY, 3)
rect(s, 340, 412, 34, 12, '#9ca3af', INK, 1.5); rect(s, 426, 412, 34, 12, '#9ca3af', INK, 1.5)
poly(s, [(366, 380), (434, 380), (420, 412), (380, 412)], A, A2, 2)
lab(s, 600, 330, 'Plug', A2, 'start', 17, 'bold'); s.ln(596, 326, 432, 392, A2, 1.5)
lab(s, 600, 438, 'Seat ring', GREY, 'start', 17, 'bold'); s.ln(596, 434, 462, 420, GREY, 1.5)
s.ar(150, 448, 250, 448, BLUE, 3); lab(s, 200, 434, 'Flow in', BLUE, 'middle', 17, 'bold')
# force arrows
s.ar(440, 164, 440, 214, RED, 3); lab(s, 456, 196, 'Actuator thrust', RED, 'start', 17, 'bold')
s.ar(358, 268, 358, 236, '#b45309', 3); lab(s, 230, 252, 'Packing', '#b45309', 'start', 17, 'bold'); lab(s, 230, 274, 'friction', '#b45309', 'start', 17, 'bold')
s.ar(400, 520, 400, 430, BLUE, 4); lab(s, 412, 512, 'Unbalance = ΔP × area', BLUE, 'start', 17, 'bold')
lab(s, 120, 330, 'Seat load =', A2, 'middle', 17, 'bold'); lab(s, 120, 352, 'load × π × d', A2, 'middle', 17)
s.ln(176, 352, 338, 414, A2, 1.5)
fig(slug, 'actuator-sizing-control-valve-forces-diagram',
    'Control valve actuator sizing diagram: thrust, packing friction, unbalance force and seat load',
    'Diagram by Instrumentation Blog of the forces in actuator sizing for a sliding stem valve: actuator thrust against unbalance, packing friction and seat load.',
    'Forces That Act on a Sliding Stem Valve', s.svg())

s = S(580, 'Six actuator sizing steps flowchart with worked example: 50 mm port, 10 bar shutoff, 3283.1 N sum, 4103.9 N required thrust')
s.head('6 Actuator Sizing Steps With Worked Example', A2)
st = [('1. Collect service data', 'd = 50 mm, ΔP = 10 bar, unbalanced'), ('2. Unbalance force', '10 bar × 0.001963 m² = 1963.5 N'),
      ('3. Seat load', '7 N/mm × π × 50 mm = 1099.6 N'), ('4. Packing friction', 'new packing value = 220 N'),
      ('5. Apply margin', '3283.1 N × 1.25 = 4103.9 N')]
for i, (a, b) in enumerate(st):
    y = 66 + i * 82
    s.box(40, y, 440, 64, [a, b], L if i % 2 == 0 else '#ffffff', A2, size=17)
    s.ar(260, y + 64, 260, y + 82, A2)
s.dia(260, 522, 400, 88, ['6. Thrust at minimum', 'supply and spring range OK?'], '#fff7e6', A2, 17)
s.pl([(460, 522), (520, 522)], A2, 2.5, False)
s.box(520, 488, 260, 68, ['Actuator', 'selected'], A, A2, '#ffffff', 17)
s.box(510, 70, 270, 150, ['Fix it', 'stiffer spring, larger', 'actuator or higher', 'supply with positioner'], '#ffffff', RED, size=17)
s.pl([(60, 522), (22, 522), (22, 54), (645, 54), (645, 68)], RED, 2, True, '6 4')
lab(s, 42, 510, 'No', RED, 'middle', 17, 'bold'); lab(s, 490, 512, 'Yes', GREEN, 'middle', 17, 'bold')
lab(s, 590, 270, 'Use maximum', A2, 'middle', 17, 'bold'); lab(s, 590, 294, 'shutoff ΔP and', A2, 'middle', 17, 'bold')
lab(s, 590, 318, 'new packing', A2, 'middle', 17, 'bold'); lab(s, 590, 342, 'friction', A2, 'middle', 17, 'bold')
fig(slug, 'actuator-sizing-steps-worked-example-flowchart',
    'Actuator sizing steps flowchart with example: 1963.5 N unbalance and 4103.9 N thrust',
    'Diagram by Instrumentation Blog of the six actuator sizing steps for a 50 mm port at 10 bar: 3283.1 N of forces becomes 4103.9 N with a 1.25 margin.',
    '6 Essential Actuator Sizing Steps', s.svg())

s = S(560, 'Actuator sizing check: required 3283.1 N before margin and 4103.9 N with margin versus fail open 5850 N and fail close 1800 N seating force')
s.head('Actuator Sizing Check: Required vs Available Thrust', A2)
k = 0.085
x0 = 230
def bar(y, segs, label):
    x = x0
    lab(s, x0 - 12, y + 26, label, A2, 'end', 17, 'bold')
    for w, c in segs:
        rect(s, x, y, w * k, 40, c, A2, 1.5); x += w * k
    return x
e = bar(70, [(1963.5, A), (1099.6, '#a3e635'), (220, '#fbbf24')], 'Forces sum')
lab(s, e + 10, 96, '3283.1 N', A2, 'start', 17, 'bold')
e = bar(130, [(4103.9, '#65a30d')], 'With 1.25 margin')
lab(s, e + 10, 156, '4103.9 N', A2, 'start', 17, 'bold')
e = bar(190, [(5850, GREEN)], 'Fail open')
lab(s, e + 10, 216, '5850 N', GREEN, 'start', 17, 'bold')
e = bar(250, [(1800, RED)], 'Fail close')
lab(s, e + 10, 276, '1800 N', RED, 'start', 17, 'bold')
s.ln(x0 + 3283.1 * k, 60, x0 + 3283.1 * k, 300, INK, 2, '6 4')
lab(s, x0 + 3283.1 * k + 8, 284, 'needed before margin', INK, 'start', 17)
rect(s, 240, 320, 18, 18, A, A2, 1); lab(s, 264, 335, 'Unbalance 1963.5', INK, 'start', 17)
rect(s, 440, 320, 18, 18, '#a3e635', A2, 1); lab(s, 464, 335, 'Seat 1099.6', INK, 'start', 17)
rect(s, 600, 320, 18, 18, '#fbbf24', A2, 1); lab(s, 624, 335, 'Packing 220', INK, 'start', 17)
card(s, 25, 360, 370, ['Area 450 cm², bench 0.4 to 1.2 bar', 'Spring seat = 0.045 × 0.4 bar', '*= 1800 N: too weak, fails'], A2, '#fef2f2', 17, 32, 'Fail close (spring seats)')
card(s, 405, 360, 370, ['Supply 2.5 bar', '0.045 × (2.5 minus 1.2) bar', '*= 5850 N: passes easily'], A2, '#f0fdf4', 17, 32, 'Fail open (air seats)')
fig(slug, 'actuator-sizing-spring-range-thrust-check-infographic',
    'Actuator sizing thrust check: 4103.9 N needed, fail open 5850 N passes, fail close fails',
    'Diagram by Instrumentation Blog comparing required thrust with spring diaphragm output: 450 cm² at 0.4 to 1.2 bar gives 5850 N air seating but only 1800 N spring seating.',
    'Spring Range and Supply Pressure in Actuator Sizing', s.svg())

main()
