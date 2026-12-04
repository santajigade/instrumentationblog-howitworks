import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'

# ================= 1. U tube manometer =================
slug = 'u-tube-manometer-working-formula'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'
LIQ = '#60a5fa'
s = S(560, 'U tube manometer with higher pressure on the left leg and height difference h between the liquid levels')
s.head('U Tube Manometer: Pressure Balance', A2)
# tube: legs at x 300 and 460, inner width 40
lx, rx, w = 280, 460, 44
top, bot = 110, 470
# liquid: left level 330, right level 230
yl, yr = 340, 220
s.raw(f'<path d="M{lx} {top} V{bot-60} Q{lx} {bot+20} {(lx+rx+w)/2} {bot+20} Q{rx+w} {bot+20} {rx+w} {bot-60} V{top}" fill="none" stroke="{A2}" stroke-width="3"/>')
s.raw(f'<path d="M{lx+w} {top} V{bot-60} Q{lx+w} {bot-24} {(lx+rx+w)/2} {bot-24} Q{rx} {bot-24} {rx} {bot-60} V{top}" fill="none" stroke="{A2}" stroke-width="3"/>')
# liquid fill (polygon approx)
s.raw(f'<path d="M{lx+2} {yl} V{bot-60} Q{lx+2} {bot+18} {(lx+rx+w)/2} {bot+18} Q{rx+w-2} {bot+18} {rx+w-2} {bot-60} V{yr} H{rx+2} V{bot-60} Q{rx+2} {bot-22} {(lx+rx+w)/2} {bot-22} Q{lx+w-2} {bot-22} {lx+w-2} {bot-60} V{yl} Z" fill="{LIQ}"/>')
# pressure arrows
s.ar(lx + w/2, 60, lx + w/2, 105, '#b91c1c', 3); s.t(lx + w/2 - 30, 78, 'P1 (higher)', 18, '#b91c1c', 'bold', 'end')
s.ar(rx + w/2, 60, rx + w/2, 105, '#1d4ed8', 3); s.t(rx + w/2 + 30, 78, 'P2 (lower)', 18, '#1d4ed8', 'bold', 'start')
# reference line and h
s.ln(lx - 40, yl, rx + w + 40, yl, GREY, 2, '8 5')
s.t(lx - 50, yl + 6, 'Reference level', 17, GREY, 'normal', 'end')
s.ln(rx + w + 10, yr, rx + w + 60, yr, A, 2)
s.raw(f'<line x1="{rx+w+50}" y1="{yr+4}" x2="{rx+w+50}" y2="{yl-4}" stroke="{A}" stroke-width="2.5" marker-start="url(#ah)" marker-end="url(#ah)"/>')
s.t(rx + w + 70, (yl + yr) / 2 + 6, 'h', 24, A, 'bold', 'start')
s.t(rx + w + 90, (yl + yr) / 2 + 6, 'height difference', 17, A2, 'normal', 'start')
s.t((lx + rx + w) / 2, bot + 60, 'Manometer liquid, density ρm (water, oil or mercury)', 17, A2, 'bold')
s.t((lx + rx + w)/2, 160, 'fluid above, ρf', 17, GREY)
s.box(40, 170, 200, 90, ['Same pressure', 'at reference level', 'in both legs'], L, A, size=17)
s.t(620, 470, 'ΔP = (ρm − ρf) × g × h', 19, A2, 'bold')
fig(slug, 'u-tube-manometer-pressure-balance-diagram',
    'U tube manometer diagram showing higher pressure leg, reference level and height difference h',
    'Diagram by Instrumentation Blog of a U tube manometer: higher pressure on the left leg pushes the liquid down until the raised column h balances the difference.',
    'What Is a U Tube Manometer?', s.svg())

s = S(560, 'U tube manometer reading procedure flowchart with meniscus decision')
s.head('Reading a U Tube Manometer Step by Step', A2)
steps = [['1 Level', 'the case side', 'and front'], ['2 Set zero', 'legs vented'], ['3 Remove', 'air bubbles'],
         ['4 Apply', 'pressure slowly'], ['5 Read at', 'eye level']]
xs = [20, 175, 330, 485, 640]
for i, st in enumerate(steps):
    s.box(xs[i], 70, 140, 100, st, L if i < 4 else A, A, '#1a2b4a' if i < 4 else '#ffffff', size=17)
    if i < 4: s.ar(xs[i] + 140, 120, xs[i] + 173, 120)
s.ar(710, 170, 710, 205); s.pl([(710, 205), (400, 205), (400, 225)])
s.dia(400, 285, 300, 116, ['Which fluid', 'in the tube?'], '#fff7e6', A2)
s.pl([(250, 285), (150, 285), (150, 360)]); s.t(200, 275, 'Water or oil', 17, A2, 'bold')
s.pl([(550, 285), (650, 285), (650, 360)]); s.t(600, 275, 'Mercury', 17, A2, 'bold')
s.box(40, 362, 220, 90, ['Concave meniscus', 'read the BOTTOM'], L, A, size=17)
s.box(540, 362, 220, 90, ['Convex meniscus', 'read the TOP'], L, A, size=17)
s.box(160, 480, 480, 60, ['Record fluid temperature for density correction'], '#ffffff', A2, size=17, bold_first=False)
s.ar(150, 452, 250, 478); s.ar(650, 452, 550, 478)
fig(slug, 'u-tube-manometer-reading-steps-flowchart',
    'flowchart of five steps to read a U tube manometer and which meniscus edge to read',
    'Diagram by Instrumentation Blog of the five manometer reading steps, then reading the bottom of a water or oil meniscus and the top of a mercury meniscus.',
    'Reading the Meniscus Correctly', s.svg())

s = S(560, 'U tube manometer formula card with vertical water and inclined red oil worked examples')
s.head('U Tube Manometer Formula: Two Worked Examples', A2)
s.box(150, 56, 500, 66, ['ΔP = (ρm − ρf) × g × h', 'Inclined tube: h = L × sin θ'], A, A2, '#ffffff', size=19)
s.raw(f'<rect x="30" y="145" width="360" height="390" rx="14" fill="{L}" stroke="{A}" stroke-width="2.5"/>')
s.raw(f'<rect x="410" y="145" width="360" height="390" rx="14" fill="#ffffff" stroke="{A}" stroke-width="2.5"/>')
s.t(210, 180, 'Vertical tube, water on air', 19, A2, 'bold')
s.t(590, 180, 'Inclined tube, red oil', 19, A2, 'bold')
L1 = ['ρm = 1000 kg/m³', 'ρf = 1.2 kg/m³', 'h = 250 mm', 'ΔP = 998.8 × 9.81 × 0.25']
L2 = ['ρm = 827 kg/m³, θ = 10°', 'L = 120 mm along tube', 'h = 120 × 0.1736', 'h = 20.84 mm', 'ΔP = 827 × 9.81 × 0.02084']
for i, ln in enumerate(L1): s.t(210, 225 + i * 36, ln, 18)
for i, ln in enumerate(L2): s.t(590, 225 + i * 36, ln, 18)
s.box(55, 400, 310, 110, ['ΔP = 2449.56 Pa', '= 2.450 kPa', '= 24.50 mbar'], A, A2, '#ffffff', size=19)
s.box(435, 410, 310, 100, ['ΔP = 169.1 Pa', 'about 7 times more scale', 'than a water column'], A, A2, '#ffffff', size=18)
fig(slug, 'u-tube-manometer-formula-worked-example-infographic',
    'manometer formula card with 250 mm water and 120 mm inclined red oil examples',
    'Diagram by Instrumentation Blog with the manometer formula and two worked examples: 250 mm of water gives 2449.56 Pa, and 120 mm of red oil at 10 degrees gives 169.1 Pa.',
    'Second Worked Example: Inclined Tube', s.svg())

# ================= 2. Varactor diode =================
slug = 'varactor-diode-working-principle'
A, A2, L = '#ea580c', '#7c2d12', '#fff7ed'
s = S(560, 'Varactor diode depletion region at low and high reverse voltage')
s.head('Varactor Diode: Reverse Voltage Sets Capacitance', A2)
def junction(x0, wd, vr, cap, note):
    P, N = '#fecaca', '#bfdbfe'
    tot = 340; pw = (tot - wd) / 2
    s.raw(f'<rect x="{x0}" y="110" width="{pw}" height="150" fill="{P}" stroke="{A2}" stroke-width="2"/>')
    s.raw(f'<rect x="{x0+pw}" y="110" width="{wd}" height="150" fill="#ffffff" stroke="{A2}" stroke-width="2"/>')
    s.raw(f'<rect x="{x0+pw+wd}" y="110" width="{pw}" height="150" fill="{N}" stroke="{A2}" stroke-width="2"/>')
    s.t(x0 + pw / 2, 150, 'P', 24, '#b91c1c', 'bold'); s.t(x0 + pw + wd + pw / 2, 150, 'N', 24, '#1d4ed8', 'bold')
    for k in range(3):
        s.t(x0 + pw / 2 - 20 + k * 20, 200, '+', 20, '#b91c1c', 'bold'); s.t(x0 + pw + wd + pw / 2 - 20 + k * 20, 200, '−', 20, '#1d4ed8', 'bold')
    s.raw(f'<line x1="{x0+pw+4}" y1="235" x2="{x0+pw+wd-4}" y2="235" stroke="{A}" stroke-width="2.5" marker-start="url(#ah)" marker-end="url(#ah)"/>')
    s.t(x0 + pw + wd / 2, 225, 'W', 20, A, 'bold')
    # battery: + to N (reverse bias)
    cx = x0 + tot / 2
    s.pl([(x0, 185), (x0 - 14, 185), (x0 - 14, 320), (cx - 12, 320)], arrow=False)
    s.pl([(x0 + tot, 185), (x0 + tot + 14, 185), (x0 + tot + 14, 320), (cx + 12, 320)], arrow=False)
    s.ln(cx - 12, 300, cx - 12, 340, '#1a2b4a', 3); s.ln(cx + 12, 290, cx + 12, 350, '#1a2b4a', 3)
    s.t(cx - 30, 312, '−', 20, '#1a2b4a', 'bold'); s.t(cx + 32, 312, '+', 20, '#1a2b4a', 'bold')
    s.t(cx, 378, vr, 18, A2, 'bold')
    s.box(x0, 400, tot, 100, [cap, note[0], note[1]], L, A, size=17)
junction(30, 50, 'Low reverse voltage Vr', 'HIGH capacitance', ['Narrow depletion region,', 'plates close together'])
junction(430, 150, 'High reverse voltage Vr', 'LOW capacitance', ['Wide depletion region,', 'plates far apart'])
s.t(400, 535, 'P and N act as plates, the depletion region acts as the dielectric', 17, GREY)
fig(slug, 'varactor-diode-depletion-region-diagram',
    'varactor diode depletion region narrow at low reverse voltage and wide at high reverse voltage',
    'Diagram by Instrumentation Blog of a reverse biased varactor diode: raising the reverse voltage widens the depletion region W and lowers the junction capacitance.',
    'Why Reverse Voltage Controls Capacitance', s.svg())

s = S(580, 'Varactor diode selection flowchart by tuning ratio, breakdown voltage and Q factor')
s.head('Varactor Diode Selection Flow', A2)
s.box(250, 58, 300, 56, ['Tuning ratio needed?'], A, A2, '#ffffff', size=19)
s.pl([(400, 114), (400, 130), (200, 130), (200, 150)]); s.pl([(400, 130), (600, 130), (600, 150)])
s.box(60, 152, 280, 96, ['About 2:1 to 4:1', 'Abrupt junction', 'γ near 0.47 to 0.5'], L, A, size=17)
s.box(460, 152, 280, 96, ['Above 4:1, up to 10:1', 'Hyperabrupt junction', 'γ about 1.5 to 2.5'], L, A, size=17)
s.pl([(200, 248), (200, 268), (400, 268), (400, 284)]); s.ln(600, 248, 600, 268); s.ln(600, 268, 400, 268)
s.box(180, 286, 440, 70, ['Breakdown voltage a safe margin', 'above the maximum tuning voltage'], '#ffffff', A2, size=17, bold_first=False)
s.ar(400, 356, 400, 380)
s.box(180, 382, 440, 56, ['Check Q at the operating frequency'], '#ffffff', A2, size=17, bold_first=False)
s.pl([(400, 438), (400, 455), (200, 455), (200, 472)]); s.pl([(400, 455), (600, 455), (600, 472)])
s.box(60, 474, 280, 86, ['VCO', 'usable while Q', 'stays above about 10'], A, A2, '#ffffff', size=17)
s.box(460, 474, 280, 86, ['Tunable filter', 'usable while Q', 'stays above about 100'], A, A2, '#ffffff', size=17)
fig(slug, 'varactor-diode-selection-flowchart',
    'varactor diode selection flowchart from tuning ratio to junction type, breakdown margin and Q limit',
    'Diagram by Instrumentation Blog of choosing a varactor diode: pick abrupt or hyperabrupt by tuning ratio, keep breakdown margin, then check Q for a VCO or filter.',
    "Do's and Don'ts of Varactor Diode Selection", s.svg())

s = S(560, 'Varactor diode capacitance versus reverse voltage curve with worked example')
s.head('Varactor Diode C V Curve and Worked Example', A2)
ox, oy, gw, gh = 90, 470, 380, 360  # axes
s.ln(ox, oy, ox + gw, oy, '#1a2b4a', 2.5); s.ln(ox, oy, ox, oy - gh, '#1a2b4a', 2.5)
vmax = 10
def P(v, c): return (ox + v / vmax * gw, oy - c / 100 * (gh - 20))
pts = [P(v / 10, 100 / (1 + v / 10 / 0.7) ** 0.5) for v in range(0, 101)]
s.pl(pts, A, 3.5, arrow=False)
for v in (0, 2, 4, 6, 8, 10): x, _ = P(v, 0); s.ln(x, oy, x, oy + 6); s.t(x, oy + 26, str(v), 17)
for c in (0, 25, 50, 75, 100): _, y = P(0, c); s.ln(ox - 6, y, ox, y); s.t(ox - 12, y + 6, str(c), 17, anchor='end')
s.t(ox + gw / 2, oy + 54, 'Reverse voltage V (volts)', 17, A2, 'bold')
s.t(ox - 10, oy - gh - 8, 'C (pF)', 17, A2, 'bold', 'start')
ex, ey = P(2.1, 50)
s.ln(ex, ey, ex, oy, GREY, 1.5, '5 4'); s.ln(ox, ey, ex, ey, GREY, 1.5, '5 4')
s.raw(f'<circle cx="{ex}" cy="{ey}" r="7" fill="{A2}"/>'); s.t(ex + 14, ey - 12, '2.1 V, 50 pF', 18, A2, 'bold', 'start')
s.raw(f'<circle cx="{ox}" cy="{P(0,100)[1]}" r="7" fill="{A2}"/>'); s.t(ox + 14, P(0, 100)[1] + 4, 'C0 = 100 pF', 17, A2, 'bold', 'start')
s.box(500, 90, 280, 100, ['Formula', 'C = C0 ÷ (1 + V/Vbi)^γ', 'abrupt γ = 0.5'], A, A2, '#ffffff', size=18)
s.box(500, 210, 280, 190, ['Worked example', 'C0 = 100 pF', 'Vbi = 0.7 V, V = 2.1 V', '1 + 2.1/0.7 = 4', '4^0.5 = 2', 'C = 100 ÷ 2 = 50 pF'], L, A, size=17)
s.box(500, 420, 280, 90, ['More reverse voltage', 'means less capacitance'], '#ffffff', A2, size=17)
fig(slug, 'varactor-diode-capacitance-voltage-curve-infographic',
    'varactor diode capacitance versus reverse voltage curve with 100 pF to 50 pF example',
    'Diagram by Instrumentation Blog of the abrupt varactor C V curve with C0 of 100 pF, Vbi of 0.7 V and gamma 0.5, giving 50 pF at 2.1 V.',
    'Interactive Capacitance Formula', s.svg())

# ================= 3. Process variables =================
slug = 'what-are-process-variables'
A, A2, L = '#059669', '#064e3b', '#ecfdf5'
s = S(560, 'Process vessel with flow, pressure, temperature, level and analyser transmitters wired to the DCS')
s.head('Five Process Variables Around One Vessel', A2)
def bub(x, y, tag, c=A):
    s.raw(f'<circle cx="{x}" cy="{y}" r="28" fill="#ffffff" stroke="{c}" stroke-width="3"/>'); s.t(x, y + 7, tag, 19, A2, 'bold')
# vessel
s.raw(f'<rect x="300" y="130" width="200" height="270" rx="30" fill="{L}" stroke="{A2}" stroke-width="3"/>')
s.raw(f'<path d="M303 250 H497 V370 Q497 397 470 397 H330 Q303 397 303 370 Z" fill="#a7f3d0"/>')
# inlet pipe
s.ln(60, 180, 300, 180, '#1a2b4a', 8); s.ar(60, 205, 130, 205, GREY, 2); s.t(60, 230, 'Inlet', 17, GREY, 'normal', 'start')
# outlet pipe
s.ln(500, 360, 740, 360, '#1a2b4a', 8); s.ar(515, 340, 585, 340, GREY, 2); s.t(515, 330, 'Outlet', 17, GREY, 'normal', 'start')
bub(190, 120, 'FT'); s.ln(190, 148, 190, 176, A, 2.5)
bub(400, 88, 'PT'); s.ln(400, 116, 400, 130, A, 2.5)
bub(250, 300, 'LT'); s.ln(278, 300, 300, 300, A, 2.5)
bub(550, 220, 'TT'); s.ln(500, 220, 522, 220, A, 2.5)
bub(620, 430, 'AT'); s.ln(620, 364, 620, 402, A, 2.5)
s.t(400, 300, 'Process', 18, A2, 'bold'); s.t(400, 324, 'vessel', 18, A2, 'bold')
# DCS
s.box(260, 480, 280, 60, ['DCS or PLC'], A, A2, '#ffffff', size=20)
for (x, y) in ((190, 148), (250, 328)):
    pass
s.pl([(162, 120), (40, 120), (40, 510), (258, 510)], A, 2, True, '7 5')
s.pl([(222, 300), (160, 300), (160, 495), (258, 495)], A, 2, False, '7 5')
s.pl([(428, 88), (760, 88), (760, 510), (542, 510)], A, 2, True, '7 5')
s.pl([(578, 220), (700, 220), (700, 495), (542, 495)], A, 2, False, '7 5')
s.pl([(620, 458), (620, 525), (542, 525)], A, 2, False, '7 5')
s.t(600, 78, '4 to 20 mA signals', 17, A2, 'bold', 'start')
fig(slug, 'process-variables-plant-vessel-transmitters-diagram',
    'process vessel with flow, pressure, level, temperature and analyser transmitters wired to DCS',
    'Diagram by Instrumentation Blog of the five process variables on one vessel: flow, pressure, level, temperature and analyser transmitters all wired to the DCS.',
    'Where Are Process Variables Measured in a Plant?', s.svg())

s = S(560, 'Flowchart to identify which process variable a measurement belongs to')
s.head('Which Process Variable Are You Measuring?', A2)
qs = [('How much fluid passes', 'per unit time?', 'FLOW', 'm³/h, kg/h'),
      ('Force per unit area', 'on walls or pipe?', 'PRESSURE', 'kPa, bar, psi'),
      ('How hot or cold', 'is the substance?', 'TEMPERATURE', '°C, K, °F'),
      ('Height of material', 'in a vessel?', 'LEVEL', 'm, mm, %'),
      ('Composition or', 'purity of the fluid?', 'QUALITY', 'pH, ppm, NTU')]
for i, (q1, q2, v, u) in enumerate(qs):
    y = 62 + i * 98
    s.box(40, y, 300, 82, [q1, q2], L, A, size=17, bold_first=False)
    s.ar(340, y + 41, 420, y + 41, A2); s.t(380, y + 33, 'Yes', 17, A2, 'bold')
    s.box(422, y + 6, 340, 70, [v, u], A, A2, '#ffffff', size=18)
    if i < 4: s.ar(190, y + 82, 190, y + 96); s.t(205, y + 94, 'No', 17, GREY, 'normal', 'start')
fig(slug, 'process-variables-identification-flowchart',
    'flowchart to decide if a measurement is flow, pressure, temperature, level or quality',
    'Diagram by Instrumentation Blog of a yes or no flow that sorts any plant measurement into one of the five process variables with its usual units.',
    'The Five Process Variables at a Glance', s.svg())

s = S(540, 'Process variable unit conversion card for pressure, temperature and flow')
s.head('Process Variables: Key Unit Conversions', A2)
cards = [('Pressure', ['1 bar = 100 kPa', '1 bar = 100,000 Pa', '1 PSI = 6.895 kPa', 'Pabs = Pg + Patm']),
         ('Temperature', ['K = °C + 273.15', '°F = °C × 9/5 + 32', '0 °C = 32 °F', '100 °C = 212 °F']),
         ('Flow and quality', ['Volume: m³/h, L/min', 'Mass: kg/h, t/h', 'pH scale 0 to 14', 'Trace: ppm or ppb'])]
for i, (h, rows) in enumerate(cards):
    x = 30 + i * 250
    s.raw(f'<rect x="{x}" y="64" width="240" height="380" rx="14" fill="{L}" stroke="{A}" stroke-width="2.5"/>')
    s.raw(f'<rect x="{x}" y="64" width="240" height="54" rx="14" fill="{A}"/>'); s.raw(f'<rect x="{x}" y="104" width="240" height="14" fill="{A}"/>')
    s.t(x + 120, 99, h, 21, '#ffffff', 'bold')
    for j, r in enumerate(rows):
        s.raw(f'<rect x="{x+14}" y="{140+j*74}" width="212" height="56" rx="8" fill="#ffffff" stroke="{A}" stroke-width="1.5"/>')
        s.t(x + 120, 175 + j * 74, r, 17, A2, 'bold')
s.t(400, 485, 'Mass flow is preferred because it does not change', 17, GREY)
s.t(400, 510, 'with fluid temperature and pressure', 17, GREY)
fig(slug, 'process-variables-unit-conversion-infographic',
    'process variables unit conversion card for bar, kPa, PSI, Celsius, Kelvin, Fahrenheit and flow',
    'Diagram by Instrumentation Blog of the key process variable unit conversions: bar to kPa and Pa, PSI to kPa, Celsius to Kelvin and Fahrenheit, and flow units.',
    'Process Variables: Complete Units of Measurement Reference', s.svg())

# ================= 4. Zero elevation and zero suppression =================
slug = 'zero-elevation-and-zero-suppression'
A, A2, L = '#b45309', '#78350f', '#fffbeb'
LQ = '#93c5fd'
s = S(580, 'Zero suppression with transmitter below tank zero and zero elevation with seal transmitter above tank zero')
s.head('Transmitter Below vs Above Tank Zero', A2)
FT = 16  # px per ft
def tank(x0, title):
    s.raw(f'<rect x="{x0}" y="{330-10*FT}" width="140" height="{10*FT}" fill="#ffffff" stroke="{A2}" stroke-width="3"/>')
    s.raw(f'<rect x="{x0+2}" y="{330-6*FT}" width="136" height="{6*FT-2}" fill="{LQ}"/>')
    s.t(x0 + 70, 330 - 10 * FT - 14, title, 18, A2, 'bold')
    s.raw(f'<line x1="{x0-14}" y1="{330-10*FT}" x2="{x0-14}" y2="330" stroke="{A}" stroke-width="2" marker-start="url(#ah)" marker-end="url(#ah)"/>')
    s.t(x0 - 22, 330 - 5 * FT + 6, '10 ft', 17, A2, 'bold', 'end')
    s.ln(x0 - 60, 330, x0 + 200, 330, GREY, 1.5, '6 4'); s.t(x0 + 70, 354, 'Tank zero level', 17, GREY)
def tx(x, y, lab):
    s.raw(f'<rect x="{x-30}" y="{y-22}" width="60" height="44" rx="6" fill="{A}" stroke="{A2}" stroke-width="2"/>'); s.t(x, y + 7, lab, 18, '#ffffff', 'bold')
# left: suppression, transmitter 5 ft below
tank(110, 'Zero suppression')
s.pl([(250, 322), (300, 322), (300, 330 + 5 * FT - 22)], '#1d4ed8', 4, False)
tx(300, 330 + 5 * FT, 'LT')
s.raw(f'<line x1="350" y1="334" x2="350" y2="{330+5*FT}" stroke="{A}" stroke-width="2" marker-start="url(#ah)" marker-end="url(#ah)"/>')
s.t(358, 330 + 2.5 * FT + 6, '5 ft', 17, A2, 'bold', 'start')
s.box(40, 470, 320, 100, ['Below zero level', 'sees 5 ft head when empty', 'LRV 5 ft, URV 15 ft'], L, A, size=17)
# right: elevation, transmitter above with seal and filled capillary
tank(520, 'Zero elevation')
s.raw(f'<circle cx="662" cy="322" r="8" fill="{A2}"/>')
s.pl([(670, 322), (700, 322), (700, 330 - 5 * FT + 22)], '#a16207', 3, False, '6 4')
tx(700, 330 - 5 * FT, 'LT')
s.raw(f'<line x1="750" y1="{330-5*FT}" x2="750" y2="326" stroke="{A}" stroke-width="2" marker-start="url(#ah)" marker-end="url(#ah)"/>')
s.t(745, 330 - 2.5 * FT + 6, '5 ft', 17, A2, 'bold', 'end')
s.t(705, 400, 'Seal and filled', 17, GREY, 'normal', 'end'); s.t(705, 422, 'capillary', 17, GREY, 'normal', 'end')
s.box(440, 470, 320, 100, ['Above zero level', 'senses less pressure', 'zero is elevated'], L, A, size=17)
fig(slug, 'zero-elevation-and-zero-suppression-mounting-diagram',
    'zero elevation and zero suppression diagram with level transmitter above and below tank zero',
    'Diagram by Instrumentation Blog of a 10 ft vented tank with the level transmitter 5 ft below zero for suppression and a sealed transmitter above zero for elevation.',
    'Let us take an example', s.svg())

s = S(540, 'Flowchart to decide between zero elevation, no offset and zero suppression')
s.head('Elevation or Suppression? Decision Flow', A2)
s.box(200, 58, 400, 70, ['Where is the transmitter', 'or LP seal mounted?'], A, A2, '#ffffff', size=18)
s.pl([(400, 128), (400, 150), (140, 150), (140, 172)]); s.ar(400, 150, 400, 172); s.pl([(400, 150), (660, 150), (660, 172)])
s.box(30, 174, 220, 70, ['Below tank zero'], L, A, size=18)
s.box(290, 174, 220, 70, ['At tank zero'], L, A, size=18)
s.box(550, 174, 220, 70, ['Above tank zero'], L, A, size=18)
s.ar(140, 244, 140, 270); s.ar(400, 244, 400, 270); s.ar(660, 244, 660, 270)
s.box(30, 272, 220, 120, ['Extra head', 'seen when the', 'tank is empty'], '#ffffff', A2, size=17)
s.box(290, 272, 220, 120, ['No offset', 'LRV = 0', 'span = tank height'], '#ffffff', A2, size=17)
s.box(550, 272, 220, 120, ['Less pressure', 'seen at the', 'zero level'], '#ffffff', A2, size=17)
s.ar(140, 392, 140, 418); s.ar(660, 392, 660, 418)
s.box(30, 420, 220, 100, ['SUPPRESS zero', 'LRV above 0'], A, A2, '#ffffff', size=18)
s.box(550, 420, 220, 100, ['ELEVATE zero', 'LRV below 0'], A, A2, '#ffffff', size=18)
s.box(290, 430, 220, 80, ['Goal in every case:', '4 mA = 0% level'], L, A2, size=17)
fig(slug, 'zero-elevation-and-zero-suppression-decision-flowchart',
    'flowchart choosing zero suppression, no offset or zero elevation from transmitter mounting height',
    'Diagram by Instrumentation Blog of the decision between zero suppression below tank zero, no offset at zero and zero elevation above zero, so 4 mA equals 0 percent.',
    'What is Zero Elevation?', s.svg())

s = S(540, 'Zero suppression calibration graph from 5 ft at 4 mA to 15 ft at 20 mA')
s.head('Zero Suppression Example: 10 ft Tank', A2)
ox, oy, gw, gh = 100, 440, 360, 340
s.ln(ox, oy, ox + gw, oy, '#1a2b4a', 2.5); s.ln(ox, oy, ox, oy - gh, '#1a2b4a', 2.5)
def G(ft, ma): return (ox + ft / 15 * gw, oy - (ma - 0) / 20 * gh)
for f in (0, 5, 10, 15): x, _ = G(f, 0); s.ln(x, oy, x, oy + 6); s.t(x, oy + 26, str(f), 17)
for m in (4, 8, 12, 16, 20): _, y = G(0, m); s.ln(ox - 6, y, ox, y); s.t(ox - 12, y + 6, str(m), 17, anchor='end')
s.t(ox + gw / 2, oy + 54, 'Head at transmitter (ft)', 17, A2, 'bold')
s.t(ox - 10, oy - gh - 10, 'Output (mA)', 17, A2, 'bold', 'start')
x0, y0 = G(5, 4); x1, y1 = G(15, 20)
s.raw(f'<rect x="{ox}" y="{oy-gh}" width="{x0-ox}" height="{gh}" fill="#fde68a" opacity="0.5"/>')
s.t((ox + x0) / 2, oy - 150, 'Suppressed', 17, A2, 'bold'); s.t((ox + x0) / 2, oy - 128, '5 ft', 17, A2, 'bold')
s.ln(x0, y0, x1, y1, A, 4)
s.raw(f'<circle cx="{x0}" cy="{y0}" r="7" fill="{A2}"/><circle cx="{x1}" cy="{y1}" r="7" fill="{A2}"/>')
s.t(x0 + 14, y0 + 6, 'Empty: 5 ft = 4 mA', 17, A2, 'bold', 'start')
s.t(x1 - 12, y1 - 12, 'Full: 15 ft = 20 mA', 17, A2, 'bold', 'end')
s.box(500, 90, 270, 140, ['Calibration', 'LRV = 5 ft', 'URV = 15 ft', 'Span = 10 ft'], A, A2, '#ffffff', size=18)
s.box(500, 250, 270, 160, ['Why', 'Transmitter is 5 ft', 'below the tank bottom,', 'so it sees 5 ft of', 'head when empty'], L, A, size=17)
fig(slug, 'zero-elevation-and-zero-suppression-calibration-infographic',
    'zero suppression calibration graph, LRV 5 ft at 4 mA, URV 15 ft at 20 mA',
    'Diagram by Instrumentation Blog of the zero suppression example: a transmitter 5 ft below a 10 ft tank is ranged 5 ft to 15 ft for 4 to 20 mA.',
    'Zero Suppression Example', s.svg())

# ================= 5. Zero speed switch =================
slug = 'zero-speed-switch-working'
A, A2, L = '#0e7490', '#164e63', '#ecfeff'
s = S(560, 'Belt conveyor with motor on drive pulley and zero speed switch sensing bolt heads on the tail pulley')
s.head('Zero Speed Switch on a Belt Conveyor', A2)
# pulleys
tx_, dx_, py, r = 170, 600, 200, 60
s.raw(f'<circle cx="{tx_}" cy="{py}" r="{r}" fill="{L}" stroke="{A2}" stroke-width="3"/>')
s.raw(f'<circle cx="{dx_}" cy="{py}" r="{r}" fill="#f1f5f9" stroke="{A2}" stroke-width="3"/>')
s.ln(tx_, py - r - 6, dx_, py - r - 6, '#1a2b4a', 8); s.ln(tx_, py + r + 6, dx_, py + r + 6, '#1a2b4a', 8)
s.raw(f'<path d="M{tx_} {py-r-6} A{r+6} {r+6} 0 0 0 {tx_} {py+r+6}" fill="none" stroke="#1a2b4a" stroke-width="8"/>')
s.raw(f'<path d="M{dx_} {py-r-6} A{r+6} {r+6} 0 0 1 {dx_} {py+r+6}" fill="none" stroke="#1a2b4a" stroke-width="8"/>')
# bolt targets on tail pulley face (4)
for k in range(4):
    a = math.radians(45 + 90 * k); bx, by = tx_ + 34 * math.cos(a), py + 34 * math.sin(a)
    s.raw(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="8" fill="{A}" stroke="{A2}" stroke-width="1.5"/>')
s.raw(f'<circle cx="{tx_}" cy="{py}" r="8" fill="{A2}"/><circle cx="{dx_}" cy="{py}" r="8" fill="{A2}"/>')
s.t(tx_ + 20, 108, 'Tail pulley (non driven)', 18, A2, 'bold')
s.t(dx_, 108, 'Drive pulley', 18, A2, 'bold')
# motor
s.ln(dx_, py, dx_ + 100, py, GREY, 6)
s.raw(f'<rect x="{dx_+100}" y="{py-30}" width="80" height="60" rx="8" fill="#e5e7eb" stroke="{A2}" stroke-width="2"/>'); s.t(dx_ + 140, py + 7, 'Motor', 17, A2, 'bold')
s.ar(340, 80, 450, 80, GREY, 2); s.t(395, 70, 'Belt travel', 17, GREY)
# sensor below tail pulley facing bolt at 135 deg? place sensor left of pulley at 180
s.raw(f'<rect x="40" y="290" width="70" height="34" rx="5" fill="{A}" stroke="{A2}" stroke-width="2"/>')
s.pl([(110, 307), (140, 307), (140, 250)], A2, 2, True, '4 3')
s.t(80, 352, 'Inductive sensor', 17, A2, 'bold', 'start')
s.t(150, 300, 'Gap 1/16 to 1/8 inch', 17, A2, 'normal', 'start')
s.t(250, 200, '4 bolt head targets', 17, A2, 'bold', 'start')
# monitor and relay
s.pl([(56, 324), (56, 450), (238, 450)], A2, 2.5, True)
s.box(240, 410, 220, 80, ['Speed monitor', 'delay and setpoint'], L, A, size=17)
s.ar(460, 450, 538, 450, A2, 2.5)
s.box(540, 410, 220, 80, ['Fail safe relay', 'to MCC or PLC'], A, A2, '#ffffff', size=17)
s.t(400, 530, 'Only the tail pulley stops when the belt slips on the drive pulley', 17, GREY)
fig(slug, 'zero-speed-switch-conveyor-tail-pulley-diagram',
    'zero speed switch on a conveyor tail pulley with bolt targets, inductive sensor and relay',
    'Diagram by Instrumentation Blog of a zero speed switch: an inductive sensor faces four bolt heads on the non driven tail pulley and feeds a speed monitor and fail safe relay.',
    'How Shaft Speed Monitoring Works', s.svg())

s = S(580, 'Zero speed switch logic flowchart with start delay, pulse comparison and fail safe trip')
s.head('Zero Speed Switch Trip Logic', A2)
s.box(270, 56, 260, 56, ['Drive starts'], A, A2, '#ffffff', size=19)
s.ar(400, 112, 400, 134)
s.box(250, 136, 300, 66, ['Start delay blocks the', 'trip while speed builds'], L, A, size=17, bold_first=False)
s.ar(400, 202, 400, 224)
s.box(250, 226, 300, 66, ['Sensor pulses measured,', 'rate f compared with ft'], L, A, size=17, bold_first=False)
s.ar(400, 292, 400, 314)
s.dia(400, 374, 300, 116, ['f below trip', 'setpoint ft?'], '#fff7e6', A2)
s.pl([(250, 374), (110, 374), (110, 259), (248, 259)]); s.t(180, 364, 'No', 18, A2, 'bold')
s.t(180, 308, 'Relay stays', 17, A2, 'bold'); s.t(180, 330, 'energised', 17, A2, 'bold')
s.ar(400, 432, 400, 460); s.t(418, 452, 'Yes', 18, A2, 'bold', 'start')
s.box(250, 462, 300, 90, ['Relay de energises', 'stop drive and', 'upstream feeders'], '#dc2626', '#7f1d1d', '#ffffff', size=17)
s.box(580, 330, 200, 90, ['Power loss or', 'sensor failure', 'also trips'], '#ffffff', '#7f1d1d', size=17)
s.pl([(680, 420), (680, 507), (552, 507)], '#7f1d1d')
fig(slug, 'zero-speed-switch-trip-logic-flowchart',
    'zero speed switch trip logic flowchart with start delay, pulse comparison and fail safe relay',
    'Diagram by Instrumentation Blog of zero speed switch logic: start delay, pulse rate compared with the setpoint, and a fail safe relay that trips on underspeed or power loss.',
    'Start Up Delay and Fail Safe Wiring', s.svg())

s = S(560, 'Zero speed switch pulse rate formula card with 60 RPM, 4 targets and 80 percent trip example')
s.head('Zero Speed Switch Pulse Rate: Worked Example', A2)
s.box(40, 60, 720, 64, [''], A, A2, '#ffffff', size=19)
for x, ftxt in ((165, 'f = RPM × N ÷ 60'), (410, 'ft = f × Trip % ÷ 100'), (650, 'period = 1 ÷ ft')): s.t(x, 99, ftxt, 19, '#ffffff', 'bold')
vals = [('Normal rate f', '60 × 4 ÷ 60', '4.00 Hz'), ('Trip rate ft', '4 × 80 ÷ 100', '3.20 Hz'), ('Period at trip', '1 ÷ 3.2', '0.31 s')]
for i, (h, f, v) in enumerate(vals):
    x = 40 + i * 245
    s.box(x, 150, 230, 140, [h, f, v], L, A, size=18)
s.t(400, 320, 'Inputs: 60 RPM shaft, N = 4 targets, trip at 80 % (192 pulses per minute)', 17, A2, 'bold')
# pulse trains
def train(y, period, lab):
    s.t(40, y - 46, lab, 17, A2, 'bold', 'start')
    x = 40; pts = [(x, y)]
    while x + period <= 760:
        pts += [(x + 10, y), (x + 10, y - 34), (x + 30, y - 34), (x + 30, y)]; x += period
    pts.append((760, y)); s.pl(pts, A, 2.5, False)
train(400, 125, 'Normal: 4 pulses per second')
train(490, 156, 'At trip: 3.2 pulses per second, longer gaps')
s.t(400, 535, 'Belt check: 2.5 m/s on a 0.8 m pulley = 2.5 × 60 ÷ (3.1416 × 0.8) = 59.7 RPM', 17, GREY)
fig(slug, 'zero-speed-switch-pulse-rate-infographic',
    'zero speed switch pulse rate example, 60 RPM, 4 targets, 3.2 Hz trip',
    'Diagram by Instrumentation Blog of the zero speed switch pulse formula: 60 RPM with 4 targets gives 4 Hz, an 80 percent trip is 3.2 Hz with a 0.31 s period.',
    'Pulse Rate and Underspeed Setpoint Formula', s.svg())

if __name__ == '__main__': main()
