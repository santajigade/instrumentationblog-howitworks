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
        if len(title) * 0.55 * 19 > w - 16: WARN.append(f'card title overflow {title!r}')
        lab(s, x + w / 2, yy, title, A2, 'middle', 19, 'bold'); yy += 38
    for ln in lines:
        bold = ln.startswith('*'); ln = ln.lstrip('*')
        if len(ln) * 0.55 * size > w - 16: WARN.append(f'card overflow {ln!r}')
        lab(s, x + w / 2, yy, ln, A2 if bold else INK, 'middle', size, 'bold' if bold else 'normal'); yy += lh
    return y + h
def zz(s, x1, y1, x2, y2, c, n=8, a=9, lead=0.2, sw=2.5):
    dx, dy = x2 - x1, y2 - y1; L_ = math.hypot(dx, dy); ux, uy = dx / L_, dy / L_; px, py = -uy, ux
    p1 = (x1 + dx * lead, y1 + dy * lead); p2 = (x2 - dx * lead, y2 - dy * lead)
    pts = [(x1, y1), p1]
    for i in range(n):
        f = (i + 0.5) / n; sg = a if i % 2 == 0 else -a
        pts.append((p1[0] + (p2[0] - p1[0]) * f + px * sg, p1[1] + (p2[1] - p1[1]) * f + py * sg))
    pts += [p2, (x2, y2)]
    s.pl([(round(a_, 1), round(b_, 1)) for a_, b_ in pts], c, sw, False)
def contact(s, x, y, nc=False, c=INK):
    s.ln(x - 9, y - 15, x - 9, y + 15, c, 3); s.ln(x + 9, y - 15, x + 9, y + 15, c, 3)
    if nc: s.ln(x - 16, y + 15, x + 16, y - 15, c, 2.5)
def valve_h(s, x, y, c=INK, f='#ffffff'):
    s.raw(f'<polygon points="{x-18},{y-12} {x-18},{y+12} {x},{y}" fill="{f}" stroke="{c}" stroke-width="2.5"/>')
    s.raw(f'<polygon points="{x+18},{y-12} {x+18},{y+12} {x},{y}" fill="{f}" stroke="{c}" stroke-width="2.5"/>')

# ================= 1. Control valve rangeability =================
slug = 'control-valve-rangeability-turndown'
A, A2, L = '#c2410c', '#7c2d12', '#fff7ed'

s = S(510, 'Control valve rangeability inherent vs installed with pump, pipe friction and valve pressure drop')
s.head('Control Valve Rangeability: Inherent vs Installed', A2)
circ(s, 100, 170, 36, L, A2, 3)
poly(s, [(86, 150), (86, 190), (122, 170)], A, A2, 2)
lab(s, 100, 232, 'Pump', A2, 'middle', 17, 'bold')
s.ln(136, 170, 342, 170, INK, 5)
lab(s, 240, 156, 'Pipe and fittings', INK, 'middle', 17, 'bold')
valve_h(s, 370, 170, A2, L)
s.ln(370, 170, 370, 118, A2, 2.5)
s.raw(f'<path d="M340 118 A30 30 0 0 1 400 118 Z" fill="{L}" stroke="{A2}" stroke-width="2.5"/>')
lab(s, 370, 214, 'Control valve', A2, 'middle', 17, 'bold')
lab(s, 370, 238, 'Valve ΔP', A, 'middle', 17, 'bold')
s.ar(388, 170, 598, 170, INK, 5)
rect(s, 600, 130, 170, 80, L, A2, 2.5, 8); lab(s, 685, 176, 'Process', A2, 'middle', 18, 'bold')
card(s, 25, 270, 365, ['Constant ΔP across the valve', '*R = Cv max ÷ Cv min = 50', 'Catalogue globe: about 50 to 1'], A2, L, 18, 32, 'Inherent: test rig')
card(s, 410, 270, 365, ['ΔP 1 bar at max, 4 bar at min', '*50 × √(1 ÷ 4) = 25 to 1', 'Half the inherent range lost'], A2, L, 18, 32, 'Installed: in the plant')
lab(s, 400, 466, 'Practical equal percentage range: about 14 to 1 (Lipták)', A2, 'middle', 18, 'bold')
fig(slug, 'control-valve-rangeability-inherent-vs-installed-diagram',
    'Control valve rangeability diagram: inherent 50 to 1 falls to 25 to 1 installed',
    'Diagram by Instrumentation Blog of a pump, piping and control valve where the valve pressure drop changes from 1 bar to 4 bar, cutting rangeability from 50 to 25.',
    'Inherent vs Installed Control Valve Rangeability', s.svg())

s = S(590, 'Control valve rangeability selection flowchart with lift window and turndown check')
s.head('Control Valve Rangeability Selection Flowchart', A2)
X, W = 40, 340
s.box(X, 56, W, 50, ['1. Get min, normal and max flow', 'cases with their pressures'], L, A2, size=17)
s.ar(210, 106, 210, 122)
s.box(X, 124, W, 50, ['2. Calculate Cv at every case', 'with IEC 60534 equations'], L, A2, size=17)
s.ar(210, 174, 210, 190)
s.box(X, 192, W, 50, ['3. Find the valve lift at', 'minimum and maximum flow'], L, A2, size=17)
s.ar(210, 242, 210, 258)
s.dia(210, 300, 300, 80, ['Min above 10 %,', 'max below 90 %?'], '#fff7e6', A2, 17)
s.ar(360, 300, 448, 300); lab(s, 404, 290, 'No', RED, 'middle', 17, 'bold')
s.box(450, 270, 330, 60, ['Resize the trim, do not add', 'margin on top of margin'], '#ffffff', A, size=17)
s.pl([(780, 300), (792, 300), (792, 149), (382, 149)], GREY, 2)
s.ar(210, 340, 210, 356); lab(s, 222, 353, 'Yes', GREEN, 'start', 17, 'bold')
s.box(X, 358, W, 50, ['4. Installed R = R × √(ΔP at', 'max flow ÷ ΔP at min flow)'], L, A2, size=17)
s.ar(210, 408, 210, 424)
s.dia(210, 466, 300, 80, ['Installed R above', 'process turndown?'], '#fff7e6', A2, 17)
s.ar(360, 466, 448, 466); lab(s, 404, 456, 'No', RED, 'middle', 17, 'bold')
s.box(450, 436, 330, 60, ['7. Split range or two valves', 'in parallel'], A, A2, '#ffffff', 17)
s.ar(210, 506, 210, 522); lab(s, 222, 519, 'Yes', GREEN, 'start', 17, 'bold')
s.box(X, 524, W, 50, ['5 and 6. Match characteristic,', 'select the valve'], '#ecfdf5', GREEN, size=17)
fig(slug, 'control-valve-rangeability-selection-rules-flowchart',
    'Control valve selection flowchart checking lift window, installed rangeability and turndown',
    'Diagram by Instrumentation Blog of the 7 practical rules: get all flow cases, size Cv, check the 10 to 90 percent lift window and compare installed rangeability with turndown.',
    '7 Practical Rules for Control Valve Rangeability', s.svg())

s = S(560, 'Equal percentage valve lift curve with worked example Cv 70 at 90.9 percent and Cv 5 at 23.4 percent')
s.head('Equal Percentage Lift and Turndown Worked Example', A2)
ox, oy, gw, gh = 80, 450, 380, 360
rect(s, ox + 0.1 * gw, oy - gh, 0.8 * gw, gh, '#fef3c7', '#fef3c7', 0)
lab(s, ox + 0.5 * gw, oy - gh + 26, 'Good lift band 10 to 90 %', '#92400e', 'middle', 17, 'bold')
s.ln(ox, oy, ox + gw, oy, INK, 2.5); s.ln(ox, oy, ox, oy - gh, INK, 2.5)
for v in (0, 25, 50, 75, 100):
    x = ox + v / 100 * gw; s.ln(x, oy, x, oy + 6, INK, 2); lab(s, x, oy + 26, str(v), INK)
for v in (50, 100):
    y = oy - v / 100 * gh; s.ln(ox - 6, y, ox, y, INK, 2); lab(s, ox - 10, y + 6, str(v), INK, 'end')
lab(s, ox + gw / 2, 512, 'Valve lift, %', INK, 'middle', 18, 'bold')
lab(s, 30, 74, 'Cv, % of rated', INK, 'start', 17, 'bold')
pts = []
for i in range(0, 101, 2):
    x = i / 100; cv = 100 * 50 ** (x - 1); pts.append((round(ox + x * gw, 1), round(oy - cv / 100 * gh, 1)))
s.pl(pts, A, 3.5, False)
px1, py1 = ox + 0.909 * gw, oy - 0.70 * gh
px2, py2 = ox + 0.234 * gw, oy - 0.05 * gh
s.ln(ox, py1, px1, py1, GREY, 2, '6 4'); s.ln(px1, py1, px1, oy, GREY, 2, '6 4')
s.ln(px2, py2, px2, oy, GREY, 2, '6 4')
dot(s, px1, py1, A2, 7); dot(s, px2, py2, A2, 7)
lab(s, 90, py1 - 10, 'Max flow: Cv 70 at 90.9 %', A2, 'start', 17, 'bold')
lab(s, 90, 300, 'Min flow: Cv 5 at 23.4 %', A2, 'start', 17, 'bold')
s.ln(150, 308, px2 - 3, py2 - 8, A2, 1.5)
card(s, 490, 70, 290, ['Rated Cv 100, R = 50', 'Lift x = 1 + ln(Cv ÷', 'Cv rated) ÷ ln(R)', 'Cv 70: x = 90.9 %', 'Cv 5: x = 23.4 %', '*Turndown 70 ÷ 5', '*= 14.0 to 1'], A2, L, 18, 32, 'Worked example')
s.box(490, 360, 290, 84, ['Below 10 % lift', 'stick slip, cycling and', 'seat erosion'], '#ffffff', A, size=17)
fig(slug, 'control-valve-rangeability-equal-percentage-lift-chart',
    'Control valve rangeability lift chart: equal percentage curve with Cv 70 and Cv 5 points',
    'Diagram by Instrumentation Blog of the equal percentage curve for rated Cv 100 and R 50, giving 90.9 percent lift at Cv 70, 23.4 percent at Cv 5 and 14 to 1 turndown.',
    'Rangeability Formula and Valve Lift', s.svg())

# ================= 2. Standard colors in PLC systems =================
slug = 'standard-colors-in-plc-systems'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'
BROWN, LBLUE, DBLUE, YEL, GRN = '#92400e', '#38bdf8', '#1d4ed8', '#facc15', '#16a34a'

s = S(520, 'Standard colors in PLC systems on a 24 V DC power supply and PLC panel wiring')
s.head('PLC Panel Wire Color Code: AC Supply to 24 V DC', A2)
for y, t in [(140, 'L'), (210, 'N'), (280, 'PE')]:
    lab(s, 42, y + 6, t, INK, 'end', 18, 'bold')
s.ln(50, 140, 290, 140, BROWN, 6); lab(s, 60, 128, 'L phase: brown', BROWN, 'start', 17, 'bold')
s.ln(50, 210, 290, 210, LBLUE, 6); lab(s, 60, 198, 'N neutral: light blue', '#0369a1', 'start', 17, 'bold')
s.ln(50, 280, 290, 280, YEL, 7); s.ln(50, 280, 290, 280, GRN, 7, '12 12'); lab(s, 60, 266, 'PE earth: yellow and green', GREEN, 'start', 17, 'bold')
rect(s, 290, 110, 150, 200, L, A2, 3, 10)
lab(s, 365, 196, '24 V DC', A2, 'middle', 20, 'bold'); lab(s, 365, 222, 'power', A2, 'middle', 17); lab(s, 365, 244, 'supply', A2, 'middle', 17)
s.ln(440, 160, 640, 160, RED, 6); lab(s, 450, 148, '+ red or white', RED, 'start', 17, 'bold')
s.ln(440, 260, 640, 260, DBLUE, 6); lab(s, 450, 248, '0 V: blue or black', DBLUE, 'start', 17, 'bold')
rect(s, 640, 110, 140, 200, '#ffffff', A2, 3, 10)
lab(s, 710, 200, 'PLC', A2, 'middle', 22, 'bold'); lab(s, 710, 228, 'inputs and', A2, 'middle', 17); lab(s, 710, 250, 'outputs', A2, 'middle', 17)
rect(s, 25, 340, 750, 160, '#ffffff', A2, 2, 12)
for i, (c, c2, t) in enumerate([(RED, None, 'DC positive: red or white'), (DBLUE, None, 'DC negative: black or blue'), (YEL, GRN, 'Earth: yellow and green mix')]):
    y = 372 + i * 44
    rect(s, 45, y - 8, 44, 14, c, c, 0)
    if c2: s.ln(45, y - 1, 89, y - 1, c2, 14, '8 8')
    lab(s, 102, y + 5, t, INK, 'start', 17)
for i, (c, t) in enumerate([(LBLUE, 'AC neutral: light blue'), (BROWN, 'AC phase: brown, black, grey'), (None, 'Always confirm with a meter')]):
    y = 372 + i * 44
    if c: rect(s, 420, y - 8, 44, 14, c, c, 0)
    lab(s, 477 if c else 420, y + 5, t, INK if c else A2, 'start', 17, 'normal' if c else 'bold')
fig(slug, 'standard-colors-in-plc-systems-panel-wiring-diagram',
    'Standard colors in PLC systems panel wiring diagram with brown, light blue and earth wires',
    'Diagram by Instrumentation Blog of a PLC panel feed with brown phase, light blue neutral and yellow green earth into a 24 V DC supply with red positive and blue 0 V.',
    'Four Color Groups Used in PLC Systems', s.svg())

s = S(600, 'PLC panel color meaning lookup flowchart for wire, HMI light and warning sign')
s.head('PLC Wire and Light Color Meaning Lookup Flowchart', A2)
X, W = 40, 340
s.box(X, 56, W, 50, ['1. You see a color in the panel'], L, A2, size=17)
s.ar(210, 106, 210, 120)
s.dia(210, 162, 300, 80, ['Is it on', 'a wire?'], '#fff7e6', A2, 17)
s.ar(360, 162, 438, 162); lab(s, 399, 152, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(440, 132, 340, 60, ['Wire rules: DC positive, DC', 'negative, phase, neutral, earth'], '#ffffff', A, size=17)
s.ar(210, 202, 210, 228); lab(s, 222, 220, 'No', RED, 'start', 17, 'bold')
s.dia(210, 270, 300, 80, ['Is it an', 'HMI light?'], '#fff7e6', A2, 17)
s.ar(360, 270, 438, 270); lab(s, 399, 260, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(440, 240, 340, 60, ['Status rules: green, red,', 'yellow, grey and blue'], '#ffffff', A, size=17)
s.ar(210, 310, 210, 332); lab(s, 222, 326, 'No', RED, 'start', 17, 'bold')
s.box(X, 334, W, 56, ['Sign or button: red means', 'danger or emergency'], '#fff1f2', RED, size=17)
s.ar(210, 390, 210, 418)
s.box(X, 420, W, 50, ['2. Check the local site standard'], L, A2, size=17)
s.pl([(780, 162), (792, 162), (792, 445), (382, 445)], GREY, 2)
s.ln(780, 270, 792, 270, GREY, 2)
s.ar(210, 470, 210, 490)
s.box(X, 492, W, 56, ['3. Test with a meter, power off,', 'before you trust the color'], A, A2, '#ffffff', 17)
lab(s, 590, 524, 'Faded wires can mislead', A2, 'middle', 17, 'bold')
fig(slug, 'standard-colors-in-plc-systems-meaning-lookup-flowchart',
    'PLC color meaning flowchart for wires, HMI status lights and danger signs with meter check',
    'Diagram by Instrumentation Blog of how to read a panel color: decide if it is a wire, an HMI light or a sign, check the site standard and test with a meter.',
    'What Does This Color Mean? Quick Lookup', s.svg())

s = S(510, 'HMI status colors green, red, yellow, grey and blue with their common meanings in PLC systems')
s.head('HMI Status Colors in PLC Systems', A2)
lab(s, 70, 76, 'Color', A2, 'middle', 18, 'bold'); lab(s, 260, 76, 'Common meaning', A2, 'start', 18, 'bold'); lab(s, 530, 76, 'Simple note', A2, 'start', 18, 'bold')
rows = [('#16a34a', 'Green', 'Running or stopped', 'Depends on local standard'),
        ('#dc2626', 'Red', 'Stopped, running, danger', 'Always check the context'),
        ('#facc15', 'Yellow', 'Tripped or warning', 'Needs quick attention'),
        ('#9ca3af', 'Grey', 'Disabled', 'Not in operation now'),
        ('#2563eb', 'Blue', 'Restart needed', 'Manual action required')]
for i, (c, n, m, note) in enumerate(rows):
    y = 90 + i * 70
    rect(s, 25, y, 750, 62, L if i % 2 == 0 else '#ffffff', A2, 1.5, 8)
    circ(s, 70, y + 31, 22, c, INK, 2.5)
    lab(s, 110, y + 38, n, A2, 'start', 18, 'bold')
    lab(s, 260, y + 38, m, INK, 'start', 17)
    lab(s, 530, y + 38, note, INK, 'start', 17)
lab(s, 400, 474, 'The same color can mean different things on a wire, a light or a sign', A2, 'middle', 17, 'bold')
fig(slug, 'standard-colors-in-plc-systems-hmi-status-infographic',
    'HMI status color chart: green, red, yellow, grey and blue lights and what they mean',
    'Diagram by Instrumentation Blog of HMI status colors: green and red for running or stopped, yellow for tripped, grey for disabled and blue for restart needed.',
    'HMI Status Colors Explained', s.svg())

# ================= 3. Heat sink calculation =================
slug = 'heat-sink-calculation'
A, A2, L = '#be123c', '#881337', '#fff1f2'

s = S(540, 'Heat sink thermal resistance chain from junction to case, pad, heat sink and ambient air')
s.head('Heat Sink Thermal Resistance Chain for a MOSFET', A2)
rect(s, 220, 120, 120, 64, '#374151', INK, 2.5, 4)
rect(s, 258, 128, 44, 16, A, A2, 1.5, 2)
rect(s, 220, 184, 120, 12, '#d1d5db', GREY, 1.5)
rect(s, 170, 196, 220, 34, '#cbd5e1', GREY, 2.5)
for i in range(8): rect(s, 176 + i * 28, 230, 14, 140, '#cbd5e1', GREY, 2)
lab(s, 280, 404, 'Ambient air', INK, 'middle', 17, 'bold')
for x in (210, 280, 350): s.ar(x, 440, x, 416, GREY, 2)
for y, t, tx, ty in [(140, 'Junction', 256, 136), (174, 'Case', 218, 170), (198, 'Pad', 218, 190), (250, 'Heat sink', 174, 214)]:
    lab(s, 150, y, t, A2, 'end', 17, 'bold'); s.ln(156, y - 6, tx, ty, A2, 1.5)
X0 = 640
s.ar(476, 96, 476, 392, A, 3)
lab(s, 476, 420, 'Heat flow 4 W', A, 'middle', 17, 'bold')
for y, t in [(90, 'Tj 99.0 °C'), (190, 'Tc 95.0 °C'), (270, 'Ts 93.0 °C'), (400, 'Ta 45 °C')]:
    lab(s, X0 - 16, y + 6, t, A2, 'end', 18, 'bold')
zz(s, X0, 90, X0, 190, A2, 6, 10)
zz(s, X0, 190, X0, 270, A2, 4, 10)
zz(s, X0, 270, X0, 400, A2, 8, 10)
for y in (90, 190, 270, 400): dot(s, X0, y, A2, 7)
lab(s, X0 + 24, 146, 'Rθjc 1.0', INK, 'start', 18, 'bold')
lab(s, X0 + 24, 236, 'Rθcs 0.5', INK, 'start', 18, 'bold')
lab(s, X0 + 24, 342, 'Rθsa 12', INK, 'start', 18, 'bold')
lab(s, X0 + 24, 370, '°C/W each', GREY, 'start', 17)
s.box(25, 460, 750, 56, ['Tj = Ta + P × (Rθjc + Rθcs + Rθsa) = 45 + 4 × 13.5 = 99.0 °C'], L, A2, size=18)
fig(slug, 'heat-sink-calculation-thermal-resistance-chain-diagram',
    'Heat sink calculation diagram of junction, case, pad and sink thermal resistances in series',
    'Diagram by Instrumentation Blog of the thermal resistance chain for a 4 W MOSFET: 1.0, 0.5 and 12 °C/W in series take the junction from 45 °C ambient to 99 °C.',
    'Heat Sink Thermal Resistance Formula', s.svg())

s = S(600, 'How to choose a heat sink in 7 steps flowchart with required thermal resistance check')
s.head('How to Choose a Heat Sink: 7 Step Flowchart', A2)
X, W = 40, 360
steps = [['1. Find worst case power P:', 'high input, high load, hot RDS(on)'],
         ['2. Set Tj target well below', 'the datasheet maximum'],
         ['3. Find the hottest ambient Ta', 'inside the enclosure'],
         ['4. Rθja = (Tj minus Ta) ÷ P'],
         ['5. Rθsa max = Rθja minus', 'Rθjc minus Rθcs']]
for i, st in enumerate(steps):
    y = 56 + i * 66
    s.box(X, y, W, 50, st, L, A2, size=17)
    if i < 4: s.ar(220, y + 50, 220, y + 64)
s.ar(220, 370, 220, 384)
s.dia(220, 424, 320, 80, ['Real sink at or', 'below Rθsa max?'], '#fff7e6', A2, 17)
s.ar(380, 424, 448, 424); lab(s, 414, 414, 'No', RED, 'middle', 17, 'bold')
s.box(450, 394, 330, 60, ['Add airflow, a larger sink', 'or cut the loss'], '#ffffff', A, size=17)
s.pl([(780, 424), (792, 424), (792, 81), (402, 81)], GREY, 2)
s.ar(220, 464, 220, 480); lab(s, 232, 477, 'Yes', GREEN, 'start', 17, 'bold')
s.box(X, 482, W, 50, ['6. Pick the sink from its rise', 'curve at your power, with margin'], L, A2, size=17)
s.ar(220, 532, 220, 544)
s.box(X, 546, W, 46, ['7. Test: Tj = Tc + P × Rθjc'], A, A2, '#ffffff', 17)
card(s, 450, 130, 330, ['Rθja = 80 ÷ 4 = 20.0 °C/W', 'Rθsa max = 18.5 °C/W', '*12 °C/W sink: Tj 99.0 °C'], A2, L, 18, 32, 'MOSFET example')
fig(slug, 'heat-sink-calculation-7-step-selection-flowchart',
    'Heat sink selection flowchart: power, Tj target, ambient, Rθja, Rθsa and test steps',
    'Diagram by Instrumentation Blog of the 7 steps to choose a heat sink, from worst case power and junction target to required sink resistance and a full load test.',
    'How to Choose a Heat Sink in 7 Steps', s.svg())

s = S(510, 'Heat sink calculation solved examples for a 4 W MOSFET and a 7 W linear regulator')
s.head('Heat Sink Calculation: Two Solved Examples', A2)
card(s, 25, 60, 365, ['P = 10² × 0.030 + 1 = 4 W', 'Ta 45 °C, Tj target 125 °C', 'Rθja = 80 ÷ 4 = 20.0 °C/W', 'Rθsa = 20.0 minus 1.5', '*= 18.5 °C/W maximum', '*12 °C/W sink: margin 26 °C'], A2, L, 18, 32, 'MOSFET, 10 A switching')
card(s, 410, 60, 365, ['P = (12 minus 5) × 1 = 7 W', 'Ta 40 °C, Tj target 125 °C', 'Rθja = 85 ÷ 7 = 12.14 °C/W', 'Rθsa = 12.14 minus 3.5', '*= 8.64 °C/W maximum', '*20 % margin: about 6.9 °C/W'], A2, L, 18, 32, 'Regulator, 12 V to 5 V')
for i, (big, small) in enumerate([('0.2 to 2 °C/W', 'pad or grease'), ('62 °C/W', 'TO 220, no sink'), ('9.42 to 4.8', '°C/W at 200 fpm'), ('80 %', 'Tj design target')]):
    x = 25 + i * 190
    rect(s, x, 342, 178, 92, A if i % 2 == 0 else A2, A2, 2, 10)
    lab(s, x + 89, 380, big, '#ffffff', 'middle', 19, 'bold'); lab(s, x + 89, 412, small, '#ffffff', 'middle', 17)
lab(s, 400, 472, 'Any sink at or below the required Rθsa meets the target', A2, 'middle', 18, 'bold')
fig(slug, 'heat-sink-calculation-mosfet-regulator-examples-infographic',
    'Heat sink calculation examples: 4 W MOSFET needs 18.5 °C/W, 7 W regulator 8.64 °C/W',
    'Diagram by Instrumentation Blog of two solved heat sink examples, a 4 W MOSFET needing 18.5 °C/W and a 7 W linear regulator needing 8.64 °C/W, plus key thermal numbers.',
    'Solved Example: Heat Sink Calculation for a MOSFET', s.svg())

# ================= 4. Float switch wiring =================
slug = 'float-switch-wiring'
A, A2, L = '#15803d', '#14532d', '#f0fdf4'

s = S(520, 'Float switch wiring two float latch circuit with contactor holding contact for pump down')
s.head('Float Switch Wiring: Two Float Pump Down Latch', A2)
LX, NX = 50, 750
s.ln(LX, 80, LX, 330, INK, 4); s.ln(NX, 80, NX, 330, INK, 4)
lab(s, LX, 72, 'L', INK, 'middle', 18, 'bold'); lab(s, NX, 72, 'N', INK, 'middle', 18, 'bold')
y = 170
s.ln(LX, y, 96, y); rect(s, 96, y - 9, 30, 18, '#ffffff', INK, 2); s.ln(126, y, 191, y)
lab(s, 111, y - 22, 'F1', INK, 'middle', 17, 'bold')
contact(s, 200, y, True); s.ln(209, y, 281, y); lab(s, 200, y - 26, 'Stop', A2, 'middle', 17, 'bold'); lab(s, 200, y + 40, 'NC', GREY, 'middle', 17)
contact(s, 290, y, True); s.ln(299, y, 371, y); lab(s, 290, y - 26, 'OL', A2, 'middle', 17, 'bold'); lab(s, 290, y + 40, 'NC', GREY, 'middle', 17)
contact(s, 380, y, False, A); s.ln(389, y, 491, y); lab(s, 380, y - 26, 'Low float', A, 'middle', 17, 'bold'); lab(s, 380, y + 40, 'Stops pump', GREY, 'middle', 17)
dot(s, 440, y)
contact(s, 500, y, False, A); s.ln(509, y, 628, y); lab(s, 500, y - 26, 'High float NO', A, 'middle', 17, 'bold'); lab(s, 500, y + 40, 'Starts pump', GREY, 'middle', 17)
dot(s, 570, y)
circ(s, 650, y, 22, L, A2, 3); lab(s, 650, y + 7, 'K', A2, 'middle', 20, 'bold'); s.ln(672, y, NX, y)
lab(s, 650, y - 32, 'Contactor coil', A2, 'middle', 17, 'bold')
s.pl([(440, y), (440, 270), (491, 270)], INK, 2.5, False); contact(s, 500, 270); s.pl([(509, 270), (570, 270), (570, y)], INK, 2.5, False)
lab(s, 500, 316, 'K aux NO holds the pump', A2, 'middle', 17, 'bold')
rect(s, 40, 360, 240, 140, '#ffffff', GREY, 2.5)
rect(s, 42, 410, 236, 88, '#bfdbfe', '#bfdbfe', 0)
circ(s, 190, 404, 14, A, A2, 2); lab(s, 212, 396, 'High', A2, 'start', 17, 'bold')
lab(s, 70, 388, 'Sump', GREY, 'start', 17, 'bold')
circ(s, 110, 468, 14, A, A2, 2); lab(s, 132, 474, 'Low', A2, 'start', 17, 'bold')
s.box(320, 360, 460, 42, ['1. Level reaches high float: pump starts'], L, A2, size=17, bold_first=False)
s.box(320, 409, 460, 42, ['2. K aux NO holds the pump as level falls'], L, A2, size=17, bold_first=False)
s.box(320, 458, 460, 42, ['3. Low float drops out: pump stops'], A, A2, '#ffffff', 17, bold_first=False)
fig(slug, 'float-switch-wiring-two-float-latch-circuit-diagram',
    'Float switch wiring diagram of a two float pump down latch with contactor holding contact',
    'Diagram by Instrumentation Blog of a two float pump down circuit: high float starts the contactor, an auxiliary contact holds it and the low float drops it out.',
    'Two Float Latch Circuit for a Pump', s.svg())

s = S(560, 'Float switch wiring steps flowchart with pump up or pump down pair and contactor check')
s.head('Float Switch Wiring Steps and Contactor Check', A2)
X, W = 30, 340
s.box(X, 60, W, 56, ['1. Isolate, lock off and', 'prove the circuit dead'], L, A2, size=17)
s.ar(200, 116, 200, 134)
s.box(X, 136, W, 56, ['2. Find common and switched', 'wires with a meter'], L, A2, size=17)
s.ar(200, 192, 200, 220)
s.dia(200, 266, 180, 90, ['Pump', 'down?'], '#fff7e6', A2, 17)
s.ar(110, 266, 110, 346); lab(s, 98, 300, 'Yes', GREEN, 'end', 17, 'bold')
s.ar(290, 266, 290, 346); lab(s, 302, 300, 'No', RED, 'start', 17, 'bold')
s.box(30, 348, 160, 62, ['Black and brown', 'cap the blue'], '#ffffff', A, size=17)
s.box(210, 348, 160, 62, ['Black and blue', 'cap the brown'], '#ffffff', A, size=17)
s.pl([(110, 410), (110, 432), (290, 432), (290, 410)], INK, 2.5, False)
s.ar(200, 432, 200, 452)
s.box(X, 454, W, 56, ['3. Cap and heat shrink the', 'unused wire and joints'], L, A2, size=17)
s.pl([(370, 482), (395, 482), (395, 88), (418, 88)], GREY, 2)
X2, W2 = 420, 360
s.box(X2, 60, W2, 56, ['4. Size the load:', 'FLC = P ÷ (V × PF × η)'], L, A2, size=17)
s.ar(600, 116, 600, 134)
s.box(X2, 136, W2, 56, ['0.75 kW, 230 V: FLC 5.1 A,', 'start 6 × FLC = 31 A'], '#ffffff', A2, size=17, bold_first=False)
s.ar(600, 192, 600, 220)
s.dia(600, 266, 220, 90, ['Start current', 'above 13 A?'], '#fff7e6', A2, 17)
s.ar(490, 266, 490, 346); lab(s, 478, 300, 'Yes', GREEN, 'end', 17, 'bold')
s.ar(710, 266, 710, 346); lab(s, 722, 300, 'No', RED, 'start', 17, 'bold')
s.box(420, 348, 170, 62, ['Contactor,', 'float on coil'], A, A2, '#ffffff', 17)
s.box(610, 348, 170, 62, ['Direct, up to', '1/2 HP only'], '#ffffff', A, size=17)
s.pl([(505, 410), (505, 432), (695, 432), (695, 410)], INK, 2.5, False)
s.ar(600, 432, 600, 452)
s.box(X2, 454, W2, 56, ['5. Wire in series, then lift and', 'drop the float to test'], L, A2, size=17)
lab(s, 400, 544, 'This 0.75 kW pump needs a contactor: 31 A start against a 13 A float', A2, 'middle', 17, 'bold')
fig(slug, 'float-switch-wiring-steps-contactor-check-flowchart',
    'Float switch wiring flowchart with pump down or pump up wire pair and contactor sizing',
    'Diagram by Instrumentation Blog of float wiring steps: isolate, find common, choose black and brown or black and blue, then compare 31 A starting current with the 13 A float.',
    'How to Wire a Float Switch to a Contactor', s.svg())

s = S(590, '3 wire float switch wiring with black common, brown and blue for pump down and pump up')
s.head('3 Wire Float Switch Wiring: Pump Down vs Pump Up', A2)
rect(s, 40, 160, 110, 56, L, A2, 3, 26); lab(s, 95, 194, 'Float', A2, 'middle', 18, 'bold')
s.ln(150, 188, 250, 188, GREY, 8)
lab(s, 200, 174, 'Cable', GREY, 'middle', 17, 'bold')
for yy, c, t in [(110, '#111827', 'Black: common'), (188, '#92400e', 'Brown'), (266, '#1d4ed8', 'Blue')]:
    s.pl([(250, 188), (300, yy), (380, yy)], c, 4, False)
    dot(s, 380, yy, c, 6)
    lab(s, 392, yy + 6, t, c, 'start', 18, 'bold')
card(s, 540, 60, 240, ['Black and brown', 'Closes as float rises', 'Blue capped'], A2, L, 18, 32, 'Pump down')
card(s, 540, 220, 240, ['Black and blue', 'Closes as float drops', 'Brown capped'], A2, '#eff6ff', 18, 32, 'Pump up')
table(s, 25, 392, [(170, 'Contact'), (290, 'Float down, low level'), (290, 'Float up, high level')],
      [['Normally open', 'Open, pump off', 'Closed, pump on'], ['Normally closed', 'Closed, pump on', 'Open, pump off']], A, A2, L, 46, 17)
lab(s, 400, 562, 'Colours follow Sump Alarm 2359, other makers differ: check with a meter', A2, 'middle', 17, 'bold')
fig(slug, 'float-switch-wiring-3-wire-pump-up-pump-down-infographic',
    'Float switch wiring for pump down and pump up: black common with brown or blue wire',
    'Diagram by Instrumentation Blog of a 3 wire float: black and brown close as the float rises for pump down, black and blue close as it drops for pump up.',
    'Float Switch Wiring Diagram for Pump Down and Pump Up', s.svg())

# ================= 5. DOL vs star delta =================
slug = 'dol-vs-star-delta-starter-which-to-use'
A, A2, L = '#4338ca', '#312e81', '#eef2ff'

s = S(540, 'DOL vs star delta starter winding connections: star at start and delta at run')
s.head('DOL vs Star Delta Starter Winding Connections', A2)
lab(s, 200, 80, 'Star at start: KM + KY closed', A2, 'middle', 18, 'bold')
lab(s, 600, 80, 'Delta at run: KM + KD closed', A2, 'middle', 18, 'bold')
cx, cy = 200, 250
P = [(200, 130), (96, 310), (304, 310)]
for (x, y) in P: zz(s, cx, cy, x, y, A, 6, 9)
dot(s, cx, cy, A2, 7)
lab(s, 214, 238, 'Star point', A2, 'start', 17, 'bold')
D = [(600, 130), (496, 310), (704, 310)]
for i in range(3): zz(s, D[i][0], D[i][1], D[(i + 1) % 3][0], D[(i + 1) % 3][1], A, 8, 9)
for (x, y), t in list(zip(P, ['L1', 'L2', 'L3'])) + list(zip(D, ['L1', 'L2', 'L3'])):
    dot(s, x, y, INK, 7)
    lab(s, x, y - 14 if y < 200 else y + 30, t, INK, 'middle', 18, 'bold')
s.ar(330, 200, 460, 200, A2, 3)
lab(s, 395, 188, 'KT timer', A2, 'middle', 17, 'bold')
card(s, 25, 370, 365, ['Each winding: 58 % of line (1/√3)', 'Line current: 2 to 3 × FLC', 'Torque: about 33 %'], A2, L, 18, 32)
card(s, 410, 370, 365, ['Each winding: full line voltage', 'DOL starts here at once:', '6 to 8 × FLC, torque 100 %'], A2, L, 18, 32)
lab(s, 400, 518, 'Star delta needs 6 motor leads; DOL needs only 3', A2, 'middle', 18, 'bold')
fig(slug, 'dol-vs-star-delta-starter-winding-connection-diagram',
    'DOL vs Star Delta Starter diagram of star and delta winding connections with KT timer',
    'Diagram by Instrumentation Blog of star connection at start with 58 percent winding voltage, then the KT timer change to delta, where DOL applies full voltage at once.',
    'DOL vs Star Delta Starter: The Basics', s.svg())

s = S(570, 'DOL or star delta starter selection flowchart using supply, load torque and nameplate checks')
s.head('DOL or Star Delta Starter: Selection Flowchart', A2)
X, W = 40, 340
s.box(X, 56, W, 50, ['Start: motor size, load torque', 'and supply strength'], L, A2, size=17)
s.ar(210, 106, 210, 118)
s.dia(210, 165, 320, 90, ['Supply accepts', '6 to 8 × FLC?'], '#fff7e6', A2, 17)
s.ar(370, 165, 448, 165); lab(s, 409, 155, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(450, 135, 330, 60, ['DOL starter: one contactor,', 'overload set at FLC'], A, A2, '#ffffff', 17)
s.ar(210, 210, 210, 238); lab(s, 222, 230, 'No', RED, 'start', 17, 'bold')
s.dia(210, 285, 320, 90, ['Load starts with', 'about 1/3 torque?'], '#fff7e6', A2, 17)
s.ar(370, 285, 448, 285); lab(s, 409, 275, 'No', RED, 'middle', 17, 'bold')
s.box(450, 255, 330, 60, ['Soft starter or VFD,', 'or a stronger supply'], '#ffffff', A, size=17)
s.ar(210, 330, 210, 358); lab(s, 222, 350, 'Yes', GREEN, 'start', 17, 'bold')
s.dia(210, 405, 320, 90, ['Six leads, delta', 'at supply voltage?'], '#fff7e6', A2, 17)
s.ar(370, 405, 448, 405); lab(s, 409, 395, 'No', RED, 'middle', 17, 'bold')
s.box(450, 375, 330, 60, ['Soft starter or VFD:', 'motor wound for DOL only'], '#ffffff', A, size=17)
s.ar(210, 450, 210, 478); lab(s, 222, 470, 'Yes', GREEN, 'start', 17, 'bold')
s.box(X, 480, W, 76, ['Star delta: KM, KY and KD,', 'KT set to acceleration time,', 'overload at 58 % of FLC'], '#ecfdf5', GREEN, size=17)
s.box(450, 480, 330, 76, ['Crushers and high inertia', 'loads need full torque at', 'standstill: avoid star delta'], '#fff1f2', RED, size=17)
fig(slug, 'dol-vs-star-delta-starter-selection-flowchart',
    'Motor starter selection flowchart: supply inrush, load torque and six lead nameplate checks',
    'Diagram by Instrumentation Blog of the three checks for choosing a starter: can the supply take 6 to 8 times FLC, can the load start on one third torque, are six leads available.',
    'When to Use Each Method', s.svg())

s = S(570, 'DOL vs star delta starter comparison of starting current, torque and winding voltage')
s.head('DOL vs Star Delta Starter: Current, Torque, Voltage', A2)
X0, X1 = 180, 680
def bar(y, frac_solid, frac_light, c, val):
    if frac_light > frac_solid: rect(s, X0 + (X1 - X0) * frac_solid, y, (X1 - X0) * (frac_light - frac_solid), 26, '#c7d2fe', c, 1.5, 0)
    rect(s, X0, y, (X1 - X0) * frac_solid, 26, c, c, 1.5, 0)
    lab(s, X0 + (X1 - X0) * max(frac_solid, frac_light) + 10, y + 20, val, INK, 'start', 17, 'bold')
for base, title, rows in [(70, 'Starting current, times FLC', [(6 / 8, 1, '6 to 8 ×'), (2 / 8, 3 / 8, '2 to 3 ×')]),
                          (178, 'Starting torque, % of rated', [(1, 1, '100 %'), (0.33, 0.33, 'about 33 %')]),
                          (286, 'Winding voltage at start, % of line', [(1, 1, '100 %'), (0.58, 0.58, '58 %')])]:
    lab(s, 30, base, title, A2, 'start', 18, 'bold')
    for j, (fs, fl, v) in enumerate(rows):
        y = base + 12 + j * 36
        lab(s, 30, y + 20, 'DOL' if j == 0 else 'Star delta', INK, 'start', 17, 'bold')
        bar(y, fs, fl, A2 if j == 0 else A, v)
table(s, 25, 382, [(190, 'Item'), (270, 'DOL'), (290, 'Star delta')],
      [['Motor leads', '3', '6'], ['Contactors', '1', '3 plus a timer'], ['Overload set', 'Motor FLC', 'About 58 % of FLC']], A, A2, L, 42, 17)
fig(slug, 'dol-vs-star-delta-starter-comparison-infographic',
    'Star delta vs DOL comparison chart of starting current, starting torque and winding voltage',
    'Diagram by Instrumentation Blog comparing DOL at 6 to 8 times FLC and full torque with star delta at 2 to 3 times FLC, 33 percent torque and 58 percent voltage.',
    'Side by Side Comparison', s.svg())

# ================= 6. DCS controller redundancy =================
slug = 'dcs-controller-redundancy-types'
A, A2, L = '#0369a1', '#0c4a6e', '#f0f9ff'

s = S(600, 'DCS controller redundancy architecture with primary and standby controllers, sync link, networks, power and I/O')
s.head('DCS Controller Redundancy: Redundant Pair Layout', A2)
s.box(150, 56, 200, 50, ['Operator station'], L, A2, size=17)
s.box(450, 56, 200, 50, ['Engineering station'], L, A2, size=17)
s.ln(60, 140, 740, 140, A, 4); s.ln(60, 162, 740, 162, A2, 4, '10 6')
lab(s, 56, 132, 'Network A', A, 'start', 17, 'bold'); lab(s, 56, 186, 'Network B', A2, 'start', 17, 'bold')
for x in (290, 320, 590, 620):
    yy = 140 if x in (290, 590) else 162
    s.ln(x, 106, x, yy, INK, 2); dot(s, x, yy, INK, 5)
for x in (170, 210, 490, 530):
    yy = 140 if x in (170, 490) else 162
    s.ln(x, yy, x, 210, INK, 2); dot(s, x, yy, INK, 5)
s.box(140, 210, 200, 80, ['Controller A', 'Primary, running'], A, A2, '#ffffff', 17)
s.box(460, 210, 200, 80, ['Controller B', 'Hot standby'], L, A2, size=17)
s.ln(340, 246, 460, 246, A2, 3); s.ln(340, 256, 460, 256, A2, 3)
lab(s, 400, 236, 'Sync link', A2, 'middle', 17, 'bold'); lab(s, 400, 282, 'Heartbeat', A2, 'middle', 17)
s.box(150, 318, 180, 44, ['PSU 1, feed A'], '#fffbeb', '#b45309', size=17)
s.box(470, 318, 180, 44, ['PSU 2, feed B'], '#fffbeb', '#b45309', size=17)
s.ln(240, 290, 240, 318, '#b45309', 2.5); s.ln(560, 290, 560, 318, '#b45309', 2.5)
s.pl([(140, 250), (100, 250), (100, 392)], INK, 2.5, False); s.pl([(660, 250), (700, 250), (700, 392)], INK, 2.5, False)
s.ln(100, 392, 700, 392, INK, 4)
lab(s, 400, 384, 'Redundant I/O bus', INK, 'middle', 17, 'bold')
s.ln(300, 392, 300, 420); s.ln(500, 392, 500, 420)
s.box(220, 420, 160, 50, ['I/O module A'], L, A2, size=17)
s.box(420, 420, 160, 50, ['I/O module B'], L, A2, size=17)
for x, t in [(180, 'PT A'), (290, 'PT B')]:
    circ(s, x, 532, 26, '#ffffff', A2, 2.5); lab(s, x, 538, t, A2, 'middle', 17, 'bold')
s.pl([(250, 470), (250, 488), (180, 488), (180, 506)], GREY, 2, False)
s.pl([(440, 470), (440, 496), (290, 496), (290, 506)], GREY, 2, False)
valve_h(s, 620, 540, A2, L); s.ln(620, 540, 620, 512, A2, 2.5)
s.raw(f'<path d="M600 512 A20 20 0 0 1 640 512 Z" fill="{L}" stroke="{A2}" stroke-width="2.5"/>')
s.pl([(540, 470), (540, 488), (700, 488), (700, 540), (640, 540)], GREY, 2, False)
lab(s, 235, 584, 'Dual transmitters', A2, 'middle', 17, 'bold'); lab(s, 620, 584, 'Control valve', A2, 'middle', 17, 'bold')
fig(slug, 'dcs-controller-redundancy-redundant-pair-architecture-diagram',
    'DCS Controller Redundancy diagram with primary and standby controllers, sync link and dual networks',
    'Diagram by Instrumentation Blog of a redundant DCS: two controllers joined by a sync link, dual networks, separate power feeds, redundant I/O and dual transmitters.',
    'Inside a Redundant Controller Pair', s.svg())

s = S(590, 'DCS redundant controller failure detection and bumpless switchover flowchart')
s.head('DCS Failure Detection and Bumpless Switchover', A2)
X, W = 40, 360
s.box(X, 56, W, 56, ['1. Primary runs the logic and', 'drives outputs every scan'], L, A2, size=17)
s.ar(220, 112, 220, 126)
s.box(X, 128, W, 56, ['2. State copied over sync link:', 'timers, counters, values'], L, A2, size=17)
s.ar(220, 184, 220, 196)
s.dia(220, 240, 300, 84, ['Heartbeat and', 'self checks OK?'], '#fff7e6', A2, 17)
s.pl([(70, 240), (22, 240), (22, 84), (38, 84)], GREY, 2); lab(s, 30, 228, 'Yes', GREEN, 'start', 17, 'bold')
s.ar(220, 282, 220, 306); lab(s, 232, 300, 'No', RED, 'start', 17, 'bold')
s.box(X, 308, W, 56, ['3. Missed heartbeats: fault', 'declared, switchover starts'], L, A2, size=17)
s.ar(220, 364, 220, 378)
s.box(X, 380, W, 56, ['4. Standby continues from the', 'same state, often under 20 ms'], L, A2, size=17)
s.ar(220, 436, 220, 450)
s.box(X, 452, W, 50, ['5. No step in outputs: bumpless'], A, A2, '#ffffff', 17)
s.ar(220, 502, 220, 516)
s.box(X, 518, W, 56, ['6. Alarm, repair the failed unit', 'and resynchronise the pair'], L, A2, size=17)
s.box(440, 128, 340, 74, ['Trigger too aggressive', 'nuisance switchovers'], '#fff1f2', RED, size=17)
s.box(440, 222, 340, 74, ['Trigger too slow', 'defeats the redundancy'], '#fff1f2', RED, size=17)
s.box(440, 316, 340, 74, ['Cold restart', 'no memory of the process'], '#ffffff', GREY, size=17)
s.box(440, 410, 340, 74, ['Matched firmware', 'on both controllers'], '#ecfdf5', GREEN, size=17)
fig(slug, 'dcs-controller-redundancy-switchover-flowchart',
    'Redundant DCS controller switchover flowchart from heartbeat loss to bumpless takeover',
    'Diagram by Instrumentation Blog of how a redundant controller pair syncs state each scan, detects missed heartbeats and hands over to the standby without a bump.',
    'How the System Actually Detects a Failure', s.svg())

s = S(540, 'DCS controller redundancy availability example with MTBF 50000 hours and MTTR 4 hours')
s.head('DCS Controller Redundancy: Availability Example', A2)
card(s, 25, 60, 365, ['A = 50,000 ÷ (50,000 + 4)', '*A ≈ 0.99992'], A2, L, 18, 32, 'Step 1: single availability')
card(s, 410, 60, 365, ['(1 minus A) × 525,600 min', '*≈ 42.04 min per year'], A2, L, 18, 32, 'Step 2: single downtime')
card(s, 25, 184, 365, ['(1 minus A)² ≈ (0.00008)²', '*≈ 0.0000000064'], A2, L, 18, 32, 'Step 3: pair unavailability')
card(s, 410, 184, 365, ['0.0000000064 × 525,600 min', '*≈ 0.00336 min per year'], A2, L, 18, 32, 'Step 4: pair downtime')
rect(s, 25, 318, 365, 130, '#fff1f2', RED, 2.5, 12)
lab(s, 207, 366, 'About 42 min/yr', RED, 'middle', 26, 'bold'); lab(s, 207, 404, 'Single controller', INK, 'middle', 18)
rect(s, 410, 318, 365, 130, '#ecfdf5', GREEN, 2.5, 12)
lab(s, 592, 366, 'About 0.003 min/yr', GREEN, 'middle', 26, 'bold'); lab(s, 592, 404, 'Redundant pair', INK, 'middle', 18)
lab(s, 400, 490, 'Given MTBF 50,000 h and MTTR 4 h; A = MTBF ÷ (MTBF + MTTR)', A2, 'middle', 18, 'bold')
fig(slug, 'dcs-controller-redundancy-availability-example-infographic',
    'Redundant controller availability example: 42 min per year single vs 0.003 min pair',
    'Diagram by Instrumentation Blog of the availability example: MTBF 50,000 h and MTTR 4 h give 42.04 minutes downtime a year alone and 0.00336 minutes as a redundant pair.',
    'Let Us Take an Example', s.svg())

# ================= 7. First out alarm =================
slug = 'first-out-alarm-plc-logic'
A, A2, L = '#b45309', '#78350f', '#fffbeb'

s = S(560, 'First out alarm PLC ladder logic with seal in latches and a common block bit')
s.head('First Out Alarm PLC Ladder Logic', A2)
LX, RX = 40, 760
s.ln(LX, 60, LX, 510, INK, 4); s.ln(RX, 60, RX, 510, INK, 4)
for i, (y, trip) in enumerate([(90, 'Low pressure'), (180, 'Low flow'), (270, 'High temp')]):
    n = i + 1
    s.ln(LX, y, 121, y); contact(s, 130, y, False, A); lab(s, 130, y - 24, trip, A, 'middle', 17, 'bold')
    s.ln(139, y, 261, y); contact(s, 270, y, True); lab(s, 270, y - 24, 'FO ANY', INK, 'middle', 17, 'bold')
    s.ln(279, y, 421, y); contact(s, 430, y, True); lab(s, 430, y - 24, 'Reset', INK, 'middle', 17, 'bold')
    s.ln(439, y, 620, y); circ(s, 640, y, 20, L, A2, 2.5); s.ln(660, y, RX, y)
    lab(s, 640, y - 28, f'FO {n}', A2, 'middle', 17, 'bold')
    s.pl([(80, y), (80, y + 42), (191, y + 42)], INK, 2.5, False); contact(s, 200, y + 42); s.pl([(209, y + 42), (330, y + 42), (330, y)], INK, 2.5, False)
    dot(s, 80, y); dot(s, 330, y)
    lab(s, 200, y + 20, f'FO {n}', INK, 'middle', 17, 'bold')
for j, y in enumerate([375, 431, 487]):
    contact(s, 200, y); lab(s, 200, y - 20, f'FO {j + 1}', A2, 'middle', 17, 'bold')
    s.ln(120, y, 191, y); s.ln(209, y, 280, y)
s.ln(LX, 375, 120, 375); s.ln(120, 375, 120, 487); s.ln(280, 375, 280, 487)
dot(s, 120, 375); dot(s, 280, 375)
s.ln(280, 375, 618, 375); circ(s, 640, 375, 20, '#ffffff', A2, 2.5); s.ln(660, 375, RX, 375)
lab(s, 640, 347, 'FO ANY', A2, 'middle', 17, 'bold')
s.box(340, 420, 400, 80, ['Any latched FO bit sets FO ANY,', 'which opens the FO ANY contact', 'in every other rung'], L, A2, size=17, bold_first=False)
lab(s, 400, 540, 'The first cause seals in; later trips show only as subsequent alarms', A2, 'middle', 17, 'bold')
fig(slug, 'first-out-alarm-plc-ladder-logic-latch-diagram',
    'First out alarm ladder logic with a seal in latch per trip and FO ANY block',
    'Diagram by Instrumentation Blog of first out ladder logic: each trip seals in its own bit only while FO ANY is off, and an OR of all bits blocks later causes.',
    'How the PLC Logic Works', s.svg())

s = S(600, 'First out alarm logic flowchart from trip input to latch, display, log and reset')
s.head('First Out Alarm Logic: 5 Step Flowchart', A2)
X, W = 40, 340
s.box(X, 56, W, 50, ['1. A trip input becomes active'], L, A2, size=17)
s.ar(210, 106, 210, 124)
s.dia(210, 170, 300, 88, ['Any first out', 'bit already set?'], '#fff7e6', A2, 17)
s.ar(360, 170, 448, 170); lab(s, 404, 160, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(450, 140, 330, 60, ['Show it as a subsequent', 'alarm, normal display'], '#ffffff', A, size=17)
s.ar(210, 214, 210, 238); lab(s, 222, 232, 'No', RED, 'start', 17, 'bold')
s.box(X, 240, W, 56, ["2. Seal in this cause's first", 'out bit, block all others'], L, A2, size=17)
s.ar(210, 296, 210, 316)
s.box(X, 318, W, 56, ['3. Show it in a distinct colour', 'or flash on the HMI'], L, A2, size=17)
s.ar(210, 374, 210, 394)
s.box(X, 396, W, 56, ['4. Time stamp and log it in', 'the event history'], L, A2, size=17)
s.ar(210, 452, 210, 470)
s.dia(210, 512, 300, 84, ['All trip inputs', 'healthy again?'], '#fff7e6', A2, 17)
s.ar(360, 512, 448, 512); lab(s, 404, 502, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(450, 482, 330, 60, ['5. Operator reset clears', 'the latches'], A, A2, '#ffffff', 17)
lab(s, 210, 580, 'No: keep the first out latched', RED, 'middle', 17, 'bold')
s.box(450, 270, 330, 110, ['Commissioning test', 'Force two inputs in quick', 'succession and confirm only', 'the first one latches'], '#ecfdf5', GREEN, size=17)
fig(slug, 'first-out-alarm-logic-steps-flowchart',
    'First out alarm logic flowchart: latch the first trip, block others, display, log and reset',
    'Diagram by Instrumentation Blog of the 5 first out steps: latch the first active trip, block the rest, show it distinctly, log it with a time stamp and reset.',
    '5 Proven First Out Alarm Steps', s.svg())

s = S(480, 'First out alarm scan time resolution with 20 ms scan and two trips 5 ms apart')
s.head('First Out Alarm Scan Time Resolution', A2)
T0, PX = 60, 11.333
for k in range(3):
    rect(s, T0 + k * 20 * PX, 120, 20 * PX, 56, L if k % 2 == 0 else '#fde68a', A2, 1.5)
    lab(s, T0 + (k + 0.5) * 20 * PX, 154, f'Scan {k + 1}', A2, 'middle', 17, 'bold')
for k in range(4):
    x = T0 + k * 20 * PX; s.ln(x, 176, x, 186, INK, 2); lab(s, x, 206, f'{k * 20} ms', INK)
xa, xb = T0 + 25 * PX, T0 + 30 * PX
s.ar(xa, 90, xa, 118, RED, 2.5); s.ar(xb, 90, xb, 118, RED, 2.5)
lab(s, xa - 6, 84, 'Trip A at 25 ms', RED, 'end', 17, 'bold'); lab(s, xb + 6, 84, 'Trip B at 30 ms', RED, 'start', 17, 'bold')
xr = T0 + 40 * PX
dot(s, xr, 176, A2, 7)
lab(s, 400, 240, 'Both inputs are read at the 40 ms scan start: order lost', A2, 'middle', 17, 'bold')
card(s, 25, 268, 365, ['Scan time 20 ms', 'Gap between trips 5 ms', '*1 minus 5 ÷ 20 = 75 %'], A2, L, 18, 32, 'Chance of same scan')
card(s, 410, 268, 365, ['Fast periodic task', 'SOE inputs with 1 ms stamps', '*Report as joint first out'], A2, '#ffffff', 18, 32, 'Fix the uncertainty')
lab(s, 400, 452, 'A gap shorter than one scan cannot be ordered by the program', A2, 'middle', 17, 'bold')
fig(slug, 'first-out-alarm-scan-time-resolution-infographic',
    'First out alarm scan time chart: two trips 5 ms apart in a 20 ms scan',
    'Diagram by Instrumentation Blog of two trips 5 ms apart read in the same 20 ms PLC scan, a 75 percent chance of losing the order, and the SOE fix.',
    'Scan Time and Resolution', s.svg())

# ================= 8. Motor starting voltage dip =================
slug = 'motor-starting-voltage-dip-calculation'
A, A2, L = '#0f766e', '#134e4a', '#f0fdfa'

s = S(500, 'Motor starting voltage dip single line diagram with 1000 kVA transformer and 150 kW DOL motor')
s.head('Motor Starting Voltage Dip on the Transformer Bus', A2)
s.box(30, 225, 90, 50, ['Grid'], L, A2, size=17)
s.ln(120, 250, 166, 250, INK, 3)
circ(s, 190, 250, 24, '#ffffff', A2, 2.5); circ(s, 222, 250, 24, '#ffffff', A2, 2.5)
s.ln(246, 250, 340, 250, INK, 3)
lab(s, 206, 212, '1000 kVA, Z 6 %', A2, 'middle', 17, 'bold'); lab(s, 206, 300, 'kVA sc 16,667', A2, 'middle', 17)
s.ln(340, 110, 340, 400, INK, 7); lab(s, 340, 98, 'LV bus', INK, 'middle', 17, 'bold')
lab(s, 352, 236, 'Bus dips to 93.8 %', RED, 'start', 17, 'bold')
s.ln(340, 150, 420, 150, INK, 3); s.box(420, 130, 80, 40, ['DOL'], L, A2, size=17); s.ln(500, 150, 590, 150, INK, 3)
circ(s, 620, 150, 30, L, A2, 3); lab(s, 620, 157, 'M', A2, 'middle', 20, 'bold')
lab(s, 662, 156, '150 kW', A2, 'start', 17, 'bold')
lab(s, 460, 116, '6 × FLC, low PF', RED, 'middle', 17, 'bold')
lab(s, 620, 204, 'Starts at 1098 kVA', A2, 'middle', 17, 'bold')
s.ln(340, 300, 540, 300, INK, 3); s.box(540, 275, 230, 50, ['Contactors and relays'], '#ffffff', A2, size=17)
lab(s, 440, 288, 'Pick up needs 85 %', GREY, 'middle', 17)
s.ln(340, 380, 540, 380, INK, 3); s.box(540, 355, 230, 50, ['Lights and drives'], '#ffffff', A2, size=17)
lab(s, 440, 368, 'Dim or trip', GREY, 'middle', 17)
s.box(25, 428, 750, 52, ['Dip = 1098 ÷ (1098 + 16,667) × 100 ≈ 6.2 %, bus at 93.8 %'], A, A2, '#ffffff', 18)
fig(slug, 'motor-starting-voltage-dip-single-line-diagram',
    'Motor starting voltage dip single line diagram with transformer, bus, DOL motor and loads',
    'Diagram by Instrumentation Blog of a 1000 kVA, 6 percent transformer feeding a 150 kW DOL motor that starts at 1098 kVA and pulls the bus down 6.2 percent.',
    'Why a Voltage Dip Happens at Start', s.svg())

s = S(580, 'Motor starting voltage dip calculation steps flowchart with worked example numbers')
s.head('Motor Starting Voltage Dip: 5 Step Calculation', A2)
X, W = 40, 360
for i, st in enumerate([['1. Rated kVA = kW ÷ (η × PF)', '150 ÷ 0.82 = 183 kVA'],
                        ['2. Starting kVA = rated × LRC', '6 × 183 = 1098 kVA'],
                        ['3. kVA sc = kVA ÷ Z per unit', '1000 ÷ 0.06 = 16,667 kVA'],
                        ['4. Dip = start ÷ (start + sc)', '1098 ÷ 17,765 × 100 = 6.2 %']]):
    y = 56 + i * 72
    s.box(X, y, W, 56, st, L, A2, size=17)
    s.ar(220, y + 56, 220, y + 70)
s.dia(220, 386, 300, 84, ['Dip within', 'the limit?'], '#fff7e6', A2, 17)
s.ar(370, 386, 448, 386); lab(s, 409, 376, 'No', RED, 'middle', 17, 'bold')
s.box(450, 356, 330, 60, ['Star delta, soft starter, VFD', 'or a stronger bus'], '#ffffff', A, size=17)
s.ar(220, 428, 220, 454); lab(s, 232, 446, 'Yes', GREEN, 'start', 17, 'bold')
s.box(X, 456, W, 56, ['5. Add cable drop, keep motor', 'terminals near 80 %'], A, A2, '#ffffff', 17)
card(s, 450, 56, 330, ['Transformer 1000 kVA, Z 6 %', 'Motor 150 kW, η × PF 0.82', 'Locked rotor 6 × FLC'], A2, '#ffffff', 18, 32, 'Given')
lab(s, 400, 556, 'Occasional starts: 10 to 15 % dip; frequent starts: 3 to 5 %', A2, 'middle', 17, 'bold')
fig(slug, 'motor-starting-voltage-dip-calculation-steps-flowchart',
    'Motor starting voltage dip calculation flowchart: rated kVA, starting kVA, source kVA and dip',
    'Diagram by Instrumentation Blog of the 5 steps: 183 kVA rated, 1098 kVA starting, 16,667 kVA short circuit and a 6.2 percent dip checked against the limits.',
    '5 Easy Steps to Calculate the Dip', s.svg())

s = S(560, 'Motor starting voltage dip limits scale with 85 percent pick up, 80 percent terminals and contactor dropout')
s.head('Motor Starting Voltage Dip Limits', A2)
def vy(v): return 80 + (100 - v) * 8
for top, bot, c in [(100, 85, '#bbf7d0'), (85, 80, '#fef08a'), (80, 70, '#fed7aa'), (70, 60, '#fecaca'), (60, 50, '#e5e7eb')]:
    rect(s, 120, vy(top), 60, vy(bot) - vy(top), c, c, 0)
rect(s, 120, 80, 60, 400, 'none', INK, 2.5)
for v, t, c in [(100, '100 %: rated voltage', INK), (93.8, '93.8 %: example bus at start', A2), (85, '85 %: AC control devices pick up', INK),
                (80, '80 %: motor terminals at start', INK), (65, '60 to 70 %: contactors drop out', RED), (50, '50 %', GREY)]:
    y = vy(v)
    s.ln(180, y, 196, y, c, 2.5)
    lab(s, 202, y + 6, t, c, 'start', 17, 'bold')
s.ln(108, vy(93.8), 182, vy(93.8), A2, 3, '6 4')
card(s, 530, 70, 250, ['Star delta: 1/3 current', 'Autotransformer: taps', 'Soft starter: ramp', '*VFD: lowest dip'], A2, L, 18, 32, 'Reduce the dip')
card(s, 530, 270, 250, ['Larger transformer', 'Lower Z percent', 'Dedicated feeder', 'Stagger starts'], A2, '#ffffff', 18, 32, 'Strengthen the bus')
lab(s, 400, 530, 'The worked example dips 6.2 %, inside the 10 to 15 % limit', A2, 'middle', 18, 'bold')
fig(slug, 'motor-starting-voltage-dip-limits-infographic',
    'Voltage dip limits chart with 85 percent pick up and 80 percent at motor terminals',
    'Diagram by Instrumentation Blog of voltage limits during motor starting, from the 93.8 percent example bus to 85 percent pick up, 80 percent terminals and contactor dropout.',
    'Acceptable Dip Limits', s.svg())

# ================= 9. PLC troubleshooting =================
slug = 'plc-troubleshooting-steps'
A, A2, L = '#a21caf', '#701a75', '#fdf4ff'

s = S(540, 'PLC troubleshooting input fault finding from field sensor to terminal, card LED and program bit')
s.head('PLC Input Troubleshooting With a Multimeter', A2)
for x, w, ln in [(30, 160, ['Field sensor', 'operates']), (220, 160, ['Input terminal', '24 V DC']), (410, 170, ['Card and LED', 'input channel']), (610, 160, ['Program bit', 'online status'])]:
    s.box(x, 80, w, 70, ln, L, A2, size=17)
for x1, x2 in [(190, 218), (380, 408), (580, 608)]: s.ar(x1, 115, x2, 115, A2, 2.5)
circ(s, 300, 206, 26, '#ffffff', INK, 2.5); lab(s, 300, 213, 'V', INK, 'middle', 20, 'bold')
s.ln(288, 182, 284, 150, RED, 2.5); s.ln(312, 182, 316, 150, '#111827', 2.5)
lab(s, 400, 262, 'Measure the voltage at the input terminal', A2, 'middle', 17, 'bold')
table(s, 25, 282, [(260, 'What you see'), (490, 'What it means')],
      [['Device on, LED off', '0 V at terminal: open cable, fuse or device'],
       ['Voltage present, LED off', 'Suspect the channel, move to a spare'],
       ['LED on, bit off', 'Check configuration, address, rack comms'],
       ['Bit on, logic wrong', 'Input is fine, follow the rung online']], A, A2, L, 46, 17)
fig(slug, 'plc-troubleshooting-input-multimeter-diagram',
    'PLC troubleshooting diagram for a dead input: sensor, terminal voltage, card LED and bit',
    'Diagram by Instrumentation Blog of input fault finding: compare the field sensor, the 24 V DC terminal voltage, the card LED and the program bit to split the fault.',
    'PLC Input and Output Troubleshooting With a Multimeter', s.svg())

s = S(590, 'PLC troubleshooting steps seven step method flowchart with LED and network decision')
s.head('PLC Troubleshooting Steps: 7 Step Flowchart', A2)
X, W = 30, 340
s.box(X, 56, W, 50, ['1. Talk to the operator: what', 'changed, which alarm came first'], L, A2, size=17)
s.ar(200, 106, 200, 120)
s.box(X, 122, W, 50, ['2. Read every LED on the PSU,', 'CPU and I/O modules'], L, A2, size=17)
s.ar(200, 172, 200, 190)
s.dia(200, 234, 300, 84, ['SF and BF', 'both lit?'], '#fff7e6', A2, 17)
s.pl([(350, 234), (605, 234), (605, 328)], INK, 2.5); lab(s, 380, 224, 'Yes', GREEN, 'start', 17, 'bold')
s.ar(200, 276, 200, 300); lab(s, 212, 294, 'No', RED, 'start', 17, 'bold')
s.box(X, 302, W, 56, ['3. Measure 24 V DC under load', 'at CPU and I/O terminals'], L, A2, size=17)
s.ar(200, 358, 200, 372)
s.box(X, 374, W, 56, ['4. Go online, record the fault', 'code and time stamp'], L, A2, size=17)
s.ar(200, 430, 200, 444)
s.box(X, 446, W, 56, ['5. Split the I/O fault: device,', 'module LED, program bit'], L, A2, size=17)
s.pl([(370, 474), (400, 474), (400, 358), (428, 358)], INK, 2.5)
s.box(430, 330, 350, 56, ['6. Check the network: link', 'LEDs, cables, node addresses'], L, A2, size=17)
s.ar(605, 386, 605, 444)
s.box(430, 446, 350, 56, ['7. Fix, clear the fault, run', 'under supervision and log it'], A, A2, '#ffffff', 17)
card(s, 430, 56, 350, ['SF alone: read diagnostic buffer', 'BF: PROFIBUS or PROFINET', 'FRCE lit: forces are active'], A2, '#ffffff', 18, 32, 'LED clues')
lab(s, 400, 556, 'Steps 3 and 5 find most faults: power and field wiring', A2, 'middle', 18, 'bold')
fig(slug, 'plc-troubleshooting-steps-7-step-method-flowchart',
    'PLC troubleshooting steps flowchart: operator, LEDs, 24 V power, fault code, I/O, network',
    'Diagram by Instrumentation Blog of the seven step method: talk to the operator, read the LEDs, measure 24 V DC, record the code, split the I/O fault and check the network.',
    'PLC Troubleshooting Steps: A Seven Step Method', s.svg())

s = S(530, 'PLC scan time and watchdog solved example with 12 ms scan, 3 ms filter and 20 ms pulse')
s.head('PLC Scan Time, Pulse and Watchdog Solved Example', A2)
X0, K = 210, 17.5
for j, (lbl, ms, val, c) in enumerate([('Minimum pulse', 15, '15.0 ms = 12 + 3', A2), ('Sensor pulse', 20, '20 ms: caught', GREEN), ('Conveyor pulse', 8, '8 ms: lost', RED)]):
    y = 70 + j * 52
    lab(s, 30, y + 24, lbl, INK, 'start', 17, 'bold')
    rect(s, X0, y, ms * K, 34, c, c, 0)
    lab(s, X0 + ms * K + 10, y + 24, val, c, 'start', 17, 'bold')
s.ln(X0 + 15 * K, 60, X0 + 15 * K, 236, A2, 2, '6 4')
s.ln(X0, 236, X0 + 30 * K, 236, INK, 2.5)
for v in (0, 10, 20, 30):
    x = X0 + v * K; s.ln(x, 236, x, 244, INK, 2); lab(s, x, 264, f'{v} ms', INK)
card(s, 25, 288, 365, ['Scan 12 ms, input filter 3 ms', 'Min pulse = 12 + 3 = 15.0 ms', 'Worst = 2 × 12 + 3 = 27.0 ms', '*Watchdog load 12 ÷ 150 = 8 %'], A2, L, 18, 32, 'Solved example')
card(s, 410, 288, 365, ['Conveyor pulse 8 ms', 'Margin 8 minus 15', '= minus 7 ms, counts lost', '*Use a high speed counter'], A2, '#fff1f2', 18, 32, 'Second example')
lab(s, 400, 500, 'Minimum reliable pulse = scan time + input filter', A2, 'middle', 18, 'bold')
fig(slug, 'plc-troubleshooting-scan-time-watchdog-infographic',
    'PLC scan time chart: 15 ms minimum pulse, 20 ms pulse caught, 8 ms pulse missed',
    'Diagram by Instrumentation Blog of the scan time example: 12 ms scan plus 3 ms filter needs a 15 ms pulse, so a 20 ms pulse is caught and an 8 ms pulse is lost.',
    'Scan Time and Watchdog Calculation With Solved Example', s.svg())

# ================= 10. AI in PLC SCADA and DCS =================
slug = 'ai-in-plc-scada-and-dcs'
A, A2, L = '#475569', '#1e293b', '#f1f5f9'

s = S(500, 'Motor not starting on start command PLC check sequence from button to motor with safety circuit')
s.head('PLC Motor Not Starting: Check Sequence', A2)
for x, ln in [(30, ['Start button', 'Meter the signal']), (290, ['PLC input', 'Input LED status']), (550, ['Ladder logic', 'Correct input used'])]:
    s.box(x, 70, 220, 76, ln, L, A2, size=17)
s.ar(250, 108, 288, 108); s.ar(510, 108, 548, 108)
s.ar(660, 146, 660, 298)
rect(s, 30, 190, 480, 66, '#fff1f2', RED, 2.5, 10, '8 5')
lab(s, 270, 216, 'Safety circuit in series', RED, 'middle', 17, 'bold')
lab(s, 270, 242, 'Stop, E stop, overload, interlocks', INK, 'middle', 17)
s.ar(400, 256, 400, 298, RED, 2.5)
for x, ln, f, tc in [(550, ['Output coil', 'Check the address'], L, A2), (290, ['Contactor', 'Test the starter coil'], L, A2), (30, ['Motor', 'Runs on command'], A, '#ffffff')]:
    s.box(x, 300, 220, 76, ln, f, A2, tc, 17)
s.ar(548, 338, 512, 338); s.ar(288, 338, 252, 338)
s.box(25, 410, 750, 66, ['In many plants the safety circuit is the real reason', 'a motor fails to start'], '#ffffff', A2, size=17, bold_first=False)
fig(slug, 'plc-scada-and-dcs-motor-not-starting-check-diagram',
    'Motor not starting PLC check diagram: start button, input, logic, output, contactor, motor',
    'Diagram by Instrumentation Blog of the check sequence AI gave for a motor not starting: start signal, input LED, ladder logic, output coil, contactor and safety circuit.',
    'PLC Scenario 2: Motor Not Starting on Start Command', s.svg())

s = S(560, 'PLC I/O module not responding troubleshooting flowchart from power to sensor signal')
s.head('PLC I/O Module Not Responding: Check Order', A2)
X, W = 30, 360
items = [['1. Power: PLC and I/O supply,', 'fuses, breakers, grounding'], ['2. Wiring: loose terminals,', 'damaged cables, wrong terminal'],
         ['3. Module LEDs: power,', 'communication and I/O signal'], ['4. Configuration matches the', 'hardware, inputs mapped right'],
         ['5. Sensor signal: meter, 4 to 20', 'mA or 0 to 10 V range']]
for i, it in enumerate(items):
    y = 60 + i * 80
    s.box(X, y, W, 58, it, L, A2, size=17)
    if i < 4: s.ar(210, y + 58, 210, y + 78)
    s.ln(390, y + 29, 420, y + 29, GREY, 2)
s.ln(420, 89, 420, 409, GREY, 2)
s.ar(420, 250, 468, 250, GREY, 2)
lab(s, 625, 196, 'Stop at the first real fault', A2, 'middle', 17, 'bold')
s.box(470, 210, 310, 80, ['Fault found', 'fix, retest and record'], A, A2, '#ffffff', 17)
s.box(25, 476, 750, 56, ['No hardware fault: check logic that disables or overwrites I/O'], '#ffffff', A, size=17, bold_first=False)
fig(slug, 'plc-scada-and-dcs-io-module-not-responding-flowchart',
    'PLC I/O module not responding flowchart: power, wiring, LEDs, configuration and signal',
    'Diagram by Instrumentation Blog of the check order for an I/O module that does not respond: power and grounding, wiring, module LEDs, configuration and sensor signal.',
    'PLC Scenario 1: I/O Module Not Responding', s.svg())

s = S(480, 'AI in PLC SCADA and DCS engineering strengths, limits and real role')
s.head('AI in PLC SCADA and DCS: Strengths and Limits', A2)
card(s, 25, 60, 365, ['Power, fuse and wiring checks', 'Module LEDs and I/O config', 'Basic start stop ladder logic', 'PLC to HMI and Modbus basics', 'PID and alarm concepts'], '#14532d', '#f0fdf4', 18, 32, 'Where AI performs well')
card(s, 410, 60, 365, ['Generic DCS answers', 'No platform specific workflow', 'No real function block diagrams', 'Vague tool references', 'No commissioning responsibility'], '#7f1d1d', '#fff1f2', 18, 32, 'Where AI falls short')
lab(s, 400, 300, 'The real role of AI', A2, 'middle', 19, 'bold')
for i, t in enumerate(['Learning assistant', 'Troubleshooting guide', 'Productivity booster']):
    s.box(25 + i * 255, 316, 240, 70, [t], A if i == 1 else L, A2, '#ffffff' if i == 1 else A2, 18)
lab(s, 400, 440, 'Engineers plus AI, not AI alone: DCS work still needs engineers', A2, 'middle', 18, 'bold')
fig(slug, 'plc-scada-and-dcs-ai-strengths-limits-infographic',
    'AI in PLC SCADA and DCS engineering infographic of strengths, limits and its real role',
    'Diagram by Instrumentation Blog comparing where AI helped in PLC tests, such as wiring checks and ladder logic, with its generic DCS answers and its role as an assistant.',
    'The Real Role of AI in Automation Engineering', s.svg())

main()
