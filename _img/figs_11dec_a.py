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


# ================= 1. Busbar sizing =================
slug = 'busbar-sizing-calculation-guide'
A, A2, L = '#c2410c', '#7c2d12', '#fff7ed'

s = S(480, 'Busbar skin effect and parallel bar spacing for busbar sizing calculation')
s.head('Busbar Skin Effect and Parallel Bar Spacing', A2)
rect(s, 20, 56, 370, 330, L, A2, 2, 12)
lab(s, 205, 90, 'One thick slab', A2, 'middle', 19, 'bold')
rect(s, 55, 112, 300, 120, A, A2, 2)
rect(s, 85, 142, 240, 60, '#fde7d6', A2, 1.5)
lab(s, 205, 178, 'Low current core', A2, 'middle', 17, 'bold')
lab(s, 205, 134, 'Current crowds here', '#ffffff', 'middle', 17, 'bold')
lab(s, 205, 270, 'AC current crowds near the surface', INK, 'middle', 17)
lab(s, 205, 306, 'Skin depth at 50 Hz', A2, 'middle', 18, 'bold')
lab(s, 205, 338, 'Copper: about 9.3 mm', INK, 'middle', 17)
lab(s, 205, 368, 'Aluminum: about 12.2 mm', INK, 'middle', 17)
rect(s, 410, 56, 370, 330, '#ffffff', A2, 2, 12)
lab(s, 595, 90, 'Parallel bars per phase', A2, 'middle', 19, 'bold')
rect(s, 500, 130, 30, 130, A, A2, 2)
rect(s, 640, 130, 30, 130, A, A2, 2)
lab(s, 515, 122, 't', A2, 'middle', 18, 'bold')
lab(s, 655, 122, 't', A2, 'middle', 18, 'bold')
dar(s, 532, 200, 638, 200, A2)
lab(s, 585, 190, 's', A2, 'middle', 18, 'bold')
lab(s, 595, 296, 'Keep spacing s at least t', INK, 'middle', 17)
lab(s, 595, 330, 's below t: about 10% derating', INK, 'middle', 17)
lab(s, 595, 364, 'Thin bars, less skin effect', INK, 'middle', 17)
s.box(40, 402, 720, 56, ['Wide, thin bars beat one thick slab of the same area'], A, A2, '#ffffff', 18)
fig(slug, 'busbar-sizing-calculation-skin-effect-parallel-bars-diagram',
    'Busbar skin effect and parallel bar spacing diagram with copper and aluminum skin depth',
    'Diagram by Instrumentation Blog of AC current crowding toward the busbar surface, the 9.3 mm copper skin depth, and parallel bars spaced at least one bar thickness apart.',
    'Skin Effect and Parallel Bar Spacing', s.svg())

s = S(600, 'Busbar sizing calculation flowchart of the five steps')
s.head('Busbar Sizing Calculation in 5 Steps', A2)
steps = [('Determine the design current', 'Max continuous load plus margin'),
         ('Area from current density', 'A = I / J, copper 1.2 to 2.5 A/mm²'),
         ('Verify temperature rise', 'IEC 61439 1: 70 K rise, 105°C max'),
         ('Check short circuit withstand', 'A = Isc × √t / k, k = 143 copper'),
         ('Apply derating', 'Enclosure, mounting, skin effect')]
ys = []
for i, (a, b) in enumerate(steps):
    y = 56 + i * 96; ys.append(y)
    s.box(150, y, 500, 66, [a, b], L, A2, size=17)
    num(s, 115, y + 33, i + 1, A)
    if i < 4: s.ar(400, y + 66, 400, y + 94, A2)
s.ln(650, ys[2] + 33, 690, ys[2] + 33, RED, 2.5)
s.pl([(650, ys[3] + 33), (690, ys[3] + 33), (690, ys[1] + 33), (652, ys[1] + 33)], RED, 2.5)
lab(s, 742, ys[2] + 60, 'Fail:', RED, 'middle', 17, 'bold')
lab(s, 742, ys[2] + 82, 'enlarge', RED, 'middle', 17, 'bold')
s.ar(400, ys[4] + 66, 400, ys[4] + 86, A2)
s.box(150, 528, 500, 56, ['Final size = governing area after derating'], A, A2, '#ffffff', 18)
fig(slug, 'busbar-sizing-calculation-5-steps-flowchart',
    'Busbar sizing calculation flowchart: design current, current density, temperature rise, short circuit, derating',
    'Diagram by Instrumentation Blog of the five busbar sizing steps in order, looping back to a larger cross section when the temperature rise or fault withstand check fails.',
    'The 5 Steps of Busbar Sizing Calculation', s.svg())

s = S(520, 'Busbar size formula worked example for 2000 A copper and 25 kA fault')
s.head('Busbar Size Formula: Worked Example', A2)
card(s, 30, 56, 355, ['*A = I / J', 'I = 2000 A', 'J = 2.0 A/mm²', '*A = 1000 mm²'], A2, L, 18, 32, 'Continuous current')
card(s, 415, 56, 355, ['*A = Isc × √t / k', 'Isc = 25,000 A, t = 0.1 s', 'k = 143 for copper', '*A = 55.3 mm²'], A2, L, 18, 32, 'Short circuit withstand')
X = lambda a: 200 + a * 0.33
rows = [('Continuous', 1000, A2), ('Fault', 55.3, A), ('Provided', 1600, GREEN)]
for i, (nm, v, c) in enumerate(rows):
    y = 262 + i * 58
    lab(s, 188, y + 24, nm, INK, 'end', 18, 'bold')
    rect(s, 200, y, X(v) - 200, 36, c, c, 1)
lab(s, X(1000) + 10, 286, '1000 mm² governs', A2, 'start', 18, 'bold')
lab(s, X(55.3) + 10, 344, '55.3 mm²', A, 'start', 18, 'bold')
lab(s, X(1600) - 10, 402, '1600 mm²', '#ffffff', 'end', 18, 'bold')
lab(s, 210, 402, '2 bars 80 × 10 mm', '#ffffff', 'start', 18, 'bold')
s.box(40, 444, 720, 56, ['Larger area governs; 2 bars per phase give margin'], L, A2, A2, 18)
fig(slug, 'busbar-sizing-calculation-worked-example-infographic',
    'Busbar size formula worked example: 2000 A copper needs 1000 mm² versus 55.3 mm² fault area',
    'Diagram by Instrumentation Blog of the article examples: 2000 A at 2.0 A/mm² needs 1000 mm², 25 kA for 0.1 s needs 55.3 mm², and two 80 by 10 mm bars give 1600 mm².',
    'Busbar Cross Section Formula and Worked Example', s.svg())

# ================= 2. Surge arrester =================
slug = 'surge-arrester-working-selection'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'

s = S(500, 'Surge arrester construction with zinc oxide blocks and connection from line to earth')
s.head('Surge Arrester Construction and Connection', A2)
rect(s, 20, 56, 370, 424, L, A2, 2, 12)
for yy in range(112, 330, 34):
    rect(s, 60, yy, 100, 10, '#ddd6fe', A2, 1.5, 5)
rect(s, 76, 96, 68, 244, '#ffffff', A2, 2.5, 6)
for k in range(6):
    rect(s, 94, 108 + k * 37, 32, 31, '#a78bfa', A2, 1.5)
rect(s, 96, 72, 28, 24, '#9ca3af', INK, 2)
rect(s, 96, 340, 28, 20, '#9ca3af', INK, 2)
s.ln(110, 360, 110, 392, INK, 2.5); earth(s, 110, 392, INK)
s.ln(126, 84, 176, 84, A2, 1.5); lab(s, 182, 90, 'Line terminal', INK, 'start', 17)
s.ln(160, 150, 176, 150, A2, 1.5); lab(s, 182, 156, 'Insulating housing', INK, 'start', 17)
s.ln(128, 236, 176, 236, A2, 1.5); lab(s, 182, 242, 'Zinc oxide blocks', INK, 'start', 17)
s.ln(126, 350, 176, 350, A2, 1.5); lab(s, 182, 356, 'Earth terminal', INK, 'start', 17)
lab(s, 205, 440, 'Gapless metal oxide arrester', A2, 'middle', 18, 'bold')
rect(s, 410, 56, 370, 424, '#ffffff', A2, 2, 12)
s.ln(420, 130, 650, 130, INK, 3)
s.box(650, 96, 120, 70, ['Transformer'], L, A2, size=17)
s.ar(430, 104, 530, 104, RED, 2.5); lab(s, 480, 94, 'Surge', RED, 'middle', 17, 'bold')
dot(s, 590, 130, INK)
s.ln(590, 130, 590, 180, INK, 2.5)
rect(s, 574, 180, 32, 80, '#a78bfa', A2, 2, 4)
s.ln(590, 260, 590, 296, INK, 2.5); earth(s, 590, 296, INK)
lab(s, 562, 226, 'Arrester', A2, 'end', 17, 'bold')
s.ar(624, 186, 624, 284, RED, 2.5)
lab(s, 634, 246, 'Surge to', RED, 'start', 17, 'bold')
lab(s, 634, 268, 'earth', RED, 'start', 17, 'bold')
lab(s, 595, 360, 'Residual voltage stays', INK, 'middle', 17)
lab(s, 595, 384, 'below transformer BIL', INK, 'middle', 17)
lab(s, 595, 430, 'Short, straight leads', A2, 'middle', 18, 'bold')
lab(s, 595, 454, 'and low resistance earth', A2, 'middle', 18, 'bold')
fig(slug, 'surge-arrester-construction-connection-diagram',
    'Surge arrester construction with zinc oxide blocks and connection between line and earth at a transformer',
    'Diagram by Instrumentation Blog of a gapless metal oxide surge arrester: zinc oxide blocks in an insulating housing, connected from line to earth right at the transformer terminals.',
    'What Is a Surge Arrester?', s.svg())

s = S(560, 'How a surge arrester clamps a surge in five stages')
s.head('How a Surge Arrester Clamps a Surge', A2)
steps = [('Surge arrives', 'Lightning or switching overvoltage'),
         ('Blocks conduct', 'Zinc oxide resistance drops sharply'),
         ('Current to earth', 'Surge current flows through arrester'),
         ('Voltage clamped', 'Residual voltage below insulation level'),
         ('Recovery', 'Blocks return to high resistance')]
for i, (a, b) in enumerate(steps):
    y = 56 + i * 94
    s.box(150, y, 460, 64, [a, b], A if 1 <= i <= 3 else L, A2, '#ffffff' if 1 <= i <= 3 else A2, size=17)
    num(s, 115, y + 32, i + 1, A2)
    if i < 4: s.ar(380, y + 64, 380, y + 92, A2)
rect(s, 630, 150, 150, 252, '#ffffff', A, 2, 10, '6,4')
lab(s, 705, 250, 'Low', A2, 'middle', 18, 'bold')
lab(s, 705, 274, 'resistance:', A2, 'middle', 18, 'bold')
lab(s, 705, 304, 'thousands', INK, 'middle', 17)
lab(s, 705, 326, 'of amps', INK, 'middle', 17)
lab(s, 705, 88, 'Tiny leakage', INK, 'middle', 17)
lab(s, 705, 480, 'No outage', INK, 'middle', 17)
s.box(100, 504, 600, 44, ['Residual voltage must stay well below equipment BIL'], L, A2, A2, 17)
fig(slug, 'surge-arrester-working-sequence-flowchart',
    'How a surge arrester works: flowchart from surge arrival to clamping and recovery',
    'Diagram by Instrumentation Blog of the five stage arrester sequence: surge arrives, zinc oxide conducts, current flows to earth, voltage is clamped and the blocks recover.',
    'How the Arrester Clamps a Surge', s.svg())

s = S(520, 'Surge arrester protective margin worked example for an 11 kV transformer')
s.head('Protective Margin and Lead Length Example', A2)
s.box(50, 52, 700, 80, ['Lead voltage = L × di/dt', 'Margin = (BIL ÷ V at equipment minus 1) × 100'], L, A2, A2, 18, bold_first=False)
lab(s, 400, 168, '11 kV transformer, 1.5 m lead at 1 µH per m, 10 kA per µs', INK, 'middle', 17)
X = lambda v: 180 + 6 * v
lab(s, X(37.5), 198, 'Lead voltage', A, 'middle', 17, 'bold')
lab(s, 170, 238, 'At equipment', INK, 'end', 17, 'bold')
rect(s, 180, 210, 180, 46, A2, A2, 1)
lab(s, 270, 240, 'Residual 30 kV', '#ffffff', 'middle', 17, 'bold')
rect(s, 360, 210, 90, 46, A, A, 1)
lab(s, 405, 240, '15 kV', '#ffffff', 'middle', 17, 'bold')
lab(s, 462, 240, '= 45 kV', A2, 'start', 18, 'bold')
lab(s, 170, 314, 'Equipment BIL', INK, 'end', 17, 'bold')
rect(s, 180, 286, 570, 46, '#ede9fe', A2, 2)
lab(s, 600, 316, 'BIL 95 kV', A2, 'middle', 18, 'bold')
s.ln(450, 258, 450, 380, RED, 2, '6,4')
dar(s, 452, 366, 748, 366, RED)
lab(s, 600, 392, '50 kV headroom', RED, 'middle', 17, 'bold')
s.box(100, 420, 600, 76, ['Margin = (95 ÷ 45 minus 1) × 100', 'about 111 percent'], A, A2, '#ffffff', 18)
fig(slug, 'surge-arrester-protective-margin-calculation-infographic',
    'Protective margin calculation for an 11 kV transformer arrester with 1.5 m lead length',
    'Diagram by Instrumentation Blog of the worked example: 30 kV residual plus 15 kV lead voltage gives 45 kV at a 95 kV BIL transformer, a 111 percent margin.',
    'Protective Margin and Lead Length Formula', s.svg())

# ================= 3. Flow meter for high temperature =================
slug = 'select-flow-meter-for-high-temperature-fluids'
A, A2, L = '#b91c1c', '#7f1d1d', '#fef2f2'

s = S(500, 'Heat effects on a flow meter for high temperature fluids')
s.head('What Heat Does to a Flow Meter on a Hot Line', A2)
rect(s, 30, 212, 740, 70, '#fee2e2', A2, 2.5)
rect(s, 340, 192, 120, 110, '#ffffff', A2, 2.5, 6)
lab(s, 400, 254, 'Meter', A2, 'middle', 18, 'bold')
s.ar(50, 264, 320, 264, A, 3)
lab(s, 180, 240, 'Hot fluid', A2, 'middle', 18, 'bold')
rect(s, 370, 140, 60, 36, '#ffffff', A2, 2, 4)
lab(s, 400, 164, 'TX', A2, 'middle', 17, 'bold')
s.ln(400, 176, 400, 192, A2, 2.5)
s.ar(620, 210, 620, 180, A, 2.5); s.ar(620, 284, 620, 314, A, 2.5)
s.box(40, 60, 260, 70, ['Density falls', 'Same volume, less mass'], L, A2, size=17)
s.box(500, 60, 260, 70, ['Electronics age', 'Mount transmitter remote'], L, A2, size=17)
s.box(40, 350, 260, 70, ['Viscosity drops', 'Reynolds number shifts'], L, A2, size=17)
s.box(500, 350, 260, 70, ['Bore expands', 'Calibrated area changes'], L, A2, size=17)
s.ln(170, 130, 170, 212, A2, 1.5, '4,3')
s.ln(500, 110, 430, 150, A2, 1.5, '4,3')
s.ln(170, 350, 170, 282, A2, 1.5, '4,3')
s.ln(600, 350, 614, 318, A2, 1.5, '4,3')
lab(s, 400, 466, 'All four effects act together on a hot line', A2, 'middle', 18, 'bold')
fig(slug, 'flow-meter-for-high-temperature-fluids-heat-effects-diagram',
    'Heat effects on a flow meter for high temperature fluids: density, viscosity, bore expansion, electronics',
    'Diagram by Instrumentation Blog of four ways heat affects a hot line flow meter: lower density, lower viscosity, an expanded bore and faster aging of line mounted electronics.',
    'What Heat Actually Does to a Flow Measurement', s.svg())

s = S(560, 'High temperature flow meter selection flowchart by typical temperature limit')
s.head('High Temperature Flow Meter Selection', A2)
s.box(220, 52, 360, 52, ['Start: maximum process temperature'], L, A2, A2, 17)
s.ar(400, 104, 400, 126, A2)
s.dia(400, 170, 320, 84, ['Above about', '400°C?'], L, A2, 17)
s.ar(560, 170, 588, 170, A2); lab(s, 574, 158, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(590, 140, 190, 60, ['Orifice or DP', '500°C and above'], A, A2, '#ffffff', 17)
s.ar(400, 212, 400, 246, A2); lab(s, 410, 236, 'No', RED, 'start', 17, 'bold')
s.dia(400, 290, 320, 84, ['Mass flow needed,', 'up to 350°C?'], L, A2, 17)
s.ar(560, 290, 588, 290, A2); lab(s, 574, 278, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(590, 260, 190, 60, ['Coriolis', '150 to 350°C'], A, A2, '#ffffff', 17)
s.ar(400, 332, 400, 366, A2); lab(s, 410, 356, 'No', RED, 'start', 17, 'bold')
s.dia(400, 410, 320, 84, ['Conductive liquid,', 'up to 180°C?'], L, A2, 17)
s.ar(560, 410, 588, 410, A2); lab(s, 574, 398, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(590, 380, 190, 60, ['Magnetic', 'Check liner rating'], A, A2, '#ffffff', 17)
s.ar(400, 452, 400, 484, A2); lab(s, 410, 474, 'No', RED, 'start', 17, 'bold')
s.box(300, 486, 200, 60, ['Vortex', 'up to 400°C'], A, A2, '#ffffff', 17)
s.box(20, 230, 190, 196, ['For every meter', 'Check gaskets', 'and seals', 'Remote mount', 'electronics', 'Correct volume', 'with ρ at T'], '#ffffff', A2, A2, 17)
fig(slug, 'flow-meter-for-high-temperature-fluids-selection-flowchart',
    'High temperature flow meter selection flowchart: orifice DP, Coriolis, magnetic or vortex by temperature limit',
    'Diagram by Instrumentation Blog of a selection path using typical limits: DP above 400°C, Coriolis to 350°C for mass flow, magnetic to 180°C and vortex to 400°C.',
    'Flow Meter Technologies for Hot Service', s.svg())

s = S(490, 'Hot oil mass flow density correction worked example')
s.head('Hot Oil Density Correction: Worked Example', A2)
s.box(230, 50, 340, 46, ['Mass flow = Q × ρ(T)'], L, A2, A2, 18)
card(s, 30, 112, 355, ['Q = 10 m³/hr', 'ρ = 850 kg/m³ (ambient)', '*Mass flow = 8,500 kg/hr'], '#4b5563', '#f3f4f6', 18, 32, 'Reference density')
card(s, 415, 112, 355, ['Q = 10 m³/hr', 'ρ = 780 kg/m³ (hot)', '*Mass flow = 7,800 kg/hr'], A2, L, 18, 32, 'Process density')
X = lambda m: 170 + m * 0.066
lab(s, 160, 320, 'Assumed', INK, 'end', 18, 'bold')
rect(s, 170, 296, X(8500) - 170, 38, '#9ca3af', '#9ca3af', 1)
lab(s, X(8500) - 10, 322, '8,500 kg/hr', '#ffffff', 'end', 18, 'bold')
lab(s, 160, 376, 'Actual', INK, 'end', 18, 'bold')
rect(s, 170, 352, X(7800) - 170, 38, A, A, 1)
lab(s, X(7800) - 10, 378, '7,800 kg/hr', '#ffffff', 'end', 18, 'bold')
s.ln(X(7800), 344, X(7800), 398, A2, 2, '4,3')
s.box(60, 414, 680, 56, ['Gap 700 kg/hr: about 8.2% lower, and no alarm shows it'], L, A2, A2, 18)
fig(slug, 'flow-meter-for-high-temperature-fluids-density-correction-infographic',
    'Hot oil mass flow density correction example: 10 m³/hr at 780 versus 850 kg/m³',
    'Diagram by Instrumentation Blog of the worked example: 10 m³/hr of hot oil is 7,800 kg/hr at 780 kg/m³, not the 8,500 kg/hr the reference density suggests.',
    'A Worked Example', s.svg())

# ================= 4. Modbus =================
slug = 'modbus-protocol-explained'
A, A2, L = '#0e7490', '#164e63', '#ecfeff'

s = S(490, 'Modbus RTU RS485 daisy chain wiring with 120 ohm termination')
s.head('Modbus RTU RS485 Daisy Chain Wiring', A2)
s.box(40, 64, 170, 76, ['Master', 'PLC or SCADA'], A, A2, '#ffffff', 17)
s.ln(60, 200, 760, 200, BLUE, 3); s.ln(60, 236, 760, 236, A2, 3)
lab(s, 36, 206, 'A', BLUE, 'middle', 18, 'bold'); lab(s, 36, 242, 'B', A2, 'middle', 18, 'bold')
s.ln(115, 140, 115, 200, BLUE, 2.5); s.ln(135, 140, 135, 236, A2, 2.5)
dot(s, 115, 200, BLUE); dot(s, 135, 236, A2)
for x in (70, 750):
    s.ln(x, 200, x, 236, INK, 2); rect(s, x - 8, 207, 16, 22, '#fde68a', INK, 2)
lab(s, 70, 186, '120 Ω', INK, 'middle', 17, 'bold'); lab(s, 750, 186, '120 Ω', INK, 'middle', 17, 'bold')
for k, (a, b) in enumerate([('Slave 1', 'Address 1'), ('Slave 2', 'Address 2'), ('Slave n', 'Up to 247')]):
    x = 220 + k * 170
    s.ln(x + 60, 200, x + 60, 290, BLUE, 2.5); s.ln(x + 80, 236, x + 80, 290, A2, 2.5)
    dot(s, x + 60, 200, BLUE); dot(s, x + 80, 236, A2)
    s.box(x, 290, 140, 70, [a, b], L, A2, size=17)
s.box(40, 390, 720, 80, ['Daisy chain only, 120 Ω at both ends, same baud and parity', 'Up to 1,200 m; 32 devices per segment without a repeater'], '#ffffff', A2, A2, 17)
fig(slug, 'modbus-protocol-rtu-rs485-wiring-diagram',
    'Modbus RTU RS485 wiring diagram: master and slaves daisy chained with 120 ohm termination',
    'Diagram by Instrumentation Blog of a Modbus RTU bus: one master and addressed slaves daisy chained on the A and B pair, with a 120 ohm resistor at each end.',
    'Modbus RTU: How It Works', s.svg())

s = S(570, 'Modbus protocol master slave polling flowchart')
s.head('Modbus Master Slave Polling Cycle', A2)
s.box(200, 52, 400, 74, ['Master sends request', 'Slave address, function code, registers'], A, A2, '#ffffff', 17)
s.ar(400, 126, 400, 150, A2)
s.box(200, 152, 400, 56, ['Every slave reads the address'], L, A2, A2, 17)
s.ar(400, 208, 400, 236, A2)
s.dia(400, 284, 300, 92, ['Address', 'matches?'], L, A2, 18)
s.ar(250, 284, 196, 284, A2); lab(s, 224, 272, 'No', RED, 'middle', 17, 'bold')
s.box(24, 254, 170, 60, ['Ignore', 'the message'], '#ffffff', RED, RED, 17)
s.ar(400, 330, 400, 358, A2); lab(s, 410, 350, 'Yes', GREEN, 'start', 17, 'bold')
s.box(200, 360, 400, 64, ['Slave performs function', 'For example FC03 read holding'], L, A2, A2, 17)
s.ar(400, 424, 400, 448, A2)
s.box(200, 450, 400, 64, ['Slave sends response', 'Requested data back to master'], L, A2, A2, 17)
s.pl([(600, 482), (690, 482), (690, 89), (602, 89)], A, 2.5)
lab(s, 700, 260, 'Poll', A, 'start', 17, 'bold'); lab(s, 700, 284, 'next', A, 'start', 17, 'bold'); lab(s, 700, 308, 'slave', A, 'start', 17, 'bold')
lab(s, 400, 550, 'Slaves never transmit unless the master asks', A2, 'middle', 18, 'bold')
fig(slug, 'modbus-protocol-master-slave-polling-flowchart',
    'Modbus protocol master slave communication flowchart: request, address check, function, response',
    'Diagram by Instrumentation Blog of a Modbus poll: the master sends address, function code and registers, only the matching slave answers, then the master polls the next one.',
    'How Modbus Works: Master-Slave Communication', s.svg())

s = S(450, 'Modbus register types with size, access, address range and function codes')
s.head('The Four Modbus Register Types', A2)
table(s, 30, 60, [(175, 'Type'), (105, 'Size'), (130, 'Access'), (150, 'Address'), (180, 'Function codes')],
      [('Coils', '1 bit', 'Read, write', '0xxxx', 'FC01, FC05'),
       ('Discrete inputs', '1 bit', 'Read only', '1xxxx', 'FC02'),
       ('Input registers', '16 bits', 'Read only', '3xxxx', 'FC04'),
       ('Holding registers', '16 bits', 'Read, write', '4xxxx', 'FC03, 06, 16')], A, A2, L, 50, 17)
s.box(60, 334, 680, 90, ['Most used: holding registers with FC03', 'Process values, setpoints and configuration'], A, A2, '#ffffff', 18)
fig(slug, 'modbus-protocol-register-types-function-codes-infographic',
    'Modbus register types chart: coils, discrete inputs, input and holding registers with function codes',
    'Diagram by Instrumentation Blog comparing the four Modbus register types by size, read or write access, address range and the function codes that read or write them.',
    'The Four Modbus Register Types', s.svg())

main()
