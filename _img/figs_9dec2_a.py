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
def zz_v(s, x, y1, y2, c, n=6, a=10):
    st = (y2 - y1) / n
    pts = [(x, y1)] + [(x + (a if i % 2 == 0 else -a), y1 + st * (i + 0.5)) for i in range(n)] + [(x, y2)]
    s.pl(pts, c, 2.5, False)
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

# ================= 1. Dielectric constant =================
slug = 'dielectric-constant-level-measurement'
A, A2, L = '#0e7490', '#164e63', '#ecfeff'

s = S(560, 'Dielectric constant and guided wave radar echoes from an oil layer over water in a tank')
s.head('Dielectric Constant and GWR Oil Water Interface Echoes', A2)
# tank
rect(s, 60, 110, 300, 90, '#f3f4f6', GREY, 0)
rect(s, 60, 200, 300, 130, '#fef3c7', GREY, 0)
rect(s, 60, 330, 300, 170, '#dbeafe', GREY, 0)
rect(s, 60, 110, 300, 390, 'none', GREY, 4, 0)
rect(s, 175, 62, 70, 40, A, A2, 2, 6); lab(s, 210, 88, 'GWR', '#ffffff', 'middle', 18, 'bold')
s.ln(210, 102, 210, 488, A2, 4)
lab(s, 76, 140, 'Vapour, εr 1.0', INK, 'start', 17, 'bold')
lab(s, 76, 232, 'Oil, εr 2.1', '#92400e', 'start', 17, 'bold')
lab(s, 76, 362, 'Water, εr 80', '#1e40af', 'start', 17, 'bold')
# pulse and echoes
s.ar(330, 140, 330, 318, RED, 3); lab(s, 330, 132, 'Pulse', RED, 'middle', 17, 'bold')
s.ar(250, 196, 250, 150, A, 1.5, '5 4')
s.ar(290, 326, 290, 150, A2, 5)
# boundary leaders
s.ln(360, 200, 420, 200, A2, 2, '6 4'); s.ln(360, 330, 420, 330, A2, 2, '6 4')
s.box(420, 158, 360, 84, ['Oil surface: weak echo', 'about 3.36 % of power returns'], L, A2, size=17)
s.box(420, 288, 360, 84, ['Oil over water: strong echo', 'about 52 % of power returns'], L, A2, size=17)
s.box(420, 400, 360, 100, ['Pulse slows in oil by √εr', 'to about two thirds of air speed,', 'used to place the interface'], '#ffffff', A2, size=17)
lab(s, 30, 535, 'Thin arrow: weak echo. Thick arrow: strong echo', GREY, 'start', 17)
fig(slug, 'dielectric-constant-gwr-oil-water-interface-diagram',
    'Guided wave radar interface diagram with oil εr 2.1 over water εr 80 and two echoes',
    'Diagram by Instrumentation Blog of a guided wave radar probe in a tank where oil returns a weak 3.36 percent echo and the water interface below returns about 52 percent.',
    'Second Worked Example: Oil Over Water Interface', s.svg())

s = S(600, 'Radar level commissioning checklist flowchart for low dielectric constant products')
s.head('Dielectric Constant Radar Commissioning Checklist Flow', A2)
X, W = 40, 360
s.box(X, 62, W, 56, ['1. Enter product εr or media', 'group in the transmitter setup'], L, A2, size=17)
s.ar(220, 118, 220, 140)
s.box(X, 142, W, 56, ['2. Check the echo curve for', 'a clear surface peak'], L, A2, size=17)
s.ar(220, 198, 220, 214)
s.dia(220, 262, 320, 92, ['Peak above', 'threshold?'], '#fff7e6', A2, 18)
s.pl([(380, 262), (450, 262)]); lab(s, 410, 252, 'No', RED, 'middle', 17, 'bold')
s.box(450, 200, 330, 56, ['Run a false echo map with', 'the tank empty or low'], '#fff1f2', RED, size=17)
s.box(450, 270, 330, 56, ['Clean probe or antenna,', 'remove condensate'], '#fff1f2', RED, size=17)
s.ln(615, 256, 615, 270, RED, 2)
s.pl([(780, 298), (790, 298), (790, 170), (402, 170)], RED, 2)
s.ar(220, 308, 220, 330); lab(s, 236, 324, 'Yes', GREEN, 'start', 17, 'bold')
s.box(X, 332, W, 56, ['3. Verify vapour space compensation', 'on steam and high pressure service'], L, A2, size=17)
s.ar(220, 388, 220, 410)
s.box(X, 412, W, 56, ['4. Compare the reading with a', 'manual dip or sight glass'], L, A2, size=17)
s.ar(220, 468, 220, 490)
s.box(X, 492, W, 56, ['5. Record echo amplitude as a', 'baseline for diagnostics'], L, A2, size=17)
s.box(450, 370, 330, 178, ['Reading jumps or freezes?', 'Look at the echo curve first:', 'weak or drifting peak means a', 'product or vapour issue,', 'fixed peak means an obstacle'], '#ffffff', A2, size=17)
fig(slug, 'dielectric-constant-radar-commissioning-checklist-flowchart',
    'Radar level commissioning flowchart for low dielectric constant products with echo curve and false echo checks',
    'Diagram by Instrumentation Blog of the radar commissioning checklist: enter the product value, check the echo peak, map false echoes, verify vapour compensation and record a baseline.',
    'Commissioning and Troubleshooting Checklist', s.svg())

s = S(540, 'Reflected power formula card with oil example and bar chart of radar echo strength')
s.head('Dielectric Constant Radar Reflected Power Formula', A2)
card(s, 25, 60, 385, ['*Reflection coefficient', 'Γ = (√εr2 minus √εr1) ÷ (√εr2 + √εr1)', 'Reflected power % = Γ² × 100',
                        '*Example: vapour 1.0, oil 2.1', '√2.1 = 1.449', 'Γ = 0.449 ÷ 2.449 = 0.183', '*3.36 %, about 14.73 dB down'], A2, L, 17, 36)
lab(s, 600, 82, 'Reflected power by boundary', A2, 'middle', 19, 'bold')
bars = [('Vapour to oil, 1.0 to 2.1', 3.36, '3.36 %'), ('Oil to water, 2.1 to 80', 52, '52 %'), ('Vapour to water, 1.0 to 80', 64, '64 %')]
for i, (n, v, t) in enumerate(bars):
    y = 120 + i * 100
    lab(s, 440, y, n, INK, 'start', 17, 'bold')
    rect(s, 440, y + 14, 300, 34, '#f3f4f6', '#d1d5db', 1, 4)
    rect(s, 440, y + 14, max(4, 300 * v / 100), 34, A, A, 1, 4)
    lab(s, 440 + max(4, 300 * v / 100) + 10, y + 38, t, A2, 'start', 18, 'bold')
lab(s, 440, 425, 'Bar scale 0 to 100 % of power', GREY, 'start', 17)
s.box(25, 452, 750, 64, ['Water returns about 19 times more echo energy than oil', '(64 % against 3.36 %) before foam or beam spreading'], A, A2, '#ffffff', 17)
fig(slug, 'dielectric-constant-reflected-power-formula-infographic',
    'Dielectric constant reflected power formula with oil 3.36 percent and water 64 percent echo',
    'Diagram by Instrumentation Blog of the reflection coefficient formula with the oil example of 3.36 percent reflected power compared with 52 percent at an oil water interface and 64 percent for water.',
    'Reflected Power Formula for a Product Surface', s.svg())

# ================= 2. Hardware fault tolerance =================
slug = 'hardware-fault-tolerance-sff-iec-61508'
A, A2, L = '#c2410c', '#7c2d12', '#fff7ed'

s = S(600, 'MooN voting architectures 1oo1, 1oo2, 2oo2 and 2oo3 with hardware fault tolerance values')
s.head('Hardware Fault Tolerance and MooN Voting Architectures', A2)
panels = [(25, 60, '1oo1', 1, 'HFT 0', ['One dangerous fault', 'defeats it']),
          (410, 60, '1oo2', 2, 'HFT 1', ['High safety, spurious', 'trip if one fails safe']),
          (25, 305, '2oo2', 2, 'HFT 0', ['Few spurious trips, one', 'dangerous fault defeats it']),
          (410, 305, '2oo3', 3, 'HFT 1', ['Safety plus availability,', 'more hardware'])]
for x0, y0, v, n, hft, txt in panels:
    rect(s, x0, y0, 365, 230, L, A2, 2, 12)
    lab(s, x0 + 20, y0 + 30, f'{v} voting', A2, 'start', 19, 'bold')
    hc = GREEN if hft == 'HFT 1' else RED
    rect(s, x0 + 255, y0 + 10, 95, 32, hc, hc, 1, 16); lab(s, x0 + 302, y0 + 32, hft, '#ffffff', 'middle', 18, 'bold')
    ys = {1: [110], 2: [85, 135], 3: [70, 110, 150]}[n]
    for k, yy in enumerate(ys):
        rect(s, x0 + 20, y0 + yy - 17, 80, 34, '#ffffff', A2, 2, 6); lab(s, x0 + 60, y0 + yy + 6, f'Tx {k + 1}', INK, 'middle', 17)
        s.ar(x0 + 100, y0 + yy, x0 + 158, y0 + 110 + (yy - 110) * 0.3, A2, 2)
    rect(s, x0 + 160, y0 + 85, 90, 50, A, A2, 2, 8); lab(s, x0 + 205, y0 + 117, v, '#ffffff', 'middle', 19, 'bold')
    s.ar(x0 + 250, y0 + 110, x0 + 278, y0 + 110, A2, 2)
    rect(s, x0 + 280, y0 + 93, 70, 34, '#ffffff', A2, 2, 6); lab(s, x0 + 315, y0 + 116, 'Trip', INK, 'middle', 17, 'bold')
    lab(s, x0 + 182, y0 + 192, txt[0], INK, 'middle', 17); lab(s, x0 + 182, y0 + 215, txt[1], INK, 'middle', 17)
s.box(140, 548, 520, 42, ['HFT = N minus M for M out of N voting'], A, A2, '#ffffff', 18)
fig(slug, 'hardware-fault-tolerance-moon-voting-1oo2-2oo3-diagram',
    'Hardware fault tolerance diagram of 1oo1, 1oo2, 2oo2 and 2oo3 voting with HFT values',
    'Diagram by Instrumentation Blog of four MooN voting groups: 1oo1 and 2oo2 give HFT 0 while 1oo2 and 2oo3 give HFT 1, since HFT equals N minus M.',
    'MooN Voting and HFT Relationship', s.svg())

s = S(600, 'Flowchart of the five rules for checking hardware fault tolerance compliance of a SIF')
s.head('Hardware Fault Tolerance Compliance Check Flow', A2)
X, W = 30, 380
s.box(X, 60, W, 56, ['1. Take SIL and demand mode', 'from the SRS for each SIF'], L, A2, size=17)
s.ar(220, 116, 220, 134)
s.box(X, 136, W, 56, ['2. Split sensors, logic solver', 'and final elements'], L, A2, size=17)
s.ar(220, 192, 220, 210)
s.box(X, 212, W, 56, ['3. Pick one route: IEC 61511', 'Table 6, Route 1H or Route 2H'], L, A2, size=17)
s.ar(220, 268, 220, 286)
s.box(X, 288, W, 56, ['4. Collect type, SFF and λ', 'values from FMEDA reports'], L, A2, size=17)
s.ar(220, 344, 220, 360)
s.dia(220, 410, 330, 96, ['Achieved HFT at least', 'the required HFT?'], '#fff7e6', A2, 17)
s.ar(220, 458, 220, 482); lab(s, 236, 476, 'Yes', GREEN, 'start', 17, 'bold')
s.box(X, 484, W, 56, ['5. Record the result and any', 'justified HFT reduction'], '#ecfdf5', GREEN, size=17)
s.ar(385, 410, 440, 410); lab(s, 412, 400, 'No', RED, 'middle', 17, 'bold')
s.box(440, 370, 340, 80, ['Add redundancy, 1oo2 or 2oo3,', 'or justify a reduction of one', 'for SIL 1 to SIL 3'], '#fff1f2', RED, size=17)
s.pl([(480, 370), (480, 352), (224, 352)], RED, 2)
table(s, 440, 62, [(110, 'SIL'), (130, 'Demand'), (100, 'Min HFT')],
      [['SIL 1', 'Any', '0'], ['SIL 2', 'Low', '0'], ['SIL 2', 'High', '1'], ['SIL 3', 'Any', '1'], ['SIL 4', 'Any', '2']], A, A2, L, 42)
lab(s, 610, 336, 'IEC 61511 2016 minimum HFT', A2, 'middle', 17, 'bold')
fig(slug, 'hardware-fault-tolerance-compliance-check-flowchart',
    'HFT compliance flowchart from SIL target to route choice, FMEDA data and required HFT check',
    'Diagram by Instrumentation Blog of the five HFT compliance rules with the IEC 61511 2016 table of minimum HFT for each SIL and demand mode.',
    '5 Essential Rules for HFT Compliance', s.svg())

s = S(580, 'Safe failure fraction calculation infographic with failure rate bar and SIL result')
s.head('Safe Failure Fraction Calculation for HFT Checks', A2)
lab(s, 400, 76, 'Smart transmitter, total 800 FIT', A2, 'middle', 19, 'bold')
x = 50
for v, c, n in [(300, GREEN, 'λS 300'), (450, BLUE, 'λDD 450'), (50, RED, 'λDU 50')]:
    w = 700 * v / 800
    rect(s, x, 92, w, 50, c, '#ffffff', 2, 0)
    if v > 100: lab(s, x + w / 2, 124, n + ' FIT', '#ffffff', 'middle', 18, 'bold')
    x += w
lab(s, 752, 166, 'λDU 50 FIT', RED, 'end', 17, 'bold')
lab(s, 50, 166, 'Safe and dangerous detected: 750 FIT', A2, 'start', 17, 'bold')
card(s, 30, 190, 360, ['SFF = (λS + λDD) ÷ total × 100', '= 750 ÷ 800 × 100', '*SFF = 93.75 %'], A2, L, 18, 34, 'Safe failure fraction')
card(s, 410, 190, 360, ['DC = λDD ÷ (λDD + λDU) × 100', '= 450 ÷ 500 × 100', '*DC = 90 %'], A2, L, 18, 34, 'Diagnostic coverage')
s.box(30, 380, 740, 60, ['Type B, SFF 90 to 99 %, HFT 1: Route 1H allows up to SIL 3'], A, A2, '#ffffff', 18)
s.box(30, 456, 740, 108, ['Shutdown valve, Type A: λS 200, λDD 0, λDU 600 FIT', 'SFF = 200 ÷ 800 = 25 %, so Route 1H needs HFT 2 for SIL 3,',
                          'IEC 61511 Table 6 needs HFT 1, two valves in 1oo2'], L, A2, size=17)
fig(slug, 'hardware-fault-tolerance-safe-failure-fraction-infographic',
    'Safe failure fraction example with 300, 450 and 50 FIT giving SFF 93.75 percent',
    'Diagram by Instrumentation Blog of the safe failure fraction and diagnostic coverage worked example and the second example of a shutdown valve for SIL 3.',
    'Safe Failure Fraction and How It Is Calculated', s.svg())

# ================= 3. Lightning protection =================
slug = 'lightning-protection-system-rolling-sphere'
A, A2, L = '#ca8a04', '#713f12', '#fefce8'

s = S(580, 'Rolling sphere method over a two level building showing touch points, air terminals and down conductors')
s.head('Lightning Protection System Rolling Sphere Method', A2)
G = 500
s.ln(10, G, 790, G, GREY, 3)
rect(s, 230, 400, 220, 100, '#f3f4f6', GREY, 2.5)
rect(s, 450, 300, 140, 200, '#e5e7eb', GREY, 2.5)
for cx, cy in [(130, 400), (350, 300), (690, 400)]:
    circ(s, cx, cy, 100, 'none', A, 2.5, '8 6')
    dot(s, cx, cy, A, 3)
# touch points
for x, y in [(230, 400), (350, 400), (450, 300), (590, 300), (590, 400)]:
    dot(s, x, y, RED, 6)
# air terminals
for x, y in [(230, 400), (450, 300), (590, 300)]:
    s.ln(x, y, x, y - 30, A2, 4); dot(s, x, y - 30, A2, 4)
# roof mesh marks
for x in range(250, 450, 25): s.ln(x, 400, x + 12, 400, A2, 3)
# down conductors and earth
for x, top in [(235, 400), (585, 300)]:
    s.ln(x, top, x, G, A2, 2.5, '6 4')
    s.ln(x, G, x, G + 40, A2, 4); s.ln(x - 10, G + 40, x + 10, G + 40, A2, 3)
s.ln(350, 300, 350, 200, A, 2); s.ar(350, 250, 350, 202, A, 2)
lab(s, 362, 232, 'R', A2, 'start', 18, 'bold')
lab(s, 690, 270, 'Side touch', RED, 'middle', 17, 'bold'); lab(s, 690, 292, 'on tall wall', RED, 'middle', 17, 'bold')
# callouts
lab(s, 20, 70, 'Sphere radius R = striking distance', A2, 'start', 18, 'bold')
lab(s, 20, 96, 'LPL I 20 m, II 30 m, III 45 m, IV 60 m', INK, 'start', 17)
dot(s, 30, 128, RED, 6); lab(s, 44, 134, 'Touch point: needs a rod, wire or mesh', INK, 'start', 17)
s.ln(25, 160, 25, 186, A2, 4); lab(s, 44, 178, 'Air terminal at corners', INK, 'start', 17)
s.ln(20, 210, 40, 210, A2, 2.5, '6 4'); lab(s, 50, 216, 'Down conductor', INK, 'start', 17)
lab(s, 340, 440, 'Roof mesh', A2, 'middle', 17, 'bold')
lab(s, 520, 440, 'Tall block', GREY, 'middle', 17)
lab(s, 425, 562, 'Earth electrodes, about 10 Ω', A2, 'middle', 17, 'bold')
fig(slug, 'lightning-protection-system-rolling-sphere-method-diagram',
    'Lightning protection system rolling sphere method diagram with touch points, air terminals and down conductors',
    'Diagram by Instrumentation Blog of a sphere of radius R rolled over a two level building, marking the touch points that need air terminals, roof mesh and down conductors to earth.',
    'How the Rolling Sphere Method Works', s.svg())

s = S(560, 'Lightning protection design flowchart with IEC 62305 sphere radius, mesh size and down conductor spacing table')
s.head('Lightning Protection System Design by Protection Level', A2)
X, W = 25, 345
steps = [['1. Risk assessment to IEC 62305', 'selects LPL I to IV'], ['2. Roll the sphere over roofs,', 'corners and parapets'],
         ['3. Fill flat roof gaps with a', 'mesh sized for the level'], ['4. Space down conductors, short', 'and straight routes'],
         ['5. Earth termination about 10 Ω,', 'bond all nearby metalwork']]
for i, st in enumerate(steps):
    y = 62 + i * 98
    s.box(X, y, W, 62, st, L if i < 4 else '#ecfdf5', A2 if i < 4 else GREEN, size=17)
    if i < 4: s.ar(X + W / 2, y + 62, X + W / 2, y + 96)
table(s, 395, 62, [(60, 'LPL'), (95, 'Radius'), (120, 'Mesh'), (105, 'Spacing')],
      [['I', '20 m', '5 m × 5 m', '10 m'], ['II', '30 m', '10 m × 10 m', '10 m'], ['III', '45 m', '15 m × 15 m', '15 m'], ['IV', '60 m', '20 m × 20 m', '20 m']], A, A2, L, 50)
s.box(395, 330, 380, 90, ['Smaller sphere, stricter level:', 'LPL I reaches into more corners'], '#ffffff', A2, size=17)
s.box(395, 436, 380, 90, ['Hospitals, fuel storage and control', 'rooms usually need LPL I or II'], L, A2, size=17)
fig(slug, 'lightning-protection-system-design-steps-flowchart',
    'Lightning protection system design flowchart with sphere radius, mesh size and down conductor spacing per LPL',
    'Diagram by Instrumentation Blog of the rolling sphere design steps beside the IEC 62305 table of sphere radius, mesh size and down conductor spacing for LPL I to IV.',
    '4 Smart Rolling Sphere Rules by Protection Level', s.svg())

s = S(520, 'Protected radius of an air terminal for LPL III with sphere radius 45 m, rod 10 m and object 3 m')
s.head('Rolling Sphere Protected Radius Worked Example', A2)
G, X0, k = 470, 70, 8.0
s.ln(20, G, 430, G, GREY, 3)
cx, cy, R = X0 + 28.3 * k, G - 45 * k, 45 * k
s.raw(f'<path d="M {X0} {G - 80} A {R} {R} 0 0 0 {cx:.1f} {G} L {X0} {G} Z" fill="{L}" stroke="none"/>')
lx = 25; ly = cy + math.sqrt(R * R - (cx - lx) ** 2)
rx = 425; ry = cy + math.sqrt(R * R - (rx - cx) ** 2)
s.raw(f'<path d="M {lx} {ly:.1f} A {R} {R} 0 0 0 {rx} {ry:.1f}" fill="none" stroke="{A}" stroke-width="3" stroke-dasharray="8 6"/>')
dot(s, cx, cy, A, 5); s.ln(cx, cy, cx, G, A, 2, '4 4')
lab(s, cx + 10, 260, 'R = 45 m', A, 'start', 18, 'bold')
lab(s, cx + 10, 284, 'sphere, LPL III', A, 'start', 17)
s.ln(X0, G - 80, X0, G, A2, 5); dot(s, X0, G - 80, A2, 5)
xp = X0 + 12.1 * k; hp = 3 * k
rect(s, xp - 26, G - hp, 26, hp, '#e5e7eb', GREY, 2)
s.ln(X0, G - hp, xp, G - hp, RED, 2.5)
lab(s, X0 + 8, G - 92, 'Rod h = 10 m', A2, 'start', 17, 'bold')
s.ln(X0, G + 22, cx, G + 22, INK, 1.5); s.ln(X0, G + 14, X0, G + 30, INK, 1.5); s.ln(cx, G + 14, cx, G + 30, INK, 1.5)
lab(s, (X0 + cx) / 2, G + 44, 'd = 28.3 m at ground', INK, 'middle', 17)
lab(s, 110, G - 60, '12.1 m at hx = 3 m', RED, 'start', 17, 'bold')
card(s, 440, 64, 340, ['d = √(h × (2R minus h))', '*Worked example, LPL III', 'R = 45 m, h = 10 m, hx = 3 m', '√(10 × 80) = 28.3 m', '√(3 × 87) = 16.2 m', '*28.3 minus 16.2 = 12.1 m'], A2, L, 18, 38)
s.box(440, 340, 340, 96, ['With R = 20 m for LPL I the', 'protected area shrinks, so', 'more rods or a mesh are needed'], '#ffffff', A2, size=17)
fig(slug, 'lightning-protection-system-protected-radius-infographic',
    'Air terminal protected radius example, LPL III sphere 45 m, rod 10 m, radius 12.1 m',
    'Diagram by Instrumentation Blog of the protected zone formula: a 10 m rod with a 45 m sphere protects a 12.1 m radius at 3 m height for LPL III.',
    'Protected Zone Formula With Example', s.svg())

# ================= 4. Multivariable transmitter =================
slug = 'multivariable-transmitter-working'
A, A2, L = '#15803d', '#14532d', '#f0fdf4'

s = S(540, 'Multivariable transmitter on an orifice run with DP and static pressure sensor, RTD input and HART output')
s.head('Multivariable Transmitter Installation on Orifice Run', A2)
rect(s, 20, 390, 760, 50, '#e5e7eb', GREY, 2.5)
s.ar(40, 415, 150, 415, A, 3); lab(s, 40, 470, 'Gas or steam flow', A2, 'start', 17, 'bold')
rect(s, 254, 372, 12, 86, A2, A2, 1)
lab(s, 260, 485, 'Orifice plate', A2, 'middle', 17, 'bold')
s.ln(225, 390, 225, 305, GREY, 3); s.ln(295, 390, 295, 305, GREY, 3)
lab(s, 210, 360, 'H', INK, 'end', 17, 'bold'); lab(s, 310, 360, 'L', INK, 'start', 17, 'bold')
rect(s, 190, 265, 140, 40, '#ffffff', A2, 2, 4); lab(s, 260, 291, '5 valve manifold', INK, 'middle', 17)
rect(s, 160, 80, 200, 170, L, A2, 2.5, 10)
lab(s, 260, 108, 'Multivariable', A2, 'middle', 18, 'bold'); lab(s, 260, 130, 'transmitter', A2, 'middle', 18, 'bold')
rect(s, 175, 145, 170, 32, '#ffffff', A2, 1.5, 4); lab(s, 260, 167, 'DP + static P', INK, 'middle', 17)
rect(s, 175, 192, 170, 32, A, A2, 1.5, 4); lab(s, 260, 214, 'Flow engine', '#ffffff', 'middle', 17, 'bold')
s.ln(260, 250, 260, 265, A2, 3)
# RTD
rect(s, 545, 330, 30, 80, '#ffffff', A2, 2, 4); rect(s, 535, 300, 50, 30, A, A2, 2, 4)
lab(s, 560, 290, 'Pt100 RTD', A2, 'middle', 17, 'bold')
lab(s, 595, 375, 'Thermowell downstream', INK, 'start', 17)
s.pl([(560, 300), (560, 230), (362, 230)], A2, 2, False, '6 4')
lab(s, 460, 222, 'RTD input', A2, 'middle', 17)
# output
s.pl([(360, 110), (470, 110)], A2, 2.5)
s.box(472, 70, 310, 120, ['4 to 20 mA: mass flow', 'HART: DP, P, T', 'One cable to DCS'], '#ffffff', A2, size=17)
fig(slug, 'multivariable-transmitter-working-principle-diagram',
    'Multivariable transmitter working principle diagram with orifice, manifold, Pt100 RTD and 4 to 20 mA output',
    'Diagram by Instrumentation Blog of a multivariable transmitter on an orifice run: one sensor module measures DP and static pressure, an RTD adds temperature and the flow engine sends mass flow.',
    'Inside the Sensor Module', s.svg())

s = S(600, 'Calculation flowchart for gas flow pressure and temperature compensation in a multivariable transmitter')
s.head('Multivariable Transmitter Flow Compensation Steps', A2)
X, W = 30, 400
steps = [['1. DP sensor gives uncompensated', 'flow Qread = 1000 Nm³/h'],
         ['2. Static pressure P = 8 bar abs,', 'design Pd = 10: P ÷ Pd = 0.8'],
         ['3. RTD gives T = 320 K, design', 'Td = 300 K: Td ÷ T = 0.9375'],
         ['4. Factor = √(0.8 × 0.9375)', '= √0.75 = 0.866'],
         ['5. Qtrue = 1000 × 0.866', '= 866 Nm³/h']]
for i, st in enumerate(steps):
    y = 62 + i * 104
    s.box(X, y, W, 66, st, L if i < 4 else A, A2, INK if i < 4 else '#ffffff', 17)
    if i < 4: s.ar(X + W / 2, y + 66, X + W / 2, y + 102)
card(s, 460, 62, 320, ['Qtrue = Qread ×', '√((P ÷ Pd) × (Td ÷ T))', 'P, T actual, absolute', 'Pd, Td design values'], A2, L, 18, 36, 'Compensation formula')
s.box(460, 300, 320, 110, ['Uncompensated meter', 'over reads by about', '15 percent here'], '#fff1f2', RED, size=18)
s.box(460, 430, 320, 110, ['The transmitter also', 'adds compressibility,', 'which this formula ignores'], '#ffffff', A2, size=17)
fig(slug, 'multivariable-transmitter-flow-compensation-flowchart',
    'Gas flow compensation steps from 1000 to 866 Nm3/h using pressure and temperature ratios',
    'Diagram by Instrumentation Blog of the compensation worked example: 8 bar abs and 320 K against design 10 bar abs and 300 K give a factor of 0.866 and 866 Nm3/h.',
    'Why Compensation Changes the Flow Reading', s.svg())

s = S(560, 'Comparison of a traditional gas meter run with three transmitters and a flow computer against one multivariable transmitter')
s.head('Multivariable Transmitter vs Traditional Meter Run', A2)
lab(s, 210, 76, 'Traditional setup', RED, 'middle', 19, 'bold')
for i, t in enumerate(['DP', 'P', 'T']):
    rect(s, 40 + i * 85, 92, 70, 44, '#fff1f2', RED, 2, 6); lab(s, 75 + i * 85, 120, t, INK, 'middle', 18, 'bold')
s.ar(284, 114, 316, 114, RED, 2.5)
rect(s, 320, 92, 100, 44, '#fff1f2', RED, 2, 6); lab(s, 370, 120, 'Computer', INK, 'middle', 17)
lab(s, 600, 76, 'Multivariable setup', A, 'middle', 19, 'bold')
rect(s, 510, 92, 180, 44, A, A2, 2, 6); lab(s, 600, 120, 'One MVT + RTD', '#ffffff', 'middle', 18, 'bold')
table(s, 20, 160, [(220, 'Item'), (270, 'Traditional'), (270, 'Multivariable')],
      [['Transmitters', '3 separate units', '1 unit'], ['Process taps', '3 or more', '1 manifold plus RTD'],
       ['Flow calculation', 'DCS or flow computer', 'Inside the transmitter'], ['Cabling', '3 loops', '1 loop'],
       ['Spare parts', 'Three models', 'One model'], ['Calibration', 'Three instruments', 'One plus RTD']], A, A2, L, 50)
lab(s, 400, 540, 'Fewer taps also mean fewer leak points on high pressure lines', A2, 'middle', 17, 'bold')
fig(slug, 'multivariable-transmitter-vs-traditional-meter-run-infographic',
    'Multivariable transmitter vs traditional meter run comparing transmitters, taps, cabling and calibration',
    'Diagram by Instrumentation Blog comparing a traditional meter run of three transmitters and a flow computer with one multivariable transmitter and an RTD.',
    'Multivariable Transmitter vs Traditional Meter Run', s.svg())

# ================= 5. BLDC motor =================
slug = 'brushless-dc-motor-working-principle'
A, A2, L = '#a21caf', '#701a75', '#fdf4ff'

s = S(580, 'Brushless DC motor block diagram with DC supply, six transistor inverter, controller, stator windings, rotor magnet and Hall sensors')
s.head('Brushless DC Motor Parts and Controller Wiring', A2)
s.box(20, 270, 110, 80, ['DC', 'supply'], '#ffffff', A2, size=18)
s.ar(130, 310, 168, 310, A2, 2.5)
rect(s, 170, 170, 270, 290, L, A2, 2.5, 10)
lab(s, 305, 198, 'Inverter, 6 transistors', A2, 'middle', 18, 'bold')
for j, (u, d) in enumerate([('T1', 'T4'), ('T3', 'T6'), ('T5', 'T2')]):
    x = 200 + j * 80
    rect(s, x, 220, 60, 50, '#ffffff', A2, 2, 6); lab(s, x + 30, 251, u, INK, 'middle', 17, 'bold')
    rect(s, x, 380, 60, 50, '#ffffff', A2, 2, 6); lab(s, x + 30, 411, d, INK, 'middle', 17, 'bold')
    s.ln(x + 30, 270, x + 30, 380, A2, 2)
lab(s, 305, 360, 'three half bridges', GREY, 'middle', 17)
# phases to motor
cxm, cym = 635, 325
for j, (ph, yy, xe) in enumerate([('A', 280, 495), ('B', 325, 510), ('C', 370, 480)]):
    s.ln(440, yy, xe, yy, A, 3); lab(s, 462, yy - 8, ph, A2, 'middle', 17, 'bold')
circ(s, cxm, cym, 115, '#ffffff', A2, 3)
for k, ang in enumerate([90, 210, 330]):
    a = math.radians(ang)
    wx, wy = cxm + 92 * math.cos(a), cym - 92 * math.sin(a)
    rect(s, wx - 18, wy - 18, 36, 36, A, A2, 2, 4); lab(s, wx, wy + 6, 'ABC'[k], '#ffffff', 'middle', 17, 'bold')
s.pl([(495, 280), (495, 190), (cxm, 190), (cxm, 215)], A, 2.5, False)
s.pl([(510, 325), (510, 371), (537, 371)], A, 2.5, False)
s.pl([(480, 370), (480, 485), (715, 485), (715, 389)], A, 2.5, False)
rect(s, cxm - 45, cym - 22, 45, 44, RED, A2, 2, 2); lab(s, cxm - 22, cym + 6, 'N', '#ffffff', 'middle', 18, 'bold')
rect(s, cxm, cym - 22, 45, 44, BLUE, A2, 2, 2); lab(s, cxm + 22, cym + 6, 'S', '#ffffff', 'middle', 18, 'bold')
for k, ang in enumerate([30, 150, 270]):
    a = math.radians(ang)
    hx, hy = cxm + 128 * math.cos(a), cym - 128 * math.sin(a)
    rect(s, hx - 11, hy - 11, 22, 22, '#facc15', A2, 2, 2)
lab(s, 430, 515, 'Stator: 3 phase windings A, B, C', A2, 'start', 17, 'bold')
lab(s, 430, 540, 'Permanent magnet rotor N and S', INK, 'start', 17)
# controller
rect(s, 170, 62, 270, 70, A, A2, 2.5, 10)
lab(s, 305, 92, 'Controller', '#ffffff', 'middle', 18, 'bold'); lab(s, 305, 116, 'Hall input, PWM gates', '#ffffff', 'middle', 17)
s.ar(305, 132, 305, 168, A2, 2.5)
s.pl([(cxm + 111, cym - 64), (cxm + 140, 97), (442, 97)], '#ca8a04', 2.5, True, '6 4')
lab(s, 600, 88, 'Hall sensors H1 to H3', '#854d0e', 'middle', 17, 'bold')
lab(s, 20, 515, 'Controller energises', A2, 'start', 17, 'bold'); lab(s, 20, 540, '2 of 3 phases at a time', A2, 'start', 17, 'bold')
fig(slug, 'brushless-dc-motor-parts-controller-wiring-diagram',
    'Brushless DC motor diagram with six transistor inverter, three phase stator, magnet rotor and Hall sensors',
    'Diagram by Instrumentation Blog of a BLDC motor: the controller reads three Hall sensors and switches six transistors so two of the three stator phases pull the magnet rotor round.',
    'Main Parts of a BLDC Motor', s.svg())

s = S(540, 'Flowchart of the electronic commutation cycle of a BLDC motor using Hall sensors and six step switching')
s.head('BLDC Motor Electronic Commutation Cycle', A2)
bx = [(30, 70), (430, 70), (430, 300), (30, 300)]
txts = [['1. Hall sensors report', 'which of 6 rotor positions,', 'every 60 electrical degrees'],
        ['2. Controller looks up', 'which 2 of the 3 phases', 'to energise'],
        ['3. Transistors switch current,', 'field angled just ahead', 'of the rotor magnet'],
        ['4. Rotor turns to chase', 'the field, new Hall reading', 'starts the next step']]
for (x, y), t in zip(bx, txts):
    s.box(x, y, 340, 120, t, L, A2, size=17)
s.ar(370, 130, 428, 130, A2, 3); s.ar(600, 190, 600, 298, A2, 3); s.ar(430, 360, 372, 360, A2, 3); s.ar(200, 300, 200, 192, A2, 3)
rect(s, 290, 205, 220, 80, A, A2, 2, 40)
lab(s, 400, 240, '6 steps × 60°', '#ffffff', 'middle', 18, 'bold'); lab(s, 400, 266, '= 360 electrical', '#ffffff', 'middle', 17)
s.box(30, 448, 740, 72, ['Speed by PWM: the share of each switching cycle that full', 'voltage stays on sets the average winding voltage'], '#ffffff', A2, size=17)
fig(slug, 'brushless-dc-motor-electronic-commutation-flowchart',
    'BLDC motor electronic commutation cycle with Hall sensor positions and six step phase switching',
    'Diagram by Instrumentation Blog of the four step commutation loop: Hall sensors report the rotor position, the controller picks two phases and the transistors switch them.',
    'How Electronic Commutation Works', s.svg())

s = S(560, 'Comparison chart of brushless DC motor and brushed DC motor features')
s.head('Brushless DC Motor vs Brushed DC Motor Comparison', A2)
tiles = [('3', 'Hall sensors'), ('6', 'switching steps'), ('60°', 'electrical per step')]
for i, (n, t) in enumerate(tiles):
    x = 40 + i * 245
    rect(s, x, 60, 225, 86, L, A2, 2, 12)
    lab(s, x + 112, 100, n, A, 'middle', 28, 'bold'); lab(s, x + 112, 130, t, INK, 'middle', 17)
table(s, 20, 166, [(180, 'Feature'), (290, 'BLDC motor'), (290, 'Brushed DC motor')],
      [['Commutation', 'Electronic, controller', 'Brushes and commutator'], ['Maintenance', 'Minimal, no contacts', 'Brush replacement'],
       ['Efficiency', 'Higher', 'Lower, brush friction'], ['Cost', 'Higher, needs controller', 'Lower upfront'],
       ['Noise', 'Quieter, no arcing', 'Brush contact, arcing'], ['Position sense', 'Hall or back EMF', 'Not needed']], A, A2, L, 52)
fig(slug, 'brushless-dc-motor-vs-brushed-dc-motor-infographic',
    'Brushless DC motor vs brushed DC motor comparison of commutation, maintenance, efficiency, cost and noise',
    'Diagram by Instrumentation Blog comparing a BLDC motor with a brushed DC motor on commutation, maintenance, efficiency, cost and noise, with the three Hall sensor and six step key numbers.',
    'BLDC Motor vs Brushed DC Motor', s.svg())

# ================= 6. Bus duct =================
slug = 'bus-duct-busway-system'
A, A2, L = '#1d4ed8', '#1e3a8a', '#eff6ff'

s = S(580, 'Bus duct layout from transformer through feeder busway to switchboard and plug in busway with tap off units, plus cross section')
s.head('Bus Duct Power Distribution Layout and Parts', A2)
circ(s, 85, 130, 34, '#ffffff', A2, 2.5); circ(s, 85, 170, 34, '#ffffff', A2, 2.5)
lab(s, 85, 230, 'Transformer', A2, 'middle', 17, 'bold')
rect(s, 125, 140, 205, 22, A, A2, 2, 3)
lab(s, 228, 128, 'Feeder busway', A2, 'middle', 17, 'bold')
rect(s, 330, 90, 120, 130, L, A2, 2.5, 6)
lab(s, 390, 140, 'Main', A2, 'middle', 17, 'bold'); lab(s, 390, 164, 'switchboard', A2, 'middle', 17, 'bold')
rect(s, 380, 220, 20, 90, A, A2, 2, 3)
rect(s, 380, 300, 400, 22, A, A2, 2, 3)
lab(s, 600, 290, 'Plug in busway', A2, 'middle', 17, 'bold')
for x in [450, 580, 710]:
    rect(s, x - 35, 330, 70, 50, '#ffffff', A2, 2, 4); lab(s, x, 361, 'MCCB', INK, 'middle', 17)
    s.ln(x, 322, x, 330, A2, 3)
    s.ln(x, 380, x, 430, A2, 2.5)
    circ(s, x, 456, 26, L, A2, 2); lab(s, x, 462, 'M', A2, 'middle', 18, 'bold')
lab(s, 580, 515, 'Tap off units feed machines', A2, 'middle', 17, 'bold')
lab(s, 580, 540, 'and can be moved without rewiring', INK, 'middle', 17)
# cross section
rect(s, 30, 300, 300, 190, '#f3f4f6', GREY, 3, 8)
lab(s, 180, 330, 'Sandwich cross section', A2, 'middle', 18, 'bold')
for i, (p, c) in enumerate([('R', RED), ('Y', '#ca8a04'), ('B', BLUE), ('N', '#111827')]):
    x = 70 + i * 60
    rect(s, x, 350, 40, 90, c, '#ffffff', 3, 2)
    lab(s, x + 20, 402, p, '#ffffff', 'middle', 18, 'bold')
lab(s, 180, 470, 'Enclosure is the earth path', INK, 'middle', 17)
fig(slug, 'bus-duct-power-distribution-layout-diagram',
    'Bus duct layout diagram with transformer, feeder busway, plug in busway, tap off units and busbars',
    'Diagram by Instrumentation Blog of a busway system: feeder busway links the transformer to the switchboard, plug in busway feeds machines through MCCB tap off units.',
    'What Is a Bus Duct?', s.svg())

s = S(600, 'Flowchart of the bus duct voltage drop calculation with the 1600 A copper busway example')
s.head('Bus Duct Voltage Drop Calculation Steps', A2)
X, W = 30, 410
steps = [['1. Data: I = 1600 A, L = 50 m,', 'cos φ = 0.85, sin φ = 0.527'],
         ['2. Catalogue: R = 0.03 and', 'X = 0.02 milliohm per m'],
         ['3. R cos φ + X sin φ', '= 0.0255 + 0.0105 = 0.036'],
         ['4. Vd = 1.732 × 1600 × 50 × 0.036', 'milliohm, about 5.0 V'],
         ['5. 5.0 ÷ 415 V × 100', '= about 1.2 percent']]
for i, st in enumerate(steps):
    y = 62 + i * 86
    s.box(X, y, W, 62, st, L, A2, size=17)
    s.ar(X + W / 2, y + 62, X + W / 2, y + 84)
s.dia(235, 544, 300, 84, ['Within a few', 'percent?'], '#fff7e6', A2, 17)
s.ar(385, 544, 470, 544); lab(s, 420, 534, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(472, 514, 300, 60, ['Accept the busway rating'], '#ecfdf5', GREEN, size=17)
card(s, 472, 62, 300, ['Vd = √3 × I × L ×', '(R cos φ + X sin φ)', 'R, X per metre per phase', 'from the maker catalogue'], A2, L, 17, 34, 'Three phase drop')
s.box(472, 300, 300, 160, ['Aluminium busway has', 'higher resistance than', 'copper for the same', 'current rating'], '#ffffff', A2, size=17)
fig(slug, 'bus-duct-voltage-drop-calculation-flowchart',
    'Bus duct voltage drop calculation steps for a 1600 A busway over 50 m',
    'Diagram by Instrumentation Blog of the busway voltage drop worked example: 1600 A over 50 m with example R and X values gives about 5.0 V, 1.2 percent of 415 V.',
    'Bus Duct Voltage Drop Formula', s.svg())

s = S(560, 'Bus duct versus parallel cables comparison table with typical bus duct ratings')
s.head('Bus Duct vs Cable Comparison and Ratings', A2)
table(s, 20, 62, [(220, 'Feature'), (250, 'Bus duct'), (290, 'Parallel cables')],
      [['Space needed', 'Small', 'Large trays or trenches'], ['Installation', 'Short', 'Long for heavy runs'],
       ['Future changes', 'Easy with tap offs', 'Needs new cables'], ['Voltage drop', 'Low', 'Higher due to spacing'],
       ['Initial cost', 'Higher for short runs', 'Lower for short runs'], ['Fire load', 'Low', 'Higher insulation']], A, A2, L, 46)
tiles = [('100 to 6500 A', 'LV busway range'), ('IP54 to IP65', 'typical enclosure'), ('100 kA, 1 s', 'short circuit, up to')]
for i, (n, t) in enumerate(tiles):
    x = 20 + i * 256
    rect(s, x, 400, 240, 80, L, A2, 2, 12)
    lab(s, x + 120, 434, n, A, 'middle', 20, 'bold'); lab(s, x + 120, 464, t, INK, 'middle', 17)
s.box(20, 496, 760, 50, ['Above roughly 1000 A, busway often wins on total installed cost'], A, A2, '#ffffff', 17)
fig(slug, 'bus-duct-vs-cable-comparison-infographic',
    'Bus duct vs cable comparison of space, installation time, voltage drop, cost and fire load',
    'Diagram by Instrumentation Blog comparing bus duct with parallel cables on space, installation, future changes, voltage drop, cost and fire load, with typical busway ratings.',
    'Bus Duct vs Cable Comparison', s.svg())

# ================= 7. Temperature switch =================
slug = 'temperature-switch-vs-temperature-transmitter'
A, A2, L = '#be123c', '#881337', '#fff1f2'

s = S(560, 'Wiring of a temperature switch direct to a motor starter compared with a temperature transmitter 4 to 20 mA loop to a DCS')
s.head('Temperature Switch vs Transmitter Wiring', A2)
rect(s, 20, 56, 370, 490, L, A2, 2, 12); rect(s, 410, 56, 370, 490, '#f0f9ff', '#0c4a6e', 2, 12)
lab(s, 205, 86, 'Temperature switch', A2, 'middle', 19, 'bold')
lab(s, 595, 86, 'Temperature transmitter', '#0c4a6e', 'middle', 19, 'bold')
# switch side
rect(s, 60, 110, 30, 120, '#ffffff', GREY, 2, 6); lab(s, 105, 175, 'Bulb in', INK, 'start', 17); lab(s, 105, 198, 'thermowell', INK, 'start', 17)
s.ln(75, 110, 75, 100, GREY, 2); s.pl([(75, 100), (75, 96), (250, 96), (250, 112)], GREY, 2, False)
s.box(190, 112, 170, 70, ['Switch', 'trip 80 °C'], '#ffffff', A2, size=17)
# SPDT contact
dot(s, 120, 300, A2, 5); dot(s, 220, 275, A2, 5); dot(s, 220, 325, A2, 5)
s.ln(120, 300, 214, 280, A2, 3)
lab(s, 100, 306, 'C', A2, 'end', 17, 'bold'); lab(s, 232, 281, 'NC', A2, 'start', 17, 'bold'); lab(s, 232, 331, 'NO', A2, 'start', 17, 'bold')
s.ln(275, 182, 275, 230, A2, 2, '5 4'); lab(s, 285, 215, 'actuates', GREY, 'start', 17)
lab(s, 205, 240, 'SPDT relay contact', A2, 'middle', 17, 'bold')
s.pl([(220, 275), (300, 275), (300, 400)], A2, 2.5, False)
s.box(80, 400, 260, 60, ['Motor starter or', 'alarm panel'], '#ffffff', A2, size=17)
s.ln(120, 300, 120, 400, A2, 2.5)
lab(s, 205, 500, 'Direct wired, no DCS', A2, 'middle', 18, 'bold')
lab(s, 205, 526, 'Answers: crossed setpoint?', INK, 'middle', 17)
# transmitter side
C2 = '#0c4a6e'
rect(s, 445, 110, 30, 120, '#ffffff', GREY, 2, 6); lab(s, 490, 175, 'Pt100', INK, 'start', 17)
s.box(560, 110, 190, 70, ['Transmitter', 'linearise, HART'], '#ffffff', C2, size=17)
s.pl([(475, 140), (558, 140)], C2, 2, False)
s.ar(655, 180, 655, 258, C2, 3); lab(s, 665, 225, '4 to 20 mA', C2, 'start', 17, 'bold')
s.box(560, 260, 190, 60, ['DCS analogue', 'input card'], '#ffffff', C2, size=17)
s.ar(655, 320, 655, 368, C2, 2.5)
s.box(560, 370, 190, 60, ['PID, alarms,', 'historian'], '#ffffff', C2, size=17)
s.pl([(560, 400), (470, 400), (470, 372)], C2, 2.5)
poly(s, [(450, 330), (490, 330), (470, 365)], '#ffffff', C2); poly(s, [(450, 330), (490, 330), (470, 295)], '#ffffff', C2)
lab(s, 445, 290, 'Valve', C2, 'start', 17)
lab(s, 595, 500, 'Needs DCS input and power', C2, 'middle', 18, 'bold')
lab(s, 595, 526, 'Answers: what is it now?', INK, 'middle', 17)
fig(slug, 'temperature-switch-vs-transmitter-wiring-diagram',
    'Temperature switch SPDT contact to motor starter vs transmitter 4 to 20 mA loop',
    'Diagram by Instrumentation Blog of a temperature switch with a SPDT contact wired straight to a motor starter beside a Pt100 transmitter sending 4 to 20 mA to a DCS for PID control.',
    'temperature switch vs transmitter: the core Difference', s.svg())

s = S(600, 'Selection flowchart to choose between a temperature switch and a temperature transmitter')
s.head('Temperature Switch or Transmitter Selection Flow', A2)
cx = 220
s.dia(cx, 120, 390, 100, ['Need a continuous PV for', 'PID control or trending?'], '#fff7e6', A2, 17)
s.ar(cx, 170, cx, 210); lab(s, cx + 12, 198, 'No', RED, 'start', 17, 'bold')
s.dia(cx, 260, 390, 100, ['Accuracy below', '±0.5 °C needed?'], '#fff7e6', A2, 17)
s.ar(cx, 310, cx, 350); lab(s, cx + 12, 338, 'No', RED, 'start', 17, 'bold')
s.dia(cx, 400, 390, 100, ['SIL rated', 'safety trip?'], '#fff7e6', A2, 17)
s.ar(cx, 450, cx, 486); lab(s, cx + 12, 474, 'No', RED, 'start', 17, 'bold')
s.box(40, 488, 360, 70, ['Temperature switch, direct', 'wired to starter or alarm'], A, A2, '#ffffff', 17)
for y in (120, 260):
    s.ar(415, y, 478, y); lab(s, 446, y - 10, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(480, 85, 300, 70, ['Temperature transmitter', '4 to 20 mA to DCS'], '#ecfdf5', GREEN, size=17)
s.box(480, 225, 300, 70, ['Calibrated Pt100 transmitter', '±0.1 to ±0.3 °C'], '#ecfdf5', GREEN, size=17)
s.ar(415, 400, 478, 400); lab(s, 446, 390, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(480, 355, 300, 90, ['SIL certified electronic', 'switch, or SIL certified', 'transmitter loop'], L, A2, size=17)
s.box(440, 488, 340, 70, ['Both can share one', 'thermowell'], '#ffffff', A2, size=17)
fig(slug, 'temperature-switch-or-transmitter-selection-flowchart',
    'Selection flowchart for temperature switch or transmitter by control need, accuracy and SIL trip',
    'Diagram by Instrumentation Blog of the selection logic: continuous control or trending and high accuracy call for a transmitter, simple protection calls for a direct wired switch.',
    'instrument selector', s.svg())

s = S(560, 'Temperature switch contact with deadband compared with linear 4 to 20 mA transmitter output and key accuracy numbers')
s.head('Temperature Switch Deadband vs Transmitter Output', A2)
# switch graph
ox, oy = 70, 330
s.ln(ox, oy, 370, oy, GREY, 2.5); s.ln(ox, oy, ox, 110, GREY, 2.5)
lab(s, 220, 80, 'Switch contact state', A2, 'middle', 18, 'bold')
xt, xr = ox + 230, ox + 170
s.pl([(ox + 5, 290), (xt, 290), (xt, 150), (360, 150)], A, 3, False)
s.ar(xt - 70, 284, xt - 30, 284, A, 2); s.ar(xr + 60, 156, xr + 20, 156, BLUE, 2)
s.pl([(xt, 150), (xr, 150), (xr, 290)], BLUE, 3, False, '6 4')
lab(s, ox - 8, 296, 'Normal', INK, 'end', 17); lab(s, ox - 8, 156, 'Trip', INK, 'end', 17)
lab(s, xt, oy + 26, '80 °C', A, 'middle', 17, 'bold'); lab(s, xr, oy + 26, '75 °C', BLUE, 'middle', 17, 'bold')
lab(s, 220, oy + 52, 'Trip rising, reset falling', INK, 'middle', 17)
s.ln(xr, 125, xt, 125, INK, 1.5); lab(s, (xr + xt) / 2, 116, '5 °C deadband', INK, 'middle', 17, 'bold')
# transmitter graph
ox2 = 470
s.ln(ox2, oy, 770, oy, GREY, 2.5); s.ln(ox2, oy, ox2, 110, GREY, 2.5)
lab(s, 620, 80, 'Transmitter output', '#0c4a6e', 'middle', 18, 'bold')
s.ln(ox2, 290, 750, 150, '#0369a1', 3.5)
lab(s, ox2 - 8, 296, '4 mA', '#0c4a6e', 'end', 17, 'bold'); lab(s, ox2 - 8, 156, '20 mA', '#0c4a6e', 'end', 17, 'bold')
lab(s, 620, oy + 26, 'LRV to URV', '#0c4a6e', 'middle', 17)
lab(s, 620, oy + 52, 'Every value, continuously', INK, 'middle', 17)
tiles = [('±1 °C', 'bimetallic switch'), ('±0.1 °C', 'Pt100 with HART'), ('5 to 10 °C', 'motor deadband'), ('3.6 or 21', 'mA on burnout')]
for i, (n, t) in enumerate(tiles):
    x = 20 + i * 192
    rect(s, x, 420, 180, 110, L if i % 2 == 0 else '#f0f9ff', A2 if i % 2 == 0 else '#0c4a6e', 2, 12)
    lab(s, x + 90, 465, n, A if i % 2 == 0 else '#0369a1', 'middle', 22, 'bold'); lab(s, x + 90, 500, t, INK, 'middle', 17)
fig(slug, 'temperature-switch-deadband-vs-transmitter-output-infographic',
    'Temperature switch 5 °C deadband graph vs linear 4 to 20 mA transmitter output',
    'Diagram by Instrumentation Blog of a switch that trips at 80 °C and resets at 75 °C beside the linear 4 to 20 mA output of a transmitter, with typical accuracy figures.',
    'temperature switch explained and When to Use It', s.svg())

# ================= 8. Differential amplifier =================
slug = 'differential-amplifier-explained-basics-and-cmrr'
A, A2, L = '#6d28d9', '#4c1d95', '#f5f3ff'

def npn(s, x, y, mirror=False, c=INK):
    # base bar at x, emitter goes down, collector up; mirror flips horizontally
    sg = -1 if mirror else 1
    s.ln(x, y - 22, x, y + 22, c, 4)
    s.ln(x, y - 10, x + sg * 28, y - 34, c, 2.5); s.ln(x + sg * 28, y - 34, x + sg * 28, y - 60, c, 2.5)
    s.raw(f'<line x1="{x}" y1="{y + 10}" x2="{x + sg * 26}" y2="{y + 32}" stroke="{c}" stroke-width="2.5" marker-end="url(#ah)"/>')
    s.ln(x + sg * 28, y + 34, x + sg * 28, y + 60, c, 2.5)
    circ(s, x + sg * 12, y, 38, 'none', c, 1.5)

s = S(580, 'Differential amplifier circuit with matched transistor pair, collector resistors and tail current source')
s.head('Differential Amplifier Long Tailed Pair Circuit', A2)
s.ln(200, 80, 600, 80, A2, 3); lab(s, 400, 70, '+Vcc', A2, 'middle', 18, 'bold')
zz_v(s, 300, 80, 170, INK); zz_v(s, 500, 80, 170, INK)
lab(s, 285, 130, 'RC1', INK, 'end', 17, 'bold'); lab(s, 515, 130, 'RC2', INK, 'start', 17, 'bold')
npn(s, 272, 254); npn(s, 528, 254, True)
s.ln(300, 170, 300, 194, INK, 2.5); s.ln(500, 170, 500, 194, INK, 2.5)
dot(s, 300, 182); dot(s, 500, 182)
lab(s, 248, 300, 'Q1', A2, 'end', 18, 'bold'); lab(s, 552, 300, 'Q2', A2, 'start', 18, 'bold')
s.ln(150, 254, 272, 254, INK, 2.5); s.ln(528, 254, 650, 254, INK, 2.5)
dot(s, 150, 254, A, 6); dot(s, 650, 254, A, 6)
lab(s, 140, 260, 'V1', A, 'end', 20, 'bold'); lab(s, 660, 260, 'V2', A, 'start', 20, 'bold')
s.pl([(300, 314), (300, 340), (500, 340), (500, 314)], INK, 2.5, False)
dot(s, 400, 340)
s.ln(400, 340, 400, 372, INK, 2.5)
circ(s, 400, 400, 28, L, A2, 2.5); s.ar(400, 384, 400, 416, A2, 2.5)
s.ln(400, 428, 400, 460, INK, 2.5)
s.ln(300, 460, 500, 460, A2, 3); lab(s, 400, 486, 'Negative supply, Vee', A2, 'middle', 17, 'bold')
lab(s, 440, 406, 'Tail current', A2, 'start', 17, 'bold'); lab(s, 440, 428, 'source I', A2, 'start', 17, 'bold')
s.ln(300, 182, 360, 182, A, 2, '5 4'); s.ln(500, 182, 440, 182, A, 2, '5 4')
lab(s, 400, 188, 'Vout', A, 'middle', 18, 'bold')
s.box(20, 506, 760, 60, ['Same change on V1 and V2 keeps the current split equal, so Vout', 'follows only V1 minus V2: common mode is rejected'], L, A2, size=17)
fig(slug, 'differential-amplifier-long-tailed-pair-circuit-diagram',
    'Differential amplifier circuit diagram with matched transistor pair, collector resistors and tail current source',
    'Diagram by Instrumentation Blog of a long tailed pair: two matched transistors share a constant current source and the output is taken between the two collectors.',
    'What Is a Differential Amplifier', s.svg())

s = S(600, 'Flowchart for measuring CMRR of a differential amplifier on the bench')
s.head('Differential Amplifier CMRR Bench Measurement', A2)
X, W = 30, 420
steps = [['1. Tie both inputs together'], ['2. Apply a known AC signal Vcm', 'to that common point'],
         ['3. Measure the small residual', 'output: Acm = Vout ÷ Vcm'], ['4. Apply a normal differential', 'signal: Ad = Vout ÷ Vd'],
         ['5. CMRR = Ad ÷ Acm, in dB', '20 × log10(Ad ÷ Acm)'], ['6. Compare with the datasheet', 'typical figure']]
for i, st in enumerate(steps):
    y = 60 + i * 90
    s.box(X, y, W, 60, st, L if i < 5 else '#ffffff', A2, size=17)
    if i < 5: s.ar(X + W / 2, y + 60, X + W / 2, y + 88)
s.box(480, 60, 300, 150, ['Common mode test', 'both inputs see the same', 'signal; ideal output is 0'], '#ffffff', A2, size=17)
s.box(480, 240, 300, 150, ['Differential test', 'inputs differ; output is', 'the wanted gain'], '#ffffff', A2, size=17)
s.box(480, 420, 300, 150, ['Measured CMRR is', 'usually lower than the', 'datasheet: tolerances', 'and PCB layout'], '#fff1f2', RED, size=17)
fig(slug, 'differential-amplifier-cmrr-measurement-flowchart',
    'Differential amplifier CMRR bench measurement steps from common mode gain to decibels',
    'Diagram by Instrumentation Blog of the bench method for CMRR: tie the inputs and apply a common signal for common mode gain, then a differential signal for differential gain.',
    'Measuring CMRR on the Bench', s.svg())

s = S(540, 'CMRR formula card with an example calculation and ideal versus practical values')
s.head('Differential Amplifier CMRR Formula and Example', A2)
card(s, 25, 60, 360, ['CMRR = Ad ÷ Acm', 'CMRR dB = 20 × log10(Ad ÷ Acm)', 'Ad: differential gain', 'Acm: common mode gain'], A2, L, 17, 36, 'Common mode rejection')
card(s, 415, 60, 360, ['Ad = 1000, Acm = 0.01', 'CMRR = 1000 ÷ 0.01 = 100000', '20 × log10(100000)', '*CMRR = 100 dB'], A2, L, 17, 36, 'Example values')
rows = [('Ideal circuit', 'Infinite, Acm = 0', A), ('Good instrumentation stage', 'Often above 100 dB', GREEN), ('Mismatched discrete pair', 'Lower, noise leaks through', RED)]
for i, (a, b, c) in enumerate(rows):
    y = 300 + i * 70
    rect(s, 25, y, 750, 58, '#ffffff', c, 2, 10)
    lab(s, 45, y + 36, a, c, 'start', 18, 'bold'); lab(s, 755, y + 36, b, INK, 'end', 18)
fig(slug, 'differential-amplifier-cmrr-formula-infographic',
    'Differential amplifier CMRR formula with decibel example of 100 dB and ideal vs practical values',
    'Diagram by Instrumentation Blog of the CMRR formula as differential gain over common mode gain, an example giving 100 dB and how matching affects practical values.',
    'Understanding CMRR', s.svg())

# ================= 9. Calibrate temperature transmitter =================
slug = 'how-to-calibrate-a-temperature-transmitter'
A, A2, L = '#0f766e', '#134e4a', '#f0fdfa'

s = S(530, 'Temperature transmitter calibration setup with dry block, reference thermometer, power supply, 250 ohm resistor, multimeter and HART communicator')
s.head('Temperature Transmitter Calibration Test Setup', A2)
rect(s, 30, 160, 190, 250, '#fee2e2', RED, 2.5, 10)
lab(s, 125, 390, 'Dry block', RED, 'middle', 18, 'bold')
rect(s, 70, 120, 18, 200, '#ffffff', A2, 2, 4); rect(s, 150, 120, 18, 200, '#ffffff', GREY, 2, 4)
lab(s, 79, 108, 'RTD', A2, 'middle', 17, 'bold'); lab(s, 159, 108, 'PRT', GREY, 'middle', 17, 'bold')
s.box(30, 440, 190, 70, ['Reference', 'thermometer'], '#ffffff', GREY, size=17)
s.pl([(159, 330), (159, 340), (200, 340), (200, 425), (125, 425), (125, 440)], GREY, 2, False, '5 4')
s.pl([(79, 120), (79, 80), (290, 80), (290, 230), (310, 230)], A2, 2.5, False)
lab(s, 190, 70, '3 wire RTD input', A2, 'middle', 17)
s.box(310, 190, 160, 110, ['Temperature', 'transmitter', 'under test'], L, A2, size=17)
# loop
s.pl([(470, 215), (560, 215), (560, 150), (600, 150)], A2, 2.5, False)
s.box(600, 110, 170, 80, ['24 V DC', 'supply'], '#ffffff', A2, size=18)
s.pl([(685, 190), (685, 230)], A2, 2.5, False)
rect(s, 670, 230, 30, 70, '#fef9c3', A2, 2, 3)
lab(s, 712, 272, '250 Ω', A2, 'start', 17, 'bold')
s.pl([(685, 300), (685, 360)], A2, 2.5, False)
s.box(600, 360, 170, 80, ['Multimeter', 'mA in series'], '#ffffff', A2, size=17)
s.pl([(600, 400), (520, 400), (520, 275), (470, 275)], A2, 2.5, False)
lab(s, 482, 208, '+', A2, 'start', 18, 'bold')
# HART
s.box(535, 250, 125, 70, ['HART', 'communicator'], L, A2, size=17)
s.ln(548, 250, 548, 215, A, 2.5, '5 4'); dot(s, 548, 215, A, 5)
s.ln(535, 300, 520, 300, A, 2.5, '5 4'); dot(s, 520, 300, A, 5)
lab(s, 310, 470, 'HART communicator clips across the loop in', INK, 'start', 17)
lab(s, 310, 494, 'parallel and needs at least 250 Ω in the loop', INK, 'start', 17)
fig(slug, 'how-to-calibrate-a-temperature-transmitter-test-setup-diagram',
    'How to calibrate a temperature transmitter: dry block, multimeter, 250 ohm resistor and HART wiring',
    'Diagram by Instrumentation Blog of the calibration setup: the sensor sits in a dry block with a reference probe, a multimeter reads the loop mA and a HART communicator clips on.',
    'How to Connect the Test Equipment', s.svg())

s = S(600, 'Five point temperature transmitter calibration procedure flowchart with sensor trim and output trim')
s.head('Temperature Transmitter 5 Point Calibration Flow', A2)
X, W = 25, 350
s.box(X, 58, W, 58, ['1. Safety checks, loop in manual,', 'interlocks bypassed'], L, A2, size=17)
s.ar(200, 116, 200, 132)
s.box(X, 134, W, 58, ['2. As found at 0, 50, 100, 150', 'and 200 °C, up and down'], L, A2, size=17)
s.ar(200, 192, 200, 206)
s.dia(200, 252, 340, 88, ['All points within', 'tolerance?'], '#fff7e6', A2, 17)
s.ar(200, 296, 200, 318); lab(s, 214, 312, 'No', RED, 'start', 17, 'bold')
s.box(X, 320, W, 58, ['3. Sensor trim: lower at 0 °C,', 'upper at 200 °C'], L, A2, size=17)
s.ar(200, 378, 200, 394)
s.box(X, 396, W, 58, ['4. Verify 100 °C reads 100.0 °C', 'and 12.000 mA'], L, A2, size=17)
s.ar(200, 454, 200, 470)
s.box(X, 472, W, 58, ['5. Output trim only if the mA', 'is off with °C correct'], L, A2, size=17)
s.ar(375, 501, 425, 501)
s.box(425, 460, 355, 82, ['6. As left at all 5 points,', 'record, return loop to auto'], '#ecfdf5', GREEN, size=17)
s.ar(370, 252, 425, 252); lab(s, 398, 242, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(425, 215, 355, 74, ['Pass as found, record, no', 'adjustment needed'], '#ecfdf5', GREEN, size=17)
s.box(425, 58, 355, 134, ['Never fix a temperature', 'error with output trim: it', 'only moves the mA signal', 'and hides the real error'], '#fff1f2', RED, size=17)
s.box(425, 310, 355, 130, ['Mid point still off after', 'zero and span trim? The', 'sensor may be non linear', 'and need replacing'], '#ffffff', A2, size=17)
fig(slug, 'how-to-calibrate-a-temperature-transmitter-5-point-flowchart',
    'Temperature transmitter 5 point calibration flowchart with as found check, sensor trim and output trim',
    'Diagram by Instrumentation Blog of the five point calibration procedure for a 0 to 200 °C transmitter: as found check, sensor trim, mid point check, output trim and as left record.',
    'Step-by-Step Temperature Transmitter Calibration Procedure', s.svg())

s = S(560, 'Expected mA at the five calibration points of a 0 to 200 degree C temperature transmitter with formula and tolerance')
s.head('Temperature Transmitter Calibration Points, 0 to 200 °C', A2)
ox, oy, gw, gh = 90, 440, 330, 340
s.ln(ox, oy, ox + gw + 20, oy, GREY, 2.5); s.ln(ox, oy, ox, oy - gh - 10, GREY, 2.5)
for i, (t, m) in enumerate([(0, 4), (50, 8), (100, 12), (150, 16), (200, 20)]):
    px, py = ox + gw * t / 200, oy - gh * (m - 4) / 16
    s.ln(px, oy, px, oy + 6, GREY, 2); lab(s, px, oy + 26, str(t), INK, 'middle', 17)
    s.ln(ox - 6, py, ox, py, GREY, 2); lab(s, ox - 10, py + 6, str(m), INK, 'end', 17)
    if i: s.ln(ox + gw * (t - 50) / 200, oy - gh * (m - 8) / 16, px, py, A, 3)
for t, m in [(0, 4), (50, 8), (100, 12), (150, 16), (200, 20)]:
    circ(s, ox + gw * t / 200, oy - gh * (m - 4) / 16, 8, A, '#ffffff', 2)
lab(s, ox + gw / 2, oy + 52, 'Applied temperature, °C', INK, 'middle', 17)
lab(s, 32, 76, 'mA', INK, 'start', 17, 'bold')
card(s, 450, 62, 330, ['Expected mA = 4 +', '((T minus LRV) ÷ Span) × 16', '*At 150 °C:', '4 + (150 ÷ 200) × 16', '*= 16.000 mA'], A2, L, 17, 34, 'Expected output')
s.box(450, 300, 330, 110, ['Error % span =', '(actual minus expected mA)', '÷ 16 × 100'], '#ffffff', A2, size=17)
s.box(450, 425, 330, 110, ['4:1 rule: a ±0.5 °C', 'transmitter needs a', 'reference of ±0.125 °C'], L, A2, size=17)
fig(slug, 'how-to-calibrate-a-temperature-transmitter-test-points-infographic',
    'Temperature transmitter calibration points 0 to 200 °C giving 4, 8, 12, 16 and 20 mA',
    'Diagram by Instrumentation Blog of the five calibration points of a 0 to 200 °C transmitter with the expected mA formula, the error in percent of span and the 4 to 1 accuracy rule.',
    'As-Found and As-Left Data Record Template', s.svg())

main()
