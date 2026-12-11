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


LIQ = '#bfdbfe'

# ================= 1. Agitated vessels =================
slug = 'level-measurement-in-agitated-vessels'
A, A2, L = '#0f766e', '#134e4a', '#f0fdfa'

s = S(560, 'Level measurement in agitated vessels with internal stilling well and external bypass chamber')
s.head('Agitated Vessel: Stilling Well vs Bypass Chamber', A2)
s.raw(f'<path d="M172 210 Q350 330 528 210 L528 498 L172 498 Z" fill="{LIQ}"/>')
s.raw('<path d="M172 200 Q350 320 528 200" fill="none" stroke="#9ca3af" stroke-width="10" stroke-dasharray="3,4"/>')
rect(s, 170, 110, 360, 390, 'none', INK, 3)
# motor and shaft
s.box(310, 58, 80, 38, ['Motor'], '#ffffff', INK, size=17)
s.ln(350, 96, 350, 400, INK, 4)
rect(s, 290, 392, 120, 14, A2, A2, 1, 3)
lab(s, 350, 438, 'Impeller', INK, 'middle', 17, 'bold')
lab(s, 362, 316, 'Vortex dip', INK, 'start', 17, 'bold')
lab(s, 430, 196, 'Foam layer', '#4b5563', 'middle', 17, 'bold')
# baffle
rect(s, 500, 140, 12, 320, '#9ca3af', INK, 1.5)
lab(s, 492, 478, 'Baffle', INK, 'end', 17, 'bold')
# stilling well (internal)
rect(s, 217, 232, 26, 238, '#60a5fa', '#60a5fa', 0)
s.ln(215, 110, 215, 440, A, 3); s.ln(245, 110, 245, 440, A, 3)
s.ln(215, 452, 215, 470, A, 3); s.ln(245, 452, 245, 470, A, 3)
s.box(205, 62, 50, 38, ['LT'], A, A2, '#ffffff', 17)
s.ln(230, 100, 230, 110, A2, 3)
lab(s, 20, 296, 'Stilling well', A2, 'start', 17, 'bold')
lab(s, 20, 318, '(internal)', A2, 'start', 17)
s.ln(132, 290, 213, 290, A2, 1.5)
lab(s, 20, 440, 'Holes near', A2, 'start', 17)
lab(s, 20, 462, 'the bottom', A2, 'start', 17)
s.ln(112, 450, 213, 450, A2, 1.5)
lab(s, 196, 76, 'Offset', A2, 'end', 17, 'bold')
lab(s, 196, 98, 'from shaft', A2, 'end', 17, 'bold')
# bypass chamber (external)
s.ln(530, 170, 600, 170, A, 4); s.ln(530, 450, 600, 450, A, 4)
rect(s, 602, 234, 26, 214, '#60a5fa', '#60a5fa', 0)
rect(s, 600, 150, 30, 320, 'none', A, 3, 4)
s.box(590, 100, 50, 38, ['LT'], A, A2, '#ffffff', 17)
s.ln(615, 138, 615, 150, A2, 3)
lab(s, 642, 270, 'Bypass', A2, 'start', 17, 'bold')
lab(s, 642, 292, 'chamber', A2, 'start', 17, 'bold')
lab(s, 642, 314, '(external)', A2, 'start', 17)
lab(s, 642, 180, 'Top tap', A2, 'start', 17)
lab(s, 642, 460, 'Bottom tap', A2, 'start', 17)
lab(s, 400, 538, 'Calm columns read one stable level away from the blade sweep', A2, 'middle', 17, 'bold')
fig(slug, 'level-measurement-in-agitated-vessels-stilling-well-bypass-diagram',
    'Stilling well and bypass chamber diagram for level measurement in agitated vessels',
    'Diagram by Instrumentation Blog of a mixed vessel with vortex and foam, an internal stilling well offset from the shaft and an external bypass chamber on process taps.',
    'Stilling Well vs Bypass Chamber', s.svg())

s = S(600, 'Agitated vessel level transmitter setup flowchart with foam, vortex, false echo and damping checks')
s.head('Agitated Vessel Level Measurement Setup Flow', A2)
s.box(230, 54, 340, 60, ['Choose GWR or FMCW radar', 'not basic ultrasonic'], L, A2, size=17)
s.ar(400, 114, 400, 136, A2)
s.box(230, 138, 340, 60, ['Mount offset from shaft', 'and blade sweep'], L, A2, size=17)
s.ar(400, 198, 400, 218, A2)
s.dia(400, 262, 300, 86, ['Heavy foam or', 'turbulence?'], '#ffffff', A2, 17)
s.ar(550, 262, 578, 262, A2); lab(s, 564, 252, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(580, 226, 205, 72, ['Add stilling well', 'or bypass chamber'], '#ffffff', A, size=17)
s.pl([(682, 298), (682, 318), (402, 318)], A2)
s.ar(400, 305, 400, 342, A2); lab(s, 390, 314, 'No', RED, 'end', 17, 'bold')
s.dia(400, 386, 300, 86, ['Strong vortex', 'in the vessel?'], '#ffffff', A2, 17)
s.ar(550, 386, 578, 386, A2); lab(s, 564, 376, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(580, 340, 205, 92, ['Well can read high', 'like a pitot tube,', 'try a baffle mount'], '#ffffff', A, size=17, bold_first=False)
s.pl([(682, 432), (682, 446), (402, 446)], A2)
s.ar(400, 429, 400, 464, A2); lab(s, 390, 442, 'No', RED, 'end', 17, 'bold')
s.box(230, 466, 340, 50, ['Run false echo mapping'], L, A2, size=17)
s.ar(400, 516, 400, 534, A2)
s.box(230, 536, 340, 50, ['Tune damping to the agitation'], A, A2, '#ffffff', 17)
fig(slug, 'level-measurement-in-agitated-vessels-best-practice-flowchart',
    'Agitated vessel level transmitter setup flowchart covering foam, vortex, false echo mapping and damping',
    'Diagram by Instrumentation Blog of the best practice order for agitated vessels: pick radar, mount off the sweep, calm the surface, map false echoes and tune damping.',
    '7 Best Practices for Level Measurement in Agitated Vessels', s.svg())

s = S(560, 'Agitation tolerance of guided wave radar, FMCW radar, DP, capacitance, ultrasonic and nucleonic level')
s.head('Level Technology vs Agitation Tolerance', A2)
rows = [('Guided wave radar', 4, 'Very good'), ('FMCW radar', 3.5, 'Good to very good'), ('DP transmitter', 2, 'Moderate'),
        ('Capacitance', 2, 'Moderate'), ('Ultrasonic', 1.5, 'Poor to moderate'), ('Nucleonic', 5, 'Excellent')]
for i, (n, v, r) in enumerate(rows):
    y = 64 + i * 52
    lab(s, 265, y + 26, n, A2, 'end', 18, 'bold')
    c = RED if v < 2 else (A if v >= 3.5 else '#d97706')
    rect(s, 280, y + 6, v * 70, 30, c, c, 1, 4)
    lab(s, 290 + v * 70, y + 27, r, INK, 'start', 17)
s.ln(278, 60, 278, 380, INK, 2)
cards = [('Turbulence', 'surface 100 mm/s'), ('Foam', '50 mm scatters 30 dB'), ('Vortex', 'no single true level')]
for i, (a, b) in enumerate(cards):
    s.box(20 + i * 258, 410, 244, 76, [a, b], L, A2, size=18)
lab(s, 400, 530, 'Three effects stack in a mixed vessel', A2, 'middle', 18, 'bold')
fig(slug, 'level-measurement-in-agitated-vessels-technology-chart',
    'Agitated vessel level technology comparison chart from ultrasonic to guided wave radar and nucleonic',
    'Diagram by Instrumentation Blog rating six level technologies for agitation tolerance, with the turbulence, foam and vortex figures that make mixed vessels difficult to measure.',
    'Level Technology vs Agitation Tolerance', s.svg())

# ================= 2. Ultrasonic gap switch =================
slug = 'ultrasonic-gap-level-switch'
A, A2, L = '#4338ca', '#312e81', '#eef2ff'

s = S(520, 'Ultrasonic gap level switch probe with transmit and receive crystals in dry and wet gap')
s.head('Ultrasonic Gap Level Switch: Dry Gap vs Wet Gap', A2)
for k, c in enumerate((200, 600)):
    wet = k == 1
    rect(s, c - 190, 52, 380, 360, '#ffffff', A2, 2, 12)
    lab(s, c, 82, 'Wet gap: liquid' if wet else 'Dry gap: air', A2, 'middle', 20, 'bold')
    if wet: rect(s, c - 188, 250, 376, 160, LIQ, LIQ, 0, 0)
    s.box(c - 60, 100, 120, 70, ['Pulse', 'electronics'], L, A2, size=17)
    rect(s, c - 30, 170, 60, 110, '#e5e7eb', A2, 2)
    rect(s, c - 60, 280, 35, 100, '#e5e7eb', A2, 2, 4)
    rect(s, c + 25, 280, 35, 100, '#e5e7eb', A2, 2, 4)
    rect(s, c - 33, 315, 8, 44, A, A, 1)
    rect(s, c + 25, 315, 8, 44, '#d97706', '#d97706', 1)
    if wet:
        for yy in (325, 337, 349): s.ar(c - 22, yy, c + 20, yy, A2, 2.5)
    else:
        s.ln(c - 22, 337, c - 4, 337, '#9ca3af', 2.5, '4,3')
    lab(s, c - 68, 330, 'Transmit', A, 'end', 17, 'bold')
    lab(s, c - 68, 352, 'crystal', A, 'end', 17)
    lab(s, c + 68, 330, 'Receive', '#b45309', 'start', 17, 'bold')
    lab(s, c + 68, 352, 'crystal', '#b45309', 'start', 17)
    s.box(c - 150, 428, 300, 70, ['Strong signal' if wet else 'Weak signal', 'Output: wet' if wet else 'Output: dry'],
          A if wet else '#ffffff', A2, '#ffffff' if wet else A2, 18)
fig(slug, 'ultrasonic-gap-level-switch-wet-dry-diagram',
    'Ultrasonic gap level switch diagram with transmit and receive crystals in dry and wet gap',
    'Diagram by Instrumentation Blog of the probe tip notch: air in the gap blocks the ultrasound, liquid carries it to the receive crystal and the output changes state.',
    'What Is an Ultrasonic Gap Switch?', s.svg())

s = S(560, 'Ultrasonic gap switch working flowchart from crystal pulse to wet or dry output')
s.head('Ultrasonic Gap Level Switch Working Sequence', A2)
s.box(240, 54, 320, 62, ['Excite', 'Electronics pulse the crystal'], L, A2, size=17)
s.ar(400, 116, 400, 138, A2)
s.box(240, 140, 320, 62, ['Transmit', 'Ultrasound launched into gap'], L, A2, size=17)
s.ar(400, 202, 400, 220, A2)
s.dia(400, 270, 260, 96, ['Liquid in', 'the gap?'], '#ffffff', A2, 18)
s.pl([(270, 270), (170, 270), (170, 346)], A2); lab(s, 220, 260, 'Yes', GREEN, 'middle', 17, 'bold')
s.pl([(530, 270), (630, 270), (630, 346)], A2); lab(s, 580, 260, 'No', RED, 'middle', 17, 'bold')
s.box(40, 348, 260, 62, ['Sound crosses gap', 'Strong received signal'], '#ffffff', A, size=17)
s.box(500, 348, 260, 62, ['Air blocks the sound', 'Weak received signal'], '#ffffff', A, size=17)
s.ar(170, 410, 170, 446, A2); s.ar(630, 410, 630, 446, A2)
s.box(30, 448, 280, 66, ['Output wet', 'High alarm: wet to alarm'], A, A2, '#ffffff', 17)
s.box(490, 448, 280, 66, ['Output dry', 'Low alarm: dry to alarm'], A, A2, '#ffffff', 17)
lab(s, 400, 545, 'Fail safe mode: power loss also gives the alarm', A2, 'middle', 17, 'bold')
fig(slug, 'ultrasonic-gap-level-switch-working-flowchart',
    'Ultrasonic gap switch working flowchart from crystal pulse to wet or dry alarm output',
    'Diagram by Instrumentation Blog of the switch cycle: pulse, transmit, couple across the gap, receive, then decide wet or dry for high or low alarm duty.',
    'How the Transmit and Receive Crystals Work', s.svg())

s = S(540, 'Ultrasonic gap switch time to overflow formula with process tank and diesel day tank examples')
s.head('Ultrasonic Gap Switch Time to Overflow', A2)
s.box(120, 52, 560, 70, ['V = π ÷ 4 × D² × h', 't = V ÷ Q × 3600 seconds'], L, A2, size=19)
card(s, 20, 142, 370, ['D = 2 m, h = 0.3 m', 'Q = 30 m³/h', 'V = 0.7854 × 4 × 0.3', '= 0.9425 m³', 't = 0.9425 ÷ 30 × 3600', '*= 113.1 s'], A2, L, 18, 32, 'Example 1: process tank')
card(s, 410, 142, 370, ['D = 1.2 m, h = 0.15 m', 'Q = 12 m³/h', 'V = 0.7854 × 1.44 × 0.15', '= 0.17 m³', 't = 0.17 ÷ 12 × 3600', '*= about 51 s'], A2, L, 18, 32, 'Example 2: day tank')
s.box(20, 402, 370, 66, ['Check against switch,', 'logic, valve response'], '#ffffff', A, size=17)
s.box(410, 402, 370, 66, ['Tight for operators:', 'trip the pump directly'], A, A2, '#ffffff', 17)
lab(s, 400, 510, 'Too little margin: lower the switch or add an automatic trip', A2, 'middle', 17, 'bold')
fig(slug, 'ultrasonic-gap-level-switch-time-to-overflow-infographic',
    'Ultrasonic gap switch time to overflow calculation with two tank worked examples',
    'Diagram by Instrumentation Blog of the high alarm margin check: 113.1 s for a 2 m tank at 30 m³/h and about 51 s for a 1.2 m day tank.',
    'Time to Overflow Formula', s.svg())

# ================= 3. Fiber optic temperature sensors =================
slug = 'fiber-optic-temperature-sensors'
A, A2, L = '#c2410c', '#7c2d12', '#fff7ed'

s = S(500, 'Fiber optic temperature sensors: FBG interrogator reading three Bragg gratings on one fiber')
s.head('Fiber Optic Temperature Sensors: FBG Multiplexing', A2)
s.box(20, 110, 180, 130, ['Interrogator', 'light source', 'and', 'spectrometer'], L, A2, size=17)
s.ln(200, 176, 780, 176, '#f59e0b', 6)
s.ar(210, 118, 770, 118, A2)
lab(s, 490, 104, 'Broadband light travels down the fiber', A2, 'middle', 17)
xs = (330, 490, 650)
for i, x in enumerate(xs):
    for k in range(7): s.ln(x - 15 + k * 5, 162, x - 15 + k * 5, 190, A2, 2)
    lab(s, x, 150, f'FBG {i + 1} (λ{i + 1})', A2, 'middle', 17, 'bold')
s.ar(760, 210, 212, 210, A)
lab(s, 490, 238, 'Each grating reflects its own wavelength back', A, 'middle', 17)
# spectrum
s.ln(220, 440, 770, 440, INK, 2)
lab(s, 230, 290, 'Reflected spectrum', A2, 'start', 17, 'bold')
for i, x in enumerate(xs):
    s.raw(f'<path d="M{x-28} 440 Q{x} 300 {x+28} 440" fill="{L}" stroke="{A}" stroke-width="2.5"/>')
    lab(s, x, 464, f'λ{i + 1}', A2, 'middle', 18, 'bold')
x = xs[1] + 34
s.raw(f'<path d="M{x-28} 440 Q{x} 300 {x+28} 440" fill="none" stroke="{RED}" stroke-width="2.5" stroke-dasharray="6,4"/>')
lab(s, 560, 330, 'Heat at FBG 2', RED, 'start', 17, 'bold')
lab(s, 560, 352, 'shifts λ2', RED, 'start', 17)
lab(s, 770, 464, 'Wavelength', INK, 'end', 17)
lab(s, 400, 492, '1 to 16 channels, up to 20 gratings on each channel', A2, 'middle', 17, 'bold')
fig(slug, 'fiber-optic-temperature-sensors-fbg-interrogator-diagram',
    'Fiber optic temperature sensors diagram of an FBG interrogator reading three Bragg gratings on one fiber',
    'Diagram by Instrumentation Blog of wavelength division multiplexing: each grating reflects its own Bragg wavelength, and heat at one grating shifts only its peak.',
    'How an FBG Interrogator Reads Multiple Sensors', s.svg())

s = S(560, 'Fiber optic temperature sensor selection flowchart for fluorescence, FBG, Raman DTS and Brillouin DTS')
s.head('Choosing Fiber Optic Temperature Sensors', A2)
s.dia(400, 108, 380, 100, ['How many readings', 'does one fiber need?'], L, A2, 18)
s.ln(400, 158, 400, 186, A2); s.ln(140, 186, 650, 186, A2)
s.ar(140, 186, 140, 230, A2); s.ar(400, 186, 400, 230, A2); s.ar(650, 186, 650, 224, A2)
lab(s, 150, 214, 'One point', A2, 'start', 17, 'bold')
lab(s, 410, 214, 'Several points', A2, 'start', 17, 'bold')
lab(s, 660, 212, 'Continuous', A2, 'start', 17, 'bold')
s.box(20, 232, 240, 84, ['Fluorescence', 'decay at the tip', 'single point'], '#ffffff', A, size=17)
s.box(280, 232, 240, 84, ['Fiber Bragg grating', 'up to 20 points', 'per channel'], '#ffffff', A, size=17)
s.dia(650, 282, 240, 112, ['Strain too, or', 'over 50 km?'], L, A2, 17)
s.ln(650, 338, 650, 372, A2)
s.pl([(650, 372), (405, 372), (405, 418)], A2); lab(s, 520, 364, 'No', RED, 'middle', 17, 'bold')
s.ar(650, 372, 650, 418, A2); lab(s, 662, 400, 'Yes', GREEN, 'start', 17, 'bold')
s.box(290, 420, 230, 84, ['Raman DTS', '30 to 50 km', 'Anti Stokes ratio'], A, A2, '#ffffff', 17)
s.box(540, 420, 240, 84, ['Brillouin DTS', 'beyond 100 km', 'temperature + strain'], A, A2, '#ffffff', 17)
lab(s, 20, 440, 'Fluorescence, FBG:', A2, 'start', 17, 'bold')
lab(s, 20, 462, 'set points only', A2, 'start', 17)
lab(s, 20, 490, 'Raman, Brillouin:', A2, 'start', 17, 'bold')
lab(s, 20, 512, 'a reading every metre', A2, 'start', 17)
fig(slug, 'fiber-optic-temperature-sensors-selection-flowchart',
    'Fiber optic temperature sensor selection flowchart for fluorescence, FBG, Raman DTS and Brillouin DTS',
    'Diagram by Instrumentation Blog of picking a sensing principle by how many readings are needed: one point, discrete gratings, or a continuous profile along the fiber.',
    'Point Sensing vs Distributed Sensing', s.svg())

s = S(520, 'FBG wavelength shift formula worked example: 1550 nm grating, 50 degree rise gives 562 pm')
s.head('FBG Wavelength Shift Formula and Example', A2)
s.box(140, 50, 520, 70, ['λB = 2 × n_eff × Λ', 'ΔλB = λB × (α + ξ) × ΔT'], L, A2, size=19)
for i, (a, b) in enumerate([('α = 0.55 ppm/°C', 'thermal expansion'), ('ξ = 6.7 ppm/°C', 'thermo optic'), ('α + ξ = 7.25', 'ppm per °C')]):
    s.box(20 + i * 258, 138, 244, 70, [a, b], '#ffffff', A, size=17)
card(s, 20, 236, 390, ['λB = 1550 nm, ΔT = 50 °C', '1550 × 7.25 ppm × 50', '*= 0.562 nm = 562 pm', '*Sensitivity 11.2 pm/°C'], A2, L, 18, 34, 'Worked example')
ox, oy = 490, 460
s.ln(ox, oy, 760, oy, INK, 2); s.ln(ox, oy, ox, 290, INK, 2)
s.ln(ox, oy, ox + 260, oy - 170, A, 3)
for t, pm in ((0, 0), (25, 281), (50, 562)):
    xx, yy = ox + t * 5.2, oy - pm * 170 / 562
    dot(s, xx, yy, A2, 5)
    lab(s, xx, 482, str(t), INK, 'middle', 17)
    lab(s, ox - 8, yy + 6, str(pm), INK, 'end', 17)
    s.ln(ox, yy, xx, yy, '#9ca3af', 1, '4,3')
lab(s, 610, 268, 'Shift in pm vs ΔT in °C', A2, 'middle', 17, 'bold')
lab(s, 760, 508, 'ΔT, °C', INK, 'end', 17)
fig(slug, 'fiber-optic-temperature-sensors-fbg-wavelength-shift-infographic',
    'FBG wavelength shift formula infographic with 1550 nm grating and 50 degree temperature rise',
    'Diagram by Instrumentation Blog of the Bragg shift formula for silica fiber: 7.25 ppm per degree on 1550 nm gives 562 pm for 50 degrees, about 11.2 pm per degree.',
    'Fiber Bragg Grating Wavelength Shift Formula', s.svg())

# ================= 4. MOSFET power loss =================
slug = 'mosfet-power-loss-calculation'
A, A2, L = '#be123c', '#881337', '#fff1f2'

s = S(530, 'MOSFET switching loss waveforms of Vds, drain current and power during turn on and turn off')
s.head('MOSFET Switching Loss Waveforms', A2)
for x in (180, 260, 520, 600): s.ln(x, 90, x, 480, '#9ca3af', 1.5, '5,4')
for x, t in ((128, 'Off'), (220, 'Turn on (tr)'), (390, 'On'), (560, 'Turn off (tf)'), (690, 'Off')):
    lab(s, x, 78, t, A2, 'middle', 17, 'bold')
lab(s, 70, 186, 'Vds', A2, 'end', 18, 'bold')
s.pl([(80, 130), (220, 130), (260, 226), (520, 226), (560, 130), (770, 130)], BLUE, 3, False)
lab(s, 700, 122, '24 V', BLUE, 'middle', 17, 'bold')
lab(s, 70, 346, 'Id', A2, 'end', 18, 'bold')
s.pl([(80, 380), (180, 380), (220, 300), (560, 300), (600, 380), (770, 380)], GREEN, 3, False)
lab(s, 390, 292, '10 A', GREEN, 'middle', 17, 'bold')
lab(s, 70, 458, 'Loss', A2, 'end', 18, 'bold')
s.ln(80, 470, 770, 470, INK, 1.5)
poly(s, [(180, 470), (220, 410), (260, 470)], A, A2, 2)
poly(s, [(520, 470), (560, 410), (600, 470)], A, A2, 2)
rect(s, 260, 460, 260, 10, '#fda4af', A2, 1.5)
lab(s, 390, 452, 'P_cond: I² × Rds(on)', A2, 'middle', 17, 'bold')
lab(s, 174, 444, 'P_sw', A, 'end', 17, 'bold')
lab(s, 606, 444, 'P_sw', A, 'start', 17, 'bold')
lab(s, 400, 512, 'P_sw = ½ × V × I × (tr + tf) × fsw', A2, 'middle', 18, 'bold')
fig(slug, 'mosfet-power-loss-calculation-switching-waveform-diagram',
    'MOSFET switching loss waveform diagram of Vds, drain current and power during turn on and off',
    'Diagram by Instrumentation Blog of a MOSFET switching cycle: voltage and current overlap during tr and tf to make switching loss, then I squared Rds(on) loss while on.',
    'How Do You Calculate MOSFET Switching Loss?', s.svg())

s = S(600, 'MOSFET junction temperature iteration flowchart with hot Rds(on) and thermal resistance')
s.head('MOSFET Junction Temperature Iteration', A2)
st = [('Collect datasheet data', 'Rds(on), Qg, tr, tf, Rθ'), ('Assume Tj', 'start at 100 °C'),
      ('Find hot Rds(on)', 'factor at the assumed Tj'), ('Add losses', 'conduction + switching'), ('Compute Tj', 'Tj = Ta + P × Rθ')]
for i, (a, b) in enumerate(st):
    y = 54 + i * 84
    s.box(200, y, 400, 62, [a, b], L if i != 4 else A, A2, A2 if i != 4 else '#ffffff', 17)
    if i < 4: s.ar(400, y + 62, 400, y + 82, A2)
s.ar(400, 452, 400, 478, A2)
s.dia(400, 528, 300, 96, ['Assumed and', 'computed Tj agree?'], '#ffffff', A2, 17)
s.pl([(550, 528), (690, 528), (690, 169), (602, 169)], A2); lab(s, 700, 350, 'No', RED, 'start', 17, 'bold')
lab(s, 700, 372, 'use', RED, 'start', 17)
lab(s, 700, 394, 'new Tj', RED, 'start', 17)
s.ar(250, 528, 207, 528, A2); lab(s, 228, 516, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(15, 490, 190, 76, ['Done', 'keep 20 to 25 °C', 'below the limit'], '#ffffff', GREEN, size=17)
fig(slug, 'mosfet-power-loss-calculation-junction-temperature-flowchart',
    'MOSFET junction temperature iteration flowchart using hot Rds(on) and thermal resistance',
    'Diagram by Instrumentation Blog of the junction temperature loop: assume Tj, read hot Rds(on), add the losses, compute Tj and repeat until the two values agree.',
    'How to Calculate MOSFET Junction Temperature', s.svg())

s = S(540, 'MOSFET power loss calculation solved example at 100 kHz and 400 kHz with junction temperature')
s.head('MOSFET Power Loss Calculation Solved Example', A2)
lab(s, 400, 72, '24 V, 10 A, 100 kHz, D = 0.5, Rθ = 40 °C/W, Ta = 25 °C', INK, 'middle', 18)
bars = [('Conduction', 0.75, '0.75 W = 10² × 0.015 × 0.5', A), ('Switching', 0.48, '0.48 W = ½ × 24 × 10 × 40 ns × 100 kHz', A),
        ('Gate (in driver)', 0.03, '0.03 W = 30 nC × 10 V × 100 kHz', '#9ca3af'), ('Device total', 1.23, '1.23 W, Tj = 74.2 °C', A2)]
for i, (n, v, t, c) in enumerate(bars):
    y = 96 + i * 44
    lab(s, 250, y + 24, n, A2, 'end', 17, 'bold')
    w = max(4, v * 240)
    rect(s, 262, y + 4, w, 28, c, c, 1, 3)
    lab(s, 272 + w, y + 24, t, INK, 'start', 17)
table(s, 100, 290, [(220, 'Same design'), (190, '100 kHz'), (190, '400 kHz')],
      [('Switching loss', '0.48 W', '1.92 W'), ('Device loss', '1.23 W', '2.67 W'), ('Junction temp', '74.2 °C', 'about 132 °C')], A, A2, L, 46, 17)
lab(s, 400, 520, 'At 400 kHz, Tj is too close to the 125 to 150 °C limit', RED, 'middle', 17, 'bold')
fig(slug, 'mosfet-power-loss-calculation-solved-example-infographic',
    'MOSFET power loss calculation solved example: conduction, switching and gate loss at 100 and 400 kHz',
    'Diagram by Instrumentation Blog of the article calculator defaults: 0.75 W conduction and 0.48 W switching give 1.23 W and 74.2 degrees C, rising to about 132 at 400 kHz.',
    'MOSFET Power Loss Calculation Calculator', s.svg())


main()
