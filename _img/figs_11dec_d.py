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

def earth(s, x, y, c=INK):
    s.ln(x - 16, y, x + 16, y, c, 2.5); s.ln(x - 10, y + 6, x + 10, y + 6, c, 2.5); s.ln(x - 4, y + 12, x + 4, y + 12, c, 2.5)
def dar(s, x1, y1, x2, y2, c=INK, w=2):
    s.raw(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" marker-start="url(#ah)" marker-end="url(#ah)"/>')

# ================= 1. Control valve sizing =================
slug = 'control-valve-sizing-basic-requirements'
A, A2, L = '#0d9488', '#134e4a', '#f0fdfa'

s = S(540, 'Control valve sizing with a 4 inch line, 3 inch valve and 10 psi of a 30 psi system pressure drop')
s.head('Control Valve Sizing: Line Size and Pressure Drop', A2)
circ(s, 70, 230, 28, L, A2)
poly(s, [(58, 214), (58, 246), (86, 230)], A2, A2, 1)
lab(s, 70, 285, 'Pump', A2, 'middle', 17, 'bold')
def pipe(x1, x2, half):
    s.ln(x1, 230 - half, x2, 230 - half, A2, 2.5); s.ln(x1, 230 + half, x2, 230 + half, A2, 2.5)
pipe(98, 240, 15)
poly(s, [(240, 215), (270, 222), (270, 238), (240, 245)], '#ffffff', A2, 2.5)
pipe(270, 300, 8)
poly(s, [(300, 205), (300, 255), (340, 230)], L, A2, 2.5)
poly(s, [(380, 205), (380, 255), (340, 230)], L, A2, 2.5)
pipe(380, 410, 8)
poly(s, [(410, 222), (440, 215), (440, 245), (410, 238)], '#ffffff', A2, 2.5)
pipe(440, 680, 15)
s.ar(680, 230, 730, 230, A2)
lab(s, 735, 270, 'To process', A2, 'end', 17, 'bold')
s.ln(340, 230, 340, 150, A2, 3)
s.raw(f'<path d="M290 150 Q340 88 390 150 Z" fill="{L}" stroke="{A2}" stroke-width="2.5"/>')
lab(s, 280, 120, 'Actuator', A2, 'end', 17, 'bold')
s.box(430, 104, 130, 44, ['Positioner'], '#ffffff', A, A2, 17)
s.ln(380, 126, 430, 126, A, 2.5)
lab(s, 170, 200, '4 inch line', A2, 'middle', 17, 'bold')
lab(s, 560, 200, '4 inch line', A2, 'middle', 17, 'bold')
lab(s, 340, 286, '3 inch valve', A, 'middle', 18, 'bold')
lab(s, 340, 312, 'Valve drop 10 psi', A2, 'middle', 17)
lab(s, 400, 352, 'Total system pressure drop: 30 psi', A2, 'middle', 18, 'bold')
rect(s, 100, 365, 200, 50, A, A2, 2)
rect(s, 300, 365, 400, 50, L, A2, 2)
lab(s, 200, 396, 'Valve 10 psi', '#ffffff', 'middle', 17, 'bold')
lab(s, 500, 396, 'Pipe, fittings, equipment 20 psi', A2, 'middle', 17)
s.box(30, 440, 360, 76, ['Valve near 1/3 of drop', '10 psi of 30 psi'], L, A2, A2, 18)
s.box(410, 440, 360, 76, ['Valve at least half line', '3 inch is above 2 inch'], L, A2, A2, 18)
fig(slug, 'control-valve-sizing-pressure-drop-line-size-diagram',
    'Control valve sizing diagram showing 4 inch line, 3 inch valve and one third pressure drop',
    'Diagram by Instrumentation Blog of the walkthrough example: a 3 inch valve in a 4 inch line takes 10 psi of the 30 psi total system pressure drop.',
    'Pressure Drop and Pipe Sizing Rules', s.svg())

s = S(620, 'Control valve sizing walkthrough flowchart from basic requirements to opening and rangeability check')
s.head('Control Valve Sizing Walkthrough Flowchart', A2)
s.box(40, 60, 330, 64, ['Check the 7 basic', 'functional requirements'], L, A2, A2, 17)
s.ar(205, 124, 205, 142, A2)
s.dia(205, 192, 300, 96, ['Flow regulating', 'type?'], '#ffffff', A2, 17)
s.ar(205, 240, 205, 268, A2); lab(s, 215, 260, 'No', RED, 'start', 17, 'bold')
s.box(40, 270, 330, 56, ['On off: match line size'], '#ffffff', A2, A2, 17)
s.ar(355, 192, 430, 192, A2); lab(s, 392, 182, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(430, 164, 340, 56, ['Line 4 inch, system drop 30 psi'], L, A2, A2, 17, False)
s.ar(600, 220, 600, 250, A2)
s.box(430, 252, 340, 56, ['Valve drop 10 psi, near 1/3'], L, A2, A2, 17, False)
s.ar(600, 308, 600, 338, A2)
s.box(430, 340, 340, 56, ['Pick 3 inch, above half line'], L, A2, A2, 17, False)
s.ar(600, 396, 600, 422, A2)
s.dia(600, 474, 320, 100, ['Normal opening in', '60 to 70 percent?'], '#ffffff', A2, 17)
s.ar(440, 474, 370, 474, A2); lab(s, 405, 464, 'No', RED, 'middle', 17, 'bold')
s.box(40, 444, 330, 60, ['Resize the valve', 'and recalculate'], '#fff1f2', RED, A2, 17)
s.pl([(205, 444), (205, 368), (428, 368)], RED)
s.ar(600, 524, 600, 546, A2); lab(s, 612, 540, 'Yes: 65%', GREEN, 'start', 17, 'bold')
s.box(430, 548, 340, 60, ['Check rangeability at', 'lowest flow, then done'], A, A2, '#ffffff', 17)
fig(slug, 'control-valve-sizing-walkthrough-flowchart',
    'Control valve sizing flowchart from basic requirements to valve size and opening check',
    'Diagram by Instrumentation Blog of the quick sizing walkthrough: 4 inch line, 10 psi valve drop of 30 psi, a 3 inch valve and 65 percent normal opening.',
    'A Quick Sizing Walkthrough', s.svg())

s = S(500, 'Control valve opening position guidelines: 10 percent at minimum flow, 60 to 70 percent normal, 90 percent at maximum flow')
s.head('Control Valve Opening Position Guidelines', A2)
X = lambda p: 60 + p * 6.8
rect(s, X(0), 150, 680, 50, '#ffffff', A2, 2.5, 6)
rect(s, X(60), 150, X(70) - X(60), 50, '#bbf7d0', GREEN, 2)
for p, c in ((10, A), (90, A)):
    s.ln(X(p), 150, X(p), 200, c, 4)
lab(s, X(10), 104, 'Minimum flow 10%', A2, 'middle', 17, 'bold'); s.ar(X(10), 112, X(10), 146, A2)
lab(s, X(65), 104, 'Normal 60 to 70%', GREEN, 'middle', 17, 'bold'); s.ar(X(65), 112, X(65), 146, GREEN)
lab(s, X(90), 72, 'Max flow 90%', A2, 'middle', 17, 'bold'); s.ar(X(90), 80, X(90), 146, A2)
for p in (0, 25, 50, 75, 100):
    s.ln(X(p), 200, X(p), 210, INK, 2); lab(s, X(p), 232, f'{p}%', INK, 'middle', 17)
lab(s, 400, 262, 'Valve travel (percent open)', INK, 'middle', 17)
s.box(40, 290, 340, 104, ['Normal at 95% open', 'Undersized: no room', 'for more demand'], '#fff1f2', RED, RED, 17)
s.box(420, 290, 340, 104, ['Normal at 15% open', 'Oversized: valve hunts', 'instead of settling'], '#fff7ed', '#c2410c', '#9a3412', 17)
s.box(100, 420, 600, 56, ['Size so normal flow sits mid travel'], A, A2, '#ffffff', 18)
fig(slug, 'control-valve-sizing-opening-position-chart',
    'Control valve opening position chart: 10 percent minimum, 60 to 70 normal, 90 maximum',
    'Diagram by Instrumentation Blog of the opening position targets for a sized valve, with the undersized 95 percent and oversized 15 percent normal positions to avoid.',
    'Opening Position Guidelines', s.svg())

# ================= 2. DP level transmitter calibration =================
slug = 'dp-level-transmitter-calibration'
A, A2, L = '#4f46e5', '#312e81', '#eef2ff'
LIQ = '#bfdbfe'

s = S(560, 'DP level transmitter calibration for a closed tank with wet leg: LRV minus 3030 mmWC and URV minus 330 mmWC')
s.head('DP Level Transmitter Wet Leg Calibration', A2)
rect(s, 170, 70, 200, 400, '#ffffff', A2, 3, 8)
rect(s, 172, 220, 196, 248, LIQ, LIQ, 0)
lab(s, 270, 100, 'Closed tank', A2, 'middle', 18, 'bold')
lab(s, 270, 124, 'vapour space', A2, 'middle', 17)
lab(s, 270, 300, 'Liquid', A2, 'middle', 18, 'bold')
lab(s, 270, 326, 'SG 0.90', A2, 'middle', 17)
s.ln(172, 140, 368, 140, A2, 1.5, '6,4')
lab(s, 270, 166, 'Full level', A2, 'middle', 17)
# HP leg
s.ln(370, 440, 420, 440, A2, 6); s.ln(420, 440, 420, 452, A2, 6)
# LP wet leg
s.ln(370, 140, 470, 140, '#2563eb', 6); s.ln(470, 140, 470, 452, '#2563eb', 6)
s.box(400, 452, 90, 40, ['DP TX'], A, A2, '#ffffff', 17)
lab(s, 405, 432, 'HP', A2, 'end', 17, 'bold')
lab(s, 484, 300, 'Wet leg', '#2563eb', 'start', 17, 'bold')
lab(s, 484, 324, 'SGL 1.0', '#2563eb', 'start', 17)
lab(s, 478, 132, 'LP', '#2563eb', 'start', 17, 'bold')
# dimensions
s.ln(140, 140, 160, 140, INK, 1.5); s.ln(140, 440, 160, 440, INK, 1.5); s.ln(140, 472, 160, 472, INK, 1.5)
dar(s, 150, 142, 150, 438)
lab(s, 135, 296, 'h = 3000 mm', INK, 'end', 17, 'bold')
lab(s, 135, 470, 'h1 = 300 mm', INK, 'end', 17, 'bold')
s.ln(150, 440, 150, 472, INK, 2)
s.ln(370, 440, 140, 440, A2, 1, '3,3')
dar(s, 540, 142, 540, 470, '#2563eb')
s.ln(530, 140, 550, 140, '#2563eb', 1.5); s.ln(490, 472, 550, 472, '#2563eb', 1.5)
lab(s, 555, 420, 'H =', '#2563eb', 'start', 17, 'bold')
lab(s, 555, 444, '3300 mm', '#2563eb', 'start', 17, 'bold')
card(s, 568, 70, 220, ['*Worked example 4', 'SG × h1 = 270', 'SGL × H = 3300', '*LRV', 'minus 3030 mmWC', '*URV', 'minus 330 mmWC', '*Span', '2700 mmWC'], A2, L, 17, 32)
fig(slug, 'dp-level-transmitter-calibration-wet-leg-diagram',
    'DP level transmitter calibration wet leg diagram for a closed tank with LRV and URV',
    'Diagram by Instrumentation Blog of worked example 4: a closed tank wet leg where the 3300 mmWC reference leg gives LRV minus 3030 and URV minus 330 mmWC.',
    'Scenarios 3 and 4: Closed Tank Level Measurement', s.svg())

s = S(600, 'Flowchart to choose the DP level transmitter formula for open tank suppression, elevation, dry leg or wet leg')
s.head('DP Level Transmitter: Which Formula to Use', A2)
s.dia(400, 110, 300, 90, ['Open or closed', 'tank?'], L, A2, 18)
s.pl([(250, 110), (200, 110), (200, 222)], A2); lab(s, 225, 100, 'Open', A2, 'middle', 17, 'bold')
s.pl([(550, 110), (592.5, 110), (592.5, 222)], A2); lab(s, 575, 100, 'Closed', A2, 'middle', 17, 'bold')
s.dia(200, 270, 200, 92, ['TX below', 'HP tap?'], '#ffffff', A2, 17)
s.dia(592.5, 270, 195, 92, ['LP impulse', 'leg dry?'], '#ffffff', A2, 17)
s.ar(100, 270, 100, 408, A2); lab(s, 88, 340, 'Yes', GREEN, 'end', 17, 'bold')
s.ar(300, 270, 300, 408, A2); lab(s, 312, 340, 'No', RED, 'start', 17, 'bold')
s.ar(495, 270, 495, 408, A2); lab(s, 483, 340, 'Yes', GREEN, 'end', 17, 'bold')
s.ar(690, 270, 690, 408, A2); lab(s, 702, 340, 'No', RED, 'start', 17, 'bold')
res = [('Suppression', 'LRV: SG × h1', 'LRV positive'), ('Elevation', 'LRV: minus SG × h2', 'LRV negative'),
       ('Dry leg', 'Use suppression', 'LRV positive'), ('Wet leg', 'Subtract SGL × H', 'LRV often negative')]
for i, r in enumerate(res):
    s.box(7.5 + i * 195, 410, 185, 100, list(r), L if i % 2 == 0 else '#ffffff', A2, A2, 17)
s.box(150, 530, 500, 50, ['Every case: Span = SG × h'], A, A2, '#ffffff', 18)
fig(slug, 'dp-level-transmitter-calibration-formula-flowchart',
    'Differential pressure level transmitter flowchart to choose suppression, elevation, dry or wet leg formula',
    'Diagram by Instrumentation Blog of how to pick the LRV formula for the four DP level installation scenarios, with the span always equal to SG times h.',
    'Formula Summary: All Four Scenarios', s.svg())

s = S(500, 'DP transmitter zero suppression range 500 to 3500 mmWC versus zero elevation range minus 300 to 2200 mmWC')
s.head('Zero Suppression vs Zero Elevation Ranges', A2)
X = lambda v: 80 + (v + 500) * 0.15
lab(s, 40, 98, 'Example 1: TX 500 mm below HP tap (suppression)', A2, 'start', 17, 'bold')
rect(s, X(500), 112, X(3500) - X(500), 44, A, A2, 2, 6)
lab(s, (X(500) + X(3500)) / 2, 140, 'Span 3000 mmWC', '#ffffff', 'middle', 17, 'bold')
lab(s, X(500), 182, '4 mA = 500', A2, 'middle', 17)
lab(s, X(3500), 182, '20 mA = 3500', A2, 'middle', 17)
lab(s, 40, 232, 'Example 3: TX 300 mm above HP tap (elevation)', '#0369a1', 'start', 17, 'bold')
rect(s, X(-300), 246, X(2200) - X(-300), 44, '#0ea5e9', '#0369a1', 2, 6)
lab(s, (X(-300) + X(2200)) / 2, 274, 'Span 2500 mmWC', '#ffffff', 'middle', 17, 'bold')
lab(s, 145, 316, '4 mA = minus 300', '#0369a1', 'middle', 17)
lab(s, X(2200), 316, '20 mA = 2200', '#0369a1', 'middle', 17)
s.ln(X(-500), 352, X(4000), 352, INK, 2)
for v in (0, 1000, 2000, 3000, 4000):
    s.ln(X(v), 346, X(v), 360, INK, 2 if v else 3)
    lab(s, X(v), 382, str(v), INK, 'middle', 17, 'bold' if v == 0 else 'normal')
lab(s, 400, 410, 'Differential pressure, mmWC', INK, 'middle', 17)
s.box(30, 428, 360, 56, ['Suppression: LRV positive'], L, A2, A2, 17)
s.box(410, 428, 360, 56, ['Elevation: LRV negative'], '#e0f2fe', '#0369a1', '#0369a1', 17)
fig(slug, 'dp-level-transmitter-calibration-zero-suppression-elevation-chart',
    'DP transmitter zero suppression vs zero elevation range chart with LRV, URV and span',
    'Diagram by Instrumentation Blog of worked examples 1 and 3: suppression shifts the range to 500 to 3500 mmWC, elevation to minus 300 to 2200 mmWC.',
    'Scenario 2: Zero Elevation | Open Tank, Transmitter Above HP Tap', s.svg())

# ================= 3. Panel heat load calculation =================
slug = 'panel-heat-load-calculation'
A, A2, L = '#ea580c', '#7c2d12', '#fff7ed'

s = S(560, 'Control panel heat flow: 600 W device losses, 314.2 W through the walls and 285.8 W removed by a filter fan')
s.head('Panel Heat Load: Where the Heat Goes', A2)
rect(s, 250, 66, 300, 394, '#ffffff', A2, 3, 6)
for (x, y, w, t) in ((268, 84, 125, 'VFD'), (407, 84, 125, 'SMPS'), (268, 150, 125, 'PLC and I/O'), (407, 150, 125, 'Transformer')):
    s.box(x, y, w, 50, [t], L, A2, A2, 17)
s.box(268, 216, 264, 50, ['Relays and MCBs'], L, A2, A2, 17)
lab(s, 400, 320, 'Device losses', A2, 'middle', 17)
lab(s, 400, 350, 'Qv = 600 W', A, 'middle', 22, 'bold')
lab(s, 400, 384, 'Ti max 40 °C', A2, 'middle', 17)
rect(s, 240, 396, 20, 48, A2, A2, 1)
s.ar(130, 420, 236, 420, BLUE, 3)
lab(s, 20, 404, 'Filter fan', BLUE, 'start', 17, 'bold')
lab(s, 20, 448, 'cool air in', BLUE, 'start', 17)
rect(s, 540, 84, 20, 48, A2, A2, 1)
s.ar(564, 108, 650, 108, RED, 3)
lab(s, 660, 100, 'Warm air', RED, 'start', 17, 'bold')
lab(s, 660, 124, 'out', RED, 'start', 17, 'bold')
for y in (250, 300, 350):
    s.raw(f'<path d="M556 {y} q10 -10 20 0 t20 0 t20 0" fill="none" stroke="{A}" stroke-width="3"/>')
    s.ar(616, y, 630, y, A, 3)
lab(s, 640, 290, 'Qs = 314.2 W', A, 'start', 18, 'bold')
lab(s, 640, 316, 'through walls', A2, 'start', 17)
lab(s, 135, 250, 'Ambient', A2, 'middle', 17, 'bold')
lab(s, 135, 276, 'Tu 30 °C', A2, 'middle', 17)
s.box(100, 480, 600, 60, ['Fan removes 600 minus 314.2 = 285.8 W'], A, A2, '#ffffff', 18)
fig(slug, 'panel-heat-load-calculation-heat-flow-diagram',
    'Control panel heat flow diagram with device losses, wall heat loss and filter fan airflow',
    'Diagram by Instrumentation Blog of a panel heat balance: 600 W of device losses, 314.2 W lost through the enclosure walls and 285.8 W left for the fan.',
    'What Is Panel Heat Load Calculation?', s.svg())

s = S(560, 'Panel heat load calculation procedure flowchart from device list to fan or cooling unit selection')
s.head('Panel Heat Load Calculation Procedure', A2)
st = [('1 List devices', 'datasheet power loss'), ('2 Add losses', 'plus 10 to 20% margin'), ('3 Find area A', 'IEC 60890 formula'),
      ('4 Set ΔT', 'Ti max, worst Tu'), ('5 Surface loss', 'Qs = A × k × ΔT'), ('6 Net heat', 'Qv minus Qs')]
xs = [25, 285, 545]
for i in range(3):
    s.box(xs[i], 60, 230, 70, list(st[i]), L, A2, A2, 17)
for i in range(3):
    s.box(xs[2 - i], 170, 230, 70, list(st[3 + i]), L, A2, A2, 17)
s.ar(255, 95, 283, 95, A2); s.ar(515, 95, 543, 95, A2)
s.ar(660, 130, 660, 168, A2)
s.ar(545, 205, 517, 205, A2); s.ar(285, 205, 257, 205, A2)
s.dia(400, 330, 340, 110, ['Ambient below set', 'point, room clean?'], '#ffffff', A2, 17)
s.pl([(140, 240), (140, 330), (228, 330)], A2)
s.pl([(570, 330), (660, 330), (660, 418)], A2); lab(s, 615, 320, 'Yes', GREEN, 'middle', 17, 'bold')
s.ar(400, 385, 400, 418, A2); lab(s, 412, 406, 'No', RED, 'start', 17, 'bold')
s.box(545, 420, 230, 80, ['Filter fan', 'V = f × net ÷ ΔT'], A, A2, '#ffffff', 17)
s.box(285, 420, 230, 80, ['Cooling unit', 'Qv plus wall gain'], '#fff1f2', RED, A2, 17)
lab(s, 400, 536, 'Example: net 285.8 W gives 88.6 m³/h of fan air', A2, 'middle', 17, 'bold')
fig(slug, 'panel-heat-load-calculation-procedure-flowchart',
    'Panel heat load calculation flowchart from device losses to fan or cooling unit choice',
    'Diagram by Instrumentation Blog of the six step procedure: list and add losses, find the IEC 60890 area, set the temperature difference, then choose a fan or cooling unit.',
    'Step by Step Procedure', s.svg())

s = S(540, 'Panel heat load calculation solved example: area 5.712 m², surface loss 314.2 W, fan airflow 88.6 m³/h')
s.head('Panel Heat Load Calculation: Solved Example', A2)
fx, fy, fw, fh, dx, dy = 60, 140, 120, 300, 60, -45
poly(s, [(fx, fy), (fx + dx, fy + dy), (fx + fw + dx, fy + dy), (fx + fw, fy)], L, A2)
poly(s, [(fx + fw, fy), (fx + fw + dx, fy + dy), (fx + fw + dx, fy + fh + dy), (fx + fw, fy + fh)], '#fed7aa', A2)
rect(s, fx, fy, fw, fh, '#ffffff', A2, 2.5)
lab(s, fx + fw / 2, fy + fh + 26, 'W 0.8 m', A2, 'middle', 17, 'bold')
lab(s, fx + fw / 2, fy + fh / 2, 'H 2.0 m', A2, 'middle', 17, 'bold')
lab(s, 220, 122, 'D 0.6 m', A2, 'start', 17, 'bold')
lab(s, 150, 496, '600 W losses', A, 'middle', 17, 'bold')
lab(s, 150, 522, 'Ti 40 °C, Tu 30 °C', A2, 'middle', 17)
card(s, 300, 58, 480, ['*Effective area (free standing)', 'A = 1.8 × 2.0 × (0.8 + 0.6) + 1.4 × 0.8 × 0.6', 'A = 5.04 + 0.672 = 5.712 m²',
                       '*Surface loss (k = 5.5, ΔT = 10 K)', 'Qs = 5.712 × 5.5 × 10 = 314.2 W', '*Net heat', '600 minus 314.2 = 285.8 W',
                       '*Fan airflow (f = 3.1)', 'V = 3.1 × 285.8 ÷ 10 ≈ 88.6 m³/h'], A2, L, 17, 32)
s.box(300, 400, 480, 64, ['Choose a fan of 120 to 150 m³/h', 'free flow for 89 m³/h at working point'], A, A2, '#ffffff', 17)
lab(s, 540, 500, 'At 45 °C ambient a fan cannot help:', RED, 'middle', 17, 'bold')
lab(s, 540, 524, 'use a cooling unit', RED, 'middle', 17, 'bold')
fig(slug, 'panel-heat-load-calculation-solved-example-infographic',
    'Panel heat load solved example: IEC 60890 area, surface loss and fan airflow in m³/h',
    'Diagram by Instrumentation Blog of the solved example: a 0.8 by 2.0 by 0.6 m steel panel with 600 W losses needs about 88.6 m³/h of fan air.',
    'Solved Example of Panel Heat Load Calculation', s.svg())

main()
