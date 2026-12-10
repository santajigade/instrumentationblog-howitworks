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


# ================= 1. Test uncertainty ratio =================
slug = 'test-uncertainty-ratio-tur-calibration'
A, A2, L = '#0f766e', '#134e4a', '#f0fdfa'

s = S(520, 'Test uncertainty ratio guard band diagram: tolerance plus or minus 0.10 bar, U 0.02 bar, acceptance limit plus or minus 0.080 bar')
s.head('TUR Guard Band: Tolerance and Acceptance Limits', A2)
x0, x1 = 100, 700          # minus 0.10 .. plus 0.10 bar, 3000 px per bar
def X(v): return 400 + v * 3000
yb = 200
rect(s, X(-0.10), yb, 600, 70, '#fef3c7', '#b45309', 2, 0)
rect(s, X(-0.08), yb, 480, 70, '#ccfbf1', A2, 2, 0)
lab(s, 400, yb + 42, 'Pass zone (guarded acceptance)', A2, 'middle', 18, 'bold')
lab(s, X(-0.09), yb + 42, 'w', '#b45309', 'middle', 18, 'bold')
lab(s, X(0.09), yb + 42, 'w', '#b45309', 'middle', 18, 'bold')
rect(s, 20, yb, X(-0.10) - 20, 70, '#fee2e2', RED, 2, 0)
rect(s, X(0.10), yb, 780 - X(0.10), 70, '#fee2e2', RED, 2, 0)
lab(s, 60, yb + 42, 'Fail', RED, 'middle', 18, 'bold')
lab(s, 740, yb + 42, 'Fail', RED, 'middle', 18, 'bold')
# axis
s.ln(20, 330, 780, 330, INK, 2)
for v, t in [(-0.10, '0.10'), (-0.08, '0.08'), (0, '0'), (0.08, '0.08'), (0.10, '0.10')]:
    s.ln(X(v), 322, X(v), 338, INK, 2)
for v, t in [(-0.10, 'minus 0.10'), (0, '0'), (0.10, 'plus 0.10')]:
    lab(s, X(v), 362, t, INK, 'middle', 17, 'bold')
lab(s, X(-0.08) + 6, 312, 'minus 0.08', A2, 'start', 17)
lab(s, X(0.08) - 6, 312, 'plus 0.08', A2, 'end', 17)
lab(s, 400, 392, 'Reading error, bar', INK, 'middle', 17)
# callouts top
s.ln(X(-0.10), 120, X(-0.10), yb, '#b45309', 2, '5 4')
s.ln(X(0.10), 120, X(0.10), yb, '#b45309', 2, '5 4')
s.ar(400, 110, X(-0.10) + 4, 110, '#b45309', 2); s.ar(400, 110, X(0.10) - 4, 110, '#b45309', 2)
rect(s, 270, 72, 260, 30, '#ffffff', '#ffffff', 0)
lab(s, 400, 94, 'Tolerance span 0.20 bar', '#b45309', 'middle', 18, 'bold')
s.ln(X(-0.08), 150, X(-0.08), yb, A2, 2, '5 4'); s.ln(X(0.08), 150, X(0.08), yb, A2, 2, '5 4')
s.ar(400, 166, X(-0.08) + 4, 166, A2, 2); s.ar(400, 166, X(0.08) - 4, 166, A2, 2)
rect(s, 270, 136, 260, 26, '#ffffff', '#ffffff', 0)
lab(s, 400, 156, 'Acceptance limit ± 0.080 bar', A2, 'middle', 18, 'bold')
s.box(20, 414, 760, 90, ['Guarded acceptance under ILAC G8', 'Guard band w = U = 0.02 bar, so acceptance limit = T minus U', 'Lower false accept risk, but more false rejects'], L, A2, size=17)
fig(slug, 'test-uncertainty-ratio-guard-band-acceptance-limit-diagram',
    'Test uncertainty ratio guard band diagram with tolerance, acceptance limit and fail zones',
    'Diagram by Instrumentation Blog of guarded acceptance: a plus or minus 0.10 bar tolerance with a 0.02 bar guard band leaves an acceptance limit of plus or minus 0.080 bar.',
    'ILAC G8 Decision Rules and Guard Banding', s.svg())

s = S(600, 'TUR calibration decision flowchart: tolerance, full uncertainty budget, TUR check against 4 to 1, guard band and decision rule')
s.head('TUR Calibration Decision Flowchart', A2)
s.box(170, 54, 460, 52, ['1. Take tolerance ± T from the datasheet'], L, A2, size=17)
s.ar(400, 106, 400, 122)
s.box(110, 124, 580, 72, ['2. Build expanded uncertainty U, k = 2', 'reference, resolution, repeatability, environment'], L, A2, size=17)
s.ar(400, 196, 400, 212)
s.box(170, 214, 460, 52, ['3. TUR = span ÷ 2U = T ÷ U'], L, A2, size=17)
s.ar(400, 266, 400, 282)
s.dia(400, 326, 240, 84, ['TUR 4:1', 'or better?'], '#fff7e6', A2, 17)
s.pl([(280, 326), (130, 326), (130, 384)]); lab(s, 205, 316, 'Yes', GREEN, 'middle', 17, 'bold')
s.pl([(520, 326), (670, 326), (670, 384)]); lab(s, 595, 316, 'No', RED, 'middle', 17, 'bold')
s.box(10, 386, 250, 96, ['Simple acceptance', 'Pass inside tolerance,', 'check near limit readings'], '#ecfdf5', GREEN, size=17)
s.box(500, 386, 280, 96, ['Better standard,', 'cut uncertainty sources', 'or guard band w = U'], '#fff1f2', RED, size=17)
s.pl([(130, 482), (130, 520), (290, 520)]); s.pl([(640, 482), (640, 520), (510, 520)])
s.box(290, 496, 220, 50, ['4. State decision rule'], A, A2, '#ffffff', 17)
lab(s, 400, 578, 'ILAC G8: agree the rule with the customer and report it', A2, 'middle', 17, 'bold')
fig(slug, 'test-uncertainty-ratio-calibration-decision-flowchart',
    'TUR calibration flowchart from tolerance and uncertainty budget to 4:1 check and decision rule',
    'Diagram by Instrumentation Blog of the TUR workflow: tolerance, full expanded uncertainty, TUR against the 4:1 target, then simple acceptance or guard banding and a stated decision rule.',
    '5 Smart Rules for Using TUR', s.svg())

s = S(560, 'Test uncertainty ratio formula card with worked example 5 to 1 and key numbers of the 4 to 1 rule')
s.head('TUR Formula, Worked Example and Key Numbers', A2)
card(s, 25, 60, 370, ['Tolerance ± 0.10 bar', 'U = 0.02 bar at k = 2', 'TUR = 0.20 ÷ (2 × 0.02)', '*TUR = 5.00:1, meets 4:1', 'Limit = 0.10 minus 0.02', '*Acceptance ± 0.080 bar'], A2, L, 18, 32, 'Worked example')
card(s, 410, 60, 365, ['TUR = span ÷ (2 × U)', 'for ± T: TUR = T ÷ U', 'TAR uses the reference', 'accuracy only, so TUR', 'is usually lower and', 'more realistic'], A2, L, 18, 32, 'Formula')
vals = [('25 %', 'Z540 1 limit on', 'standards = 4:1'), ('< 1 %', 'false accept', 'risk at 4:1'), ('2 %', 'max false accept', 'Z540.3 clause 5.3'), ('50 %', 'false accept risk', 'reading at limit')]
for i, (v, a, b) in enumerate(vals):
    x = 25 + i * 190
    rect(s, x, 340, 175, 150, '#ffffff', A, 2.5, 12)
    lab(s, x + 87.5, 388, v, A, 'middle', 30, 'bold')
    lab(s, x + 87.5, 428, a, INK, 'middle', 17)
    lab(s, x + 87.5, 452, b, INK, 'middle', 17)
lab(s, 400, 530, 'A higher TUR lowers false accepts and false rejects together', A2, 'middle', 18, 'bold')
fig(slug, 'test-uncertainty-ratio-formula-example-infographic',
    'Test uncertainty ratio formula example: 0.10 bar tolerance and 0.02 bar uncertainty give 5:1',
    'Diagram by Instrumentation Blog of the TUR formula with the article example, a 5.00:1 ratio and 0.080 bar acceptance limit, plus the 25 percent, 1, 2 and 50 percent figures.',
    'TUR Formula and Example', s.svg())

# ================= 2. BJT currents and voltages =================
slug = 'bjt-currents-and-voltages-explained'
A, A2, L = '#4338ca', '#312e81', '#eef2ff'

def arrowhead(s, x, y, dx, dy, c, sz=13):
    m = math.hypot(dx, dy); ux, uy = dx / m, dy / m; px, py = -uy, ux
    pts = [(x, y), (x - ux * sz + px * sz * 0.5, y - uy * sz + py * sz * 0.5), (x - ux * sz - px * sz * 0.5, y - uy * sz - py * sz * 0.5)]
    poly(s, pts, c, c, 1)

s = S(540, 'NPN BJT construction with emitter, base and collector regions and symbol with base, collector and emitter currents')
s.head('NPN BJT Construction, Currents and Voltages', A2)
# construction strip
lab(s, 190, 76, 'Construction', A2, 'middle', 19, 'bold')
rect(s, 40, 100, 120, 120, '#c7d2fe', A2, 2.5)
rect(s, 160, 100, 36, 120, '#fde68a', '#b45309', 2.5)
rect(s, 196, 100, 150, 120, '#e0e7ff', A2, 2.5)
lab(s, 100, 156, 'N+', A2, 'middle', 22, 'bold'); lab(s, 100, 182, 'Emitter', INK, 'middle', 17)
lab(s, 178, 166, 'P', '#b45309', 'middle', 22, 'bold')
lab(s, 271, 156, 'N', A2, 'middle', 22, 'bold'); lab(s, 271, 182, 'Collector', INK, 'middle', 17)
s.ln(178, 220, 178, 250, '#b45309', 2.5); lab(s, 178, 272, 'Base', '#b45309', 'middle', 17, 'bold')
s.box(30, 300, 330, 200, ['Doping and size', 'Emitter: heavily doped,', 'injects carriers', 'Base: very thin, lightly', 'doped, few recombine', 'Collector: moderate doping,', 'largest, handles heat'], L, A2, size=17)
# symbol
cx, cy = 590, 290
circ(s, cx, cy, 95, '#ffffff', A2, 2.5)
s.ln(555, 235, 555, 345, INK, 6)
s.ln(410, 290, 555, 290, INK, 3)
s.pl([(555, 262), (625, 222), (625, 90)], INK, 3, False)
s.pl([(555, 318), (625, 358), (625, 470)], INK, 3, False)
arrowhead(s, 618, 354, 70, 40, INK, 16)
lab(s, 402, 296, 'B', INK, 'end', 20, 'bold'); lab(s, 642, 100, 'C', INK, 'start', 20, 'bold'); lab(s, 642, 470, 'E', INK, 'start', 20, 'bold')
# current arrows
s.ar(422, 270, 482, 270, A, 3); lab(s, 448, 256, 'IB 0.5 mA', A, 'middle', 17, 'bold')
s.ar(665, 140, 665, 200, A, 3); lab(s, 680, 176, 'IC 60 mA', A, 'start', 17, 'bold')
s.ar(665, 400, 665, 460, A, 3); lab(s, 680, 436, 'IE 60.5 mA', A, 'start', 17, 'bold')
# VBE
lab(s, 455, 340, 'VBE about', '#b45309', 'middle', 17, 'bold')
lab(s, 455, 362, '0.7 V', '#b45309', 'middle', 17, 'bold')
s.box(420, 486, 360, 44, ['IE = IB + IC, β = IC ÷ IB = 120'], A, A2, '#ffffff', 17)
fig(slug, 'bjt-currents-and-voltages-npn-construction-diagram',
    'BJT currents and voltages diagram of an NPN transistor with IB, IC, IE and VBE',
    'Diagram by Instrumentation Blog of NPN BJT construction and its symbol with base current 0.5 mA, collector current 60 mA, emitter current 60.5 mA and VBE about 0.7 V.',
    'The Three BJT Currents', s.svg())

s = S(580, 'BJT operating regions flowchart: cutoff, active and saturation from base emitter and collector base junction bias')
s.head('BJT Operating Region Flowchart', A2)
s.box(200, 56, 400, 52, ['Check the junction voltages'], L, A2, size=18)
s.ar(400, 108, 400, 124)
s.dia(400, 172, 340, 92, ['Base emitter junction', 'forward biased?'], '#fff7e6', A2, 17)
s.pl([(230, 172), (140, 172), (140, 214)]); lab(s, 185, 162, 'No', RED, 'middle', 17, 'bold')
s.box(20, 216, 240, 110, ['Cutoff', 'IC about zero', 'Switch OFF'], '#f3f4f6', GREY, size=18)
s.ar(400, 218, 400, 262); lab(s, 412, 246, 'Yes, VBE 0.7 V', GREEN, 'start', 17, 'bold')
s.dia(400, 312, 340, 92, ['Collector base junction', 'reverse biased?'], '#fff7e6', A2, 17)
s.pl([(400, 358), (400, 400), (240, 400), (240, 418)]); lab(s, 320, 390, 'Yes', GREEN, 'middle', 17, 'bold')
s.pl([(570, 312), (650, 312), (650, 418)]); lab(s, 610, 302, 'No', RED, 'middle', 17, 'bold')
s.box(80, 420, 320, 120, ['Active region', 'IC = β × IB', 'Linear amplifier'], '#ecfdf5', GREEN, size=18)
s.box(450, 420, 330, 120, ['Saturation', 'Both junctions forward', 'VCE(sat) about 0.2 V', 'Switch ON'], L, A2, size=18)
fig(slug, 'bjt-currents-and-voltages-operating-regions-flowchart',
    'BJT operating regions flowchart for cutoff, active and saturation from junction bias',
    'Diagram by Instrumentation Blog of how junction bias sets the BJT region: cutoff as switch OFF, active region as amplifier with IC equal to beta times IB, saturation as switch ON.',
    'BJT Operating Regions', s.svg())

s = S(540, 'BJT current calculation example: beta 120, IB 0.5 mA gives IC 60 mA and IE 60.5 mA')
s.head('BJT Current Calculation: β = 120, IB = 0.5 mA', A2)
card(s, 25, 60, 360, ['Given β = 120, IB = 0.5 mA', 'IC = β × IB = 120 × 0.5', '*IC = 60 mA', 'IE = IC + IB = 60 + 0.5', '*IE = 60.5 mA'], A2, L, 18, 34, 'Worked example')
card(s, 405, 60, 370, ['IE = IC + IB (KCL)', 'β = IC ÷ IB', 'IC = β × IB', 'VBE about 0.7 V (silicon)', 'VCE(sat) about 0.2 V'], A2, L, 18, 34, 'Key relationships')
# bar chart of currents
k = 8.5
for i, (nm, v, c) in enumerate([('IB', 0.5, '#b45309'), ('IC', 60, A), ('IE', 60.5, A2)]):
    y = 330 + i * 56
    lab(s, 110, y + 26, nm, c, 'end', 19, 'bold')
    rect(s, 125, y, max(v * k, 4), 38, c, c, 1, 4)
    lab(s, 125 + max(v * k, 4) + 12, y + 26, f'{v} mA', c, 'start', 18, 'bold')
lab(s, 400, 515, 'Design with the minimum β from the datasheet, β varies with temperature', A2, 'middle', 17, 'bold')
fig(slug, 'bjt-currents-and-voltages-calculation-example-infographic',
    'BJT current calculation example with beta 120: IC 60 mA and IE 60.5 mA',
    'Diagram by Instrumentation Blog of the worked BJT example: beta 120 and base current 0.5 mA give collector current 60 mA and emitter current 60.5 mA.',
    'Practical Example of BJT Current Calculation', s.svg())

# ================= 3. Level measurement in slurries =================
slug = 'level-measurement-in-slurries'
A, A2, L = '#a16207', '#713f12', '#fefce8'

s = S(560, 'Settled slurry tank with clear liquid, mixed slurry and settled solids layers, nucleonic gauge, radar and DP transmitter')
s.head('Slurry Tank Layers and Level Sensor Positions', A2)
tx, tw, ty, th = 250, 260, 120, 360
rect(s, tx, ty, tw, th, '#f9fafb', GREY, 3, 0)
rect(s, tx + 2, 210, tw - 4, 70, '#dbeafe', '#dbeafe', 0)
rect(s, tx + 2, 280, tw - 4, 110, '#fde68a', '#fde68a', 0)
rect(s, tx + 2, 390, tw - 4, 88, '#a16207', '#a16207', 0)
s.ln(tx, 210, tx + tw, 210, BLUE, 2.5)
lab(s, 380, 252, 'Clear liquid or froth', BLUE, 'middle', 17, 'bold')
lab(s, 380, 330, 'Mixed slurry,', A2, 'middle', 17, 'bold')
lab(s, 380, 354, 'density varies', A2, 'middle', 17)
lab(s, 380, 432, 'Settled solids,', '#ffffff', 'middle', 17, 'bold')
lab(s, 380, 456, 'highest density', '#ffffff', 'middle', 17)
# radar on top
rect(s, 355, 80, 50, 40, L, A2, 2.5, 4)
s.ar(380, 124, 380, 204, BLUE, 2, '6 4')
lab(s, 412, 106, 'Radar', A2, 'start', 17, 'bold')
lab(s, 412, 160, 'sees top surface only', INK, 'start', 17)
# nucleonic
rect(s, 190, 220, 44, 120, '#fee2e2', RED, 2.5, 4)
lab(s, 212, 286, 'S', RED, 'middle', 20, 'bold')
rect(s, 526, 220, 44, 120, '#fee2e2', RED, 2.5, 4)
lab(s, 548, 286, 'D', RED, 'middle', 20, 'bold')
lab(s, 175, 260, 'Gamma', RED, 'end', 17, 'bold'); lab(s, 175, 284, 'source', RED, 'end', 17, 'bold')
lab(s, 585, 260, 'Detector,', RED, 'start', 17, 'bold'); lab(s, 585, 284, 'no wetted', RED, 'start', 17); lab(s, 585, 308, 'contact', RED, 'start', 17)
# DP at base
s.ln(tx + tw, 462, 590, 462, INK, 4)
rect(s, 590, 436, 80, 52, L, A2, 2.5, 6)
lab(s, 630, 468, 'DP', A2, 'middle', 18, 'bold')
lab(s, 630, 512, 'Hydrostatic DP', A2, 'middle', 17, 'bold')
lab(s, 630, 536, 'sees total weight', INK, 'middle', 17)
lab(s, 120, 420, 'Density', A2, 'middle', 17, 'bold'); lab(s, 120, 444, 'rises with', A2, 'middle', 17); lab(s, 120, 468, 'depth', A2, 'middle', 17)
s.ar(120, 330, 120, 398, A2, 2.5)
lab(s, 380, 512, 'Settled slurry tank', INK, 'middle', 17, 'bold')
fig(slug, 'level-measurement-in-slurries-settled-tank-layers-diagram',
    'Level measurement in slurries diagram of a settled tank with radar, gamma gauge and DP transmitter',
    'Diagram by Instrumentation Blog of a settled slurry tank with clear liquid, mixed slurry and settled solids, and what radar, a nucleonic gauge and a DP transmitter each see.',
    'Cause 1 in Detail: How Settling Distorts a Level Reading', s.svg())

s = S(572, 'Slurry level sensor selection flowchart in six steps from solids data to inspection schedule')
s.head('Slurry Level Sensor Selection Flowchart', A2)
steps = [('1. Characterize the solids', 'percent solids, particle size, hardness, SG'),
         ('2. Confirm settling behavior', 'how fast solids settle when flow stops'),
         ('3. Weigh abrasion against budget', 'nucleonic vs repeated probe replacement'),
         ('4. Plan density compensation', 'verify slurry density regularly for DP'),
         ('5. Account for surface turbulence', 'can radar or ultrasonic see through froth?'),
         ('6. Schedule inspection and cleaning', 'buildup, wear, settled solids')]
y = 54
for i, (a, b) in enumerate(steps):
    fillc = A if i == 5 else L
    tc = '#ffffff' if i == 5 else A2
    s.box(130, y, 540, 70, [a, b], fillc, A2, tc, 17)
    if i < 5: s.ar(400, y + 70, 400, y + 84)
    y += 86
fig(slug, 'level-measurement-in-slurries-sensor-selection-flowchart',
    'Slurry level sensor selection flowchart in six steps from solids data to inspection',
    'Diagram by Instrumentation Blog of the six step slurry level sensor selection: solids data, settling, abrasion versus budget, density compensation, surface turbulence and inspection.',
    'A Step-by-Step Approach to Selecting a Slurry Level Sensor', s.svg())

s = S(560, 'Slurry density hydrostatic level example: 35 percent solids, SG 1.2827, 50 kPa gives 3.974 m versus 5.097 m with water density')
s.head('Slurry Density and DP Level Worked Example', A2)
card(s, 25, 60, 420, ['Cw 35 %, SGs 2.7, SGl 1.0, P 50 kPa', 'SG = 100 ÷ (35 ÷ 2.7 + 65 ÷ 1.0)', 'SG = 100 ÷ 77.96 = 1.2827', 'ρ = 1282.7 kg/m³', 'h = 50000 ÷ (1282.7 × 9.81)', '*True level h = 3.974 m'], A2, L, 18, 32, 'Step by step')
card(s, 465, 60, 310, ['Same 50 kPa with', 'water density 1000', 'h = 50000 ÷ 9810', '*h = 5.097 m', '*Over 1 m too high'], A2, '#fff1f2', 18, 32, 'Wrong assumption')
k = 95
x0 = 200
for i, (nm, v, c) in enumerate([('Slurry SG 1.2827', 3.974, A), ('Water SG 1.0', 5.097, RED)]):
    y = 352 + i * 64
    lab(s, x0 - 12, y + 28, nm, c, 'end', 17, 'bold')
    rect(s, x0, y, v * k, 42, c, c, 1, 4)
    lab(s, x0 + v * k + 10, y + 28, f'{v} m', c, 'start', 18, 'bold')
s.ln(x0, 488, x0 + 5 * k, 488, INK, 2)
for m in range(6):
    s.ln(x0 + m * k, 488, x0 + m * k, 496, INK, 2); lab(s, x0 + m * k, 516, str(m), INK, 'middle', 17)
lab(s, 400, 548, 'Calculated level, m, for the same 50 kPa DP reading', INK, 'middle', 17)
fig(slug, 'level-measurement-in-slurries-density-dp-example-infographic',
    'Slurry density DP level example: 35 percent solids gives 3.974 m, water density 5.097 m',
    'Diagram by Instrumentation Blog of the worked slurry example: 35 percent solids by weight gives SG 1.2827, so 50 kPa means 3.974 m, not the 5.097 m from water density.',
    'Let Us Take an Example', s.svg())

# ================= 4. Thermowell failure =================
slug = 'thermowell-failure-causes-and-fixes'
A, A2, L = '#be123c', '#881337', '#fff1f2'

s = S(560, 'Thermowell failure by vortex induced vibration: side view with tip deflection and root crack, top view with alternating vortex shedding')
s.head('Thermowell Failure by Vortex Induced Vibration', A2)
lab(s, 190, 76, 'Side view', A2, 'middle', 19, 'bold')
rect(s, 30, 170, 330, 300, '#eff6ff', '#eff6ff', 0)
s.ln(30, 170, 360, 170, INK, 4); s.ln(30, 470, 360, 470, INK, 4)
rect(s, 150, 112, 100, 24, '#d1d5db', INK, 2.5)
rect(s, 172, 136, 56, 34, '#e5e7eb', INK, 2.5)
# ghost deflected wells
for dx in (-22, 22):
    poly(s, [(182, 170), (218, 170), (210 + dx, 400), (190 + dx, 400)], 'none', GREY, 1.5)
poly(s, [(182, 170), (218, 170), (210, 400), (190, 400)], '#cbd5e1', INK, 2.5)
s.ar(176, 418, 150, 418, A, 2.5); s.ar(224, 418, 250, 418, A, 2.5)
lab(s, 200, 448, 'Tip deflection', A, 'middle', 17, 'bold')
s.pl([(222, 178), (236, 186), (226, 192), (242, 200)], RED, 3, False)
lab(s, 248, 206, 'Root crack', RED, 'start', 17, 'bold')
for y in (250, 330):
    s.ar(45, y, 120, y, BLUE, 3)
lab(s, 82, 300, 'Flow', BLUE, 'middle', 17, 'bold')
lab(s, 290, 135, 'Flange', INK, 'start', 17)
# top view
lab(s, 585, 76, 'Top view of the shank', A2, 'middle', 19, 'bold')
rect(s, 390, 100, 390, 370, '#eff6ff', BLUE, 2, 8)
circ(s, 470, 285, 30, '#cbd5e1', INK, 2.5)
s.ar(400, 285, 432, 285, BLUE, 3)
def vortex(cx, cy, cw):
    circ(s, cx, cy, 24, 'none', A, 2.5); circ(s, cx, cy, 11, 'none', A, 2)
    arrowhead(s, cx + (8 if cw else -8), cy - 24, 1 if cw else -1, 0, A, 13)
vortex(560, 245, True); vortex(640, 325, False); vortex(720, 245, True)
s.pl([(498, 272), (538, 252)], A, 1.5, False, '4 4'); s.pl([(498, 298), (616, 328)], A, 1.5, False, '4 4')
s.ar(470, 245, 470, 196, A2, 3); s.ar(470, 325, 470, 374, A2, 3)
lab(s, 470, 186, 'Side force', A2, 'middle', 17, 'bold')
lab(s, 470, 400, 'Side force', A2, 'middle', 17, 'bold')
lab(s, 640, 150, 'Vortex shedding', A, 'middle', 17, 'bold')
lab(s, 640, 424, 'Wake', GREY, 'middle', 17)
s.box(30, 488, 750, 56, ['Shedding near natural frequency: tip deflects, root cracks, well shears'], A, A2, '#ffffff', 17)
fig(slug, 'thermowell-failure-vortex-induced-vibration-diagram',
    'Thermowell failure diagram showing vortex shedding, tip deflection and a fatigue crack at the root',
    'Diagram by Instrumentation Blog of vortex induced vibration: alternating vortices push the thermowell side to side, the tip deflects near resonance and a fatigue crack grows at the root.',
    'How Vortex Induced Vibration Leads to Failure', s.svg())

s = S(600, 'Thermowell vibration troubleshooting flowchart from field signs to ASME PTC 19.3 TW 2016 check and fixes')
s.head('Thermowell Vibration Check and Fix Flowchart', A2)
s.box(110, 54, 580, 96, ['Field sign seen', 'erratic readings, humming at some flows, flange wear,', 'drift after a process change, no ASME check on file'], L, A2, size=17)
s.ar(400, 150, 400, 166)
s.box(130, 168, 540, 72, ['Run ASME PTC 19.3 TW 2016 for all cases', 'normal, startup and grade change conditions'], L, A2, size=17)
s.ar(400, 240, 400, 256)
s.dia(400, 300, 320, 84, ['Passes all', 'four limits?'], '#fff7e6', A2, 17)
s.pl([(240, 300), (130, 300), (130, 340)]); lab(s, 185, 290, 'Yes', GREEN, 'middle', 17, 'bold')
s.pl([(560, 300), (650, 300), (650, 340)]); lab(s, 605, 290, 'No', RED, 'middle', 17, 'bold')
s.box(20, 342, 220, 96, ['Keep in service', 'File the check,', 'inspect for wear'], '#ecfdf5', GREEN, size=17)
s.box(470, 342, 310, 120, ['Fix the design', 'Twisted square profile, or', 'shorter or thicker well', '(slower response)'], '#ffffff', A, size=17)
s.pl([(625, 462), (625, 500), (520, 500)])
s.box(240, 476, 280, 50, ['Re run PTC 19.3 check'], A, A2, '#ffffff', 17)
s.pl([(240, 501), (130, 501), (130, 440)])
lab(s, 400, 574, 'A twisted square well still needs its own PTC 19.3 evaluation', A2, 'middle', 17, 'bold')
fig(slug, 'thermowell-failure-check-and-fix-flowchart',
    'Thermowell vibration flowchart from warning signs to ASME PTC 19.3 check, twisted square fix and recheck',
    'Diagram by Instrumentation Blog of the thermowell failure response: field signs, a PTC 19.3 TW 2016 check for all operating cases, then keep in service or fix and recheck.',
    '5 Field Signs a Thermowell May Be Failing', s.svg())

s = S(560, 'ASME PTC 19.3 TW 2016 four limits and thermowell oversizing tradeoffs table')
s.head('ASME PTC 19.3 TW 2016 Limits and Sizing Tradeoffs', A2)
lims = [('Frequency', 'resonance above', 'operating range'), ('Dynamic stress', 'fatigue stress', 'within bounds'), ('Static stress', 'steady stress', 'within bounds'), ('Hydrostatic', 'tip, shank, flange', 'within rating')]
for i, (a, b, c) in enumerate(lims):
    x = 25 + i * 190
    rect(s, x, 60, 175, 130, L, A2, 2.5, 12)
    num(s, x + 87.5, 88, i + 1, A)
    lab(s, x + 87.5, 128, a, A2, 'middle', 18, 'bold')
    lab(s, x + 87.5, 152, b, INK, 'middle', 17); lab(s, x + 87.5, 174, c, INK, 'middle', 17)
lab(s, 400, 226, 'A design must pass all four, using nearly twenty variables', A2, 'middle', 18, 'bold')
table(s, 25, 250, [(190, 'Design'), (210, 'Vibration risk'), (130, 'Response'), (220, 'Installation')],
      [('Undersized', 'High, fails frequency', 'Fast', 'Easy penetration'),
       ('Correct size', 'Low, passes all four', 'Normal', 'Standard'),
       ('Oversized', 'Low, wastes margin', 'Slow', 'Larger penetration')], A, A2, L, 52, 17)
lab(s, 400, 500, 'Twisted square well: up to 90 % less vibration in some cases,', A2, 'middle', 17, 'bold')
lab(s, 400, 526, 'but higher cost and longer lead time', A2, 'middle', 17, 'bold')
fig(slug, 'thermowell-failure-asme-limits-sizing-infographic',
    'ASME PTC 19.3 TW 2016 four limits and thermowell sizing tradeoffs chart',
    'Diagram by Instrumentation Blog of the four ASME PTC 19.3 TW 2016 limits and the vibration, response and installation tradeoffs of undersized, correct and oversized thermowells.',
    'ASME PTC 19.3 TW 2016: Four Limits at a Glance', s.svg())

# ================= 5. Modbus RTU troubleshooting =================
slug = 'modbus-rtu-troubleshooting'
A, A2, L = '#0e7490', '#164e63', '#ecfeff'

def resv(s, x, y1, y2, c=INK):
    m = (y1 + y2) / 2
    s.ln(x, y1, x, m - 14, c, 2.5); s.ln(x, m + 14, x, y2, c, 2.5)
    rect(s, x - 8, m - 14, 16, 28, '#ffffff', c, 2.5)
def gnd(s, x, y, c=INK):
    s.ln(x - 14, y, x + 14, y, c, 2.5); s.ln(x - 9, y + 6, x + 9, y + 6, c, 2.5); s.ln(x - 4, y + 12, x + 4, y + 12, c, 2.5)

s = S(560, 'RS485 Modbus RTU wiring diagram with master, three slaves, 120 ohm terminators at both ends, biasing resistors and 60 ohm check')
s.head('Modbus RTU RS485 Wiring: Termination and Biasing', A2)
YB, YA = 190, 240
s.ln(30, YB, 770, YB, BLUE, 3.5); s.ln(30, YA, 770, YA, '#ea580c', 3.5)
lab(s, 400, YB - 12, 'D1 = B', BLUE, 'middle', 17, 'bold')
lab(s, 450, YA + 26, 'D0 = A', '#ea580c', 'middle', 17, 'bold')
for x in (30, 770):
    resv(s, x, YB, YA, A2)
lab(s, 44, 140, '120 Ω', A2, 'start', 17, 'bold'); s.ln(40, 146, 32, 200, A2, 1.5)
lab(s, 756, 140, '120 Ω', A2, 'end', 17, 'bold'); s.ln(752, 146, 768, 200, A2, 1.5)
# bias
resv(s, 190, 80, YB, BLUE); lab(s, 190, 72, '+5 V', BLUE, 'middle', 17, 'bold')
resv(s, 225, YA, 330, '#ea580c'); gnd(s, 225, 330, INK)
lab(s, 205, 380, 'Bias 450 to 650 Ω', A2, 'middle', 17, 'bold')
lab(s, 205, 402, 'once per segment', A2, 'middle', 17)
devs = [(95, 'Master', 'PLC or DCS'), (350, 'Slave', 'ID 1'), (520, 'Slave', 'ID 2'), (690, 'Slave', 'ID 3')]
for cx, a, b in devs:
    for dx, y0, c in ((-25, YB, BLUE), (25, YA, '#ea580c')):
        s.ln(cx + dx, y0, cx + dx, 290, c, 2.5); dot(s, cx + dx, y0, c, 5)
    s.box(cx - 62, 290, 124, 72, [a, b], L, A2, size=17)
# 60 ohm check
s.box(285, 400, 490, 60, ['Power off: two 120 Ω ends in parallel = 60 Ω'], '#ffffff', A, size=17)
s.box(25, 478, 750, 66, ['Terminate only the two trunk ends, 32 devices per segment,', '1000 m at 9600 baud, shield bonded at one end only'], A, A2, '#ffffff', 17)
fig(slug, 'modbus-rtu-troubleshooting-rs485-wiring-termination-diagram',
    'Modbus RTU troubleshooting diagram of RS485 wiring with 120 ohm terminators and biasing',
    'Diagram by Instrumentation Blog of a Modbus RTU RS485 trunk with D1 B and D0 A lines, 120 ohm terminators at both ends, biasing resistors and the 60 ohm power off check.',
    'RS485 Wiring Checks: A/B Swap, Termination and Biasing', s.svg())

s = S(600, 'Modbus RTU no response or timeout troubleshooting flowchart in seven steps')
s.head('Modbus RTU No Response Troubleshooting Flowchart', A2)
st = [('1', 'Power on, mode set to RTU'), ('2', 'Slave ID 1 to 247 matches'), ('3', 'Baud, data bits, parity, stop'), ('4', 'Swap A/B pair if silent'), ('5', 'About 60 Ω with power off')]
y = 56
for n, t in st:
    num(s, 46, y + 23, n, A)
    s.box(72, y, 330, 46, [t], L, A2, size=17, bold_first=False)
    s.ar(237, y + 46, 237, y + 62)
    y += 62
s.box(72, y, 330, 46, ['6. Test the device alone'], A, A2, '#ffffff', 17)
lab(s, 237, y + 76, 'laptop + Modbus Poll,', A2, 'middle', 17)
lab(s, 237, y + 98, 'short cable', A2, 'middle', 17)
s.ar(402, 389, 470, 389)
s.dia(600, 389, 260, 76, ['Answers on', 'the bench?'], '#fff7e6', A2, 17)
s.ar(600, 351, 600, 302); lab(s, 612, 334, 'Yes', GREEN, 'start', 17, 'bold')
s.box(455, 196, 320, 104, ['Fault is on the bus', 'cable, earthing or another', 'node: isolate and divide'], '#ecfdf5', GREEN, size=17)
s.ar(600, 427, 600, 444); lab(s, 614, 442, 'No', RED, 'start', 17, 'bold')
s.box(455, 446, 320, 60, ['Device or settings fault', 'check manual and defaults'], '#fff1f2', RED, size=17)
s.ar(600, 506, 600, 528)
s.pl([(775, 248), (788, 248), (788, 556), (777, 556)])
s.box(25, 530, 750, 52, ['7. Set master timeout above the poll time, allow the 3.5 character gap'], L, A2, size=17, bold_first=False)
fig(slug, 'modbus-rtu-troubleshooting-no-response-flowchart',
    'Modbus RTU no response flowchart: slave ID, baud, parity, A/B swap, 60 ohm and bench test',
    'Diagram by Instrumentation Blog of the seven step Modbus RTU no response check, from power and slave ID to a bench test with Modbus Poll and timeout settings.',
    'Modbus RTU No Response or Timeout: Step by Step', s.svg())

s = S(560, 'Modbus RTU frame timing example at 9600 baud: character time 1.146 ms, t3.5 4.010 ms, poll time 65.8 ms')
s.head('Modbus RTU Frame Timing at 9600 Baud', A2)
card(s, 25, 60, 370, ['11 bits ÷ 9600 = 1.146 ms', 't1.5 = 1.5 × 1.146 = 1.719 ms', 't3.5 = 3.5 × 1.146 = 4.010 ms', 'Above 19200: 750 µs, 1.750 ms'], A2, L, 18, 32, 'Character time')
card(s, 410, 60, 365, ['Read 10 registers', 'Request 8 + reply 25 bytes', '33 × 1.146 = 37.81 ms', '*Poll 65.8 ms, 10 slaves 658 ms'], A2, L, 18, 32, 'Poll cycle')
segs = [('Request', 9.17, A), ('t3.5', 4.01, '#9ca3af'), ('Turnaround', 20, '#f59e0b'), ('Reply', 28.65, A2), ('t3.5', 4.01, '#9ca3af')]
x, k, y = 40, 720 / 65.84, 300
for nm, v, c in segs:
    w = v * k
    rect(s, x, y, w, 56, c, '#ffffff', 1.5, 0)
    if w > 70:
        lab(s, x + w / 2, y + 35, nm, '#ffffff', 'middle', 17, 'bold')
    lab(s, x + w / 2, y + 84 if nm != 't3.5' else y + 84, f'{v:g} ms' if nm != 't3.5' else '4.01', c if c != '#9ca3af' else GREY, 'middle', 17, 'bold')
    x += w
lab(s, 40, 286, 'One poll of one slave', A2, 'start', 18, 'bold')
lab(s, 760, 286, '65.8 ms total', A2, 'end', 18, 'bold')
lab(s, 400, 430, 'Grey = silent gap t3.5 (4.01 ms)', GREY, 'middle', 17)
s.box(25, 460, 750, 70, ['One dead slave adds a full timeout to every scan:', 'raise baud, read register blocks or split the bus'], A, A2, '#ffffff', 17)
fig(slug, 'modbus-rtu-troubleshooting-frame-timing-infographic',
    'Modbus RTU frame timing at 9600 baud: 1.146 ms character, 4.010 ms gap, 65.8 ms poll',
    'Diagram by Instrumentation Blog of the Modbus RTU timing example: 11 bit characters at 9600 baud, a 4.010 ms silent gap and a 65.8 ms poll, or 658 ms for 10 slaves.',
    'Frame Timing Formula With Solved Example', s.svg())

# ================= 6. Motor full load current =================
slug = 'motor-full-load-current-flc'
A, A2, L = '#047857', '#064e3b', '#ecfdf5'

s = S(500, 'Motor feeder single line diagram: breaker, contactor, overload relay and cable all sized from motor full load current 27.8 A')
s.head('Motor Feeder Parts Sized From Full Load Current', A2)
y = 170
xs = [(30, 'Supply', ['415 V', '3 phase']), (175, 'Breaker', ['MCCB']), (320, 'Contactor', ['KM']), (465, 'Overload', ['relay']), (610, 'Motor', ['20 HP'])]
for i, (x, a, b) in enumerate(xs):
    if a == 'Motor':
        circ(s, x + 80, y + 50, 50, L, A2, 3)
        lab(s, x + 80, y + 50, 'M', A2, 'middle', 26, 'bold'); lab(s, x + 80, y + 76, '20 HP', A2, 'middle', 17)
    else:
        s.box(x, y, 120, 100, [a] + b, L, A2, size=17)
for x in (150, 295, 440):
    s.ar(x, y + 50, x + 23, y + 50, A2, 3)
s.ar(585, y + 50, 638, y + 50, A2, 3)
lab(s, 612, y + 38, 'Cable', A2, 'middle', 17, 'bold')
s.box(160, 60, 480, 66, ['Nameplate FLC first, else calculate:', '20 HP, 415 V, PF 0.85, Eff 0.88 = 27.8 A'], '#ffffff', A, size=17)
s.box(25, 310, 750, 80, ['Overload setting, contactor rating, breaker and cable size', 'are all chosen from FLC, not from horsepower alone'], A, A2, '#ffffff', 18)
s.box(25, 406, 750, 70, ['Starting current runs 5 to 10 times FLC, briefly,', 'so FLC is the running reference, not the start value'], '#fff7ed', '#c2410c', size=17)
fig(slug, 'motor-full-load-current-feeder-sizing-diagram',
    'Motor full load current feeder diagram with breaker, contactor, overload relay and cable',
    'Diagram by Instrumentation Blog of a 415 V motor feeder where the breaker, contactor, overload relay and cable are all sized from the 27.8 A full load current of a 20 HP motor.',
    'Where FLC Calculations Are Used', s.svg())

s = S(580, 'How to calculate motor FLC flowchart: rating and voltage, motor type, three phase, single phase or DC formula, compare with nameplate')
s.head('How to Calculate Motor FLC in 4 Steps', A2)
s.box(150, 54, 500, 62, ['1. Note HP or kW, voltage and phases', 'kW × 1.341 = HP'], L, A2, size=17)
s.ar(400, 116, 400, 134)
s.dia(400, 176, 300, 80, ['2. Motor type?'], '#fff7e6', A2, 18)
s.pl([(250, 176), (135, 176), (135, 236)]); s.ar(400, 216, 400, 236); s.pl([(550, 176), (665, 176), (665, 236)])
s.box(20, 238, 230, 120, ['Three phase', 'P × 746 ÷', '(√3 × V × PF × Eff)'], '#ffffff', A2, size=17)
s.box(285, 238, 230, 120, ['Single phase', 'P × 746 ÷', '(V × PF × Eff)'], '#ffffff', A2, size=17)
s.box(550, 238, 230, 120, ['DC motor', 'P × 746 ÷', '(V × Eff)'], '#ffffff', A2, size=17)
for x in (135, 400, 665): s.ln(x, 358, x, 384, INK, 2.5)
s.ln(135, 384, 665, 384, INK, 2.5); s.ar(400, 384, 400, 402)
s.box(150, 404, 500, 62, ['3. Calculate with efficiency and PF', 'example: 14,920 ÷ 537.7 = 27.8 A'], L, A2, size=17)
s.ar(400, 466, 400, 484)
s.box(150, 486, 500, 62, ['4. Compare with nameplate or tables', 'nameplate FLC always wins'], A, A2, '#ffffff', 17)
fig(slug, 'motor-full-load-current-calculation-steps-flowchart',
    'Motor FLC calculation flowchart with three phase, single phase and DC formulas',
    'Diagram by Instrumentation Blog of the four step motor FLC method: rating and voltage, the formula for the motor type, efficiency and power factor, then a nameplate check.',
    'How to Calculate Motor Full Load Current: 4 Steps', s.svg())

s = S(560, 'Motor full load current formula example 20 HP 415 V 27.8 A with typical power factor and efficiency by motor type')
s.head('Motor FLC Formula Example and Typical Values', A2)
card(s, 25, 60, 750, ['FLC = (P × 746) ÷ (√3 × V × PF × Eff)', '= (20 × 746) ÷ (1.732 × 415 × 0.85 × 0.88)', '*= 14,920 ÷ 537.7 ≈ 27.8 A'], A2, L, 19, 34, '20 HP three phase motor at 415 V')
table(s, 25, 250, [(200, 'Motor type'), (150, 'Uses √3'), (200, 'Typical PF'), (200, 'Typical Eff')],
      [('Three phase', 'Yes', '0.80 to 0.90', '85 to 95 %'),
       ('Single phase', 'No', '0.65 to 0.80', '60 to 80 %'),
       ('DC motor', 'No PF term', 'Not used', '75 to 90 %')], A, A2, L, 52, 17)
lab(s, 400, 500, 'Lower PF or efficiency means higher current for the same output', A2, 'middle', 18, 'bold')
lab(s, 400, 530, 'Leaving them out gives a result that is usually too low', INK, 'middle', 17)
fig(slug, 'motor-full-load-current-formula-example-infographic',
    'Motor full load current formula example: 20 HP at 415 V gives about 27.8 A',
    'Diagram by Instrumentation Blog of the three phase FLC formula with the 20 HP, 415 V example giving 27.8 A, plus typical power factor and efficiency for each motor type.',
    'The Full Load Current Formulas', s.svg())

# ================= 7. Reflex vs transparent level gauge =================
slug = 'reflex-vs-transparent-level-gauge'
A, A2, L = '#1d4ed8', '#1e3a8a', '#eff6ff'

s = S(540, 'Reflex level gauge prism glass: total internal reflection in vapour looks silver, light absorbed in liquid looks black')
s.head('How a Reflex Level Gauge Prism Glass Shows Level', A2)
# front view
lab(s, 120, 74, 'Front view', A2, 'middle', 18, 'bold')
rect(s, 60, 90, 120, 380, '#9ca3af', INK, 2.5, 6)
rect(s, 92, 110, 56, 170, '#f1f5f9', INK, 2)
for yy in range(122, 280, 16): s.ln(96, yy, 144, yy, '#cbd5e1', 2)
rect(s, 92, 280, 56, 170, '#111827', INK, 2)
s.ln(80, 280, 200, 280, RED, 3)
lab(s, 206, 286, 'Level', RED, 'start', 18, 'bold')
lab(s, 120, 500, 'Silver over black', A2, 'middle', 17, 'bold')
# section
lab(s, 520, 74, 'Section through the prism glass', A2, 'middle', 18, 'bold')
rect(s, 550, 100, 90, 180, '#f8fafc', GREY, 1.5)
rect(s, 550, 280, 90, 180, '#1f2937', GREY, 1.5)
pts = [(430, 100)]
for k in range(6):
    y0 = 100 + 60 * k
    pts += [(520, y0), (550, y0 + 30), (520, y0 + 60)]
pts += [(430, 460)]
poly(s, pts, '#dbeafe', A2, 2.5)
s.ln(640, 100, 640, 460, INK, 4)
s.ln(520, 280, 660, 280, RED, 2.5, '6 4')
# eye
s.raw('<ellipse cx="300" cy="300" rx="22" ry="13" fill="#ffffff" stroke="#1a2b4a" stroke-width="2.5"/>')
circ(s, 300, 300, 6, INK, INK, 1)
lab(s, 300, 336, 'Eye', INK, 'middle', 17, 'bold')
# vapour ray
s.pl([(340, 180), (540, 180), (540, 200), (340, 200)], '#f59e0b', 3)
# liquid ray
s.pl([(340, 360), (600, 360)], '#f59e0b', 3, False)
s.ln(600, 360, 632, 360, '#f59e0b', 3, '4 4')
lab(s, 600, 400, 'absorbed', '#fde68a', 'middle', 17, 'bold')
lab(s, 380, 166, 'Light in', '#b45309', 'start', 17, 'bold')
lab(s, 380, 226, 'Reflected', '#b45309', 'start', 17, 'bold')
lab(s, 380, 384, 'Light in', '#b45309', 'start', 17, 'bold')
lab(s, 655, 160, 'Vapour', A2, 'start', 17, 'bold'); lab(s, 655, 184, 'total', INK, 'start', 17); lab(s, 655, 206, 'reflection,', INK, 'start', 17); lab(s, 655, 228, 'silver', INK, 'start', 17)
lab(s, 655, 340, 'Liquid', A2, 'start', 17, 'bold'); lab(s, 655, 364, 'similar', INK, 'start', 17); lab(s, 655, 386, 'refractive', INK, 'start', 17); lab(s, 655, 408, 'index, black', INK, 'start', 17)
lab(s, 475, 486, '90 degree prism grooves', A2, 'middle', 17, 'bold')
lab(s, 475, 512, 'on the inner face', A2, 'middle', 17)
fig(slug, 'reflex-level-gauge-prism-glass-working-diagram',
    'Reflex level gauge prism glass diagram showing silver vapour zone and black liquid zone',
    'Diagram by Instrumentation Blog of a reflex level gauge: 90 degree prism grooves reflect light back in the vapour zone so it looks silver, while liquid absorbs light and looks black.',
    'How the Prism Glass Shows Level', s.svg())

s = S(560, 'Gauge glass blowdown routine flowchart: close water valve, blow through steam side, swap valves, close drain, watch return')
s.head('Gauge Glass Blowdown Routine Flowchart', A2)
st = ['Close water valve, open drain', 'Blow through the steam side', 'Close steam, open water valve', 'Close drain, open both slowly']
y = 56
for i, t in enumerate(st):
    num(s, 196, y + 25, i + 1, A)
    s.box(222, y, 380, 50, [t], L, A2, size=17, bold_first=False)
    s.ar(412, y + 50, 412, y + 66)
    y += 66
s.dia(412, y + 48, 360, 96, ['5. Level returns quickly', 'with lively movement?'], '#fff7e6', A2, 17)
s.pl([(232, y + 48), (130, y + 48), (130, y + 116)]); lab(s, 181, y + 38, 'Yes', GREEN, 'middle', 17, 'bold')
s.pl([(592, y + 48), (680, y + 48), (680, y + 116)]); lab(s, 636, y + 38, 'No', RED, 'middle', 17, 'bold')
s.box(20, y + 118, 260, 96, ['Gauge OK', 'Both passages clear,', 'reading can be trusted'], '#ecfdf5', GREEN, size=17)
s.box(500, y + 118, 280, 96, ['Choked water side', 'Repeat flush on that', 'side, clear the passage'], '#fff1f2', RED, size=17)
s.pl([(780, y + 166), (792, y + 166), (792, 81), (604, 81)])
fig(slug, 'reflex-level-gauge-blowdown-routine-flowchart',
    'Gauge glass blowdown flowchart with water valve, steam valve, drain and level return check',
    'Diagram by Instrumentation Blog of the gauge glass blowdown routine: water valve, steam flush, valve swap, drain closed, then a quick lively return confirms clear passages.',
    'Gauge Valves, Cocks and the Blowdown Routine', s.svg())

s = S(520, 'Boiler drum gauge glass density error example: gauge 300 mm, drum 384.0 mm, error 84.0 mm low')
s.head('Why the Gauge Glass Reads Lower Than the Drum', A2)
# drum and gauge columns
base = 470; k = 0.8
yd, yg = base - 384 * k, base - 300 * k
rect(s, 60, 90, 150, 380, '#ffffff', INK, 2.5, 8)
rect(s, 62, yd, 146, 384 * k - 2, '#bfdbfe', '#bfdbfe', 0)
lab(s, 135, yd + 30, 'Drum level', A2, 'middle', 17, 'bold')
lab(s, 135, yd + 54, '384.0 mm', A2, 'middle', 17, 'bold')
lab(s, 135, 420, '750 kg/m³', A2, 'middle', 17)
rect(s, 270, 90, 50, 380, '#ffffff', INK, 2.5, 4)
rect(s, 272, yg, 46, 300 * k - 2, A, A, 0)
lab(s, 330, yg + 6, 'Glass 300 mm', A, 'start', 17, 'bold')
lab(s, 330, 420, '950 kg/m³', A, 'start', 17)
lab(s, 330, 444, 'cooler, denser', A, 'start', 17)
s.ln(40, base, 340, base, INK, 2.5)
s.ln(210, 112, 270, 112, INK, 3); s.ln(210, 455, 270, 455, INK, 3)
s.ln(208, yd, 322, yd, RED, 1.5, '5 4'); s.ln(210, yg, 270, yg, RED, 1.5, '5 4')
s.ar(240, yg, 240, yd + 3, RED, 2.5); s.ar(240, yd, 240, yg - 3, RED, 2.5)
lab(s, 332, yd + 6, '84.0 mm low', RED, 'start', 17, 'bold')
card(s, 460, 60, 315, ['h drum = h glass ×', '(ρg minus ρs) ÷', '(ρd minus ρs)', 'steam 36 kg/m³', '300 × 914 ÷ 714', '*= 384.0 mm', '*Error 84.0 mm low'], A2, L, 18, 30, 'Example 1')
card(s, 460, 370, 315, ['250 × 890 ÷ 840 = 264.9 mm', '*Error only about 15 mm'], A2, '#ffffff', 17, 30, 'Lower pressure boiler')
fig(slug, 'reflex-level-gauge-drum-density-error-infographic',
    'Boiler drum gauge glass density error: glass shows 300 mm while drum level is 384 mm',
    'Diagram by Instrumentation Blog of the gauge glass density error: cooler 950 kg per cubic metre water shows 300 mm while the 750 kg per cubic metre drum holds 384.0 mm.',
    'Why the Gauge Reads Lower Than the Drum', s.svg())

# ================= 8. Power factor correction =================
slug = 'power-factor-correction-explained'
A, A2, L = '#b45309', '#78350f', '#fffbeb'

s = S(540, 'Power factor correction power triangle: 100 kW, 88.2 kVAR at PF 0.75 reduced to 32.9 kVAR at PF 0.95 by a 55.3 kVAR capacitor bank')
s.head('Power Triangle Before and After Correction', A2)
k = 3.6
x0, y0 = 60, 480
xe = x0 + 100 * k
y1, y2 = y0 - 88.2 * k, y0 - 32.9 * k
s.ln(x0, y0, xe, y0, INK, 4)
lab(s, (x0 + xe) / 2, y0 + 30, 'Real power P = 100 kW', INK, 'middle', 18, 'bold')
s.ln(xe, y0, xe, y1, RED, 4)
s.ln(x0, y0, xe, y1, RED, 3)
s.ln(x0, y0, xe, y2, GREEN, 3.5)
# Qc bracket
s.ar(xe + 40, y1, xe + 40, y2, A, 3)
s.ln(xe, y1, xe + 50, y1, A, 1.5, '4 4'); s.ln(xe, y2, xe + 50, y2, A, 1.5, '4 4')
lab(s, xe + 54, (y1 + y2) / 2 - 6, 'Capacitor', A, 'start', 17, 'bold')
lab(s, xe + 54, (y1 + y2) / 2 + 18, 'Qc = 55.3 kVAR', A, 'start', 17, 'bold')
lab(s, xe + 54, y2 + (y0 - y2) / 2 + 6, 'Q2 = 32.9 kVAR', GREEN, 'start', 17, 'bold')
lab(s, xe + 12, y1 - 12, 'Q1 = 88.2 kVAR', RED, 'start', 17, 'bold')
lab(s, 150, 260, 'S1 = 133.3 kVA', RED, 'end', 17, 'bold')
lab(s, 150, 284, 'PF 0.75', RED, 'end', 17)
lab(s, 310, 458, 'S2 = 105.3 kVA, PF 0.95', GREEN, 'middle', 17, 'bold')
s.raw(f'<path d="M {x0+70} {y0} A 70 70 0 0 0 {x0+70*math.cos(math.radians(41.4)):.1f} {y0-70*math.sin(math.radians(41.4)):.1f}" fill="none" stroke="#dc2626" stroke-width="2"/>')
lab(s, x0 + 76, y0 - 8, 'θ1 41.4°', RED, 'start', 17)
s.box(560, 70, 220, 130, ['Power factor', 'PF = cos θ', '= kW ÷ kVA'], L, A2, size=18)
fig(slug, 'power-factor-correction-power-triangle-diagram',
    'Power factor correction power triangle with kW, kVAR, kVA before and after a capacitor bank',
    'Diagram by Instrumentation Blog of the power triangle for 100 kW: a 55.3 kVAR capacitor bank cuts reactive power from 88.2 to 32.9 kVAR and lifts PF from 0.75 to 0.95.',
    'The Power Triangle', s.svg())

s = S(600, 'Capacitor bank sizing flowchart: peak demand kW, existing and target power factor, kVAR formula, harmonics check, overcorrection check')
s.head('Capacitor Bank Sizing Flowchart', A2)
s.box(130, 54, 540, 56, ['1. Measure peak demand kW and existing PF1'], L, A2, size=17, bold_first=False)
s.ar(400, 110, 400, 126)
s.box(130, 128, 540, 56, ['2. Pick target PF2, practical 0.95 to 0.98'], L, A2, size=17, bold_first=False)
s.ar(400, 184, 400, 200)
s.box(130, 202, 540, 72, ['3. Qc = P × (tan θ1 minus tan θ2)', 'θ = inverse cosine of each PF'], L, A2, size=17)
s.ar(400, 274, 400, 290)
s.dia(400, 336, 340, 88, ['VFDs, rectifiers or', 'UPS harmonics?'], '#fff7e6', A2, 17)
s.pl([(230, 336), (140, 336), (140, 384)]); lab(s, 185, 326, 'No', GREY, 'middle', 17, 'bold')
s.pl([(570, 336), (660, 336), (660, 384)]); lab(s, 615, 326, 'Yes', RED, 'middle', 17, 'bold')
s.box(20, 386, 240, 72, ['Standard', 'capacitor bank'], '#ffffff', A2, size=17)
s.box(500, 386, 280, 72, ['Detuned bank with', 'series reactors'], '#fff1f2', RED, size=17)
s.pl([(140, 458), (140, 492), (250, 492)]); s.pl([(640, 458), (640, 492), (550, 492)])
s.box(250, 470, 300, 50, ['4. Check overcorrection'], A, A2, '#ffffff', 17)
lab(s, 400, 556, 'Leading PF causes voltage rise, so stop short of 1.0', A2, 'middle', 17, 'bold')
fig(slug, 'power-factor-correction-capacitor-sizing-flowchart',
    'Capacitor bank sizing flowchart from peak kW and target PF to kVAR, harmonics and overcorrection',
    'Diagram by Instrumentation Blog of capacitor bank sizing: peak demand and existing PF, a 0.95 to 0.98 target, the kVAR formula, a harmonics check and an overcorrection check.',
    'Capacitor Bank Sizing Calculator', s.svg())

s = S(540, 'Power factor correction kVAR formula worked example: 100 kW from PF 0.75 to 0.95 needs 55.3 kVAR')
s.head('Power Factor Correction kVAR Formula Example', A2)
card(s, 25, 60, 750, ['Qc = P × [tan(arccos PF1) minus tan(arccos PF2)]'], A2, L, 19, 34, 'Capacitor sizing formula')
steps = [('θ1', 'arccos 0.75', '41.4°', 'tan 0.882'), ('θ2', 'arccos 0.95', '18.2°', 'tan 0.329'), ('Qc', '100 × 0.553', '55.3', 'kVAR')]
for i, (a, b, c, d) in enumerate(steps):
    x = 25 + i * 255
    fillc = A if i == 2 else '#ffffff'
    tc = '#ffffff' if i == 2 else A2
    rect(s, x, 190, 240, 170, fillc, A2, 2.5, 12)
    lab(s, x + 120, 226, a, tc, 'middle', 22, 'bold')
    lab(s, x + 120, 260, b, tc, 'middle', 18)
    lab(s, x + 120, 304, c, tc, 'middle', 30, 'bold')
    lab(s, x + 120, 338, d, tc, 'middle', 18)
lab(s, 400, 400, 'P = 100 kW, PF1 = 0.75 existing, PF2 = 0.95 target', INK, 'middle', 18, 'bold')
s.box(25, 426, 750, 90, ['Size the bank against peak demand, not average load', 'Utilities commonly penalise PF below 0.90', 'Target 0.95 to 0.98, not a perfect 1.0'], L, A2, size=17)
fig(slug, 'power-factor-correction-kvar-formula-example-infographic',
    'Power factor correction kVAR example: 100 kW from PF 0.75 to 0.95 needs 55.3 kVAR',
    'Diagram by Instrumentation Blog of the kVAR sizing example: tan 41.4 degrees is 0.882, tan 18.2 degrees is 0.329, so 100 kW needs a 55.3 kVAR capacitor bank.',
    'Capacitor Sizing Formula', s.svg())

# ================= 9. Absolute vs gauge pressure =================
slug = 'absolute-vs-gauge-pressure'
A, A2, L = '#7e22ce', '#581c87', '#faf5ff'

s = S(560, 'Absolute vs gauge pressure scale: perfect vacuum zero, atmosphere 1.013 bar(a) equals 0 bar(g), 2 bar(g) equals 3.013 bar(a)')
s.head('Absolute vs Gauge Pressure Reference Diagram', A2)
k = 105
def Y(pa): return 480 - pa * k
xa, xg = 250, 550
s.ln(xa, Y(0), xa, Y(3.4), A2, 3); s.ln(xg, Y(0), xg, Y(3.4), '#0f766e', 3)
lab(s, xa, 74, 'Absolute, bar(a)', A2, 'middle', 18, 'bold')
lab(s, xg, 74, 'Gauge, bar(g)', '#0f766e', 'middle', 18, 'bold')
# atmosphere band
s.ln(xa, Y(1.013), xg, Y(1.013), BLUE, 3, '8 5')
lab(s, 400, Y(1.013) - 10, 'Local atmosphere', BLUE, 'middle', 17, 'bold')
s.ln(xa, Y(0), xg, Y(0), INK, 3)
lab(s, 400, Y(0) + 26, 'Perfect vacuum', INK, 'middle', 17, 'bold')
pts = [(3.013, '3.013', '2'), (1.013, '1.013', '0'), (0.213, '0.213', 'minus 0.8'), (0, '0', 'minus 1.013')]
for pa, ta, tg in pts:
    s.ln(xa - 8, Y(pa), xa + 8, Y(pa), A2, 3); s.ln(xg - 8, Y(pa), xg + 8, Y(pa), '#0f766e', 3)
    lab(s, xa - 16, Y(pa) + 6, ta, A2, 'end', 18, 'bold')
    lab(s, xg + 16, Y(pa) + 6, tg, '#0f766e', 'start', 18, 'bold')
# process points
dot(s, 400, Y(3.013), RED, 8); lab(s, 400, Y(3.013) - 16, 'Line at 2 bar(g)', RED, 'middle', 17, 'bold')
s.ln(xa, Y(3.013), xg, Y(3.013), RED, 1.5, '4 4')
dot(s, 400, Y(0.213), '#ea580c', 8); lab(s, 400, Y(0.213) - 14, 'Vacuum vessel', '#ea580c', 'middle', 17, 'bold')
s.ln(xa, Y(0.213), xg, Y(0.213), '#ea580c', 1.5, '4 4')
s.box(25, 120, 160, 120, ['Absolute', 'from vacuum,', 'never negative'], L, A2, size=17)
s.box(615, 120, 160, 120, ['Gauge', 'from air,', 'can go negative'], '#f0fdfa', '#0f766e', size=17)
s.box(615, 300, 160, 100, ['Abs = gauge', '+ atmosphere'], A, A2, '#ffffff', 17)
fig(slug, 'absolute-vs-gauge-pressure-reference-scale-diagram',
    'Absolute vs gauge pressure diagram with vacuum zero, atmospheric zero and bar(a) bar(g) scales',
    'Diagram by Instrumentation Blog of absolute and gauge scales: absolute starts at perfect vacuum, gauge at local atmosphere, so 2 bar(g) is 3.013 bar(a) at sea level.',
    'Relationship: Absolute Vs Gauge Pressure', s.svg())

s = S(600, 'Pressure sensor selection flowchart: choose absolute or gauge reference, range, media, environment, calibration and inspection')
s.head('Pressure Sensor Selection and Upkeep Flowchart', A2)
s.dia(400, 110, 400, 100, ['Vacuum, altitude sensitive', 'or precise gas service?'], '#fff7e6', A2, 17)
s.pl([(200, 110), (120, 110), (120, 170)]); lab(s, 160, 100, 'Yes', GREEN, 'middle', 17, 'bold')
s.pl([(600, 110), (680, 110), (680, 170)]); lab(s, 640, 100, 'No', GREY, 'middle', 17, 'bold')
s.box(20, 172, 200, 64, ['Absolute sensor', 'psia, bar(a)'], L, A2, size=17)
s.box(580, 172, 200, 64, ['Gauge sensor', 'psig, bar(g)'], '#f0fdfa', '#0f766e', size=17)
s.pl([(120, 236), (120, 262), (400, 262)], INK, 2.5, False); s.pl([(680, 236), (680, 262), (400, 262)], INK, 2.5, False)
s.ar(400, 262, 400, 278)
st = [('Range slightly above max pressure', 'media: stainless steel or ceramic'), ('Temperature, humidity, vibration, EMI', 'output 4 to 20 mA, voltage or digital'), ('Calibrate with 4:1 TUR', '10 rising and 10 falling readings'), ('Inspect every 6 to 12 months', 'keep maintenance records')]
y = 280
for i, (a, b) in enumerate(st):
    fillc = A if i == 3 else L
    tc = '#ffffff' if i == 3 else A2
    s.box(170, y, 460, 62, [a, b], fillc, A2, tc, 17)
    if i < 3: s.ar(400, y + 62, 400, y + 78)
    y += 78
fig(slug, 'absolute-vs-gauge-pressure-sensor-selection-flowchart',
    'Pressure sensor selection flowchart for absolute or gauge reference, range, calibration and inspection',
    'Diagram by Instrumentation Blog of pressure sensor selection: pick absolute or gauge reference first, then range, media, environment, 4:1 TUR calibration and regular inspection.',
    'Best Practices for Accurate Pressure Measurement', s.svg())

s = S(520, 'Absolute vs gauge pressure conversion examples and reference error sizes: 30 mbar weather, 200 mbar at 2000 m, nearly 1 bar mixup')
s.head('Absolute and Gauge Pressure Conversions and Errors', A2)
card(s, 25, 60, 370, ['2 bar(g) + 1.013 = 3.013 bar(a)', '1.013 minus 0.8 = 0.213 bar(a)', '34 psig + 14.7 = 48.7 psia', '*Use local barometric value'], A2, L, 18, 34, 'Sea level conversions')
card(s, 410, 60, 365, ['Denver air about 12.5 psia', 'same 48.7 psia reads', '48.7 minus 12.5 = 36.2 psig', '*Gauge rises as air falls'], A2, L, 18, 34, 'Altitude effect')
errs = [('± 30 mbar', 'weather change,', 'gauge used for abs'), ('200 mbar', 'sea level to', '2,000 m altitude'), ('Nearly 1 bar', 'gauge and absolute', 'sensors mixed up')]
for i, (v, a, b) in enumerate(errs):
    x = 25 + i * 255
    rect(s, x, 300, 240, 150, '#ffffff', A, 2.5, 12)
    lab(s, x + 120, 346, v, A, 'middle', 28, 'bold')
    lab(s, x + 120, 386, a, INK, 'middle', 17); lab(s, x + 120, 410, b, INK, 'middle', 17)
lab(s, 400, 492, 'Serious near 1 bar in pneumatics, negligible at 400 bar hydraulics', A2, 'middle', 18, 'bold')
fig(slug, 'absolute-vs-gauge-pressure-conversion-errors-infographic',
    'Absolute vs gauge pressure conversion examples and error sizes from weather, altitude and mixups',
    'Diagram by Instrumentation Blog of absolute and gauge conversions, the Denver altitude effect and errors of 30 mbar, 200 mbar and nearly 1 bar from the wrong reference.',
    'Absolute vs Gauge Pressure: Quick Conversion Table', s.svg())


main()
