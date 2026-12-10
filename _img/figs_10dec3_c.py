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

def chip(s, x, y, w, h, lines, fill, stroke, tc=INK, size=17, dash=None):
    rect(s, x, y, w, h, fill, stroke, 2.5, 10, dash)
    n = len(lines); lh = size + 6; y0 = y + h / 2 - (n - 1) * lh / 2 + size * 0.35
    for i, ln in enumerate(lines):
        if len(ln) * 0.55 * size > w - 10: WARN.append(f'chip overflow {ln!r}')
        s.t(x + w / 2, y0 + i * lh, ln, size, tc, 'bold' if i == 0 else 'normal')

def ground(s, x, y, c=INK):
    s.ln(x - 20, y, x + 20, y, c, 2.5); s.ln(x - 12, y + 8, x + 12, y + 8, c, 2.5); s.ln(x - 5, y + 16, x + 5, y + 16, c, 2.5)

# ================= 1. THIN FILM RTD =================
slug = 'thin-film-rtd-its-advantages'
A, A2, L = '#c2410c', '#7c2d12', '#fff7ed'

s = S(500, 'Thin film RTD construction with ceramic substrate, platinum film track, pads and lead wires')
s.head('Thin Film RTD Construction and Parts', A2)
rect(s, 100, 90, 320, 230, '#f5f5f4', A2, 2.5, 8)
pts = [(140, 300)]
for i in range(12):
    x = 140 + 20 * i
    y = 130 if i % 2 == 0 else 280
    pts.append((x, y))
    if i < 11: pts.append((x + 20, y))
pts.append((360, 300))
s.pl(pts, '#64748b', 4, arrow=False)
rect(s, 122, 296, 36, 22, '#d6d3d1', A2, 2, 3); rect(s, 342, 296, 36, 22, '#d6d3d1', A2, 2, 3)
s.ln(140, 318, 140, 410, '#57534e', 5); s.ln(360, 318, 360, 410, '#57534e', 5)
s.ln(400, 105, 462, 105, GREY, 1.5); lab(s, 470, 111, 'Ceramic substrate', A2, 'start', 18, 'bold')
s.ln(362, 205, 462, 205, GREY, 1.5); lab(s, 470, 211, 'Platinum film track', A2, 'start', 18, 'bold')
lab(s, 470, 236, 'sets 100 Ω, 500 Ω', INK, 'start'); lab(s, 470, 259, 'or 1000 Ω at 0 °C', INK, 'start')
s.ln(380, 307, 462, 307, GREY, 1.5); lab(s, 470, 313, 'Bond pads', A2, 'start', 18, 'bold')
s.ln(362, 390, 462, 390, GREY, 1.5); lab(s, 470, 396, 'Lead wires', A2, 'start', 18, 'bold')
lab(s, 470, 420, 'solder, crimp or weld', INK, 'start')
s.box(30, 440, 740, 46, ['Range minus 200 °C to +850 °C, leaded or SMD'], L, A2, size=18)
fig(slug, 'thin-film-rtd-construction-diagram',
    'Thin film RTD construction showing ceramic substrate, platinum film track, bond pads and lead wires',
    'Diagram by Instrumentation Blog of a thin film RTD with its platinum film on a ceramic substrate, pads and lead wires, rated minus 200 to 850 °C.',
    'Thin Film RTD', s.svg())

s = S(510, 'Flowchart for choosing a thin film RTD by temperature range, resistance, format and lead connection')
s.head('How to Choose a Thin Film RTD', A2)
s.dia(250, 100, 380, 80, ['Process within', 'minus 200 to 850 °C?'], '#fff7e6', A2, 18)
s.ar(440, 100, 518, 100); lab(s, 479, 90, 'No', RED, 'middle', 17, 'bold')
s.box(520, 70, 250, 60, ['Ask for a special', 'high temperature design'], '#ffffff', RED, size=17)
s.ar(250, 140, 250, 166); lab(s, 262, 160, 'Yes', GREEN, 'start', 17, 'bold')
s.box(60, 168, 380, 60, ['Pick nominal resistance', '100 Ω, 500 Ω or 1000 Ω'], L, A2, size=18)
s.ar(250, 228, 250, 252)
s.box(60, 254, 380, 60, ['Choose the format', 'leaded or surface mount'], L, A2, size=18)
s.ar(250, 314, 250, 338)
s.box(60, 340, 380, 60, ['Choose lead joint', 'solder, crimp, braze or weld'], L, A2, size=18)
s.ar(250, 400, 250, 424)
s.box(60, 426, 380, 60, ['Compare datasheets', 'of the top 10 makers'], A, A2, '#ffffff', 18)
for y, ln2 in ((168, ['Higher resistance', 'gives more sensitivity']), (254, ['Small size suits', 'instrument housings']),
               (340, ['Easy lead joints', 'simplify interfacing']), (426, ['Thin film costs less', 'than wire wound'])):
    s.ln(440, y + 30, 478, y + 30, A, 2, '5,4')
    s.box(480, y, 290, 60, ln2, '#ffffff', A, size=17)
fig(slug, 'thin-film-rtd-selection-flowchart',
    'Flowchart to choose a thin film RTD by range, nominal resistance, format and lead joint',
    'Diagram by Instrumentation Blog of the checks before buying a thin film RTD: temperature range, 100, 500 or 1000 ohm element, leaded or SMD format and lead joint.',
    'Top 10 Thin Film RTD Manufacturers', s.svg())

s = S(530, 'Thin film RTD advantages infographic with sensitivity of 100, 500 and 1000 ohm elements')
s.head('Thin Film RTD Advantages and Sensitivity', A2)
for i, (r, v) in enumerate((('100 Ω', '0.385 Ω per °C'), ('500 Ω', '1.925 Ω per °C'), ('1000 Ω', '3.85 Ω per °C'))):
    s.box(40 + 250 * i, 58, 220, 76, [r, v], A if i == 2 else L, A2, '#ffffff' if i == 2 else A2, 18)
lab(s, 400, 162, 'Higher nominal resistance gives higher sensitivity (α = 0.00385)', A2, 'middle', 17, 'bold')
adv = [('Low cost', 'Minimal material, costs', 'less than wire wound'), ('Small size', 'Fits instrumentation and', 'control applications'),
       ('Fast response', 'Resistance follows', 'temperature quickly'), ('Vibration proof', 'Robust where machines', 'shake a lot'),
       ('Repeatable', 'Excellent repeatability', 'and no drift'), ('Easy to connect', 'Solder, crimp, braze', 'or weld the leads')]
for i, a in enumerate(adv):
    x = 40 + 380 * (i % 2); y = 184 + 110 * (i // 2)
    s.box(x, y, 340, 96, list(a), L if i % 2 == 0 else '#ffffff', A2, size=17)
fig(slug, 'thin-film-rtd-advantages-infographic',
    'Thin film RTD advantages: low cost, small size, fast response, vibration proof and repeatable',
    'Diagram by Instrumentation Blog of six thin film RTD advantages and the sensitivity of 100, 500 and 1000 ohm platinum elements at alpha 0.00385.',
    'Advantages of Thin Film RTD', s.svg())

# ================= 2. HEAT LOSS IN PIPING =================
slug = 'calculate-heat-loss-in-piping'
A, A2, L = '#b91c1c', '#7f1d1d', '#fef2f2'

s = S(520, 'Insulated pipe cross section showing inner radius r1, outer radius r2 and radial heat loss Q')
s.head('Heat Loss in Piping: Insulated Pipe Cross Section', A2)
cx, cy = 230, 290
circ(s, cx, cy, 150, '#fde68a', '#a16207', 2.5)
circ(s, cx, cy, 100, '#fecaca', A2, 5)
lab(s, cx, 240, 'Hot fluid', A2, 'middle', 18, 'bold'); lab(s, cx, 264, 'T1 = 80 °C', A2, 'middle', 18)
s.ar(cx, cy, cx + 97, cy, INK, 2); lab(s, 282, 282, 'r1', INK, 'middle', 18, 'bold')
s.ar(cx, cy, cx, cy + 147, INK, 2); lab(s, cx, 464, 'r2 (outer radius with insulation)', INK, 'middle', 17, 'bold')
for ang in (180, 210, 240, 300):
    a = math.radians(ang); s.ar(round(cx + 158 * math.cos(a)), round(cy + 158 * math.sin(a)), round(cx + 205 * math.cos(a)), round(cy + 205 * math.sin(a)), RED, 3)
lab(s, 20, 84, 'Heat loss Q to air at T2 = 25 °C', RED, 'start', 17, 'bold')
card(s, 430, 70, 350, ['Q = heat loss rate, W', 'k = insulation conductivity', 'L = pipe length, 20 m', 'T1 = fluid, 80 °C', 'T2 = ambient air, 25 °C', 'r1 = 0.05 m, pipe inner', 'r2 = 0.07 m, insulated outer'], A2, L, 17, 30, 'Formula terms')
s.ln(320, 360, 428, 380, GREY, 1.5); lab(s, 436, 386, 'Insulation, k = 0.03 W/m·K', '#a16207', 'start', 17, 'bold')
s.box(430, 410, 350, 62, ['Q = 2π × k × L × (T1 minus T2)', '÷ ln(r2 ÷ r1)'], A, A2, '#ffffff', 17, bold_first=False)
fig(slug, 'heat-loss-in-piping-insulated-pipe-cross-section-diagram',
    'Insulated pipe cross section with radii r1 and r2 for heat loss in piping formula',
    'Diagram by Instrumentation Blog of an insulated pipe cross section with r1 0.05 m, r2 0.07 m, k 0.03 W/m·K and heat flowing out to 25 °C air.',
    'How to calculate Heat Loss?', s.svg())

s = S(600, 'Flowchart of the heat loss calculation for a 20 m pipe giving about 617 W')
s.head('Pipe Heat Loss Example: 20 m Pipe Step by Step', A2)
steps = [('1  Collect data', 'L 20 m, T1 80 °C, T2 25 °C'), ('2  Temperature difference', '80 minus 25 = 55 °C'),
         ('3  Radius ratio log', 'ln(0.07 ÷ 0.05) = ln 1.4 = 0.336'), ('4  Top of formula', '2π × 0.03 × 20 × 55 = 207.3'),
         ('5  Divide', 'Q = 207.3 ÷ 0.336 ≈ 617 W')]
for i, (a, b) in enumerate(steps):
    y = 60 + 78 * i
    s.box(40, y, 420, 58, [a, b], L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 4: s.ar(250, y + 58, 250, y + 76)
s.box(520, 60, 250, 136, ['Given data', 'r1 = 0.05 m', 'r2 = 0.07 m', 'k = 0.03 W/m·K'], '#ffffff', A, size=17)
s.box(520, 294, 250, 136, ['Result', '≈ 617 W', 'for 20 m of pipe', '≈ 31 W per metre'], A, A2, '#ffffff', 18)
s.ar(250, 430, 250, 450)
s.dia(250, 490, 360, 76, ['Loss too high', 'for the process?'], '#fff7e6', A2, 17)
s.ar(430, 490, 518, 490); lab(s, 474, 480, 'Yes', RED, 'middle', 17, 'bold')
s.box(520, 458, 250, 64, ['Thicker insulation', 'or lower k material'], '#ffffff', RED, size=17)
s.ar(250, 528, 250, 548); lab(s, 262, 544, 'No', GREEN, 'start', 17, 'bold')
s.box(40, 550, 420, 40, ['Keep insulation dry and inspect it'], '#ffffff', GREEN, size=17, bold_first=False)
fig(slug, 'heat-loss-in-piping-calculation-steps-flowchart',
    'Heat loss in piping calculation steps for a 20 m pipe giving 617 W',
    'Diagram by Instrumentation Blog of the five calculation steps for a 20 m insulated pipe at 80 °C in 25 °C air, giving a heat loss of about 617 W.',
    'Heat Loss in Piping with an example', s.svg())

s = S(540, 'Bar chart of pipe heat loss against insulation outer radius plus tips to reduce heat loss')
s.head('Pipe Heat Loss vs Insulation Thickness', A2)
lab(s, 400, 66, '20 m pipe, r1 = 0.05 m, k = 0.03 W/m·K, 80 °C fluid, 25 °C air', INK, 'middle', 17)
top = 2 * math.pi * 0.03 * 20 * 55
for i, (r2, t) in enumerate(((0.06, 10), (0.07, 20), (0.08, 30), (0.10, 50))):
    q = 617 if r2 == 0.07 else round(top / math.log(r2 / 0.05))
    y = 86 + 58 * i; w = round(q * 0.42)
    lab(s, 205, y + 23, f'r2 = {r2:.2f} m', A2, 'end', 17, 'bold'); lab(s, 205, y + 43, f'{t} mm insulation', GREY, 'end', 17)
    rect(s, 220, y + 8, w, 36, A if r2 == 0.07 else '#fca5a5', A2, 2, 4)
    lab(s, 228 + w, y + 32, f'≈ {q} W' + ('  (article)' if r2 == 0.07 else ''), A2, 'start', 17, 'bold')
tips = [('Low k material', 'mineral wool, calcium', 'silicate, PU foam'), ('No air gaps', 'fit insulation tight', 'to the pipe'),
        ('Keep it dry', 'cladding protects', 'outdoor insulation'), ('Cover fittings', 'insulate valves', 'and flanges')]
for i, tp in enumerate(tips):
    s.box(40 + 380 * (i % 2), 330 + 96 * (i // 2), 340, 82, list(tp), L if i in (0, 3) else '#ffffff', A2, size=17)
fig(slug, 'heat-loss-in-piping-insulation-thickness-chart',
    'Chart of pipe heat loss falling from 1137 W to 299 W as insulation gets thicker',
    'Diagram by Instrumentation Blog of heat loss for the same 20 m pipe with 10 to 50 mm insulation, worked from the radial formula, plus four tips to reduce it.',
    'Tips to Reduce Heat Loss in Piping', s.svg())

# ================= 3. ALTITUDE EFFECTS =================
slug = 'altitude-effects-on-instrumentation'
A, A2, L = '#0369a1', '#0c4a6e', '#f0f9ff'

s = S(540, 'Mountain profile with atmospheric pressure and air density at 0, 1000, 2000 and 3000 m altitude')
s.head('Altitude Effects: Air Pressure and Density vs Height', A2)
lab(s, 400, 66, 'Higher site, lower pressure, thinner air, weaker cooling', INK, 'middle', 17)
poly(s, [(40, 480), (150, 330), (210, 380), (320, 140), (440, 480)], L, A2, 2.5)
lab(s, 510, 116, 'Altitude', A2, 'middle', 17, 'bold'); lab(s, 620, 116, 'Pressure', A2, 'middle', 17, 'bold'); lab(s, 730, 116, 'Air density', A2, 'middle', 17, 'bold')
for h, p, d in ((3000, '70.1 kPa', '0.909 kg/m³'), (2000, '79.5 kPa', '1.007 kg/m³'), (1000, '89.9 kPa', '1.112 kg/m³'), (0, '101.3 kPa', '1.225 kg/m³')):
    y = 480 - h * 0.11
    c = RED if h == 2000 else (A2 if h == 0 else GREY)
    if h: s.ln(40, y, 460, y, c, 2, '7,5')
    else: s.ln(20, y, 460, y, A2, 3)
    lab(s, 510, y + 6, f'{h} m', c if h else A2, 'middle', 17, 'bold'); lab(s, 620, y + 6, p, INK); lab(s, 730, y + 6, d, INK)
lab(s, 50, 250, 'Datasheet limit 2000 m', RED, 'start', 17, 'bold')
lab(s, 40, 506, 'Sea level', A2, 'start', 17, 'bold')
lab(s, 620, 520, 'Standard atmosphere values', GREY, 'middle', 17)
fig(slug, 'altitude-effects-air-pressure-density-diagram',
    'Altitude effects diagram of air pressure and air density from sea level to 3000 m',
    'Diagram by Instrumentation Blog of atmospheric pressure falling from 101.3 kPa at sea level to 70.1 kPa at 3000 m, with air density and the 2000 m datasheet limit.',
    'What Do We Mean by Altitude?', s.svg())

s = S(560, 'Flowchart of altitude checks for pressure, gas flow, oxygen analyzer, electronics and level instruments')
s.head('Altitude Effects Checklist for Instruments', A2)
s.box(250, 56, 300, 50, ['Find the site altitude'], L, A2, size=18)
s.ar(400, 106, 400, 124)
s.dia(400, 166, 360, 80, ['Above the 2000 m', 'datasheet rating?'], '#fff7e6', A2, 18)
s.ar(580, 166, 618, 166); lab(s, 599, 156, 'No', GREEN, 'middle', 17, 'bold')
s.box(620, 136, 160, 60, ['Standard', 'rating OK'], '#ffffff', GREEN, size=17)
s.ar(400, 206, 400, 232); lab(s, 412, 226, 'Yes', RED, 'start', 17, 'bold')
s.box(150, 234, 500, 44, ['Check each instrument type'], A, A2, '#ffffff', 18)
s.ln(400, 278, 400, 296, A2, 2.5); s.ln(88, 296, 712, 296, A2, 2.5)
items = [['Pressure', 'Use absolute', 'transmitter'], ['Gas flow', 'Add density', 'or P and T', 'compensation'],
         ['O2 analyzer', 'Recalibrate', 'for altitude'], ['Electronics', 'Derate, watch', 'overheating'], ['Level', 'Compensated DP', 'or absolute']]
for i, it in enumerate(items):
    c = 88 + 156 * i
    s.ar(c, 296, c, 314, A2)
    s.box(c - 74, 316, 148, 150, it, L if i % 2 == 0 else '#ffffff', A2, size=17)
s.box(40, 490, 720, 50, ['RTDs and thermocouples need no altitude correction'], '#ffffff', GREEN, size=18, bold_first=False)
fig(slug, 'altitude-effects-instrument-checklist-flowchart',
    'Altitude effects checklist flowchart for pressure, gas flow, oxygen analyzer, electronics and level',
    'Diagram by Instrumentation Blog of the altitude checks above the 2000 m datasheet rating: absolute pressure, gas flow compensation, analyzer recalibration, derating and level compensation.',
    'Rules to be followed in Altitude Effects', s.svg())

s = S(520, 'Four plant examples of altitude effects on oxygen sensor, DP flow meter, pressure gauge and transmitter')
s.head('Altitude Effects: 4 Real Plant Examples', A2)
cards = [('Mountain power plant', 'Oxygen sensor', 'Shows less oxygen', 'than really present', 'Fix: recalibrate'),
         ('3000 m air flow line', 'DP flow meter', 'Under reads the flow', 'because air is thin', 'Fix: density compensation'),
         ('Refinery at 2500 m', 'Pressure gauge', 'Zero reading shifts', 'in lighter atmosphere', 'Fix: absolute type'),
         ('Desert site at 3000 m', 'Transmitter electronics', 'May overheat due', 'to poor cooling', 'Fix: derate, check rating')]
for i, c in enumerate(cards):
    x = 30 + 390 * (i % 2); y = 58 + 196 * (i // 2)
    rect(s, x, y, 350, 182, L if i in (0, 3) else '#ffffff', A2, 2.5, 12)
    lab(s, x + 175, y + 32, c[0], A2, 'middle', 19, 'bold')
    lab(s, x + 175, y + 64, c[1], INK, 'middle', 18, 'bold')
    lab(s, x + 175, y + 96, c[2], RED); lab(s, x + 175, y + 122, c[3], RED)
    lab(s, x + 175, y + 160, c[4], GREEN, 'middle', 17, 'bold')
s.box(30, 456, 740, 50, ['Temperature sensors are not directly affected by altitude'], A, A2, '#ffffff', 18, bold_first=False)
fig(slug, 'altitude-effects-plant-examples-infographic',
    'Altitude effects examples: oxygen sensor reads low, DP flow under reads, gauge zero shifts',
    'Diagram by Instrumentation Blog of four plant cases at 2500 to 3000 m showing how altitude changes oxygen, flow, pressure and electronics, and the fix for each.',
    'Let us have an Quick Recap with Examples', s.svg())

# ================= 4. PLC ANALOG INPUT =================
slug = 'plc-analog-input-explained'
A, A2, L = '#15803d', '#14532d', '#f0fdf4'

s = S(510, 'Two wire 4 to 20 mA transmitter wired to a PLC analog input module with 250 ohm shunt and ADC')
s.head('PLC Analog Input Wiring: 2 Wire 4 to 20 mA Loop', A2)
s.box(40, 70, 200, 110, ['Level transmitter', '2 wire, 4 to 20 mA', '0 to 5 m'], L, A2, size=17)
s.box(40, 250, 200, 90, ['24 V DC', 'loop supply'], '#ffffff', A2, size=18)
rect(s, 470, 66, 300, 284, L, A2, 2.5, 10)
lab(s, 620, 92, 'S7 1500 AI module', A2, 'middle', 18, 'bold')
s.pl([(240, 280), (290, 280), (290, 160), (240, 160)], RED, 3, arrow=False)
s.ln(240, 110, 470, 110, A, 3)
s.pl([(470, 300), (380, 300), (380, 320), (240, 320)], INK, 3, arrow=False)
for x, y in ((240, 110), (240, 160), (240, 280), (240, 320), (470, 110), (470, 300)): dot(s, x, y, INK, 5)
lab(s, 254, 102, '−', INK, 'start', 20, 'bold'); lab(s, 254, 152, '+', RED, 'start', 20, 'bold')
lab(s, 254, 272, '+', RED, 'start', 20, 'bold'); lab(s, 254, 314, '−', INK, 'start', 20, 'bold')
lab(s, 380, 100, '4 to 20 mA', A, 'middle', 17, 'bold')
lab(s, 482, 136, 'I+', A2, 'start', 17, 'bold'); lab(s, 482, 290, 'I−', A2, 'start', 17, 'bold')
s.pl([(470, 110), (560, 110), (560, 170)], INK, 2.5, arrow=False)
rect(s, 545, 170, 30, 90, '#ffffff', INK, 2.5)
s.pl([(560, 260), (560, 300), (470, 300)], INK, 2.5, arrow=False)
s.pl([(560, 140), (700, 140), (700, 180)], GREY, 2, arrow=False)
s.pl([(560, 280), (700, 280), (700, 240)], GREY, 2, arrow=False)
dot(s, 560, 140, INK, 4); dot(s, 560, 280, INK, 4)
lab(s, 588, 208, '250 Ω', INK, 'start', 17, 'bold'); lab(s, 588, 231, 'shunt', INK, 'start', 17)
s.box(650, 180, 100, 60, ['ADC'], A, A2, '#ffffff', 18)
s.ar(620, 350, 620, 398)
s.box(500, 400, 270, 90, ['PLC CPU', 'raw 0 to 27648', 'scaled every scan'], A, A2, '#ffffff', 18)
s.box(40, 400, 420, 90, ['Shunt turns current into voltage', '4 to 20 mA × 250 Ω', '= 1 to 5 V for the ADC'], '#ffffff', A, size=17)
fig(slug, 'plc-analog-input-2-wire-transmitter-wiring-diagram',
    'PLC analog input wiring of a 2 wire transmitter to an S7 1500 module',
    'Diagram by Instrumentation Blog of a loop powered level transmitter wired to the I+ and I minus terminals, where a 250 ohm shunt gives 1 to 5 V for the ADC.',
    'Siemens S7-1500 Analog Input Wiring for 4-20 mA Transmitters', s.svg())

s = S(600, 'Flowchart of the PLC analog input signal path with NAMUR NE43 fault check and pump control setpoints')
s.head('PLC Analog Input Signal Path With Fault Check', A2)
for i, (a, b) in enumerate((('1  Sensor measures', 'tank level 0 to 5 m'), ('2  Transmitter sends', '4 to 20 mA current'), ('3  AI module ADC', 'raw value 0 to 27648'))):
    y = 60 + 80 * i
    s.box(40, y, 380, 58, [a, b], L if i % 2 == 0 else '#ffffff', A2, size=17)
    s.ar(230, y + 58, 230, y + 78)
s.box(500, 140, 270, 58, ['4 mA = 0 %', '20 mA = 100 %'], '#ffffff', A, size=17)
s.box(500, 220, 270, 58, ['12 mA = 50 %', 'raw value 13824'], '#ffffff', A, size=17)
s.ln(420, 169, 498, 169, A, 2, '5,4'); s.ln(420, 249, 498, 249, A, 2, '5,4')
s.dia(230, 340, 380, 84, ['Below 3.6 mA or', 'above 20.5 mA?'], '#fff7e6', A2, 18)
s.ar(420, 340, 498, 340); lab(s, 459, 330, 'Yes', RED, 'middle', 17, 'bold')
s.box(500, 306, 270, 68, ['Wire break or', 'sensor fault alarm'], '#ffffff', RED, size=17)
s.ar(230, 382, 230, 400); lab(s, 242, 396, 'No', GREEN, 'start', 17, 'bold')
s.box(40, 402, 380, 58, ['4  NORM_X and SCALE_X', 'raw value to metres'], L, A2, size=17)
s.ar(230, 460, 230, 480)
s.box(40, 482, 380, 100, ['Pump control', 'START at 1.0 m', 'STOP at 4.5 m', 'High high alarm 4.8 m'], A, A2, '#ffffff', 17)
s.box(500, 402, 270, 68, ['NAMUR NE43', 'diagnostic limits'], '#ffffff', A, size=17)
fig(slug, 'plc-analog-input-signal-path-flowchart',
    'PLC analog input signal path from level sensor to pump control with wire break check',
    'Diagram by Instrumentation Blog of the four step PLC analog input path for a 0 to 5 m tank, with the 3.6 and 20.5 mA fault check and pump setpoints.',
    'PLC Analog Input: The 4-Step Signal Path Every Beginner Must Master', s.svg())

s = S(520, 'PLC analog input scaling table from 4 to 20 mA to Siemens S7 raw value and level in metres')
s.head('PLC Analog Input Scaling: mA to S7 Raw Value', A2)
table(s, 40, 60, [(160, 'Current'), (140, '% of range'), (200, 'S7 raw value'), (220, 'Level 0 to 5 m')],
      [('4.0 mA', '0 %', '0', '0.00 m'), ('8.0 mA', '25 %', '6912', '1.25 m'), ('12.0 mA', '50 %', '13824', '2.50 m'),
       ('16.0 mA', '75 %', '20736', '3.75 m'), ('20.0 mA', '100 %', '27648', '5.00 m')], A, A2, L, 48, 17)
s.box(40, 368, 720, 64, ['EU = LRV + (mA minus 4) ÷ 16 × (URV minus LRV)', '16 mA: (12 ÷ 16) × 5 m = 3.75 m'], A, A2, '#ffffff', 17)
s.box(40, 446, 720, 52, ['Raw value = (mA minus 4) ÷ 16 × 27648'], L, A2, size=18, bold_first=False)
fig(slug, 'plc-analog-input-s7-raw-value-scaling-infographic',
    'PLC analog input scaling table from mA to S7 raw value and metres',
    'Diagram by Instrumentation Blog of the Siemens S7 scaling table where 4, 8, 12, 16 and 20 mA give raw values 0 to 27648 and a 0 to 5 m level.',
    'PLC Analog Input Scaling Reference Table (Siemens S7 Normalised Values)', s.svg())

# ================= 5. VOLTAGE REFERENCE =================
slug = 'voltage-reference-ic-selection'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'

s = S(480, 'Series voltage reference and shunt voltage reference circuits with load, feed resistor and ground')
s.head('Voltage Reference: Series vs Shunt Circuits', A2)
rect(s, 20, 56, 365, 410, L, A, 1.5, 12, '6,5'); rect(s, 405, 56, 375, 410, '#ffffff', A, 1.5, 12, '6,5')
lab(s, 202, 86, 'Series reference (3 pins)', A2, 'middle', 19, 'bold'); lab(s, 592, 86, 'Shunt reference (2 pins)', A2, 'middle', 19, 'bold')
lab(s, 56, 171, 'Vin', INK, 'end', 17, 'bold')
s.ln(60, 165, 140, 165, INK, 2.5)
s.box(140, 120, 120, 90, ['Series', 'reference'], A, A2, '#ffffff', 17)
s.ln(260, 165, 340, 165, INK, 2.5); lab(s, 300, 155, 'Vout', A2, 'middle', 17, 'bold')
s.ln(340, 165, 340, 220, INK, 2.5); rect(s, 325, 220, 30, 80, '#ffffff', INK, 2.5); s.ln(340, 300, 340, 350, INK, 2.5)
lab(s, 316, 266, 'Load', INK, 'end', 17)
s.ln(200, 210, 200, 350, INK, 2.5); s.ln(200, 350, 340, 350, INK, 2.5); s.ln(270, 350, 270, 358, INK, 2.5); ground(s, 270, 358)
for i, t in enumerate(('Pass transistor in series', 'Low quiescent current', 'No resistor to calculate')): lab(s, 202, 406 + 26 * i, t, INK)
lab(s, 436, 171, 'Vin', INK, 'end', 17, 'bold')
s.ln(440, 165, 470, 165, INK, 2.5); rect(s, 470, 150, 90, 30, '#ffffff', INK, 2.5); lab(s, 515, 140, 'R feed', INK, 'middle', 17, 'bold')
s.ln(560, 165, 720, 165, INK, 2.5); lab(s, 670, 155, 'Vout', A2, 'middle', 17, 'bold'); dot(s, 620, 165)
s.ln(620, 165, 620, 222, INK, 2.5)
poly(s, [(605, 250), (635, 250), (620, 222)], A, A2, 2)
s.pl([(600, 228), (605, 222), (635, 222), (640, 216)], A2, 2.5, arrow=False)
s.ln(620, 250, 620, 350, INK, 2.5)
lab(s, 594, 234, 'Shunt', A2, 'end', 17, 'bold'); lab(s, 594, 257, 'ref', A2, 'end', 17, 'bold')
s.ln(720, 165, 720, 220, INK, 2.5); rect(s, 705, 220, 30, 80, '#ffffff', INK, 2.5); s.ln(720, 300, 720, 350, INK, 2.5)
lab(s, 698, 266, 'Load', INK, 'end', 17)
s.ln(620, 350, 720, 350, INK, 2.5); s.ln(670, 350, 670, 358, INK, 2.5); ground(s, 670, 358)
for i, t in enumerate(('Sits in parallel with the load', 'Works from any supply', 'Handles supplies above 40 V')): lab(s, 592, 406 + 26 * i, t, INK)
fig(slug, 'voltage-reference-series-vs-shunt-circuit-diagram',
    'Voltage reference series vs shunt circuit diagram with load, feed resistor and ground',
    'Diagram by Instrumentation Blog of a three pin series reference in line with the load and a two pin shunt reference fed through a resistor across the load.',
    'Series and Shunt Topologies Compared', s.svg())

s = S(590, 'Flowchart of a voltage reference ADC error budget: 2125 ppm, 5.31 mV and 8.70 LSB')
s.head('Voltage Reference Error Budget for a 12 Bit ADC', A2)
s.box(40, 56, 720, 50, ['2.5 V reference, 0.1 %, 25 ppm per °C, 25 to 70 °C, 12 bit'], A, A2, '#ffffff', 17, bold_first=False)
st = [('1  Initial error', '0.1 × 10000 = 1000 ppm'), ('2  Drift', '25 × 45 = 1125 ppm'), ('3  Total', '1000 + 1125 = 2125 ppm'),
      ('4  Error in volts', '2.5 × 2125 ÷ 1000000 = 5.31 mV'), ('5  One LSB', '2.5 ÷ 4096 = 0.61 mV'), ('6  Error in counts', '5.31 ÷ 0.61 = 8.70 LSB')]
for i, (a, b) in enumerate(st):
    y = 126 + 76 * i
    s.box(40, y, 440, 56, [a, b], L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 5: s.ar(260, y + 56, 260, y + 74)
notes = [(126, ['Calibration', 'removes initial', 'error only']), (278, ['Drift and noise', 'stay, so pick a', 'lower tempco']), (430, ['Linear sum is', 'worst case, safe', 'for industry'])]
for y, n in notes:
    s.ln(480, y + 66, 518, y + 66, A, 2, '5,4')
    s.box(520, y, 240, 132, n, '#ffffff', A, size=17)
fig(slug, 'voltage-reference-adc-error-budget-flowchart',
    'Voltage reference error budget steps from ppm to mV to ADC LSB counts',
    'Diagram by Instrumentation Blog of the ADC error budget for a 2.5 V, 0.1 percent, 25 ppm per °C reference: 2125 ppm, 5.31 mV and 8.70 LSB at 12 bits.',
    'ADC Error Budget Formula', s.svg())

s = S(510, 'Shunt reference resistor sizing for LM4040 with R max 8.96 kilohm and R min 3.01 kilohm')
s.head('Shunt Reference Resistor Sizing: LM4040 Example', A2)
for i, (a, b) in enumerate((('Supply', '12 to 48 V'), ('Load', '0.1 to 1 mA'), ('LM4040 current', '60 µA to 15 mA'))):
    s.box(30 + 255 * i, 58, 230, 70, [a, b], L, A2, size=18)
s.box(30, 148, 360, 110, ['R max', '(12 minus 2.5) ÷ (1 + 0.06) mA', '= 8.96 kΩ'], '#ffffff', A2, size=17)
s.box(410, 148, 360, 110, ['R min', '(48 minus 2.5) ÷ (0.1 + 15) mA', '= 3.01 kΩ'], '#ffffff', A2, size=17)
X = lambda r: 80 + r * 64
rect(s, X(3.01), 316, X(8.96) - X(3.01), 28, '#dcfce7', GREEN, 2, 4)
s.ln(80, 330, 720, 330, INK, 2.5)
for r in range(0, 11, 2):
    s.ln(X(r), 322, X(r), 338, INK, 2); lab(s, X(r), 362, f'{r} kΩ' if r == 10 else str(r), INK)
lab(s, X(3.01), 304, '3.01 kΩ', GREEN, 'middle', 17, 'bold'); lab(s, X(8.96), 304, '8.96 kΩ', GREEN, 'middle', 17, 'bold')
lab(s, 400, 396, 'Choose a standard value inside the green band', A2, 'middle', 18, 'bold')
s.box(30, 418, 740, 76, ['Pick near the upper end to save feed current,', 'then check resistor wattage at 48 V input'], A, A2, '#ffffff', 17, bold_first=False)
fig(slug, 'voltage-reference-shunt-resistor-sizing-infographic',
    'Voltage reference shunt resistor sizing: LM4040 from 12 to 48 V needs 3.01 to 8.96 kilohm',
    'Diagram by Instrumentation Blog of shunt resistor limits for a 2.5 V LM4040 fed from 12 to 48 V with a 0.1 to 1 mA load, giving 3.01 to 8.96 kilohm.',
    'Second Worked Example: Sizing a Shunt Resistor', s.svg())

# ================= 6. REMOTE SEAL =================
slug = 'pressure-transmitter-remote-seal-temperature-effect'
A, A2, L = '#b45309', '#78350f', '#fffbeb'

s = S(520, 'Remote seal DP level transmitter on a tank with diaphragm seals and equal capillaries')
s.head('Remote Seal DP Level System With Capillaries', A2)
rect(s, 60, 100, 200, 380, '#ffffff', A2, 3, 6)
rect(s, 62, 240, 196, 238, '#e0f2fe', '#e0f2fe', 0)
lab(s, 160, 180, 'Vapour space', GREY, 'middle', 17); lab(s, 160, 360, 'Process liquid', A2, 'middle', 18, 'bold')
rect(s, 260, 120, 16, 40, A, A2, 2, 2); rect(s, 260, 410, 16, 40, A, A2, 2, 2)
lab(s, 268, 86, 'LP diaphragm seal', A2, 'middle', 17, 'bold')
s.pl([(276, 140), (420, 140), (420, 260), (470, 260)], A2, 4, arrow=False)
s.pl([(276, 430), (440, 430), (440, 320), (470, 320)], A2, 4, arrow=False)
lab(s, 300, 130, 'LP capillary', A2, 'start', 17); lab(s, 300, 420, 'HP capillary', A2, 'start', 17)
lab(s, 290, 462, 'HP diaphragm seal', A2, 'start', 17, 'bold')
lab(s, 555, 182, 'Equal capillary lengths', A, 'middle', 17, 'bold'); lab(s, 555, 204, 'cancel the temperature error', A, 'middle', 17)
s.box(470, 222, 170, 136, ['DP', 'transmitter'], L, A2, size=18)
card(s, 460, 376, 320, ['Capillary ID 1.5 to 2.5 mm', 'Seal: 316 SS, C276, tantalum', 'Fill: silicone or glycerine'], A2, '#ffffff', 17, 30)
fig(slug, 'remote-seal-dp-level-capillary-diagram',
    'Remote seal DP level transmitter with diaphragm seals and equal capillaries on a tank',
    'Diagram by Instrumentation Blog of a DP level transmitter with HP and LP diaphragm seals linked by equal fill fluid capillaries of 1.5 to 2.5 mm bore.',
    'How the Remote Seal System Works', s.svg())

s = S(630, 'Flowchart of how ambient temperature makes remote seal fill fluid expand and shift the zero')
s.head('Remote Seal Temperature Error: Cause to Effect', A2)
st = [('Ambient rises 10 °C', 'sun, season or day to night'), ('Fill fluid expands', 'silicone β = 0.00096 per °C'),
      ('5 m capillary, 2 mm ID', 'holds about 15.7 cm³'), ('Volume change', '0.00096 × 15.7 × 10 = 0.151 cm³'),
      ('Stiff sensing element', 'turns it into 3 to 8 mbar')]
for i, (a, b) in enumerate(st):
    y = 60 + 80 * i
    s.box(40, y, 400, 60, [a, b], L if i % 2 == 0 else '#ffffff', A2, size=17)
    s.ar(240, y + 60, 240, y + 78)
s.box(520, 140, 250, 130, ['Glycerine fill', 'β = 0.00045', 'about half', 'the error'], '#ffffff', GREEN, size=17)
s.box(520, 300, 250, 130, ['Mainly a zero shift,', 'span error if the', 'two sides differ', 'in temperature'], '#ffffff', A, size=17)
s.ln(440, 170, 518, 205, GREEN, 2, '5,4'); s.ln(440, 410, 518, 365, A, 2, '5,4')
s.dia(240, 500, 400, 84, ['DP with equal capillaries', 'at same temperature?'], '#fff7e6', A2, 17)
s.ar(440, 500, 518, 500); lab(s, 479, 490, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(520, 466, 250, 68, ['Errors cancel', 'at the DP cell'], '#ffffff', GREEN, size=17)
s.ar(240, 542, 240, 562); lab(s, 252, 558, 'No', RED, 'start', 17, 'bold')
s.box(40, 564, 400, 50, ['Zero shift stays in the reading'], '#ffffff', RED, size=17, bold_first=False)
fig(slug, 'remote-seal-temperature-error-flowchart',
    'Remote seal temperature error flowchart from fill fluid expansion to zero shift',
    'Diagram by Instrumentation Blog of how a 10 °C rise expands silicone fill in a 5 m capillary by 0.151 cm³, giving 3 to 8 mbar of zero error.',
    'Why Temperature Causes a Remote Seal Measurement Error', s.svg())

s = S(530, 'Bar chart of fill fluid thermal expansion coefficients for remote seal capillaries with temperature ranges')
s.head('Remote Seal Fill Fluid Expansion Coefficients', A2)
lab(s, 420, 76, 'β per °C (lower is better)', A2, 'middle', 17, 'bold'); lab(s, 728, 76, 'Range °C', A2, 'middle', 17, 'bold')
fl = [('Silicone DC200', 0.00096, '−40 to 200'), ('Food grade silicone', 0.00095, '−40 to 200'), ('Halocarbon', 0.00080, '−18 to 175'),
      ('Silicone DC704', 0.00078, '−40 to 315'), ('Propylene glycol', 0.00050, '−45 to 150'), ('Glycerine/water', 0.00045, '−10 to 120')]
for i, (n, b, r) in enumerate(fl):
    y = 92 + 54 * i; w = round(b * 343750)
    lab(s, 245, y + 28, n, A2, 'end', 17, 'bold')
    rect(s, 255, y + 8, w, 32, '#86efac' if b < 0.0006 else ('#fcd34d' if i else A), A2, 2, 4)
    lab(s, 263 + w, y + 30, f'{b:.5f}', INK, 'start', 17)
    lab(s, 728, y + 30, r, INK, 'middle', 17)
s.box(30, 430, 740, 76, ['Glycerine/water (80/20) roughly halves the error vs DC200', 'but cannot be used below minus 10 °C'], L, A2, size=17, bold_first=False)
fig(slug, 'remote-seal-fill-fluid-expansion-chart',
    'Remote seal fill fluid chart comparing expansion of silicone, halocarbon, glycol and glycerine',
    'Diagram by Instrumentation Blog of the thermal expansion of six capillary fill fluids, from 0.00096 per °C for silicone DC200 to 0.00045 for glycerine and water.',
    'Fill Fluid Selection for Capillary Systems', s.svg())

# ================= 7. SIL DETERMINATION =================
slug = 'sil-determination-risk-graph-lopa-consequence-severity-matrix'
A, A2, L = '#be123c', '#881337', '#fff1f2'

s = S(550, 'Risk graph path for a reactor runaway: C3, F2, P2 and W1 giving SIL 1, W2 giving SIL 2')
s.head('SIL Determination Risk Graph: Reactor Runaway Path', A2)
rows = [('C', 'Consequence', [('C1', 'minor injury'), ('C2', 'serious harm'), ('C3', 'one fatality'), ('C4', 'many deaths')], 2),
        ('F', 'Occupancy', [('F1', 'rare occupancy'), ('F2', 'frequent occupancy')], 1),
        ('P', 'Avoidance', [('P1', 'avoidance possible'), ('P2', 'almost impossible')], 1),
        ('W', 'Demand rate', [('W1', 'very low'), ('W2', 'low'), ('W3', 'relatively high')], 0)]
cen = []
for r, (k, nm, opts, sel) in enumerate(rows):
    y = 66 + 100 * r
    s.box(30, y, 150, 64, [k, nm], A2, A2, '#ffffff', 17)
    n = len(opts); w = (572 - 10 * (n - 1)) / n
    for j, (a, b) in enumerate(opts):
        x = 192 + j * (w + 10)
        chip(s, x, y, w, 64, [a, b], A if j == sel else '#ffffff', A2, '#ffffff' if j == sel else INK)
        if j == sel: cen.append((x + w / 2, y))
for (x1, y1), (x2, y2) in zip(cen, cen[1:]): s.ar(round(x1), y1 + 64, round(x2), y2 - 2, INK, 2.5)
s.box(30, 466, 150, 64, ['Result', 'SIL target'], A2, A2, '#ffffff', 17)
s.box(192, 466, 280, 64, ['W1 gives SIL 1', 'article example'], A, A2, '#ffffff', 17)
s.box(484, 466, 280, 64, ['If W were W2', 'output is SIL 2'], '#ffffff', A2, size=17)
s.ar(round(cen[3][0]), 430, 332, 464, INK, 2.5)
s.ar(round(cen[3][0]) + 194, 430, 624, 464, GREY, 2, '6,4')
fig(slug, 'sil-determination-risk-graph-diagram',
    'SIL determination risk graph path C3 F2 P2 W1 giving SIL 1 for a reactor runaway',
    'Diagram by Instrumentation Blog of the risk graph branches for the reactor runaway example, where C3, F2, P2 and W1 give SIL 1 and W2 would give SIL 2.',
    'Method 1: The Risk Graph as a SIL Determination Tool', s.svg())

s = S(610, 'LOPA flowchart: 0.1 per year initiating event, two IPLs and a 0.25 modifier give 0.000025 per year')
s.head('SIL Determination by LOPA: Reactor Example', A2)
st = [('Initiating event', 'loss of cooling, 0.1 per year'), ('× IPL 1', 'PFD 0.1'), ('× IPL 2', 'PFD 0.01'),
      ('× Conditional modifier', '0.25'), ('Mitigated frequency', '0.1 × 0.1 × 0.01 × 0.25 = 0.000025')]
for i, (a, b) in enumerate(st):
    y = 60 + 74 * i
    s.box(40, y, 400, 56, [a, b], A if i == 4 else (L if i % 2 == 0 else '#ffffff'), A2, '#ffffff' if i == 4 else A2, 17)
    if i < 4: s.ar(240, y + 56, 240, y + 72)
s.box(520, 134, 250, 110, ['Each IPL credit', 'cuts the event', 'frequency'], '#ffffff', A, size=17)
s.box(520, 282, 250, 110, ['Risk graph gave', 'SIL 1, LOPA gives', 'no SIF here'], '#ffffff', A, size=17)
s.ar(240, 412, 240, 432)
s.dia(240, 476, 400, 84, ['Above target of', '0.0001 per year?'], '#fff7e6', A2, 18)
s.ar(440, 476, 518, 476); lab(s, 479, 466, 'Yes', RED, 'middle', 17, 'bold')
s.box(520, 442, 250, 68, ['SIF PFD = target', '÷ mitigated, map SIL'], '#ffffff', RED, size=17)
s.ar(240, 518, 240, 538); lab(s, 252, 534, 'No', GREEN, 'start', 17, 'bold')
s.box(40, 540, 400, 52, ['Tolerable: no SIF required'], '#ffffff', GREEN, size=18, bold_first=False)
fig(slug, 'sil-determination-lopa-calculation-flowchart',
    'SIL determination by LOPA flowchart with initiating event, IPL credits and tolerable risk check',
    'Diagram by Instrumentation Blog of the LOPA steps for the reactor case: 0.1 per year, IPLs of 0.1 and 0.01 and a 0.25 modifier give 0.000025 per year, so no SIF.',
    'Method 2: LOPA as a SIL Determination Method', s.svg())

s = S(450, 'Comparison table of risk graph, LOPA and consequence severity matrix for SIL determination')
s.head('SIL Determination Methods Compared', A2)
table(s, 30, 60, [(170, 'Criteria'), (190, 'Risk Graph'), (190, 'LOPA'), (190, 'Severity Matrix')],
      [('Type', 'Qualitative', 'Semi quantitative', 'Qualitative'), ('Time each', '5 to 15 min', '30 to 60 min', '2 to 5 min'),
       ('Conservatism', 'Up to 1 SIL more', 'Least', 'Most'), ('Consistency', 'Moderate', 'High', 'Low'),
       ('Calibration', 'High need', 'Low need', 'High need'), ('Best use', 'Mid size studies', 'SIL 2 and above', 'Screening only')], A, A2, L, 48, 17)
lab(s, 400, 424, 'IEC 61511 accepts all three if calibrated and documented', A2, 'middle', 18, 'bold')
fig(slug, 'sil-determination-methods-comparison-infographic',
    'Risk graph vs LOPA vs severity matrix comparison of time, conservatism and best use',
    'Diagram by Instrumentation Blog comparing the three SIL determination methods by type, study time per scenario, conservatism, consistency, calibration need and best use.',
    'Risk Graph vs LOPA vs Consequence Severity Matrix: Full Comparison', s.svg())

# ================= 8. DCS ONLINE DOWNLOAD =================
slug = 'dcs-online-download-configuration-in-run'
A, A2, L = '#0e7490', '#164e63', '#ecfeff'

s = S(600, 'DCS online download architecture with ES, OS, redundant AS pair and PROFIBUS DP slave added by CiR')
s.head('DCS Online Download With Siemens CiR', A2)
s.box(40, 66, 200, 80, ['Engineering', 'station (ES)'], L, A2, size=18)
s.box(560, 66, 200, 80, ['Operator', 'station (OS)'], L, A2, size=18)
lab(s, 400, 104, 'Change compiled on ES,', A2, 'middle', 17, 'bold'); lab(s, 400, 128, 'sent with CPU in RUN', A2, 'middle', 17, 'bold')
s.ln(140, 146, 140, 190, A2, 3); s.ln(660, 146, 660, 190, A2, 3); s.ln(140, 190, 660, 190, A2, 4)
lab(s, 400, 180, 'Plant bus', GREY, 'middle', 17)
s.ln(290, 190, 290, 230, A2, 3); s.ln(540, 190, 540, 230, A2, 3)
s.box(200, 230, 180, 80, ['AS primary', 'S7 400 in RUN'], A, A2, '#ffffff', 17)
s.box(450, 230, 180, 80, ['AS standby', 'loaded first'], '#ffffff', A2, size=17)
s.ln(380, 285, 450, 285, A2, 2.5, '5,4'); lab(s, 415, 274, 'sync', A2, 'middle', 17, 'bold')
s.ln(290, 310, 290, 340, A2, 3)
s.box(200, 340, 180, 56, ['CP 443 5 Ext'], L, A2, size=17)
s.ln(290, 396, 290, 440, A2, 3); s.ln(60, 440, 760, 440, '#7c3aed', 4)
lab(s, 310, 430, 'PROFIBUS DP, up to 125 slaves', '#7c3aed', 'start', 17, 'bold')
for i, x in enumerate((50, 230, 410)):
    s.ln(x + 75, 440, x + 75, 470, '#7c3aed', 3)
    s.box(x, 470, 150, 50, [f'Slave {i + 1}'], '#ffffff', '#7c3aed', size=17)
s.ln(665, 440, 665, 470, GREEN, 3, '5,4')
chip(s, 590, 470, 150, 50, ['New slave'], '#f0fdf4', GREEN, GREEN, 17, '6,4')
lab(s, 665, 544, 'added with CiR', GREEN, 'middle', 17, 'bold')
lab(s, 400, 576, 'During CiR sync the I/O is held at its last value', A2, 'middle', 17)
fig(slug, 'dcs-online-download-cir-architecture-diagram',
    'DCS online download architecture with redundant controllers and PROFIBUS slave added by CiR',
    'Diagram by Instrumentation Blog of an ES sending a change to a running S7 400 pair, with the standby loaded first and a PROFIBUS DP slave added by CiR.',
    'How Siemens Configuration in Run Works', s.svg())

s = S(500, 'Flowchart of 7 steps for a safe DCS online download with verify and roll back decision')
s.head('DCS Online Download: 7 Step Safe Procedure', A2)
left = [('1  Back up', 'project and controller state'), ('2  Compare', 'online vs offline differences'),
        ('3  Approve MOC', 'change sign off complete'), ('4  Simulate', 'test system or simulator')]
right = [('5  Notify operators', 'timing and affected loops'), ('6  Download at low load', 'one controller at a time'),
         ('7  Verify', 'outputs, alarms, redundancy')]
for i, (a, b) in enumerate(left):
    y = 60 + 80 * i
    s.box(40, y, 330, 60, [a, b], L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 3: s.ar(205, y + 60, 205, y + 78)
for i, (a, b) in enumerate(right):
    y = 60 + 80 * i
    s.box(430, y, 330, 60, [a, b], L if i % 2 == 1 else '#ffffff', A2, size=17)
    if i < 2: s.ar(595, y + 60, 595, y + 78)
s.pl([(370, 330), (395, 330), (395, 90), (428, 90)], A2, 2.5)
s.ar(595, 280, 595, 306)
s.dia(595, 350, 330, 84, ['Outputs and', 'redundancy OK?'], '#fff7e6', A2, 17)
s.ar(595, 392, 595, 418); lab(s, 607, 412, 'Yes', GREEN, 'start', 17, 'bold')
s.box(430, 420, 330, 60, ['Log the change', 'time, author, scope'], '#ffffff', GREEN, size=17)
s.pl([(430, 350), (410, 350), (410, 450), (372, 450)], RED, 2.5); lab(s, 404, 394, 'No', RED, 'end', 17, 'bold')
s.box(40, 420, 330, 60, ['Roll back', 'to the previous version'], '#ffffff', RED, size=17)
fig(slug, 'dcs-online-download-safe-steps-flowchart',
    'DCS online download 7 step procedure: back up, compare, MOC, simulate, notify, download, verify',
    'Diagram by Instrumentation Blog of the seven steps for a safe DCS online download, with a verify check that either logs the change or rolls back.',
    '7 Proven Steps for a Safe Download', s.svg())

s = S(470, 'DCS download window timeline: 4 min download, 3 min sync, 5 min verify per controller, 72 min for 6')
s.head('DCS Online Download Window Calculation', A2)
s.box(40, 56, 720, 56, ['Window = Controllers × (Download + Sync + Verification)'], A, A2, '#ffffff', 18)
lab(s, 400, 140, 'One controller = 12 min', A2, 'middle', 18, 'bold')
for x, w, c, t in ((100, 200, A, 'Download 4 min'), (300, 150, '#d97706', 'Sync 3 min'), (450, 250, GREEN, 'Verify 5 min')):
    rect(s, x, 152, w, 48, c, '#ffffff', 2, 0); lab(s, x + w / 2, 182, t, '#ffffff', 'middle', 17, 'bold')
lab(s, 400, 246, '6 controllers, one at a time', A2, 'middle', 18, 'bold')
for i in range(6):
    rect(s, 100 + 100 * i, 258, 100, 46, A if i % 2 == 0 else '#67e8f9', '#ffffff', 2, 0)
    lab(s, 150 + 100 * i, 287, f'C{i + 1}', '#ffffff' if i % 2 == 0 else A2, 'middle', 17, 'bold')
s.ln(100, 314, 700, 314, INK, 2)
for i in range(7):
    s.ln(100 + 100 * i, 308, 100 + 100 * i, 320, INK, 2); lab(s, 100 + 100 * i, 342, f'{12 * i} min' if i == 6 else str(12 * i), INK)
s.box(200, 370, 400, 76, ['Total = 6 × 12 = 72 min', 'about 1.20 hours'], L, A2, size=18)
fig(slug, 'dcs-online-download-window-timeline-infographic',
    'DCS online download window of 72 minutes for 6 controllers at 12 minutes each',
    'Diagram by Instrumentation Blog of the download window formula, with 4 minutes download, 3 minutes sync and 5 minutes verification per controller, 72 minutes for six.',
    'Download Window Formula', s.svg())

# ================= 9. SENSOR SCALING =================
slug = 'sensor-scaling-instrumentation'
A, A2, L = '#1d4ed8', '#1e3a8a', '#eff6ff'

s = S(560, 'Sensor scaling graph of Y = 15X minus 45 for a 0 to 180 bar sensor with 3 to 15 V output')
s.head('Sensor Scaling Graph: Y = M × X + B', A2)
PX = lambda v: 100 + v * 36
PY = lambda b: 398 - b * 1.6
for b in (45, 90, 135, 180): s.ln(100, PY(b), 640, PY(b), '#e5e7eb', 1)
s.ar(100, 486, 100, 84, INK, 2.5); s.ar(100, 398, 666, 398, INK, 2.5)
for v in (3, 6, 9, 12, 15): s.ln(PX(v), 392, PX(v), 404, INK, 2); lab(s, PX(v), 424, str(v), INK)
for b in (0, 45, 90, 135, 180): lab(s, 90, PY(b) + 6, str(b), INK, 'end')
lab(s, 90, PY(-45) + 6, '−45', RED, 'end', 17, 'bold')
lab(s, 112, 80, 'Y, bar', A2, 'start', 17, 'bold'); lab(s, 680, 404, 'X, volts', A2, 'start', 17, 'bold')
s.ln(PX(0), PY(-45), PX(3), PY(0), RED, 2.5, '7,5')
s.ln(PX(3), PY(0), PX(15), PY(180), A, 4)
s.ln(PX(9), PY(90), PX(12), PY(90), GREY, 2, '5,4'); s.ln(PX(12), PY(90), PX(12), PY(135), GREY, 2, '5,4')
lab(s, (PX(9) + PX(12)) / 2, PY(90) + 24, '3 V', GREY, 'middle', 17, 'bold'); lab(s, PX(12) + 10, (PY(90) + PY(135)) / 2 + 6, '45 bar', GREY, 'start', 17, 'bold')
dot(s, PX(3), PY(0), A, 6); dot(s, PX(15), PY(180), A, 6); dot(s, PX(0), PY(-45), RED, 6)
lab(s, 230, 452, '3 V gives 0 bar', A2, 'start', 17, 'bold')
lab(s, PX(15) - 14, PY(180) - 8, '15 V gives 180 bar', A2, 'end', 17, 'bold')
lab(s, 112, 506, 'B = offset = −45 bar', RED, 'start', 17, 'bold')
s.box(440, 466, 330, 70, ['M = 180 ÷ 12 = 15 bar per V', 'Y = 15X minus 45'], L, A2, size=17)
fig(slug, 'sensor-scaling-linear-graph-diagram',
    'Sensor scaling linear graph showing scale factor M and offset B',
    'Diagram by Instrumentation Blog of the straight line Y = 15X minus 45 for a 0 to 180 bar sensor, with slope 15 bar per volt and offset minus 45.',
    'Linear Relationship Between Signal and Measurement', s.svg())

s = S(560, 'Flowchart of sensor scaling steps: signal span, scale factor, offset, equation and verification')
s.head('Sensor Scaling Steps: 0 to 180 bar, 3 to 15 V', A2)
st = [('1  Signal span', '15 minus 3 = 12 V'), ('2  Scale factor M', '180 ÷ 12 = 15 bar per V'),
      ('3  Offset B', 'minus (3 × 15) = minus 45'), ('4  Equation', 'Y = 15X minus 45')]
for i, (a, b) in enumerate(st):
    y = 60 + 78 * i
    s.box(40, y, 420, 58, [a, b], L if i % 2 == 0 else '#ffffff', A2, size=17)
    s.ar(250, y + 58, 250, y + 76)
s.box(530, 60, 240, 136, ['Inputs', 'Range 0 to 180 bar', 'Signal 3 to 15 V'], '#ffffff', A, size=17)
s.box(530, 216, 240, 136, ['Verify', '15 × 15 minus 45 = 180', '15 × 3 minus 45 = 0'], '#ffffff', A, size=17)
s.dia(250, 414, 400, 84, ['3 V gives 0 and', '15 V gives 180?'], '#fff7e6', A2, 18)
s.ar(450, 414, 528, 414); lab(s, 489, 404, 'No', RED, 'middle', 17, 'bold')
s.box(530, 380, 240, 68, ['Recheck spans', 'and signal limits'], '#ffffff', RED, size=17)
s.ar(250, 456, 250, 476); lab(s, 262, 472, 'Yes', GREEN, 'start', 17, 'bold')
s.box(40, 478, 420, 58, ['Load M and B into the', 'PLC, SCADA or indicator'], A, A2, '#ffffff', 17)
fig(slug, 'sensor-scaling-calculation-steps-flowchart',
    'Sensor scaling calculation flowchart for a 180 bar pressure sensor',
    'Diagram by Instrumentation Blog of the sensor scaling steps: 12 V signal span, 15 bar per volt scale factor, minus 45 offset and a check at 3 and 15 V.',
    'Practical Pressure Sensor Scaling Example', s.svg())

s = S(480, 'Table of scale factor M and offset B for common sensor signals on a 0 to 180 bar range')
s.head('Scale Factor and Offset for Common Signals', A2)
lab(s, 400, 66, 'Same 0 to 180 bar range on each signal', GREY, 'middle', 17)
table(s, 30, 80, [(170, 'Signal'), (160, 'Signal span'), (200, 'Scale factor M'), (210, 'Offset B')],
      [('4 to 20 mA', '16 mA', '11.25 bar per mA', '−45 bar'), ('0 to 20 mA', '20 mA', '9 bar per mA', '0'),
       ('1 to 5 V', '4 V', '45 bar per V', '−45 bar'), ('0 to 5 V', '5 V', '36 bar per V', '0'),
       ('0 to 10 V', '10 V', '18 bar per V', '0'), ('3 to 15 V', '12 V', '15 bar per V', '−45 bar')], A, A2, L, 46, 17)
lab(s, 400, 434, 'Zero based signals need no offset, so B = 0', A2, 'middle', 18, 'bold')
lab(s, 400, 462, 'Live zero signals like 4 to 20 mA reveal cable breaks', INK, 'middle', 17)
fig(slug, 'sensor-scaling-signal-types-infographic',
    'Scale factor and offset table for common mA and volt sensor signals',
    'Diagram by Instrumentation Blog of scale factor M and offset B for six common output signals on a 0 to 180 bar range, worked from Y = M × X + B.',
    'Common Sensor Output Signals Used in Industry', s.svg())

# ================= 10. PLC SEQUENCER =================
slug = 'plc-sequencer-instruction-sqo-sqi'
A, A2, L = '#0f766e', '#134e4a', '#f0fdfa'

s = S(560, 'PLC sequencer instruction mask shown bit by bit: step 12, mask 63, old destination 192, new 204')
s.head('PLC Sequencer Instruction Mask: Bit by Bit', A2)
lab(s, 255, 82, 'Bit', A2, 'end', 17, 'bold')
for i in range(8):
    lab(s, 296 + 56 * i, 82, str(7 - i), GREY if i < 2 else A2, 'middle', 17, 'bold')
rows = [('Step word = 12', '00001100', A), ('Mask = 63', '00111111', '#d97706'), ('Step AND Mask', '00001100', A),
        ('Old destination 192', '11000000', '#64748b'), ('Dest AND NOT Mask', '11000000', '#64748b'), ('New destination 204', '11001100', A2)]
for r, (nm, bits, c) in enumerate(rows):
    y = 96 + 62 * r
    lab(s, 255, y + 29, nm, A2 if r == 5 else INK, 'end', 17, 'bold' if r in (0, 1, 3, 5) else 'normal')
    for i, b in enumerate(bits):
        x = 270 + 56 * i
        rect(s, x, y, 52, 46, c if b == '1' else '#ffffff', c, 2, 6)
        lab(s, x + 26, y + 30, b, '#ffffff' if b == '1' else GREY, 'middle', 18, 'bold')
s.ln(256, 214, 720, 214, GREY, 1.5, '4,4'); s.ln(256, 400, 720, 400, A2, 2)
lab(s, 400, 482, 'Bits 6 and 7 stay with other logic, bits 0 to 5 follow the step table', INK, 'middle', 17)
s.box(60, 498, 680, 46, ['Destination = (Step AND Mask) OR (Destination AND NOT Mask)'], A, A2, '#ffffff', 17)
fig(slug, 'plc-sequencer-instruction-mask-bits-diagram',
    'PLC sequencer instruction mask diagram: step 12 AND mask 63 OR old 192 gives 204',
    'Diagram by Instrumentation Blog of the SQO mask worked bit by bit, where step word 12 and mask 63 keep bits 6 and 7 of destination 192, giving 204.',
    'How the Mask Works', s.svg())

s = S(565, 'Flowchart to build a sequencer program and how SQO steps through positions at run time')
s.head('PLC Sequencer Instruction: Build and Run Flow', A2)
lab(s, 205, 72, 'Build the program', A2, 'middle', 18, 'bold'); lab(s, 600, 72, 'At run time', A2, 'middle', 18, 'bold')
bl = [('1  Draw the step table', 'mark outputs on per step'), ('2  Assign bits', 'one output per bit'), ('3  Enter the array', 'each row as a decimal'),
      ('4  Set mask and length', 'mask 63, length 6'), ('5  Add step trigger', 'timer done bit or sensor'), ('6  Add a reset', 'first scan to safe step 0')]
for i, (a, b) in enumerate(bl):
    y = 86 + 74 * i
    s.box(30, y, 350, 58, [a, b], L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 5: s.ar(205, y + 58, 205, y + 72)
s.box(430, 86, 340, 58, ['Rung goes false to true'], A, A2, '#ffffff', 18)
s.ar(600, 144, 600, 164)
s.box(430, 166, 340, 58, ['POS increments by 1'], '#ffffff', A2, size=18)
s.ar(600, 224, 600, 244)
s.box(430, 246, 340, 70, ['Masked step word', 'sent to the outputs'], L, A2, size=18)
s.ar(600, 316, 600, 334)
s.dia(600, 376, 320, 80, ['POS equal', 'to LEN?'], '#fff7e6', A2, 18)
s.pl([(440, 376), (410, 376), (410, 115), (428, 115)], A2, 2.5); lab(s, 414, 400, 'No', RED, 'start', 17, 'bold')
s.ar(600, 416, 600, 436); lab(s, 612, 432, 'Yes', GREEN, 'start', 17, 'bold')
s.box(430, 438, 340, 70, ['DN bit set, next', 'trigger wraps POS to 1'], '#ffffff', GREEN, size=18)
lab(s, 400, 546, 'The trigger rung must go false again before the next step', INK, 'middle', 17)
fig(slug, 'plc-sequencer-instruction-build-and-run-flowchart',
    'PLC sequencer instruction flowchart: build the step table, then SQO position steps at run time',
    'Diagram by Instrumentation Blog of the six steps to build a sequencer program and the SQO run cycle where POS rises on each false to true rung and wraps to 1.',
    '6 Powerful Steps to Build a Sequencer Program', s.svg())

s = S(530, 'Two way traffic light sequencer step table with binary and decimal step words and times')
s.head('Traffic Light Sequencer Step Table (SQO)', A2)
table(s, 30, 58, [(80, 'Step'), (130, 'Road A'), (130, 'Road B'), (150, 'Binary'), (110, 'Decimal'), (140, 'Time')],
      [('1', 'Green', 'Red', '0000 1100', '12', '30 s'), ('2', 'Yellow', 'Red', '0000 1010', '10', '4 s'),
       ('3', 'Red', 'Red', '0000 1001', '9', '2 s'), ('4', 'Red', 'Green', '0010 0001', '33', '30 s'),
       ('5', 'Red', 'Yellow', '0001 0001', '17', '4 s'), ('6', 'Red', 'Red', '0000 1001', '9', '2 s')], A, A2, L, 46, 17)
cols = [('#fee2e2', RED), ('#fef9c3', '#a16207'), ('#dcfce7', GREEN)]
for i, (r, nm) in enumerate((('A', 'red'), ('A', 'yellow'), ('A', 'green'), ('B', 'red'), ('B', 'yellow'), ('B', 'green'))):
    f, st_ = cols[i % 3]
    chip(s, 30 + 125 * i, 404, 115, 62, [f'bit {i}', f'{r} {nm}'], f, st_, INK, 17)
lab(s, 400, 500, 'Mask 63, length 6, steps 3 and 6 are all red clearance', A2, 'middle', 18, 'bold')
fig(slug, 'plc-sequencer-instruction-traffic-light-table-infographic',
    'Traffic light step table for a PLC sequencer with binary step words',
    'Diagram by Instrumentation Blog of the six step two way traffic light sequence with road A and B lamps, binary and decimal step words, step times and bit map.',
    'Worked Example: Two Way Traffic Light', s.svg())


main()
