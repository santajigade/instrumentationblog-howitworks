import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'
NAVY = '#1a2b4a'

def dot(s, x, y, c=NAVY, r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def rect(s, x, y, w, h, fill='#ffffff', stroke=NAVY, sw=2.5, rx=0, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def circ(s, x, y, r, fill='#ffffff', stroke=NAVY, sw=2.5, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def poly(s, pts, fill, stroke=NAVY, sw=2.5):
    s.raw(f'<polygon points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def path(s, d, stroke=NAVY, sw=2.5, fill='none', dash=None, arrow=False):
    dd = f' stroke-dasharray="{dash}"' if dash else ''
    m = ' marker-end="url(#ah)"' if arrow else ''
    s.raw(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{dd}{m}/>')
def card(s, x, y, w, h, big, lines, c, fill='#ffffff', bsize=26):
    rect(s, x, y, w, h, fill, c, 2.5, 10)
    s.t(x + w / 2, y + 38, big, bsize, c, 'bold')
    for i, ln in enumerate(lines): s.t(x + w / 2, y + 68 + i * 23, ln, 17, NAVY)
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
def zz(s, x1, y1, x2, y2, c, n=6, a=9, lead=0.3):
    dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L; nx, ny = -uy, ux
    p0 = (x1 + dx * lead, y1 + dy * lead); p1 = (x2 - dx * lead, y2 - dy * lead)
    seg = L * (1 - 2 * lead) / n
    pts = [(x1, y1), p0]
    for i in range(n):
        d = seg * (i + 0.5); sg = a if i % 2 == 0 else -a
        pts.append((round(p0[0] + ux * d + nx * sg, 1), round(p0[1] + uy * d + ny * sg, 1)))
    pts += [p1, (x2, y2)]
    s.pl(pts, c, 2.5, False)
def yes(s, x, y, a='start'): s.t(x, y, 'Yes', 17, GREEN, 'bold', a)
def no(s, x, y, a='start'): s.t(x, y, 'No', 17, RED, 'bold', a)

# ================= 1. Control valve body types =================
slug = 'control-valve-body-types-globe-angle-rotary-three-way'
A, A2, L = '#0f766e', '#134e4a', '#f0fdfa'
FLUID = '#99f6e4'

s = S(580, 'Control valve body types diagram showing the flow path of globe, angle, rotary butterfly and three way mixing bodies')
s.head('Control Valve Body Types: Flow Path Diagram', A2)
def panel(px, py, title, cap):
    rect(s, px, py, 360, 245, '#ffffff', A2, 2, 10)
    s.t(px + 180, py + 28, title, 19, A2, 'bold')
    s.t(px + 180, py + 232, cap, 17, NAVY)
# globe
px, py = 30, 60
panel(px, py, 'Globe body', 'S shaped path, FL 0.85 to 0.95')
rect(s, px + 100, py + 50, 160, 140, '#f8fafc', A2, 2.5, 30)
for yy in (py + 105, py + 135):
    s.ln(px + 20, yy, px + 100, yy, A2, 2.5); s.ln(px + 260, yy, px + 340, yy, A2, 2.5)
s.pl([(px + 150, py + 52), (px + 150, py + 120), (px + 166, py + 120)], A2, 3, False)
s.pl([(px + 194, py + 120), (px + 210, py + 120), (px + 210, py + 188)], A2, 3, False)
rect(s, px + 168, py + 96, 24, 22, '#fde68a', '#92400e', 2, 3)
s.ln(px + 180, py + 96, px + 180, py + 40, '#92400e', 4)
s.pl([(px + 30, py + 120), (px + 122, py + 120), (px + 122, py + 165), (px + 180, py + 165), (px + 180, py + 130)], A, 3)
s.pl([(px + 198, py + 106), (px + 236, py + 106), (px + 236, py + 120), (px + 330, py + 120)], A, 3)
s.t(px + 60, py + 98, 'In', 17, A2, 'bold'); s.t(px + 300, py + 98, 'Out', 17, A2, 'bold')
s.t(px + 190, py + 72, 'Stem, plug', 17, '#92400e', 'bold', 'start')
# angle
px, py = 410, 60
panel(px, py, 'Angle body', 'Inlet and outlet at 90°, FL 0.85 to 0.90')
rect(s, px + 110, py + 50, 140, 110, '#f8fafc', A2, 2.5, 24)
for yy in (py + 90, py + 120):
    s.ln(px + 20, yy, px + 110, yy, A2, 2.5)
for xx in (px + 160, px + 200):
    s.ln(xx, py + 160, xx, py + 205, A2, 2.5)
s.ln(px + 140, py + 150, px + 166, py + 150, A2, 3); s.ln(px + 194, py + 150, px + 220, py + 150, A2, 3)
rect(s, px + 168, py + 118, 24, 30, '#fde68a', '#92400e', 2, 3)
s.ln(px + 180, py + 118, px + 180, py + 40, '#92400e', 4)
s.pl([(px + 30, py + 105), (px + 140, py + 105), (px + 140, py + 132)], A, 3)
s.ar(px + 180, py + 160, px + 180, py + 202, A, 3)
s.t(px + 60, py + 82, 'In', 17, A2, 'bold')
s.t(px + 212, py + 192, 'Out, drains', 17, A2, 'bold', 'start')
s.t(px + 190, py + 72, 'Stem, plug', 17, '#92400e', 'bold', 'start')
# rotary
px, py = 30, 320
panel(px, py, 'Rotary body (butterfly)', '90° quarter turn, FL 0.55 to 0.75')
cy = py + 120
s.ln(px + 20, cy - 50, px + 340, cy - 50, A2, 2.5); s.ln(px + 20, cy + 50, px + 340, cy + 50, A2, 2.5)
s.ln(px + 180, cy - 48, px + 180, cy + 48, GREY, 2, '6 5')
s.ln(px + 156, cy + 34, px + 204, cy - 34, '#92400e', 7)
dot(s, px + 180, cy, '#92400e', 7)
path(s, f'M {px+180} {cy-60} A 60 60 0 0 1 {px+240} {cy}', A, 2.5, arrow=True)
s.t(px + 200, cy - 60, '90° turn', 17, A, 'bold', 'start')
s.ar(px + 30, cy - 22, px + 120, cy - 22, A, 3); s.ar(px + 230, cy + 22, px + 330, cy + 22, A, 3)
s.t(px + 290, cy - 16, 'Out', 17, A2, 'bold')
s.t(px + 180, cy + 78, 'Disc on shaft', 17, '#92400e', 'bold')
# three way
px, py = 410, 320
panel(px, py, 'Three way body (mixing)', 'Two inlets, one common outlet')
cx, cy = px + 180, py + 110
rect(s, cx - 50, cy - 45, 100, 90, '#f8fafc', A2, 2.5, 20)
for yy in (cy - 15, cy + 15):
    s.ln(px + 20, yy, cx - 50, yy, A2, 2.5); s.ln(cx + 50, yy, px + 340, yy, A2, 2.5)
for xx in (cx - 15, cx + 15):
    s.ln(xx, cy + 45, xx, py + 205, A2, 2.5)
s.ar(px + 30, cy, cx - 56, cy, A, 3); s.ar(cx, py + 205, cx, cy + 50, '#c2410c', 3); s.ar(cx + 56, cy, px + 332, cy, A2, 3)
s.t(px + 50, cy - 24, 'Inlet A', 17, A, 'bold', 'start')
s.t(cx + 24, py + 196, 'Inlet B', 17, '#c2410c', 'bold', 'start')
s.t(px + 335, cy - 24, 'Common', 17, A2, 'bold', 'end')
fig(slug, 'control-valve-body-types-flow-path-diagram',
    'Control valve body types diagram: globe, angle, rotary butterfly and three way flow paths',
    'Diagram by Instrumentation Blog of the four control valve body types, showing the globe S path, the 90 degree angle body, the quarter turn butterfly and a three way mixing body.',
    'Four Body Types Explained', s.svg())

s = S(600, 'Flowchart for selecting a control valve body type by service, pipe size and pressure drop')
s.head('Control Valve Body Selection Flowchart', A2)
X = 240
ds = [(110, ['Mixing or diverting', 'two streams?'], ['Three way body', 'constant total flow']),
      (225, ['Slurry, erosive or', 'flashing liquid?'], ['Angle body', 'outlet down, flow up']),
      (340, ['Pipe DN150', '(6 inch) or larger?'], ['Rotary body', 'butterfly or V port ball']),
      (455, ['High pressure', 'letdown?'], ['Globe body with', 'multi stage or cage trim'])]
for i, (y, q, r) in enumerate(ds):
    s.dia(X, y, 340, 96, q, '#fff7e6', A2, 17)
    s.ar(X + 170, y, 498, y, A2); yes(s, X + 182, y - 10)
    s.box(500, y - 42, 270, 84, r, L if i != 3 else '#fef3c7', A2, size=17)
    if i < 3:
        s.ar(X, y + 48, X, y + 66, A2); no(s, X + 10, y + 63)
s.ar(X, 503, X, 528, A2); no(s, X + 10, 522)
s.box(70, 530, 340, 56, ['Globe body, default choice', 'contoured plug, 50:1'], '#ecfccb', GREEN, size=17)
fig(slug, 'control-valve-body-selection-flowchart',
    'Control valve body selection flowchart for globe, angle, rotary and three way bodies',
    'Diagram by Instrumentation Blog of a control valve body selection flow: mixing service, slurry or flashing liquid, pipe size of DN150 and high pressure letdown decide the body type.',
    'Body Type Selector', s.svg())

s = S(580, 'Control valve body comparison chart with travel, FL pressure recovery factor and rangeability for each body type')
s.head('Control Valve Body Comparison: FL and Rangeability', A2)
cols = [(120, 'Body'), (150, 'Travel'), (140, 'FL'), (140, 'Rangeability'), (190, 'Best for')]
rows = [('Globe', 'Sliding stem', '0.85 to 0.95', '50:1', 'General throttling'),
        ('Angle', 'Sliding stem', '0.85 to 0.90', '50:1', 'Flashing, slurry'),
        ('Rotary', '90° rotation', '0.55 to 0.75', '20:1 to 300:1', 'DN150 and above'),
        ('Three way', 'Sliding stem', '0.80 to 0.90', '50:1', 'Mixing, diverting')]
table(s, 30, 58, cols, rows, A, A2, L, 46)
s.t(400, 320, 'FL pressure recovery factor range by body type', 19, A2, 'bold')
x0, x1 = 170, 740
fx = lambda v: x0 + (v - 0.5) / 0.5 * (x1 - x0)
bars = [('Globe', 0.85, 0.95), ('Angle', 0.85, 0.90), ('Rotary', 0.55, 0.75), ('Three way', 0.80, 0.90)]
for i, (n, a, b) in enumerate(bars):
    y = 340 + i * 36
    s.t(x0 - 12, y + 20, n, 17, A2, 'bold', 'end')
    rect(s, fx(a), y + 5, fx(b) - fx(a), 22, A if n != 'Rotary' else '#c2410c', 'none', 0, 4)
s.ln(x0, 488, x1, 488, A2, 2)
for v in (0.5, 0.6, 0.7, 0.8, 0.9, 1.0):
    s.ln(fx(v), 488, fx(v), 496, A2, 2); s.t(fx(v), 516, f'{v:.1f}', 17, A2)
s.t(400, 556, 'Higher FL: less pressure recovery, better throttling, lower cavitation risk', 17, GREY)
fig(slug, 'control-valve-body-fl-rangeability-comparison-chart',
    'Comparison chart of globe, angle, rotary and three way bodies by FL and rangeability',
    'Diagram by Instrumentation Blog comparing the four body types by stem travel, FL pressure recovery factor, rangeability and best use, with an FL range bar chart.',
    'Control Valve Body Types: Side-by-Side Comparison', s.svg())

# ================= 2. Varistor =================
slug = 'what-is-a-varistor-working-principle-applications'
A, A2, L = '#b45309', '#78350f', '#fffbeb'

s = S(500, 'Varistor construction diagram: zinc oxide grains between two electrodes, each grain boundary acting as back to back diodes of 2 to 4 V')
s.head('Inside a Varistor: Zinc Oxide Grains and Boundaries', A2)
rect(s, 60, 90, 22, 250, '#cbd5e1', A2, 2.5, 2); rect(s, 478, 90, 22, 250, '#cbd5e1', A2, 2.5, 2)
s.ln(30, 215, 60, 215, A2, 3); s.ln(500, 215, 540, 215, A2, 3)
rect(s, 82, 90, 396, 250, '#fef3c7', A2, 2, 0)
gw, gh = 66, 62
for r in range(4):
    for c in range(6):
        off = 0 if r % 2 == 0 else 0
        rect(s, 82 + c * gw + 4, 90 + r * gh + 4, gw - 8, gh - 8, '#fde68a' if (r != 1) else '#fbbf24', '#b45309', 1.5, 14)
s.ar(100, 152, 462, 152, RED, 3)
s.t(280, 372, 'Ceramic disc: millions of ZnO grains', 17, A2, 'bold')
s.t(280, 398, 'Current crosses many boundaries in series', 17, RED, 'bold')
s.t(71, 80, 'Electrode', 17, A2, 'bold', 'start')
# zoom
rect(s, 560, 90, 210, 250, '#ffffff', A2, 2, 10)
s.t(665, 118, 'One boundary', 18, A2, 'bold')
yy = 200
s.ln(575, yy, 600, yy, A2, 2.5)
poly(s, [(600, yy - 16), (600, yy + 16), (628, yy)], '#fde68a', A2, 2); s.ln(630, yy - 16, 630, yy + 16, A2, 3)
s.ln(630, yy, 672, yy, A2, 2.5)
s.ln(672, yy - 16, 672, yy + 16, A2, 3); poly(s, [(702, yy - 16), (702, yy + 16), (674, yy)], '#fde68a', A2, 2)
s.ln(702, yy, 755, yy, A2, 2.5)
s.t(665, 252, 'Back to back', 17, NAVY); s.t(665, 274, 'diode pair', 17, NAVY)
s.t(665, 314, '2 to 4 V each', 18, RED, 'bold')
s.ln(500, 120, 560, 120, GREY, 2, '5 4')
rect(s, 30, 420, 740, 64, L, A, 2, 10)
s.t(400, 446, 'More boundaries in series (thicker disc, smaller grains)', 17, A2, 'bold')
s.t(400, 472, 'means a higher rated varistor voltage', 17, A2, 'bold')
fig(slug, 'what-is-a-varistor-zinc-oxide-grain-boundary-diagram',
    'What is a varistor inside: zinc oxide grains with 2 to 4 V diode like boundaries',
    'Diagram by Instrumentation Blog of a metal oxide varistor disc, where each zinc oxide grain boundary acts as a back to back diode pair of about 2 to 4 volts.',
    'Inside a Grain Boundary: Where the Physics Actually Happens', s.svg())

s = S(600, 'MOV varistor working flowchart from normal operation to surge clamping, energy absorption and fuse protected end of life')
s.head('How a Varistor Works: Normal vs Surge Flowchart', A2)
s.box(250, 58, 300, 50, ['Line voltage across the MOV'], L, A2, size=17)
s.ar(400, 108, 400, 128, A2)
s.dia(400, 180, 340, 100, ['Above varistor voltage', '(rated at 1 mA)?'], '#fff7e6', A2, 17)
s.pl([(230, 180), (130, 180), (130, 236)], A2); no(s, 160, 170)
s.box(30, 238, 200, 104, ['Normal operation', 'megaohms, microamps', 'load unaffected'], '#ecfccb', GREEN, size=17)
s.pl([(60, 238), (60, 83), (246, 83)], GREEN, 2.5, True, '6 4')
s.ar(400, 230, 400, 256, A2); yes(s, 410, 250)
s.box(260, 258, 280, 60, ['Resistance falls to a few', 'ohms within nanoseconds'], '#fee2e2', RED, size=17)
s.ar(400, 318, 400, 340, A2)
s.box(260, 342, 280, 60, ['Surge current diverted', 'away from the load'], '#fee2e2', RED, size=17)
s.ar(400, 402, 400, 424, A2)
s.box(260, 426, 280, 60, ['Energy absorbed in joules,', 'MOV degrades slightly'], L, A2, size=17)
s.ar(540, 456, 568, 456, A2)
s.dia(670, 456, 200, 100, ['Lifetime', 'used up?'], '#fff7e6', A2, 17)
s.ar(670, 506, 670, 528, A2); yes(s, 680, 524)
s.box(560, 530, 220, 56, ['Series fuse opens,', 'fails safe'], '#fef3c7', A, size=17)
s.pl([(670, 406), (670, 83), (553, 83)], GREY, 2.5, True, '6 4')
no(s, 680, 395)
s.t(682, 280, 'Ready for', 17, GREY, 'bold', 'start'); s.t(682, 302, 'next surge', 17, GREY, 'bold', 'start')
fig(slug, 'what-is-a-varistor-mov-working-flowchart',
    'MOV varistor working flowchart from megaohm normal state to surge clamping and fuse',
    'Diagram by Instrumentation Blog of varistor operation: megaohm resistance at normal voltage, a drop to a few ohms in nanoseconds during a surge, energy absorption and fuse protection.',
    'Normal Operation vs Overvoltage Condition', s.svg())

s = S(580, 'Varistor V I curve, energy absorption formula with worked example of 1 joule and UL 1449 clamping voltage tiers')
s.head('Varistor Energy Formula and UL Rating Tiers', A2)
rect(s, 30, 60, 350, 280, '#ffffff', A2, 2, 10)
s.t(205, 88, 'V I curve: I = k × V^α', 18, A2, 'bold')
ox, oy = 70, 310
s.ar(ox, oy, 360, oy, A2, 2); s.ar(ox, oy, ox, 110, A2, 2)
s.t(352, oy + 24, 'V', 17, A2, 'bold'); s.t(ox + 14, 122, 'I', 17, A2, 'bold', 'start')
pts = []
for i in range(0, 41):
    v = i / 40
    pts.append((round(ox + v * 260, 1), round(oy - 170 * (v ** 30), 1)))
s.pl(pts, RED, 3.5, False)
s.ln(ox + 260 * 0.9, oy, ox + 260 * 0.9, oy - 6, A2, 2)
s.t(ox + 120, oy - 26, 'megaohms, microamps', 17, GREEN, 'bold')
s.t(ox + 180, 150, 'α 20 to 100', 17, RED, 'bold', 'end')
rect(s, 400, 60, 370, 280, L, A, 2.5, 10)
s.t(585, 92, 'E = K × Vc × I × Γ', 22, A2, 'bold')
for i, ln in enumerate(['Vc = 500 V, I = 100 A', 'Γ = 20 µs (8/20 µs wave)', 'K ≈ 1', 'E = 500 × 100 × 0.00002']):
    s.t(585, 132 + i * 30, ln, 17, NAVY)
s.t(585, 278, '= 1.0 J per pulse', 26, RED, 'bold')
s.t(585, 316, 'simplified estimate', 17, GREY)
cols = [(250, 'Rating level'), (250, 'Clamp V (UL 1449)'), (240, 'Energy rating')]
rows = [('Minimum acceptable', '500 V', '200 to 400 J'), ('Good protection', '400 V', '400 to 600 J'), ('Better protection', '330 V', '600 J and above')]
table(s, 30, 362, cols, rows, A, A2, L, 50)
fig(slug, 'what-is-a-varistor-energy-formula-rating-infographic',
    'Varistor energy absorption formula with 1 joule example and UL 1449 clamping voltage tiers',
    'Diagram by Instrumentation Blog of the varistor V I curve, the energy formula E equals K times Vc times I times duration, a 1 joule example and UL 1449 rating tiers.',
    'The Power Law and Energy Absorption Formula', s.svg())

# ================= 3. Absolute pressure transmitter =================
slug = 'absolute-pressure-transmitter-working-principle'
A, A2, L = '#1d4ed8', '#1e3a8a', '#eff6ff'

s = S(520, 'Absolute pressure transmitter working principle diagram: diaphragm with sealed vacuum reference versus gauge transmitter vented to atmosphere')
s.head('Absolute Pressure Transmitter Working Principle', A2)
def sensor(px, title, absolute):
    s.t(px + 180, 78, title, 19, A2 if absolute else GREY, 'bold')
    rect(s, px + 40, 100, 280, 150, '#ffffff', A2, 2.5, 12)
    rect(s, px + 42, 102, 136, 146, '#dbeafe', 'none', 0, 10)
    rect(s, px + 182, 102, 136, 146, '#e5e7eb' if absolute else '#ecfccb', 'none', 0, 10)
    zz(s, px + 180, 102, px + 180, 248, A, 8, 7, 0.05)
    for yy in (160, 190): s.ln(px, yy, px + 40, yy, A2, 2.5)
    s.ar(px + 4, 175, px + 60, 175, A, 3)
    s.t(px + 110, 140, 'Process', 17, A2, 'bold'); s.t(px + 110, 220, 'pressure', 17, A2, 'bold')
    if absolute:
        s.t(px + 250, 165, 'Sealed', 17, NAVY, 'bold'); s.t(px + 250, 189, 'vacuum', 17, NAVY, 'bold'); s.t(px + 250, 213, '0 kPa(a)', 17, RED, 'bold')
    else:
        for yy in (160, 190): s.ln(px + 320, yy, px + 356, yy, A2, 2.5)
        s.ar(px + 354, 175, px + 300, 175, GREEN, 3)
        s.t(px + 245, 145, 'Vented to', 17, NAVY, 'bold'); s.t(px + 245, 222, 'atmosphere', 17, NAVY, 'bold')
    s.ar(px + 180, 250, px + 180, 280, A2)
    s.box(px + 70, 282, 220, 50, ['Sensor electronics'], L, A2, size=17)
    s.ar(px + 180, 332, px + 180, 356, A2)
    s.box(px + 70, 358, 220, 50, ['4 to 20 mA or HART'], L, A2, size=17)
    rect(s, px + 10, 428, 340, 70, '#ffffff', A if absolute else GREY, 2, 8)
    s.t(px + 180, 456, 'At atmosphere it reads', 17, NAVY)
    s.t(px + 180, 482, '101.3 kPa(a)' if absolute else '0 kPa(g)', 19, RED if absolute else GREEN, 'bold')
sensor(30, 'Absolute: reference is vacuum', True)
sensor(410, 'Gauge: reference is air', False)
fig(slug, 'absolute-pressure-transmitter-working-principle-diagram',
    'Absolute pressure transmitter working principle diagram with sealed vacuum reference cavity',
    'Diagram by Instrumentation Blog of an absolute pressure transmitter sensor with a sealed vacuum reference behind the diaphragm, compared with a gauge sensor vented to atmosphere.',
    'How an Absolute Pressure Transmitter Works', s.svg())

s = S(600, 'Flowchart for choosing an absolute, gauge or differential pressure transmitter')
s.head('Absolute vs Gauge vs Differential: Selection Flow', A2)
X = 240
qs = [(110, ['Pressure across two', 'points? (flow, level)']),
      (225, ['Process runs below', 'atmosphere (vacuum)?']),
      (340, ['Used in steam tables,', 'ratio or vapour math?']),
      (455, ['Near atmosphere or at', 'altitude, errors matter?'])]
for i, (y, q) in enumerate(qs):
    s.dia(X, y, 400, 96, q, '#fff7e6', A2, 17)
    s.ar(X + 200, y, 518, y, A2); yes(s, X + 208, y - 10)
    if i < 3: s.ar(X, y + 48, X, y + 66, A2); no(s, X + 10, y + 63)
s.box(520, 75, 250, 70, ['Differential (DP)', 'HP port vs LP port'], '#f5f3ff', '#6d28d9', size=17)
s.box(520, 190, 250, 300, ['Absolute', 'transmitter', 'zero = perfect', 'vacuum, never', 'shifts with weather', 'or altitude'], L, A2, size=17)
s.ar(X, 503, X, 526, A2); no(s, X + 10, 520)
s.box(40, 528, 400, 60, ['Gauge transmitter: tank and', 'pipe pressure, relief setpoints'], '#ecfccb', GREEN, size=17)
fig(slug, 'absolute-pressure-transmitter-selection-flowchart',
    'Flowchart to choose absolute, gauge or differential pressure transmitter for an application',
    'Diagram by Instrumentation Blog of a selection flow that picks differential, absolute or gauge pressure transmitters from vacuum service, steam table use, altitude and setpoint rules.',
    'When to Choose Absolute vs Gauge vs Differential', s.svg())

s = S(580, 'Absolute vs gauge pressure scale from perfect vacuum to 500 kPa gauge with P abs equals P gauge plus P atm')
s.head('Absolute vs Gauge Pressure Scale (Sea Level)', A2)
top, bot = 100, 530
fy = lambda v: bot - v / 601.3 * (bot - top)
rect(s, 330, top, 40, bot - top, '#dbeafe', A2, 2, 4)
rect(s, 330, fy(101.3), 40, bot - fy(101.3), '#e5e7eb', 'none', 0, 0)
s.t(310, 78, 'Absolute', 19, A2, 'bold', 'end'); s.t(390, 78, 'Gauge', 19, GREEN, 'bold', 'start')
pts = [(0, 'Perfect vacuum, 0 kPa(a)', 'minus 101.3 kPa(g)', ''), (51.3, '51.3 kPa(a)', 'minus 50 kPa(g)', ''),
       (101.3, '101.3 kPa(a)', '0 kPa(g), atmosphere', ''), (301.3, '301.3 kPa(a)', '200 kPa(g)', ''), (601.3, '601.3 kPa(a)', '500 kPa(g)', '')]
for v, a, g, n in pts:
    y = fy(v)
    s.ln(318, y, 382, y, A2, 2.5)
    s.t(310, y + 6, a, 17, A2, 'bold', 'end'); s.t(390, y + 6, g, 17, GREEN, 'bold', 'start')
rect(s, 30, 150, 280, 120, L, A, 2.5, 10)
s.t(170, 182, 'P abs = P gauge + P atm', 18, A2, 'bold')
s.t(170, 212, 'P atm = 101.325 kPa', 17, NAVY)
s.t(170, 242, '200 + 101.325 = 301.325', 17, RED, 'bold')
rect(s, 560, 150, 210, 150, '#ffffff', GREY, 2, 10)
s.t(665, 180, 'Absolute is', 17, NAVY, 'bold'); s.t(665, 204, 'never negative.', 17, NAVY, 'bold')
s.t(665, 240, 'Gauge goes', 17, NAVY); s.t(665, 264, 'negative in vacuum.', 17, NAVY)
fig(slug, 'absolute-pressure-transmitter-vs-gauge-pressure-scale-chart',
    'Absolute vs gauge pressure scale chart from vacuum to 500 kPa gauge at sea level',
    'Diagram by Instrumentation Blog of absolute and gauge pressure on one scale, from perfect vacuum at 0 kPa absolute to 601.3 kPa absolute, using P abs equals P gauge plus 101.325.',
    'Absolute vs Gauge vs Vacuum: Understanding the Three Pressure References', s.svg())

# ================= 4. Safety signal bypass =================
slug = 'safety-signal-bypass-explained'
A, A2, L = '#be123c', '#881337', '#fff1f2'

s = S(540, 'Safety signal bypass points in a safety instrumented function: MOS switch at the junction box, software override in the logic solver and manual isolation at the final element')
s.head('Where a Safety Signal Bypass Is Applied in a SIF', A2)
bx = [(30, 'Sensor', 'transmitter'), (215, 'Field JB', 'with MOS'), (420, 'SIS logic', 'solver'), (625, 'Final', 'element')]
ws = [140, 160, 160, 145]
for (x, a, b), w in zip(bx, ws):
    s.box(x, 140, w, 90, [a, b], L, A2, size=18)
s.ar(170, 185, 213, 185, A2, 3); s.ar(375, 185, 418, 185, A2, 3); s.ar(580, 185, 623, 185, A2, 3)
num(s, 295, 140, 1, A, 16); num(s, 500, 140, 2, A, 16); num(s, 697, 140, 3, A, 16)
s.box(420, 270, 160, 80, ['Control room', 'bypass display'], '#fef3c7', '#b45309', size=17)
s.ln(500, 230, 500, 268, '#b45309', 2.5, '6 4')
s.box(160, 270, 220, 80, ['Compensating measure', 'extra rounds cover gap'], '#ecfccb', GREEN, size=17)
s.t(400, 92, 'Signal path of one safety instrumented function', 18, GREY, 'bold')
rect(s, 30, 380, 740, 140, '#ffffff', A2, 2, 10)
for i, ln in enumerate(['Maintenance override switch (MOS) at the field junction box',
                        'Software override inside the logic solver',
                        'Manual isolation valve on the final element']):
    y = 412 + i * 40
    num(s, 62, y, i + 1, A, 15); s.t(92, y + 6, ln, 17, NAVY, 'normal', 'start')
fig(slug, 'safety-signal-bypass-points-sif-diagram',
    'Safety signal bypass points in a SIF: MOS switch, logic solver override, final element isolation',
    'Diagram by Instrumentation Blog of a safety instrumented function showing the three places a bypass is applied, with control room indication and a compensating measure.',
    'What Is a Safety Signal Bypass', s.svg())

s = S(600, 'Safety signal bypass lifecycle flowchart from request and approval to compensating measure, tracking, removal and function test')
s.head('Safety Signal Bypass Lifecycle Flowchart', A2)
steps = [['Request: reason, scope,', 'expected duration'], ['Sign off by supervisor', 'or safety engineer'],
         ['Compensating measure in', 'place before bypass'], ['Log on live tracking list', 'seen by the control room']]
for i, ln in enumerate(steps):
    y = 58 + i * 86
    s.box(110, y, 340, 64, ln, L if i != 2 else '#ecfccb', A2 if i != 2 else GREEN, size=17)
    num(s, 80, y + 32, i + 1, A, 16)
    s.ar(280, y + 64, 280, y + 84, A2)
s.dia(280, 452, 340, 96, ['Work done within', 'the time limit?'], '#fff7e6', A2, 17)
s.ar(450, 452, 538, 452, A2); no(s, 466, 442)
s.box(540, 412, 230, 80, ['Review and approve', 'again or escalate', 'the repair'], '#fef3c7', '#b45309', size=17)
s.pl([(655, 412), (655, 312), (452, 312)], '#b45309', 2.5)
s.ar(280, 500, 280, 522, A2); yes(s, 290, 517)
s.box(110, 524, 340, 64, ['Remove bypass and test', 'the function, then close'], '#dbeafe', '#1d4ed8', size=17)
num(s, 80, 556, 5, A, 16)
fig(slug, 'safety-signal-bypass-lifecycle-flowchart',
    'Safety signal bypass lifecycle flowchart: request, approval, compensating measure, tracking, removal',
    'Diagram by Instrumentation Blog of the five step bypass lifecycle, with a time limit check that sends long jobs back for new approval or escalation before the function is restored.',
    'The Full Lifecycle of a Bypass', s.svg())

s = S(560, 'Four controls every safety signal bypass needs and four failures that happen without good bypass management')
s.head('Safety Signal Bypass: 4 Controls and 4 Failures', A2)
s.t(400, 76, 'Controls every bypass needs', 19, GREEN, 'bold')
ctl = [('Approval', ['named person', 'approves first']), ('Time limit', ['defined expiry,', 'review if long']),
       ('Cover', ['compensating', 'measure in place']), ('Visibility', ['alarm or panel', 'shows bypass'])]
for i, (b, ln) in enumerate(ctl):
    card(s, 30 + i * 187, 90, 175, 130, b, ln, GREEN, '#f0fdf4', 21)
s.t(400, 262, 'What goes wrong without them', 19, A, 'bold')
bad = [('Forgotten', ['loop left', 'unprotected']), ('Stacked', ['several layers', 'removed at once']),
       ('No cover', ['nothing fills', 'the gap']), ('Hidden', ['operators do', 'not know'])]
for i, (b, ln) in enumerate(bad):
    card(s, 30 + i * 187, 276, 175, 130, b, ln, A, L, 21)
rect(s, 30, 430, 740, 110, '#ffffff', A2, 2, 10)
s.t(400, 466, 'IEC 61511 requires structured bypass management', 18, A2, 'bold')
s.t(400, 498, 'Review the active bypass list at every shift handover', 17, NAVY)
s.t(400, 524, 'and question anything active longer than planned', 17, NAVY)
fig(slug, 'safety-signal-bypass-controls-failures-infographic',
    'Safety signal bypass controls infographic: approval, time limit, compensating measure, visibility',
    'Diagram by Instrumentation Blog of the four controls a bypass needs and the four failures seen without them, forgotten, stacked, uncovered and hidden bypasses, under IEC 61511.',
    'Controls Every Safety Signal Bypass Needs', s.svg())

# ================= 5. Bode plot =================
slug = 'bode-plot-gain-phase-margin'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'

s = S(520, 'Bode plot building blocks: magnitude and phase asymptotes for constant gain, integrator, real pole and real zero')
s.head('Bode Plot Building Blocks: Gain, Integrator, Pole, Zero', A2)
blocks = [('Constant K', 'flat at 20 log K', '0°', 'flat', 'flat0'),
          ('Integrator 1/s', 'minus 20 dB/dec', 'minus 90°', 'down', 'flat90'),
          ('Real pole', 'minus 20 after fc', '0 to minus 90°', 'pole', 'pole'),
          ('Real zero', 'plus 20 after fz', '0 to plus 90°', 'zero', 'zero')]
for i, (nm, ml, pl, mk, pk) in enumerate(blocks):
    px = 30 + i * 187; w = 175
    rect(s, px, 58, w, 440, '#ffffff', A2, 2, 10)
    s.t(px + w / 2, 86, nm, 18, A2, 'bold')
    ax0, ax1 = px + 20, px + w - 15
    s.t(px + 22, 112, 'dB', 17, GREY, 'normal', 'start')
    s.ln(ax0, 120, ax0, 230, GREY, 1.5); s.ln(ax0, 175, ax1, 175, GREY, 1.5)
    mid = (ax0 + ax1) / 2
    if mk == 'flat': s.pl([(ax0, 150), (ax1, 150)], A, 3.5, False)
    elif mk == 'down': s.pl([(ax0, 130), (ax1, 220)], A, 3.5, False)
    elif mk == 'pole': s.pl([(ax0, 150), (mid, 150), (ax1, 210)], A, 3.5, False)
    else: s.pl([(ax0, 200), (mid, 200), (ax1, 140)], A, 3.5, False)
    if mk in ('pole', 'zero'):
        s.ln(mid, 120, mid, 230, GREY, 1.5, '4 4')
        s.t(mid, 250, 'fc' if mk == 'pole' else 'fz', 17, GREY, 'bold')
    s.t(px + w / 2, 280, ml, 17, A2, 'bold')
    s.t(px + 22, 312, 'phase', 17, GREY, 'normal', 'start')
    s.ln(ax0, 320, ax0, 430, GREY, 1.5); s.ln(ax0, 375, ax1, 375, GREY, 1.5)
    if pk == 'flat0': s.pl([(ax0, 375), (ax1, 375)], '#c2410c', 3.5, False)
    elif pk == 'flat90': s.pl([(ax0, 420), (ax1, 420)], '#c2410c', 3.5, False)
    elif pk == 'pole':
        s.pl([(ax0, 375), (ax0 + 25, 375), (ax1 - 25, 420), (ax1, 420)], '#c2410c', 3.5, False); dot(s, mid, 397.5, '#c2410c', 5)
    else:
        s.pl([(ax0, 375), (ax0 + 25, 375), (ax1 - 25, 330), (ax1, 330)], '#c2410c', 3.5, False); dot(s, mid, 352.5, '#c2410c', 5)
    s.t(px + w / 2, 462, pl, 17, '#c2410c', 'bold')
    if mk == 'pole': s.t(px + w / 2, 486, 'minus 45° at fc', 17, GREY)
    if mk == 'zero': s.t(px + w / 2, 486, 'plus 45° at fz', 17, GREY)
fig(slug, 'bode-plot-pole-zero-building-blocks-diagram',
    'Bode plot building blocks: gain, integrator, real pole and real zero slopes and phase',
    'Diagram by Instrumentation Blog of Bode plot asymptotes for constant gain, an integrator, a real pole and a real zero, with the 20 dB per decade slopes and phase changes.',
    'Pole and Zero Building Blocks', s.svg())

s = S(600, 'Flowchart to sketch a Bode plot in five steps and then read gain margin and phase margin for stability')
s.head('Bode Plot: Sketch in 5 Steps, Then Read Margins', A2)
s.t(205, 74, 'Sketch the plot', 19, A, 'bold'); s.t(595, 74, 'Read the margins', 19, '#c2410c', 'bold')
sk = [['Factor the transfer', 'function: K, poles, zeros'], ['Mark corner frequencies', 'on the log axis'],
      ['Start magnitude at', '20 log K or 1/s slope'], ['Slope: minus 20 dB/dec', 'per pole, plus 20 per zero'],
      ['Add phase: each pole', 'minus 90° over 2 decades']]
for i, ln in enumerate(sk):
    y = 90 + i * 98
    s.box(60, y, 310, 70, ln, L, A2, size=17); num(s, 40, y + 35, i + 1, A, 16)
    if i < 4: s.ar(215, y + 70, 215, y + 96, A2)
s.pl([(370, 517), (395, 517), (395, 125), (418, 125)], A2, 2.5)
rd = [['Gain crossover:', 'loop gain = 0 dB'], ['PM = phase + 180°', 'minus 120° gives 60°'],
      ['Phase crossover:', 'phase = minus 180°'], ['GM = minus gain in dB', 'at phase crossover']]
for i, ln in enumerate(rd):
    y = 90 + i * 98
    s.box(420, y, 330, 70, ln, '#fff7ed', '#c2410c', size=17)
    if i < 3: s.ar(585, y + 70, 585, y + 96, '#c2410c')
s.ar(585, 454, 585, 500, '#c2410c')
s.box(420, 502, 330, 84, ['Stable if both positive', 'target PM 45° or more,', 'GM 6 to 10 dB'], '#ecfccb', GREEN, size=17)
fig(slug, 'bode-plot-sketch-steps-flowchart',
    'Bode plot flowchart: five sketch steps then reading gain margin and phase margin',
    'Diagram by Instrumentation Blog of the five steps to sketch a Bode plot and the four steps to read phase margin and gain margin, with 45 degree and 6 to 10 dB targets.',
    '5 Easy Steps to Sketch a Bode Plot', s.svg())

s = S(600, 'Bode plot of a loop with K 100 and poles at 10 Hz, 1 kHz and 10 kHz showing gain crossover 784 Hz, phase margin 48.1 degrees and gain margin 20.9 dB')
s.head('Bode Plot Gain and Phase Margin Example', A2)
Kg, poles = 100, (10, 1e3, 1e4)
gx0, gx1 = 120, 760
fx = lambda f: gx0 + math.log10(f) / 5 * (gx1 - gx0)
my0, my1 = 60, 270
fm = lambda db: my0 + (40 - db) / 100 * (my1 - my0)
py0, py1 = 315, 525
fp = lambda ph: py0 + (-ph) / 270 * (py1 - py0)
def mag(f): return 20 * math.log10(Kg / math.prod(math.hypot(1, f / p) for p in poles))
def ph(f): return -sum(math.degrees(math.atan(f / p)) for p in poles)
rect(s, gx0, my0, gx1 - gx0, my1 - my0, '#ffffff', GREY, 1.5)
rect(s, gx0, py0, gx1 - gx0, py1 - py0, '#ffffff', GREY, 1.5)
for d in range(1, 5):
    x = gx0 + d * (gx1 - gx0) / 5
    s.ln(x, my0, x, my1, '#e5e7eb', 1); s.ln(x, py0, x, py1, '#e5e7eb', 1)
for db in (40, 0, -40):
    y = fm(db); s.ln(gx0, y, gx1, y, '#e5e7eb' if db else GREY, 1.5)
    s.t(gx0 - 8, y + 6, str(db) if db >= 0 else 'minus ' + str(-db), 17, GREY, 'normal', 'end')
for p_ in (0, -90, -180, -270):
    y = fp(p_); s.ln(gx0, y, gx1, y, '#e5e7eb' if p_ != -180 else GREY, 1.5)
    s.t(gx0 - 8, y + 6, '0' if p_ == 0 else 'minus ' + str(-p_), 17, GREY, 'normal', 'end')
s.t(gx0 + 8, my0 + 22, 'Magnitude, dB', 17, A2, 'bold', 'start'); s.t(gx1 - 8, py0 + 22, 'Phase, degrees', 17, '#c2410c', 'bold', 'end')
mp, pp = [], []
for i in range(0, 501):
    f = 10 ** (i / 100)
    m = mag(f)
    if m >= -60: mp.append((round(fx(f), 1), round(fm(m), 1)))
    pp.append((round(fx(f), 1), round(fp(ph(f)), 1)))
s.pl(mp, A, 3.5, False); s.pl(pp, '#c2410c', 3.5, False)
for lab, d in (('1 Hz', 0), ('10', 1), ('100', 2), ('1k', 3), ('10k', 4), ('100k', 5)):
    s.t(gx0 + d * (gx1 - gx0) / 5, py1 + 24, lab, 17, GREY)
fgc, fpc = 784, 3180
s.ln(fx(fgc), my0, fx(fgc), py1, GREEN, 2, '6 4'); s.ln(fx(fpc), my0, fx(fpc), py1, RED, 2, '6 4')
dot(s, fx(fgc), fm(0), GREEN, 6); dot(s, fx(fpc), fm(mag(fpc)), RED, 6)
s.ar(fx(fpc) + 14, fm(mag(fpc)), fx(fpc) + 14, fm(0) + 3, RED, 2.5)
s.t(fx(fpc) + 24, fm(-10) + 6, 'GM 20.9 dB', 17, RED, 'bold', 'start')
dot(s, fx(fgc), fp(ph(fgc)), GREEN, 6)
s.ar(fx(fgc) - 14, fp(ph(fgc)), fx(fgc) - 14, fp(-180) - 3, GREEN, 2.5)
s.t(fx(fgc) - 24, fp(-156) + 6, 'PM 48.1°', 17, GREEN, 'bold', 'end')
s.t(fx(fgc) - 6, my1 - 12, '784 Hz', 17, GREEN, 'bold', 'end')
s.t(fx(fpc) + 6, my1 - 12, '3180 Hz', 17, RED, 'bold', 'start')
s.t(400, 586, 'K = 100, poles at 10 Hz, 1 kHz, 10 kHz: both margins positive, stable', 17, A2, 'bold')
fig(slug, 'bode-plot-gain-phase-margin-example-chart',
    'Bode plot gain and phase margin example: crossover 784 Hz, PM 48.1 degrees, GM 20.9 dB',
    'Diagram by Instrumentation Blog of the article example loop, K of 100 with poles at 10 Hz, 1 kHz and 10 kHz, giving a 48.1 degree phase margin and 20.9 dB gain margin.',
    'Gain Margin and Phase Margin', s.svg())

# ================= 6. Diaphragm seal =================
slug = 'what-is-a-diaphragm-seal'
A, A2, L = '#0369a1', '#0c4a6e', '#f0f9ff'
FILL = '#fde68a'

s = S(540, 'Diaphragm seal diagram with capillary: process pipe, corrugated diaphragm, fill fluid cavity, capillary and remote pressure gauge')
s.head('Diaphragm Seal With Capillary: Parts Diagram', A2)
rect(s, 30, 420, 320, 64, '#bae6fd', A2, 2.5, 0)
s.ar(60, 452, 330, 452, A2, 2.5)
rect(s, 150, 380, 60, 40, '#bae6fd', A2, 2.5, 0)
rect(s, 115, 290, 130, 92, '#cbd5e1', A2, 2.5, 6)
rect(s, 127, 302, 106, 78, FILL, 'none', 0, 0)
zz(s, 117, 380, 243, 380, A, 12, 4, 0.02)
path(s, 'M 180 290 L 180 190 Q 180 160 210 160 L 528 160', '#92400e', 5)
path(s, 'M 180 290 L 180 190 Q 180 160 210 160 L 528 160', FILL, 2)
circ(s, 600, 160, 72, '#ffffff', A2, 3)
for k in range(9):
    an = math.radians(225 - k * 33.75)
    s.ln(600 + 58 * math.cos(an), 160 - 58 * math.sin(an), 600 + 68 * math.cos(an), 160 - 68 * math.sin(an), A2, 2)
s.ln(600, 160, 640, 125, RED, 3.5); dot(s, 600, 160, A2, 6)
num(s, 95, 452, 1, A, 15)
num(s, 270, 386, 2, A, 15)
num(s, 270, 330, 3, A, 15)
num(s, 350, 136, 4, A, 15)
num(s, 690, 90, 5, A, 15)
rect(s, 380, 270, 390, 250, '#ffffff', A2, 2, 10)
leg = ['Process media, never enters', 'Corrugated metal diaphragm', 'Sealed cavity with fill fluid', 'Capillary with fill fluid', 'Gauge or transmitter']
for i, ln in enumerate(leg):
    y = 306 + i * 46
    num(s, 408, y, i + 1, A, 15); s.t(436, y + 6, ln, 17, NAVY, 'normal', 'start')
fig(slug, 'diaphragm-seal-capillary-parts-diagram',
    'Diaphragm seal diagram with capillary, fill fluid and remote mounted pressure gauge',
    'Diagram by Instrumentation Blog of a diaphragm seal on a process pipe, where the corrugated diaphragm passes pressure through fill fluid and a capillary to a remote gauge.',
    'Diaphragm Seal with Capillary – Remote Mounting', s.svg())

s = S(600, 'Diaphragm seal selection flowchart by process condition: flush, in line, capillary, flanged or threaded seal')
s.head('Diaphragm Seal Selection Flowchart', A2)
X = 230
qs = [(105, ['Viscous, slurry or', 'crystallising media?'], ['Flush diaphragm seal', 'no dead cavity']),
      (205, ['Flowing media that', 'must not stagnate?'], ['In line seal', 'flow sweeps diaphragm']),
      (305, ['Hot process or', 'heavy vibration?'], ['Seal with capillary', 'instrument remote']),
      (405, ['High pressure or', 'large line?'], ['Flanged seal', 'strong bolted joint'])]
for i, (y, q, r) in enumerate(qs):
    s.dia(X, y, 340, 86, q, '#fff7e6', A2, 17)
    s.ar(X + 170, y, 498, y, A2); yes(s, X + 180, y - 10)
    s.box(500, y - 38, 270, 76, r, L, A2, size=17)
    if i < 3: s.ar(X, y + 43, X, y + 60, A2); no(s, X + 10, y + 57)
s.ar(X, 448, X, 466, A2); no(s, X + 10, 462)
s.box(60, 468, 340, 50, ['Threaded seal, small clean line'], '#ecfccb', GREEN, size=17)
rect(s, 30, 534, 740, 56, '#fef3c7', '#b45309', 2, 10)
s.t(400, 557, 'Then pick a diaphragm material that resists the medium', 17, '#92400e', 'bold')
s.t(400, 580, 'and a fill fluid stable over the full temperature range', 17, '#92400e', 'bold')
fig(slug, 'diaphragm-seal-selection-flowchart',
    'Diaphragm seal selection flowchart for slurry, flowing, hot and high pressure service',
    'Diagram by Instrumentation Blog of a selection flow that matches process conditions to flush, in line, capillary, flanged or threaded diaphragm seals before choosing material and fill.',
    'Diaphragm Seal Selection Guide by Process Condition', s.svg())

s = S(440, 'Four common diaphragm seal designs: threaded, flanged, flush and in line, with the service each one suits')
s.head('Common Diaphragm Seal Designs Compared', A2)
des = [('Threaded', ['standard pipe', 'connections']), ('Flanged', ['high pressure,', 'large pipes']),
       ('Flush', ['viscous or', 'slurry media']), ('In line', ['continuous', 'flowing lines'])]
for i, (nm, ln) in enumerate(des):
    px = 30 + i * 187; w = 175; cx = px + w / 2
    rect(s, px, 58, w, 362, '#ffffff', A2, 2, 10)
    s.t(cx, 88, nm, 20, A2, 'bold')
    if nm == 'Threaded':
        rect(s, cx - 45, 110, 90, 60, '#cbd5e1', A2, 2, 6)
        zz(s, cx - 45, 170, cx + 45, 170, A, 8, 3, 0.02)
        rect(s, cx - 20, 172, 40, 50, '#e2e8f0', A2, 2, 0)
        for k in range(5): s.ln(cx - 20, 180 + k * 9, cx + 20, 186 + k * 9, A2, 1.5)
    elif nm == 'Flanged':
        rect(s, cx - 35, 110, 70, 50, '#cbd5e1', A2, 2, 6)
        rect(s, cx - 70, 160, 140, 22, '#94a3b8', A2, 2, 3)
        zz(s, cx - 45, 182, cx + 45, 182, A, 8, 3, 0.02)
        for dx in (-55, 55): circ(s, cx + dx, 171, 5, '#ffffff', A2, 1.5)
        rect(s, cx - 70, 186, 140, 36, '#bae6fd', A2, 2, 0)
    elif nm == 'Flush':
        rect(s, cx - 70, 120, 140, 102, '#bae6fd', A2, 2, 0)
        rect(s, cx - 70, 120, 140, 18, '#94a3b8', A2, 2, 0)
        rect(s, cx - 30, 102, 60, 18, '#cbd5e1', A2, 2, 3)
        zz(s, cx - 30, 138, cx + 30, 138, A, 6, 3, 0.02)
        s.t(cx, 190, 'vessel', 17, A2)
    else:
        rect(s, cx - 70, 130, 140, 70, '#cbd5e1', A2, 2, 6)
        rect(s, cx - 70, 145, 140, 40, '#bae6fd', A2, 2, 0)
        s.ar(cx - 60, 165, cx + 60, 165, A2, 2.5)
        zz(s, cx - 40, 147, cx + 40, 147, A, 8, 3, 0.02); zz(s, cx - 40, 183, cx + 40, 183, A, 8, 3, 0.02)
        rect(s, cx - 15, 104, 30, 26, '#cbd5e1', A2, 2, 3)
    for k, l2 in enumerate(ln): s.t(cx, 270 + k * 26, l2, 17, NAVY)
    rect(s, px + 15, 340, w - 30, 56, L, A, 1.5, 8)
    s.t(cx, 365, 'Diaphragm', 17, A, 'bold'); s.t(cx, 387, ['on thread', 'on flange', 'flush to wall', 'ring in pipe'][i], 17, A)
fig(slug, 'diaphragm-seal-designs-comparison-infographic',
    'Diaphragm seal designs compared: threaded, flanged, flush and in line types with uses',
    'Diagram by Instrumentation Blog comparing threaded, flanged, flush and in line diaphragm seal designs, showing where the diaphragm sits and the process each design suits best.',
    'Common Diaphragm Seal Designs', s.svg())

# ================= 7. Weigh feeder =================
slug = 'weigh-feeder-working-principle'
A, A2, L = '#4d7c0f', '#365314', '#f7fee7'
MAT = '#d6b98c'

s = S(560, 'Weigh feeder diagram comparing a loss in weight feeder with hopper on load cells and a weigh belt feeder with load cell and tachometer')
s.head('Weigh Feeder Types: Loss in Weight vs Weigh Belt', A2)
for px, ttl in ((30, 'Loss in weight (LIW) feeder'), (410, 'Weigh belt feeder (WBF)')):
    rect(s, px, 55, 360, 490, '#ffffff', A2, 2, 10); s.t(px + 180, 82, ttl, 18, A2, 'bold')
# LIW
px = 30
s.box(px + 100, 98, 140, 40, ['Refill valve'], '#fef3c7', '#b45309', size=17)
s.ar(px + 170, 138, px + 170, 160, '#b45309')
poly(s, [(px + 100, 162), (px + 240, 162), (px + 200, 280), (px + 140, 280)], '#f1f5f9', A2, 2.5)
poly(s, [(px + 112, 200), (px + 228, 200), (px + 200, 278), (px + 140, 278)], MAT, 'none', 0)
s.t(px + 170, 232, 'Hopper', 17, A2, 'bold')
rect(s, px + 120, 282, 200, 34, '#e2e8f0', A2, 2.5, 4)
zz(s, px + 130, 299, px + 300, 299, GREY, 12, 9, 0.02)
s.box(px + 20, 280, 90, 38, ['Motor'], '#ffffff', A2, size=17)
s.ar(px + 310, 316, px + 310, 372, '#92400e', 3)
s.t(px + 300, 396, 'To process', 17, '#92400e', 'bold')
s.ln(px + 110, 299, px + 120, 299, A2, 4)
for xx in (px + 120, px + 225):
    s.ln(xx, 318, xx, 360, A2, 2.5)
    poly(s, [(xx - 14, 360), (xx + 14, 360), (xx, 378)], '#fde68a', A2, 2)
s.t(px + 172, 398, 'Load cells', 17, A2, 'bold')
s.box(px + 40, 425, 280, 100, ['Controller', 'rate = weight loss per', 'second, sets screw speed'], L, A2, size=17)
s.pl([(px + 120, 380), (px + 120, 423)], A, 2, True, '5 4')
s.pl([(px + 60, 425), (px + 60, 320)], A, 2, True, '5 4')
# WBF
px = 410
poly(s, [(px + 70, 110), (px + 140, 110), (px + 120, 180), (px + 90, 180)], '#f1f5f9', A2, 2.5)
s.t(px + 105, 102, 'Inlet', 17, A2, 'bold')
circ(s, px + 60, 230, 22, '#ffffff', A2, 2.5); circ(s, px + 300, 230, 22, '#ffffff', A2, 2.5)
s.ln(px + 60, 208, px + 300, 208, A2, 3); s.ln(px + 60, 252, px + 300, 252, A2, 3)
poly(s, [(px + 85, 206), (px + 290, 206), (px + 290, 190), (px + 100, 186)], MAT, 'none', 0)
s.ar(px + 50, 275, px + 140, 275, A2, 2.5); s.t(px + 95, 298, 'belt travel', 17, GREY)
rect(s, px + 150, 196, 70, 10, 'none', RED, 2, 2, '4 3')
s.ln(px + 185, 252, px + 185, 318, A2, 2.5)
poly(s, [(px + 171, 318), (px + 199, 318), (px + 185, 336)], '#fde68a', A2, 2)
s.t(px + 185, 360, 'Load cell under', 17, A2, 'bold'); s.t(px + 185, 382, 'weigh section', 17, A2, 'bold')
circ(s, px + 300, 230, 9, '#fde68a', A2, 2)
s.t(px + 300, 176, 'Tacho', 17, A2, 'bold')
s.ln(px + 300, 182, px + 300, 205, A2, 1.5, '3 3')
s.box(px + 40, 425, 280, 100, ['Controller', 'rate = weight per length', 'times belt speed'], L, A2, size=17)
s.pl([(px + 185, 392), (px + 185, 423)], A, 2, True, '5 4')
s.pl([(px + 309, 230), (px + 340, 230), (px + 340, 475), (px + 322, 475)], A, 2, True, '5 4')
fig(slug, 'weigh-feeder-loss-in-weight-vs-belt-diagram',
    'Weigh feeder diagram: loss in weight hopper on load cells vs weigh belt with tachometer',
    'Diagram by Instrumentation Blog of a loss in weight feeder hopper on load cells beside a weigh belt feeder with a load cell under the weigh section and a belt speed tachometer.',
    'Loss-in-Weight vs Weigh Belt Feeder', s.svg())

s = S(600, 'Loss in weight feeder control flowchart with gravimetric control and the switch to volumetric mode during hopper refill')
s.head('Loss in Weight Feeder Control and Refill Flowchart', A2)
st = [['Weigh hopper, feeder and', 'material continuously'], ['Rate = weight loss', 'per unit time'],
      ['Compare with set rate', '(mass per unit time)'], ['Adjust screw speed', 'to hold the set rate']]
for i, ln in enumerate(st):
    y = 60 + i * 88
    s.box(60, y, 320, 64, ln, L, A2, size=17)
    s.ar(220, y + 64, 220, y + 86, A2)
s.dia(220, 460, 300, 96, ['Hopper at low', 'level?'], '#fff7e6', A2, 17)
s.pl([(70, 460), (30, 460), (30, 92), (58, 92)], GREY, 2.5); no(s, 40, 450)
s.ar(370, 460, 418, 460, A2); yes(s, 380, 450)
s.box(420, 418, 350, 84, ['Refill: hold screw speed,', 'switch to volumetric mode'], '#fef3c7', '#b45309', size=17)
s.ar(595, 418, 595, 352, '#b45309')
s.box(420, 284, 350, 66, ['Refill complete,', 'weight reading settles'], '#fef3c7', '#b45309', size=17)
s.ar(595, 284, 595, 218, '#b45309')
s.box(420, 150, 350, 66, ['Resume gravimetric', '(weight based) control'], '#ecfccb', GREEN, size=17)
s.pl([(595, 150), (595, 110), (382, 110)], GREEN, 2.5)
rect(s, 60, 540, 710, 46, '#ffffff', GREY, 1.5, 8)
s.t(415, 570, 'LIW accuracy about ±0.25 to 1% of set rate', 17, A2, 'bold')
fig(slug, 'weigh-feeder-loss-in-weight-control-flowchart',
    'Loss in weight feeder control flowchart with volumetric mode during hopper refill',
    'Diagram by Instrumentation Blog of loss in weight feeder control, from weighing the hopper and computing the loss rate to the volumetric hold during refill and return to gravimetric control.',
    'What is a Weigh Feeder?', s.svg())

s = S(520, 'Weigh belt feeder formula with worked example of 50 lb per ft at 300 ft per min and incline angle compensation at 30 degrees')
s.head('Weigh Belt Feeder Formula and Incline Correction', A2)
rect(s, 30, 60, 360, 330, L, A, 2.5, 10)
s.t(210, 94, 'Rate = weight per length', 19, A2, 'bold'); s.t(210, 120, '× belt speed', 19, A2, 'bold')
s.t(210, 166, 'Belt loading 50 lb/ft', 17, NAVY); s.t(210, 194, 'Belt speed 300 ft/min', 17, NAVY)
s.t(210, 230, '50 × 300', 18, NAVY, 'bold')
s.t(210, 280, '= 15,000 lb/min', 28, RED, 'bold')
s.t(210, 330, 'Totalizer: about 30,000', 17, GREY); s.t(210, 354, 'weight additions per minute', 17, GREY)
rect(s, 410, 60, 360, 330, '#ffffff', A2, 2, 10)
s.t(590, 92, 'Inclined belt at 30°', 19, A2, 'bold')
bx0, by0 = 450, 300; ang = math.radians(30); Lb = 280
bx1, by1 = bx0 + Lb * math.cos(ang), by0 - Lb * math.sin(ang)
s.ln(bx0, by0, bx1, by1, A2, 5)
s.ln(bx0, by0, bx0 + 170, by0, GREY, 1.5, '5 4')
path(s, f'M {bx0+90} {by0} A 90 90 0 0 0 {bx0+90*math.cos(ang):.1f} {by0-90*math.sin(ang):.1f}', GREY, 2)
s.t(bx0 + 98, by0 - 18, '30°', 17, GREY, 'bold', 'start')
mx, my = bx0 + 150 * math.cos(ang), by0 - 150 * math.sin(ang)
rect(s, mx - 18, my - 50, 36, 36, MAT, '#92400e', 2, 3)
s.ar(mx, my - 14, mx, my + 40, RED, 3); s.t(mx + 10, my + 34, 'W = 40 lb', 17, RED, 'bold', 'start')
s.t(590, 338, 'Scale reads 40 × 0.866', 17, NAVY); s.t(590, 364, '= 34.6 lb', 18, RED, 'bold')
rect(s, 30, 410, 740, 90, '#fef3c7', '#b45309', 2, 10)
s.t(400, 442, 'Correct the reading: divide by cos(angle)', 18, '#92400e', 'bold')
s.t(400, 472, 'Fixed angle: constant factor. Variable angle stacker: live angle compensator', 17, '#92400e')
fig(slug, 'weigh-feeder-belt-formula-incline-infographic',
    'Weigh belt feeder formula example: 50 lb/ft at 300 ft/min gives 15,000 lb/min',
    'Diagram by Instrumentation Blog of the weigh belt rate formula with the 15,000 lb per minute worked example and the cosine correction for a belt scale on a 30 degree incline.',
    'Weigh Belt Feeder Formula', s.svg())

# ================= 8. Hydrogen purity analyzer =================
slug = 'hydrogen-purity-analyzer-generator'
A, A2, L = '#db2777', '#831843', '#fdf2f8'

s = S(520, 'Hydrogen purity analyzer thermal conductivity Wheatstone bridge with measuring element in sample gas and reference element in sealed gas')
s.head('Hydrogen Purity Analyzer: Thermal Conductivity Bridge', A2)
T, Lf, R, B = (330, 110), (210, 260), (450, 260), (330, 410)
zz(s, *Lf, *T, A, 6, 10); zz(s, *T, *R, GREY, 6, 10)
zz(s, *Lf, *B, A2, 6, 10); zz(s, *B, *R, A2, 6, 10)
for p_ in (T, Lf, R, B): dot(s, *p_, A2, 6)
s.pl([(330, 110), (330, 85), (70, 85), (70, 238)], A2, 2.5, False)
s.pl([(70, 282), (70, 435), (330, 435), (330, 410)], A2, 2.5, False)
circ(s, 70, 260, 22, '#ffffff', A2, 2.5); s.ar(70, 274, 70, 246, A2, 2)
s.t(30, 478, 'Constant current supply', 17, A2, 'bold', 'start')
s.ln(210, 260, 310, 260, A2, 2.5); s.ln(350, 260, 450, 260, A2, 2.5)
circ(s, 330, 260, 20, '#fff7ed', '#c2410c', 2.5); s.t(330, 267, 'V', 18, '#c2410c', 'bold')
s.t(86, 140, 'Measuring element', 17, A, 'bold', 'start'); s.t(86, 162, 'in sample gas', 17, A, 'normal', 'start')
s.t(370, 140, 'Reference element', 17, GREY, 'bold', 'start'); s.t(394, 162, 'in sealed gas', 17, GREY, 'normal', 'start')
s.t(240, 370, 'R1 fixed', 17, A2, 'bold', 'end'); s.t(420, 370, 'R2 fixed', 17, A2, 'bold', 'start')
s.t(330, 300, 'bridge output', 17, '#c2410c', 'bold')
s.t(655, 76, 'Signal path', 18, A2, 'bold')
sp = [['More H2 cools the', 'element, R falls'], ['Bridge imbalance', 'gives a voltage'], ['Electronics linearise', 'to percent H2'], ['4 to 20 mA to DCS', 'plus alarm contacts']]
for i, ln in enumerate(sp):
    y = 92 + i * 100
    s.box(540, y, 230, 70, ln, L, A2, size=17)
    if i < 3: s.ar(655, y + 70, 655, y + 98, A2)
fig(slug, 'hydrogen-purity-analyzer-thermal-conductivity-bridge-diagram',
    'Hydrogen purity analyzer thermal conductivity Wheatstone bridge with sample and reference cells',
    'Diagram by Instrumentation Blog of the Wheatstone bridge inside a hydrogen purity analyzer, where hydrogen cools the measuring element and the bridge imbalance becomes a 4 to 20 mA signal.',
    'How a Hydrogen Purity Analyzer Measures', s.svg())

s = S(580, 'Generator hydrogen filling sequence with carbon dioxide purge and the analyzer mode used at each step')
s.head('Generator CO2 Purge and H2 Fill Sequence', A2)
s.t(240, 72, 'Filling step', 19, A2, 'bold'); s.t(640, 72, 'Analyzer mode', 19, '#0369a1', 'bold')
fl = [(['Admit CO2 at the bottom,', 'air leaves at the top'], ['Air in CO2', '0 to 100%']),
      (['Monitor until air is', 'almost fully displaced'], ['Air in CO2', '0 to 100%']),
      (['Admit H2 at the top,', 'CO2 leaves at the bottom'], ['H2 in CO2', '0 to 100%']),
      (['Monitor until H2 is', 'near full concentration'], ['H2 in CO2', '0 to 100%']),
      (['Raise pressure, switch', 'to purity mode'], ['H2 in air', '80 to 100%'])]
for i, (st_, md) in enumerate(fl):
    y = 86 + i * 88
    s.box(80, y, 330, 64, st_, L, A2, size=17); num(s, 52, y + 32, i + 1, A, 16)
    s.ar(410, y + 32, 518, y + 32, GREY, 2, '5 4')
    s.box(520, y, 240, 64, md, '#e0f2fe' if i < 4 else '#ecfccb', '#0369a1' if i < 4 else GREEN, size=17)
    if i < 4: s.ar(245, y + 64, 245, y + 86, A2)
rect(s, 30, 530, 740, 40, '#fef3c7', '#b45309', 2, 8)
s.t(400, 557, 'Before maintenance reverse it: CO2 displaces H2, then air displaces CO2', 17, '#92400e', 'bold')
fig(slug, 'hydrogen-purity-analyzer-co2-purge-sequence-flowchart',
    'Generator CO2 purge and hydrogen fill flowchart with analyzer mode at each step',
    'Diagram by Instrumentation Blog of the hydrogen cooled generator purge sequence, with carbon dioxide between air and hydrogen and the analyzer range selected at every step.',
    'Purging Sequence With Carbon Dioxide', s.svg())

s = S(560, 'Hydrogen purity linear estimate formula with 93.10 percent worked example and key generator hydrogen numbers')
s.head('Hydrogen Purity Formula and Key Numbers', A2)
rect(s, 30, 58, 740, 230, L, A, 2.5, 10)
s.t(400, 94, 'x (% H2) = (k mix minus k air) ÷ (k H2 minus k air) × 100', 18, A2, 'bold')
s.t(400, 130, 'k mix = 6.40, k H2 = 6.80, k air = 1.00 (relative to air)', 17, NAVY)
s.t(400, 164, '(6.40 minus 1.00) ÷ (6.80 minus 1.00) = 5.40 ÷ 5.80 = 0.9310', 17, NAVY)
s.t(400, 218, '93.10% H2, 6.90% air', 30, RED, 'bold')
s.t(400, 262, 'Linear teaching estimate; real analyzers use calibration curves', 17, GREY)
kn = [('6.80', ['H2 conductivity', 'vs air 1.00']), ('12%', ['windage rise per', '1% purity drop']),
      ('2100 kW', ['output loss,', '99% to 92%']), ('4 to 75%', ['H2 flammable', 'range in air'])]
for i, (b, ln) in enumerate(kn):
    card(s, 30 + i * 187, 310, 175, 130, b, ln, A2 if i < 3 else RED, '#ffffff', 26)
rect(s, 30, 462, 740, 80, '#ffffff', GREY, 1.5, 10)
s.t(400, 494, 'Low purity raises windage loss and cuts cooling.', 17, NAVY, 'bold')
s.t(400, 522, 'Moisture in the sample lowers the H2 reading.', 17, NAVY)
fig(slug, 'hydrogen-purity-analyzer-formula-key-numbers-infographic',
    'Hydrogen purity analyzer formula example giving 93.10 percent H2 with generator key numbers',
    'Diagram by Instrumentation Blog of the linear purity estimate from relative thermal conductivity, the 93.10 percent example, and windage, output loss and flammability figures.',
    'Purity Estimate Formula', s.svg())

# ================= 9. Electromagnetic flow meter =================
slug = 'electromagnetic-flow-meter-working-principle'
A, A2, L = '#059669', '#064e3b', '#ecfdf5'

s = S(560, 'Electromagnetic flow meter construction diagram, pipe cross section with field coils, magnetic field, electrodes, insulating liner and transmitter')
s.head('Electromagnetic Flow Meter Construction (Cross Section)', A2)
cx, cy = 290, 290
circ(s, cx, cy, 150, '#94a3b8', A2, 2.5)
circ(s, cx, cy, 138, '#fde68a', A2, 2)
circ(s, cx, cy, 124, '#dbeafe', A2, 2)
rect(s, 225, 92, 130, 40, '#fdba74', '#9a3412', 2.5, 6); rect(s, 225, 448, 130, 40, '#fdba74', '#9a3412', 2.5, 6)
s.t(290, 118, 'Coil', 17, '#9a3412', 'bold'); s.t(290, 474, 'Coil', 17, '#9a3412', 'bold')
for xx in (215, 365):
    s.ar(xx, 185, xx, 395, '#7c3aed', 2.5, '7 5')
s.t(225, 215, 'B', 19, '#7c3aed', 'bold', 'start')
circ(s, cx, cy, 20, '#ffffff', A2, 2.5); s.ln(cx - 14, cy - 14, cx + 14, cy + 14, A2, 2.5); s.ln(cx - 14, cy + 14, cx + 14, cy - 14, A2, 2.5)
s.t(cx, cy + 46, 'flow into', 17, A2, 'bold'); s.t(cx, cy + 68, 'the page', 17, A2, 'bold')
rect(s, 140, 280, 26, 20, '#475569', A2, 2, 2); rect(s, 414, 280, 26, 20, '#475569', A2, 2, 2)
s.t(cx, cy - 34, 'E induced', 17, RED, 'bold')
s.ar(cx - 60, cy - 30, 175, cy - 10, RED, 2); s.ar(cx + 60, cy - 30, 405, cy - 10, RED, 2)
s.pl([(140, 290), (100, 290), (100, 525), (640, 525), (640, 502)], RED, 2.5, False)
s.pl([(440, 290), (500, 290), (500, 470), (538, 470)], RED, 2.5, False)
s.box(540, 440, 230, 60, ['Transmitter', 'E to flow, 4 to 20 mA'], L, A2, size=17)
rect(s, 520, 70, 250, 340, '#ffffff', A2, 2, 10)
lg = [('#fdba74', 'Field coils, pulsed DC'), ('#7c3aed', 'Magnetic field B'), ('#475569', 'Electrodes sense E'),
      ('#fde68a', 'Insulating liner'), ('#dbeafe', 'Conductive liquid'), ('#94a3b8', 'Flow tube wall')]
for i, (c, ln) in enumerate(lg):
    y = 100 + i * 50
    rect(s, 538, y - 4, 26, 22, c, A2, 1.5, 3); s.t(576, y + 13, ln, 17, NAVY, 'normal', 'start')
fig(slug, 'electromagnetic-flow-meter-construction-diagram',
    'Electromagnetic flow meter construction diagram: coils, magnetic field, electrodes and liner',
    'Diagram by Instrumentation Blog of a magnetic flow meter cross section, with field coils above and below, electrodes on the pipe sides, the insulating liner and the transmitter.',
    'Construction of an Electromagnetic Flow Meter', s.svg())

s = S(580, 'Electromagnetic flow meter working flowchart from coil excitation and Faraday voltage to velocity, flow rate and output signal')
s.head('Electromagnetic Flow Meter Working Sequence', A2)
wk = [['Coils energised with pulsed', 'DC, field B across the pipe'], ['Conductive liquid flows', 'through the magnetic field'],
      ['Voltage E induced across', 'the electrodes (Faraday)'], ['E = B × D × V × k, so E', 'is proportional to velocity'],
      ['Transmitter: Q = A × V,', '4 to 20 mA, pulse, HART']]
for i, ln in enumerate(wk):
    y = 60 + i * 102
    s.box(80, y, 380, 72, ln, L if i != 3 else '#fef3c7', A2 if i != 3 else '#b45309', size=17); num(s, 52, y + 36, i + 1, A, 16)
    if i < 4: s.ar(270, y + 72, 270, y + 100, A2)
rect(s, 500, 60, 270, 276, '#ffffff', RED, 2, 10)
s.t(635, 92, 'Must be true', 19, RED, 'bold')
for i, ln in enumerate(['Liquid is conductive', 'Pipe runs completely full', 'B perpendicular to flow', 'Good grounding', 'No high point install']):
    s.t(520, 134 + i * 44, ln, 17, NAVY, 'normal', 'start'); dot(s, 512, 128 + i * 44, RED, 4)
rect(s, 500, 356, 270, 194, L, A, 2, 10)
s.t(635, 388, 'Not affected by', 19, A2, 'bold')
for i, ln in enumerate(['density', 'viscosity', 'pressure']):
    s.t(635, 426 + i * 34, ln, 17, NAVY)
fig(slug, 'electromagnetic-flow-meter-working-flowchart',
    'Electromagnetic flow meter working flowchart from Faraday voltage to flow rate output',
    'Diagram by Instrumentation Blog of the magnetic flow meter working sequence, from pulsed DC coils and the induced electrode voltage to Q equals A times V and the output signal.',
    'Working of an Electromagnetic Flow Meter', s.svg())

s = S(520, 'Magnetic flow meter formula card with worked example: 100 mm bore at 2 m/s gives 56.5 cubic metres per hour')
s.head('Magnetic Flow Meter Formula: Worked Example', A2)
fm_ = [('Voltage', 'E = k × B × D × v'), ('Velocity', 'v = E ÷ (k × B × D)'), ('Area', 'A = π × D² ÷ 4'), ('Flow', 'Q = A × v')]
for i, (n, f) in enumerate(fm_):
    y = 62 + i * 62
    rect(s, 30, y, 300, 50, L, A, 2, 8)
    s.t(45, y + 32, n, 17, A2, 'bold', 'start'); s.t(315, y + 32, f, 18, NAVY, 'bold', 'end')
rect(s, 360, 62, 410, 236, '#ffffff', A2, 2.5, 10)
s.t(565, 94, 'Bore D = 100 mm = 0.1 m, v = 2 m/s', 17, A2, 'bold')
s.t(565, 134, 'A = 3.1416 × 0.1² ÷ 4 = 0.007854 m²', 17, NAVY)
s.t(565, 172, 'Q = 0.007854 × 2 = 0.0157 m³/s', 17, NAVY)
s.t(565, 210, 'Q = 0.0157 × 3600', 17, NAVY)
s.t(565, 268, '= 56.5 m³/h', 30, RED, 'bold')
rect(s, 30, 322, 740, 176, '#ffffff', GREY, 1.5, 10)
s.t(400, 352, 'E grows in a straight line with velocity', 18, A2, 'bold')
gx0, gy0, gx1, gy1 = 180, 470, 620, 380
s.ar(gx0, gy0, gx1 + 20, gy0, GREY, 2); s.ar(gx0, gy0, gx0, gy1 - 10, GREY, 2)
s.ln(gx0, gy0, gx1, gy1 + 5, A, 4)
s.t(gx1 + 30, gy0 + 6, 'v', 17, GREY, 'bold', 'start'); s.t(gx0 - 10, gy1 + 6, 'E', 17, GREY, 'bold', 'end')
s.t(700, 420, 'linear', 17, A, 'bold'); s.t(700, 442, 'output', 17, A, 'bold')
fig(slug, 'electromagnetic-flow-meter-formula-worked-example',
    'Magnetic flow meter formula worked example: 100 mm bore at 2 m/s gives 56.5 m3/h',
    'Diagram by Instrumentation Blog of the magnetic flow meter formulas and the article worked example, a 0.1 m bore at 2 metres per second giving 56.5 cubic metres per hour.',
    'Magnetic Flow Meter Working Principle in Formula Form', s.svg())

# ================= 10. Difference between AC and DC =================
slug = 'difference-between-ac-and-dc'
A, A2, L = '#4338ca', '#312e81', '#eef2ff'

s = S(500, 'AC sine waveform at 50 Hz with a 20 ms cycle compared with a steady 24 V DC line')
s.head('AC vs DC Waveform: 50 Hz Sine vs 24 V DC', A2)
x0, x1 = 110, 740
s.t(30, 84, 'AC', 22, A, 'bold', 'start')
ay = 175
s.ln(x0, ay, x1, ay, GREY, 1.5); s.ln(x0, 80, x0, 270, GREY, 1.5)
pts = [(round(x0 + i * (x1 - x0) / 400, 1), round(ay - 80 * math.sin(2 * math.pi * 2 * i / 400), 1)) for i in range(401)]
s.pl(pts, A, 3.5, False)
xc = x0 + (x1 - x0) / 2
s.ln(xc, 262, xc, 278, A2, 2); s.ln(x0, 262, x0, 278, A2, 2)
s.ar(x0 + 4, 270, xc - 4, 270, A2, 2); s.ar(xc - 4, 270, x0 + 4, 270, A2, 2)
s.t((x0 + xc) / 2, 296, 'one cycle = 1/50 s = 20 ms', 17, A2, 'bold')
s.t(x0 + (x1 - x0) / 8, 82, 'one direction', 17, GREEN, 'bold')
s.t(x0 + 3 * (x1 - x0) / 8, 215, 'reversed', 17, RED, 'bold')
s.t(30, 352, 'DC', 22, '#b45309', 'bold', 'start')
dy0 = 450
s.ln(x0, dy0, x1, dy0, GREY, 1.5); s.ln(x0, 330, x0, dy0, GREY, 1.5)
s.ln(x0, 370, x1, 370, '#b45309', 4)
s.t(x0 - 8, 376, '24 V', 17, '#b45309', 'bold', 'end'); s.t(x0 - 8, dy0 + 6, '0', 17, GREY, 'normal', 'end')
s.t(425, 410, 'steady, one direction, zero frequency', 17, '#b45309', 'bold')
s.t(x1, dy0 + 28, 'time', 17, GREY, 'normal', 'end')
fig(slug, 'difference-between-ac-and-dc-waveform-diagram',
    'Difference between AC and DC waveform: 50 Hz sine wave vs steady 24 V DC line',
    'Diagram by Instrumentation Blog of an AC sine wave at 50 Hz, one cycle every 20 ms with the current reversing each half cycle, beside a steady 24 V DC supply.',
    'What is AC (Alternating Current)?', s.svg())

s = S(560, 'Flowchart of how AC and DC work together in industry from power station transmission to motors, 24 V DC control and solar inverters')
s.head('How Industry Uses AC and DC Together', A2)
ch = [['Power station', 'AC generator'], ['Transformer', 'steps it up'], ['Long distance', 'AC transmission'], ['Transformer', 'steps it down']]
for i, ln in enumerate(ch):
    x = 30 + i * 190
    s.box(x, 70, 170, 70, ln, L, A2, size=17)
    if i < 3: s.ar(x + 170, 105, x + 188, 105, A2)
s.ar(685, 140, 685, 168, A2)
s.box(470, 170, 300, 64, ['Plant AC supply', 'panel and MCC'], L, A2, size=18)
s.pl([(560, 234), (560, 270), (180, 270), (180, 298)], A2, 2.5)
s.ar(680, 234, 680, 298, A2)
s.box(560, 300, 210, 90, ['AC loads', 'motors, pumps,', 'compressors'], '#e0e7ff', A, size=17)
s.box(60, 300, 240, 70, ['Rectifier power', 'supply, AC to DC'], '#fef3c7', '#b45309', size=17)
s.ar(180, 370, 180, 400, '#b45309')
s.box(60, 402, 240, 60, ['24 V DC'], '#fef3c7', '#b45309', size=20)
s.ar(180, 462, 180, 488, '#b45309')
s.box(30, 490, 300, 60, ['PLC, transmitters,', 'sensors, relays'], '#ffedd5', '#b45309', size=17)
s.box(400, 420, 170, 70, ['Solar panels', 'make DC'], '#fef3c7', '#b45309', size=17)
s.ar(570, 455, 598, 455, '#b45309')
s.box(600, 420, 170, 70, ['Inverter', 'DC to AC'], '#e0e7ff', A, size=17)
s.t(585, 520, 'Batteries and UPS also', 17, GREY, 'bold'); s.t(585, 542, 'store energy as DC', 17, GREY, 'bold')
fig(slug, 'difference-between-ac-and-dc-industrial-use-flowchart',
    'Flowchart of AC and DC in industry: transmission, motors, 24 V DC control, solar inverter',
    'Diagram by Instrumentation Blog of how a plant uses both supplies, AC from the grid for motors and a rectifier making 24 V DC for PLCs and transmitters, plus solar DC through an inverter.',
    'Why Industries Use Both AC and DC Together', s.svg())

s = S(480, 'Difference between AC and DC comparison table: direction, waveform, frequency, transmission, storage and typical use')
s.head('Difference Between AC and DC: Comparison Table', A2)
cols = [(200, 'Feature'), (270, 'AC'), (270, 'DC')]
rows = [('Direction', 'Keeps reversing', 'One fixed direction'), ('Waveform', 'Sine wave', 'Straight, constant'),
        ('Frequency', '50 Hz India, 60 Hz others', 'Zero'), ('Transmission', 'Easy to step up or down', 'Not used for basic grids'),
        ('Storage', 'Cannot be stored directly', 'Stored in batteries'), ('Typical use', 'Motors, power systems', 'PLCs, 24 V DC circuits')]
table(s, 30, 60, cols, rows, A, A2, L, 52)
s.t(400, 455, 'AC is a two way road, DC is a one way road', 18, A, 'bold')
fig(slug, 'difference-between-ac-and-dc-comparison-chart',
    'Difference between AC and DC comparison chart: direction, frequency, transmission, storage, use',
    'Diagram by Instrumentation Blog comparing AC and DC by current direction, waveform, frequency, transmission, storage and typical industrial use, such as motors and 24 V DC PLC circuits.',
    'Understanding the Difference Between AC and DC', s.svg())

main()
