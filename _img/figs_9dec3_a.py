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
def valve_h(s, x, y, c=INK, f='#ffffff'):
    s.raw(f'<polygon points="{x-15},{y-10} {x-15},{y+10} {x},{y}" fill="{f}" stroke="{c}" stroke-width="2"/>')
    s.raw(f'<polygon points="{x+15},{y-10} {x+15},{y+10} {x},{y}" fill="{f}" stroke="{c}" stroke-width="2"/>')
def cap_v(s, x, y, c=INK):
    s.raw(f'<rect x="{x-24}" y="{y-7}" width="48" height="14" fill="#ffffff" stroke="none"/>')
    s.ln(x - 22, y - 6, x + 22, y - 6, c, 4); s.ln(x - 22, y + 6, x + 22, y + 6, c, 4)

# ================= 1. Hot work permit =================
slug = 'hot-work-permit-explained'
A, A2, L = '#b91c1c', '#7f1d1d', '#fef2f2'

s = S(560, 'Hot work permit 35 foot clearance zone around welding with fire watch and combustibles')
s.head('Hot Work Permit 35 ft Clearance Zone and Fire Watch', A2)
cx, cy = 220, 310
circ(s, cx, cy, 150, L, A, 2.5, '10 6')
lab(s, cx, 150, '35 ft clearance zone', A2, 'middle', 18, 'bold')
for a in range(0, 360, 45):
    r1, r2 = 24, 40
    s.ln(cx + r1 * math.cos(math.radians(a)), cy + r1 * math.sin(math.radians(a)), cx + r2 * math.cos(math.radians(a)), cy + r2 * math.sin(math.radians(a)), '#f59e0b', 3)
circ(s, cx, cy, 18, A, A2, 2)
lab(s, cx + 30, cy + 40, 'Hot work', A2, 'start', 17, 'bold')
rect(s, 160, 184, 120, 40, '#fde68a', '#92400e', 2, 4); lab(s, 220, 210, 'Packaging', '#92400e', 'middle', 17, 'bold')
s.ln(cx, cy - 42, cx, 226, GREY, 2, '4 3'); lab(s, cx + 8, 262, '20 ft', INK, 'start', 17, 'bold')
rect(s, 384, 282, 100, 56, '#fde68a', '#92400e', 2, 4); lab(s, 434, 316, 'Stored', '#92400e', 'middle', 17, 'bold')
s.ln(cx + 42, cy, 382, cy, GREY, 2, '4 3'); lab(s, 300, cy - 10, '50 ft', INK, 'middle', 17, 'bold')
s.ln(cx, cy + 42, cx, cy + 150, A, 2); lab(s, cx + 8, 440, '35 ft', A, 'start', 17, 'bold')
# fire watch person
circ(s, 120, 342, 10, '#ffffff', INK, 2.5); s.ln(120, 352, 120, 382, INK, 3); s.ln(104, 364, 136, 364, INK, 3)
s.ln(120, 382, 108, 402, INK, 3); s.ln(120, 382, 132, 402, INK, 3)
rect(s, 142, 364, 14, 32, A, A2, 1.5, 4)
lab(s, 128, 426, 'Fire watch', A2, 'middle', 17, 'bold')
s.box(500, 62, 280, 90, ['Within 35 ft', 'Remove or shield all', 'combustible material'], L, A2, size=17)
s.box(500, 162, 280, 90, ['Fire watch', 'A separate person with a', 'charged extinguisher'], L, A2, size=17)
s.box(500, 262, 280, 90, ['After work stops', 'Watch at least 30 min,', 'OSHA 1910.252 baseline'], L, A2, size=17)
s.box(500, 362, 280, 90, ['Concealed spaces', 'Wall cavity or ceiling void:', '60 min extended watch'], '#ffffff', A, size=17)
s.box(25, 486, 755, 56, ['Check above, below and on both sides, horizontally and vertically'], A, A2, '#ffffff', 17)
fig(slug, 'hot-work-permit-35-ft-clearance-zone-fire-watch-diagram',
    'Hot work permit clearance zone diagram with 35 ft radius, combustibles and fire watch',
    'Diagram by Instrumentation Blog of the 35 ft hot work clearance zone with packaging at 20 ft to shield or remove, stored material at 50 ft and a separate fire watch.',
    'Hot Work Permit Clearance and Fire Watch Calculator', s.svg())

s = S(590, 'Hot work permit process flowchart from area inspection to fire watch after work')
s.head('Hot Work Permit Process Step by Step Flowchart', A2)
X, W = 30, 360
s.box(X, 60, W, 56, ['1. Inspect above, below and', 'on both sides of the area'], L, A2, size=17)
s.ar(210, 116, 210, 134)
s.box(X, 136, W, 56, ['2. Remove or shield combustibles', 'within 35 ft, seal openings'], L, A2, size=17)
s.ar(210, 192, 210, 206)
s.dia(210, 252, 300, 88, ['Confined or', 'enclosed space?'], '#fff7e6', A2, 17)
s.ar(360, 252, 448, 252); lab(s, 400, 242, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(450, 216, 330, 72, ['Test for flammable vapor', 'and low oxygen, record it'], '#ffffff', A, size=17)
s.pl([(615, 288), (615, 312), (394, 312)], A, 2)
s.ar(210, 296, 210, 314); lab(s, 222, 309, 'No', RED, 'start', 17, 'bold')
s.box(X, 316, W, 56, ['3. Issuer signs the permit for', 'one location and time window'], L, A2, size=17)
s.ar(210, 372, 210, 390)
s.box(X, 392, W, 56, ['4. Assign a separate fire watch', 'with a charged extinguisher'], L, A2, size=17)
s.ar(210, 448, 210, 466)
s.box(X, 468, W, 56, ['5. Do the hot work, stop if', 'conditions change'], L, A2, size=17)
s.ar(390, 496, 448, 496)
s.box(450, 460, 330, 72, ['6. Fire watch stays at least', '30 min after work stops'], A, A2, '#ffffff', 17)
s.box(450, 350, 330, 90, ['Job moved or past the', 'approved hours? A new', 'permit is required'], '#ffffff', A2, size=17)
lab(s, 400, 566, 'Never end the watch the moment the torch or grinder stops', A2, 'middle', 17, 'bold')
fig(slug, 'hot-work-permit-process-step-by-step-flowchart',
    'Hot work permit process flowchart with inspection, gas test, permit signing and fire watch',
    'Diagram by Instrumentation Blog of the hot work permit sequence: inspect the area, clear combustibles within 35 ft, test the atmosphere, sign the permit and keep the fire watch.',
    'The Hot Work Permit Process Step by Step', s.svg())

s = S(560, 'Hot work scenarios compared with fire watch durations in OSHA and NFPA 51B')
s.head('Hot Work Permit Scenarios and Fire Watch Times', A2)
card(s, 25, 60, 365, ['Distance to combustible 20 ft', 'Concealed spaces: No', '*Remove or shield material', '*30 min fire watch'], A2, L, 18, 32, 'Scenario one')
card(s, 410, 60, 365, ['Distance to combustible 50 ft', 'Concealed spaces: Yes', '*Clears the 35 ft zone', '*60 min extended fire watch'], A2, L, 18, 32, 'Scenario two')
table(s, 25, 262, [(190, 'Standard'), (250, 'Scope'), (310, 'Minimum fire watch')],
      [['OSHA 1910.252', 'General industry', '30 min after work'], ['OSHA 1926.352', 'Construction', '30 min after work'],
       ['NFPA 51B', 'Hot work fire safety', '30 min, often extended'], ['Marine chemist', 'Shipboard hot work', 'Set by the chemist']], A, A2, L, 48, 17)
lab(s, 400, 538, 'Distance alone does not decide the outcome', A2, 'middle', 18, 'bold')
fig(slug, 'hot-work-permit-fire-watch-scenarios-infographic',
    'Hot work fire watch time comparison: 30 min OSHA baseline and 60 min with concealed spaces',
    'Diagram by Instrumentation Blog comparing two hot work jobs at 20 ft and 50 ft and the minimum fire watch times in OSHA 1910.252, OSHA 1926.352 and NFPA 51B.',
    'Two Job Site Scenarios Compared', s.svg())

# ================= 2. Anti surge controller =================
slug = 'compressor-anti-surge-controller'
A, A2, L = '#0f766e', '#134e4a', '#f0fdfa'

s = S(560, 'Compressor anti surge control loop with transmitters, controller and recycle valve')
s.head('Compressor Anti Surge Controller Loop Diagram', A2)
s.ln(30, 300, 320, 300, INK, 5)
poly(s, [(320, 250), (440, 275), (440, 325), (320, 350)], L, A2, 3)
lab(s, 380, 306, 'K', A2, 'middle', 20, 'bold')
s.ar(440, 300, 760, 300, INK, 5)
lab(s, 30, 288, 'Suction', INK, 'start', 17, 'bold'); lab(s, 720, 284, 'Discharge', INK, 'end', 17, 'bold')
lab(s, 380, 376, 'Compressor', A2, 'middle', 17, 'bold')
s.pl([(500, 300), (500, 170), (120, 170), (120, 296)], A, 4)
valve_h(s, 310, 170, A2)
s.ln(310, 170, 310, 132, A2, 2.5)
s.raw(f'<path d="M290 132 A20 20 0 0 1 330 132 Z" fill="{L}" stroke="{A2}" stroke-width="2.5"/>')
lab(s, 210, 160, 'Recycle line', A, 'middle', 17, 'bold')
lab(s, 410, 160, 'Fail open valve', A2, 'middle', 17, 'bold')
for x, t in [(170, 'PT'), (225, 'TT'), (280, 'FT'), (560, 'PT'), (620, 'TT')]:
    s.ln(x, 300, x, 376, GREY, 2)
    circ(s, x, 400, 24, '#ffffff', A2, 2.5); lab(s, x, 406, t, A2, 'middle', 17, 'bold')
    s.ln(x, 424, x, 470, GREY, 2, '6 4')
s.ln(170, 470, 770, 470, GREY, 2, '6 4'); s.pl([(770, 470), (770, 102), (752, 102)], GREY, 2, True, '6 4')
s.box(470, 70, 280, 64, ['Anti surge controller', 'PI control plus fast trip'], A, A2, '#ffffff', 17)
s.pl([(470, 96), (360, 96), (360, 112), (332, 112)], GREY, 2, True, '6 4')
s.box(25, 490, 755, 56, ['Valve strokes fully in 0.5 to 2 s and sits close to the discharge'], L, A2, size=17)
fig(slug, 'anti-surge-controller-compressor-recycle-loop-diagram',
    'Compressor anti surge control loop diagram with PT, TT, FT and fail open recycle valve',
    'Diagram by Instrumentation Blog of an anti surge loop: suction and discharge pressure and temperature plus flow feed the controller, which opens a recycle valve back to suction.',
    'Measuring Key Variables', s.svg())

s = S(600, 'Anti surge controller logic flowchart with rapid trip line and surge control line decisions')
s.head('Anti Surge Controller Logic Flowchart', A2)
X, W = 40, 340
s.box(X, 60, W, 56, ['1. Measure suction and discharge', 'pressure, temperature and flow'], L, A2, size=17)
s.ar(210, 116, 210, 134)
s.box(X, 136, W, 56, ['2. Locate the operating point', 'on the compressor map'], L, A2, size=17)
s.ar(210, 192, 210, 206)
s.dia(210, 252, 300, 88, ['Rapid trip line', 'crossed?'], '#fff7e6', A2, 17)
s.ar(360, 252, 448, 252); lab(s, 404, 242, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(450, 216, 330, 72, ['Fast trip: open the recycle', 'valve quickly'], '#fff1f2', RED, size=17)
s.ar(210, 296, 210, 330); lab(s, 222, 318, 'No', RED, 'start', 17, 'bold')
s.dia(210, 378, 300, 88, ['Operating point', 'at the SCL?'], '#fff7e6', A2, 17)
s.ar(360, 378, 448, 378); lab(s, 404, 368, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(450, 342, 330, 72, ['PI control opens the recycle', 'valve, gas returns to suction'], '#ecfdf5', GREEN, size=17)
s.ar(210, 422, 210, 454); lab(s, 222, 444, 'No', RED, 'start', 17, 'bold')
s.box(X, 456, W, 56, ['3. Valve stays closed, normal', 'running right of the SCL'], L, A2, size=17)
s.ln(780, 252, 792, 252, GREY, 2); s.ln(780, 378, 792, 378, GREY, 2)
s.pl([(792, 378), (792, 88), (382, 88)], GREY, 2)
s.pl([(40, 484), (22, 484), (22, 88), (38, 88)], GREY, 2)
lab(s, 400, 556, 'Manual override and bumpless transfer are standard features', A2, 'middle', 17, 'bold')
fig(slug, 'anti-surge-controller-logic-flowchart',
    'Anti surge controller logic flowchart with rapid trip and PI recycle valve control',
    'Diagram by Instrumentation Blog of the anti surge logic: measure, locate the operating point, fast trip past the rapid trip line or PI control near the surge control line.',
    'How Anti Surge Controller Works: Sensing and Logic', s.svg())

s = S(560, 'Compressor map with surge limit line, rapid trip line, surge control line and operating point')
s.head('Anti Surge Controller Lines on the Compressor Map', A2)
ox, oy = 70, 470
s.ln(ox, oy, 490, oy, INK, 2.5); s.ln(ox, oy, ox, 80, INK, 2.5)
lab(s, 280, 505, 'Flow', INK, 'middle', 18, 'bold'); lab(s, ox + 8, 74, 'Pressure ratio', INK, 'start', 17, 'bold')
def sll(u, off=0): return (110 + 140 * u + off, 450 - 330 * u)
for u in (0.3, 0.6, 0.9):
    x0, y0 = sll(u)
    s.raw(f'<path d="M{x0} {y0} Q{x0 + 130} {y0 - 15} {x0 + 230} {y0 + 75}" fill="none" stroke="#9ca3af" stroke-width="2.5"/>')
for off, c, dsh in [(0, RED, None), (24, '#d97706', '8 5'), (48, GREEN, '8 5')]:
    a, b = sll(0, off), sll(1, off)
    s.ln(a[0], a[1], b[0], b[1], c, 3.5, dsh)
lab(s, 120, 230, 'Surge', RED, 'middle', 18, 'bold')
lab(s, 450, 440, 'Choke', GREY, 'middle', 17, 'bold')
circ(s, 360, 250, 9, BLUE, '#ffffff', 2)
s.ar(348, 250, 300, 250, BLUE, 2.5, '5 4')
lab(s, 350, 224, 'Operating point', BLUE, 'middle', 17, 'bold')
for i, (c, dsh, t) in enumerate([(RED, None, 'Surge limit line SLL'), ('#d97706', '8 5', 'Rapid trip line RTL'), (GREEN, '8 5', 'Surge control line SCL')]):
    y = 92 + i * 34
    s.ln(520, y, 556, y, c, 3.5, dsh); lab(s, 564, y + 6, t, INK, 'start', 17)
s.box(520, 200, 260, 78, ['SCL is typically', '10 % right of the SLL'], L, A2, size=17)
s.box(520, 290, 260, 78, ['Valve full stroke', '0.5 to 2 s, fail open'], L, A2, size=17)
s.box(520, 380, 260, 78, ['Valve sized 1.8 to 2.2 ×', 'worst case surge flow'], L, A2, size=17)
lab(s, 400, 540, 'Grey curves are compressor speed lines', GREY, 'middle', 17)
fig(slug, 'anti-surge-controller-compressor-map-control-lines-infographic',
    'Compressor map with surge limit line, rapid trip line and surge control line 10 percent right',
    'Diagram by Instrumentation Blog of a compressor map with the surge limit, rapid trip and surge control lines, plus valve stroke time and sizing numbers.',
    'Surge Margin and Control Lines', s.svg())

# ================= 3. Safety PLC =================
slug = 'safety-plc-sil-3-controller'
A, A2, L = '#4338ca', '#312e81', '#eef2ff'

s = S(540, 'Safety PLC block diagram in a safety instrumented function with dual CPUs and shutdown valve')
s.head('Safety PLC Block Diagram in a SIL 3 Loop', A2)
lab(s, 75, 150, 'Sensors', A2, 'middle', 17, 'bold')
for i, y in enumerate((170, 250)):
    s.box(30, y, 90, 44, [f'PT {i + 1}'], '#ffffff', A2, size=17)
    s.ar(120, y + 22, 183, y + 22, A2, 2)
rect(s, 170, 100, 360, 300, L, A2, 2.5, 12)
lab(s, 350, 128, 'Safety PLC, IEC 61508', A2, 'middle', 18, 'bold')
s.box(185, 160, 95, 150, ['Input', 'dual', 'channel'], '#ffffff', A2, size=17)
s.box(305, 150, 110, 64, ['CPU A', 'self tests'], '#ffffff', A, size=17)
s.box(305, 266, 110, 64, ['CPU B', 'self tests'], '#ffffff', A, size=17)
s.ln(318, 214, 318, 266, A, 3); s.ln(402, 214, 402, 266, A, 3); lab(s, 360, 246, 'Compare', A, 'middle', 17, 'bold')
s.ar(280, 182, 303, 182, A2, 2); s.ar(280, 298, 303, 298, A2, 2)
s.box(435, 160, 85, 150, ['Output', 'tested'], '#ffffff', A2, size=17)
s.ar(415, 182, 433, 182, A2, 2); s.ar(415, 298, 433, 298, A2, 2)
lab(s, 350, 384, 'Defined safe state on any fault', A2, 'middle', 17, 'bold')
s.ar(520, 235, 618, 235, RED, 2.5)
lab(s, 665, 150, 'Final element', A2, 'middle', 17, 'bold')
s.ln(665, 205, 665, 235, INK, 2.5)
s.raw(f'<path d="M645 205 A20 20 0 0 1 685 205 Z" fill="{L}" stroke="{A2}" stroke-width="2.5"/>')
valve_h(s, 665, 245, A2); s.ln(610, 245, 650, 245, INK, 4); s.ln(680, 245, 760, 245, INK, 4)
lab(s, 680, 290, 'Shutdown valve', INK, 'middle', 17)
lab(s, 680, 314, 'de energise to trip', INK, 'middle', 17)
s.pl([(530, 370), (680, 370), (680, 456)], GREY, 2, True, '6 4')
lab(s, 605, 360, 'PROFIsafe', GREY, 'middle', 17, 'bold')
s.box(560, 458, 220, 56, ['Remote safety I/O', 'black channel'], '#ffffff', A2, size=17)
s.box(170, 440, 360, 74, ['Separate BPCS', 'a control fault cannot', 'defeat protection'], '#f3f4f6', GREY, size=17)
fig(slug, 'safety-plc-block-diagram-dual-cpu-sil-3-diagram',
    'Safety PLC block diagram with dual CPUs, input and output cards and shutdown valve',
    'Diagram by Instrumentation Blog of a safety PLC between two transmitters and a shutdown valve, with compared CPU channels, PROFIsafe remote I/O and a separate BPCS.',
    'What Is a Safety PLC?', s.svg())

s = S(580, 'Safety PLC diagnostic scan flowchart: channel compare, self tests and safe state')
s.head('Safety PLC Diagnostics and Safe State Flowchart', A2)
X, W = 40, 340
s.box(X, 60, W, 56, ['1. Read inputs on both', 'redundant channels'], L, A2, size=17)
s.ar(210, 116, 210, 128)
s.dia(210, 172, 260, 84, ['Channels', 'agree?'], '#fff7e6', A2, 17)
s.ar(210, 214, 210, 232); lab(s, 222, 228, 'Yes', GREEN, 'start', 17, 'bold')
s.box(X, 234, W, 56, ['2. Self test memory, clocks', 'and outputs'], L, A2, size=17)
s.ar(210, 290, 210, 302)
s.dia(210, 346, 260, 84, ['Self tests', 'pass?'], '#fff7e6', A2, 17)
s.ar(210, 388, 210, 404); lab(s, 222, 400, 'Yes', GREEN, 'start', 17, 'bold')
s.box(X, 406, W, 56, ['3. Run locked, checksummed', 'safety logic'], L, A2, size=17)
s.ar(210, 462, 210, 476)
s.dia(210, 518, 240, 80, ['Trip', 'demand?'], '#fff7e6', A2, 17)
s.box(450, 254, 330, 120, ['Safe state', 'De energise outputs', 'and alarm the fault'], '#fff1f2', RED, size=18)
s.pl([(340, 172), (615, 172), (615, 252)], RED, 2.5); lab(s, 380, 162, 'No', RED, 'middle', 17, 'bold')
s.ar(340, 346, 448, 346, RED, 2.5); lab(s, 380, 336, 'No', RED, 'middle', 17, 'bold')
s.pl([(330, 518), (615, 518), (615, 376)], RED, 2.5); lab(s, 380, 508, 'Yes', RED, 'middle', 17, 'bold')
s.pl([(90, 518), (22, 518), (22, 88), (38, 88)], GREY, 2); lab(s, 56, 508, 'No', GREY, 'middle', 17, 'bold')
s.box(450, 62, 330, 90, ['A detected fault becomes a', 'safe action instead of a', 'hidden danger'], '#ffffff', A2, size=17)
fig(slug, 'safety-plc-diagnostics-safe-state-flowchart',
    'Safety PLC diagnostic flowchart with channel comparison, self tests and de energise to trip',
    'Diagram by Instrumentation Blog of a safety PLC scan: read both channels, compare them, run self tests and logic, and de energise outputs on a fault or trip demand.',
    '6 Essential Safety PLC Features', s.svg())

s = S(560, 'Safety PLC PFDavg example for 1oo1 and 1oo2 on a SIL band scale')
s.head('Safety PLC PFDavg 1oo1 vs 1oo2 Example', A2)
card(s, 25, 60, 340, ['PFDavg 1oo1 ≈ λDU × TI ÷ 2', 'PFDavg 1oo2 ≈ (λDU × TI)² ÷ 3', '*λDU = 0.000002 per hour', '*TI = 8760 h',
                       '1oo1 = 0.00876', '1oo2 = 0.01752² ÷ 3 = 0.000102'], A2, L, 17, 32, 'Formulas and example')
bands = [('SIL 1', '#dbeafe'), ('SIL 2', '#c7d2fe'), ('SIL 3', '#a5b4fc'), ('SIL 4', '#818cf8')]
for i, (n, c) in enumerate(bands):
    rect(s, 450, 80 + 80 * i, 100, 80, c, A2, 1.5, 0); lab(s, 500, 126 + 80 * i, n, A2, 'middle', 18, 'bold')
for i, v in enumerate(['0.1', '0.01', '0.001', '0.0001', '0.00001']):
    s.ln(440, 80 + 80 * i, 450, 80 + 80 * i, A2, 2); lab(s, 434, 86 + 80 * i, v, INK, 'end', 17)
for v, t, c in [(0.00876, '1oo1: 0.00876, SIL 2', RED), (0.000102, '1oo2: 0.000102, SIL 3', GREEN)]:
    y = 80 + (-1 - math.log10(v)) * 80
    s.ln(550, y, 575, y, c, 3); circ(s, 550, y, 6, c, c, 1); lab(s, 580, y + 6, t, c, 'start', 17, 'bold')
lab(s, 500, 424, 'PFDavg scale', GREY, 'middle', 17)
s.box(25, 444, 750, 100, ['Redundancy improves PFDavg by about 86 times', 'Common cause failures must be added with a beta factor;', 'sensors and valves usually dominate the loop'], A, A2, '#ffffff', 17)
fig(slug, 'safety-plc-pfdavg-1oo1-vs-1oo2-infographic',
    'Safety PLC PFDavg 1oo1 0.00876 in SIL 2 band and 1oo2 0.000102 in SIL 3 band',
    'Diagram by Instrumentation Blog of PFDavg formulas for 1oo1 and 1oo2 with λDU 0.000002 per hour and an 8760 h proof test, placed on a SIL band scale.',
    'PFDavg for 1oo1 and 1oo2', s.svg())

# ================= 4. Capacitors in series and parallel =================
slug = 'capacitors-in-series-and-parallel'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'

s = S(560, 'Capacitors in series and parallel circuit with 10, 22 and 47 microfarad parts on 50 V')
s.head('Capacitors in Series and Parallel Circuit Example', A2)
lab(s, 150, 90, 'Series string', A2, 'middle', 19, 'bold')
s.pl([(60, 269), (60, 130), (230, 130), (230, 460), (60, 460), (60, 321)], INK, 2.5, False)
circ(s, 60, 295, 26, '#ffffff', A2, 2.5); lab(s, 60, 301, '50 V', A2, 'middle', 17, 'bold')
for y, c, v in [(190, '10 µF', '29.99 V'), (295, '22 µF', '13.63 V'), (400, '47 µF', '6.38 V')]:
    cap_v(s, 230, y, A)
    lab(s, 262, y - 4, c, INK, 'start', 17, 'bold'); lab(s, 262, y + 20, v, A, 'start', 17, 'bold')
lab(s, 620, 90, 'Parallel bank', A2, 'middle', 19, 'bold')
s.pl([(480, 259), (480, 150), (740, 150), (740, 420), (480, 420), (480, 311)], INK, 2.5, False)
s.ln(560, 150, 560, 420, INK, 2.5); s.ln(650, 150, 650, 420, INK, 2.5)
circ(s, 480, 285, 26, '#ffffff', A2, 2.5); lab(s, 480, 291, '50 V', A2, 'middle', 17, 'bold')
for x, c in [(560, '10 µF'), (650, '22 µF'), (740, '47 µF')]:
    cap_v(s, x, 285, A)
    lab(s, x, 136, c, INK, 'middle', 17, 'bold'); lab(s, x, 448, '50 V', A, 'middle', 17, 'bold')
s.box(25, 480, 370, 64, ['Cs = 6.00 µF', 'Same charge Q = 299.9 µC'], L, A2, size=17)
s.box(420, 480, 355, 64, ['Cp = 10 + 22 + 47 = 79 µF', 'Same 50 V on every part'], L, A2, size=17)
fig(slug, 'capacitors-in-series-and-parallel-circuit-diagram',
    'Capacitors in series and parallel circuit diagram with 10, 22 and 47 µF on 50 V',
    'Diagram by Instrumentation Blog of 10, 22 and 47 µF capacitors in series sharing 29.99, 13.63 and 6.38 V, and the same parts in parallel giving 79 µF.',
    'What Are Capacitors in Series and Parallel?', s.svg())

s = S(590, 'Balancing resistor sizing flowchart for series capacitor banks with 700 V worked example')
s.head('Series Capacitor Balancing Resistor Sizing Steps', A2)
X, W = 30, 370
steps = [['1. Find bus voltage', 'Max DC link with regen rise'], ['2. Choose string count', 'Each part well below rating'],
         ['3. Estimate leakage spread', 'Datasheet value at temperature'], ['4. Size resistors', 'Keep R × ΔI ÷ 2 in the margin'],
         ['5. Check power', 'V² ÷ R per resistor, derate'], ['6. Verify in test', 'Measure cells after hours at full V']]
for i, st in enumerate(steps):
    y = 60 + 76 * i
    s.box(X, y, W, 56, st, L, A2, size=17)
    if i < 5: s.ar(215, y + 56, 215, y + 74)
card(s, 430, 60, 350, ['*Two parts, R across each', 'V = 700 V, R = 100 kΩ', 'ΔI leak = 0.1 mA', 'V1 = V ÷ 2 + R × ΔI ÷ 2', 'V1 = 350 + 5 = 355 V', 'P = 350² ÷ 100000', '*= 1.23 W per resistor'], A2, L, 17, 32, 'Worked example')
s.box(430, 344, 350, 90, ['Lower R', 'tighter sharing,', 'more power lost as heat'], '#ffffff', A2, size=17)
s.box(430, 444, 350, 72, ['Higher R', 'less loss, more imbalance'], '#ffffff', A2, size=17)
s.box(30, 530, 750, 46, ['Bleeder resistors also discharge the bank after power off'], A, A2, '#ffffff', 17)
fig(slug, 'capacitors-in-series-and-parallel-balancing-resistor-flowchart',
    'Balancing resistor sizing flowchart for capacitors in series with 700 V and 100 kΩ example',
    'Diagram by Instrumentation Blog of the six steps to size balancing resistors for a series capacitor bank, with the 700 V, 100 kΩ example giving 355 V and 1.23 W.',
    'Balancing Resistors for Series Capacitors', s.svg())

s = S(560, 'Formula card for capacitors in series and parallel, equivalent ESR and stored energy')
s.head('Capacitors in Series and Parallel Formula Card', A2)
card(s, 25, 60, 365, ['Cs = C1 × C2 ÷ (C1 + C2)', '10 µF and 47 µF at 50 V', 'Cs = 470 ÷ 57 = 8.25 µF', '*10 µF part sees about 41 V'], A2, L, 18, 32, 'Series')
card(s, 410, 60, 365, ['Cp = C1 + C2 + C3', 'Rating = lowest rated part', '*10 + 22 + 47 = 79 µF', 'Ripple shares by ESR'], A2, L, 18, 32, 'Parallel')
card(s, 25, 252, 365, ['Series: ESR values add', 'Parallel: 1 ÷ ESR values add', '50 mΩ and 80 mΩ in parallel', '*= 30.8 mΩ'], A2, L, 18, 32, 'Equivalent ESR')
card(s, 410, 252, 365, ['E = ½ × C × V²', 'Two 4700 µF in series', '= 2350 µF', '*At 700 V: about 576 J'], A2, L, 18, 32, 'Stored energy')
s.box(25, 446, 750, 90, ['n equal parts: series C ÷ n, parallel n × C, parallel ESR ÷ n', 'In series the smallest capacitor takes the largest voltage'], A, A2, '#ffffff', 17)
fig(slug, 'capacitors-in-series-and-parallel-formula-esr-energy-infographic',
    'Series and parallel capacitance formulas with ESR 30.8 mΩ and 576 J stored energy example',
    'Diagram by Instrumentation Blog of the series and parallel capacitance formulas, equivalent ESR of 50 and 80 mΩ in parallel and the 576 J energy of a 700 V bank.',
    'Equivalent ESR and Stored Energy', s.svg())

# ================= 5. Via current capacity =================
slug = 'pcb-via-current-capacity'
A, A2, L = '#b45309', '#78350f', '#fffbeb'
CU = '#d97706'

s = S(580, 'Plated via barrel cross section with hole diameter, plating thickness and barrel area formula')
s.head('Via Current Capacity: Plated Barrel Cross Section', A2)
rect(s, 60, 150, 360, 260, '#ecfccb', '#65a30d', 2, 0)
rect(s, 210, 138, 60, 284, '#ffffff', '#ffffff', 0, 0)
rect(s, 198, 138, 12, 284, CU, A2, 1.5, 0); rect(s, 270, 138, 12, 284, CU, A2, 1.5, 0)
rect(s, 60, 138, 150, 12, CU, A2, 1.5, 0); rect(s, 270, 410, 150, 12, CU, A2, 1.5, 0)
lab(s, 120, 128, 'Top trace', A2, 'middle', 17, 'bold'); lab(s, 345, 447, 'Bottom trace', A2, 'middle', 17, 'bold')
s.ar(204, 190, 204, 370, RED, 3)
lab(s, 130, 270, 'FR4 board', '#3f6212', 'middle', 17, 'bold'); lab(s, 130, 294, 'L = 1.6 mm', '#3f6212', 'middle', 17)
lab(s, 351, 252, 'Copper wall', A2, 'middle', 17, 'bold'); lab(s, 351, 276, 't = 25 µm', A2, 'middle', 17)
s.ln(212, 445, 268, 445, INK, 2); s.ln(212, 437, 212, 453, INK, 2); s.ln(268, 437, 268, 453, INK, 2)
lab(s, 200, 476, 'Hole d = 0.3 mm', INK, 'middle', 17, 'bold')
lab(s, 120, 360, 'Current in', RED, 'middle', 17, 'bold'); lab(s, 120, 384, 'the barrel wall', RED, 'middle', 17, 'bold')
lab(s, 630, 100, 'Top view of barrel', A2, 'middle', 18, 'bold')
circ(s, 630, 185, 62, CU, A2, 2); circ(s, 630, 185, 46, '#ffffff', A2, 2)
s.ln(586, 185, 674, 185, INK, 2); lab(s, 630, 177, 'd', INK, 'middle', 17, 'bold')
lab(s, 710, 140, 't', A2, 'start', 18, 'bold'); s.ln(706, 146, 680, 160, A2, 2)
card(s, 460, 270, 320, ['A = π × t × (d + t)', 'π × 0.025 × 0.325', '= 0.02553 mm²', '*= 39.56 mil²'], A2, L, 18, 32, 'Barrel area')
s.box(25, 500, 755, 60, ['IPC 6012 hole wall copper: 20 µm Class 2, 25 µm Class 3'], A, A2, '#ffffff', 18)
fig(slug, 'via-current-capacity-barrel-cross-section-diagram',
    'PCB via cross section diagram with 0.3 mm hole, 25 µm plating and barrel area formula',
    'Diagram by Instrumentation Blog of a plated through via in a 1.6 mm board where current flows in the 25 µm copper wall, with the barrel area of 39.56 square mils.',
    'Via Barrel Cross Section and Plating Thickness', s.svg())

s = S(600, 'Flowchart to calculate via current capacity and the number of vias for a power net')
s.head('Via Current Capacity Calculation Steps', A2)
rows = [(['1. Set total current and', 'allowed temperature rise'], '5 A total, ΔT = 10 °C'),
        (['2. Take hole d and plating t', 'from the fab class'], 'd = 0.3 mm, t = 25 µm'),
        (['3. Barrel area', 'A = π × t × (d + t)'], '0.02553 mm² = 39.56 mil²'),
        (['4. Current per via', 'I = 0.048 × ΔT^0.44 × A^0.725'], '0.048 × 2.754 × 14.39 = 1.90 A'),
        (['5. Via count = total ÷ per via,', 'then round up'], '5 ÷ 1.90 = 2.63, so 3 vias'),
        (['6. Spread vias across the pour,', 'check with a thermal camera'], '10 A: 10 ÷ 1.90 = 5.3, so 6')]
lab(s, 230, 70, 'Step', A2, 'middle', 18, 'bold'); lab(s, 620, 70, 'Worked example', A2, 'middle', 18, 'bold')
for i, (st, ex) in enumerate(rows):
    y = 84 + 80 * i
    s.box(30, y, 400, 58, st, L, A2, size=17)
    s.ln(430, y + 29, 458, y + 29, GREY, 2, '4 3')
    s.box(460, y + 6, 320, 46, [ex], '#ffffff', A, size=17, bold_first=False)
    if i < 5: s.ar(230, y + 58, 230, y + 80)
lab(s, 400, 580, 'Resistance per via R = ρ × L ÷ A = 1.05 mΩ, so about 2 mV drop at 1.9 A', A2, 'middle', 17, 'bold')
fig(slug, 'via-current-capacity-calculation-steps-flowchart',
    'Via current capacity calculation flowchart from barrel area to amps per via and via count',
    'Diagram by Instrumentation Blog of the via current calculation: barrel area, IPC 2221 current of 1.90 A per 0.3 mm via, then 3 vias for 5 A and 6 vias for 10 A.',
    'How Many Vias for High Current?', s.svg())

s = S(560, 'Bar chart of via current capacity at 10 degree C rise for common hole sizes')
s.head('Via Current Capacity Chart by Hole Size, 10 °C Rise', A2)
data = [('0.2 mm, 25 µm', 1.46), ('0.25 mm, 25 µm', 1.69), ('0.3 mm, 20 µm', 1.60), ('0.3 mm, 25 µm', 1.90),
        ('0.4 mm, 25 µm', 2.31), ('0.5 mm, 25 µm', 2.69), ('1.0 mm, 25 µm', 4.37)]
for i, (n, v) in enumerate(data):
    y = 72 + 52 * i
    hl = n == '0.3 mm, 25 µm'
    lab(s, 30, y + 23, n, A2 if hl else INK, 'start', 17, 'bold' if hl else 'normal')
    rect(s, 190, y, 96 * v, 34, A if hl else '#fbbf24', A2, 1.5, 4)
    lab(s, 200 + 96 * v, y + 23, f'{v:.2f} A', A2, 'start', 17, 'bold')
s.ln(190, 66, 190, 438, INK, 2)
lab(s, 190, 462, 'Amps per via, outer layer constant 0.048', GREY, 'start', 17)
s.box(30, 478, 745, 70, ['Class 3 over Class 2 plating on a 0.3 mm via: 1.60 A to 1.90 A,', 'close to 19 % more current with the same drill'], L, A2, size=17)
fig(slug, 'via-current-capacity-hole-size-chart',
    'Via current capacity chart for 0.2 to 1.0 mm holes, 1.90 A per 0.3 mm via',
    'Diagram by Instrumentation Blog of amps per via at a 10 °C rise for finished holes from 0.2 to 1.0 mm, with 20 and 25 µm plating compared on a 0.3 mm via.',
    'Via Current Capacity Table for Common Hole Sizes', s.svg())

# ================= 6. S7-1200 vs S7-1500 =================
slug = 'siemens-s7-1200-vs-s7-1500'
A, A2, L = '#0284c7', '#075985', '#f0f9ff'

s = S(560, 'Siemens S7 1200 compact CPU with 8 signal modules and S7 1500 with redundant CPUs and remote I/O')
s.head('Siemens S7 1200 vs S7 1500 System Architecture', A2)
s.box(250, 56, 300, 46, ['Both in TIA Portal on PROFINET'], A, A2, '#ffffff', 17)
rect(s, 25, 124, 360, 416, L, A2, 2, 12)
lab(s, 205, 156, 'S7 1200 compact', A2, 'middle', 19, 'bold')
s.box(45, 190, 80, 150, ['CPU'], '#ffffff', A2, size=17)
for k in range(8):
    rect(s, 133 + 30 * k, 200, 26, 130, '#e0f2fe', A2, 1.5, 3); lab(s, 146 + 30 * k, 271, str(k + 1), A2, 'middle', 17, 'bold')
lab(s, 252, 365, '8 signal modules', INK, 'middle', 17, 'bold')
for i, t in enumerate(['LAD, FBD, SCL', 'Step 7 Basic', 'No CPU redundancy', 'Standalone machines']):
    lab(s, 205, 410 + 30 * i, t, INK, 'middle', 17)
rect(s, 415, 124, 360, 416, L, A2, 2, 12)
lab(s, 595, 156, 'S7 1500 modular', A2, 'middle', 19, 'bold')
s.box(450, 180, 120, 56, ['CPU A'], '#ffffff', A2, size=17)
s.box(620, 180, 120, 56, ['CPU B'], '#ffffff', A2, size=17)
s.ln(570, 208, 620, 208, A, 3, '5 4')
lab(s, 595, 262, 'Redundant pair', A2, 'middle', 17, 'bold')
s.ln(510, 236, 510, 300, A, 2.5); s.ln(680, 236, 680, 300, A, 2.5)
s.ln(440, 300, 760, 300, A, 3); lab(s, 595, 292, 'PROFINET', A, 'middle', 17, 'bold')
for k, n in enumerate(['ET200SP', 'ET200MP', 'ET200PRO']):
    x = 432 + 112 * k
    s.ln(x + 48, 300, x + 48, 330, A, 2.5)
    s.box(x, 330, 96, 46, [n], '#ffffff', A2, size=17)
for i, t in enumerate(['LAD, FBD, SCL, STL, GRAPH', 'Step 7 Professional', 'Thousands of I/O points', 'Plant wide lines']):
    lab(s, 595, 410 + 30 * i, t, INK, 'middle', 17)
fig(slug, 's7-1200-vs-s7-1500-system-architecture-diagram',
    'Siemens S7 1200 compact CPU with 8 signal modules beside S7 1500 with ET200 remote I/O',
    'Diagram by Instrumentation Blog comparing the compact S7 1200 with eight signal modules and the modular S7 1500 with a redundant CPU pair and ET200 remote I/O on PROFINET.',
    'S7-1200 vs S7-1500: The Core Distinction', s.svg())

s = S(600, 'Flowchart for choosing between Siemens S7 1200 and S7 1500 PLC')
s.head('S7 1200 or S7 1500 PLC Selection Flowchart', A2)
qs = [['CPU redundancy', 'needed?'], ['SIL 3 or PLe with', 'safe motion?'], ['Legacy PROFIBUS', 'DP devices?'],
      ['Advanced motion,', 'camming, kinematics?'], ['Plant wide, or I/O', 'well above 100?']]
for i, q in enumerate(qs):
    cy = 105 + 92 * i
    s.dia(210, cy, 340, 80, q, '#fff7e6', A2, 17)
    s.ar(380, cy, 468, cy, GREEN, 2.5); lab(s, 424, cy - 10, 'Yes', GREEN, 'middle', 17, 'bold')
    if i < 4: s.ar(210, cy + 40, 210, cy + 52); lab(s, 222, cy + 52, 'No', RED, 'start', 17, 'bold')
s.ar(210, 513, 210, 540); lab(s, 222, 534, 'No', RED, 'start', 17, 'bold')
s.box(40, 542, 340, 46, ['S7 1200: compact, lower cost'], '#ecfdf5', GREEN, size=17)
s.box(470, 70, 310, 470, ['Choose S7 1500', 'Flagship modular CPU', 'Step 7 Professional', '', 'S7 1200 code moves', 'up with little change'], L, A2, size=18)
fig(slug, 's7-1200-vs-s7-1500-plc-selection-flowchart',
    'Siemens S7 1200 or S7 1500 selection flowchart by redundancy, safety, PROFIBUS, motion and I/O',
    'Diagram by Instrumentation Blog of five questions that point to the S7 1500: CPU redundancy, SIL 3 safety, PROFIBUS DP, advanced motion and plant wide I/O.',
    'Which One Should You Choose?', s.svg())

s = S(570, 'Siemens S7 1200 vs S7 1500 comparison chart of I/O, languages, redundancy and software')
s.head('Siemens S7 1200 vs S7 1500 Comparison Chart', A2)
table(s, 25, 56, [(190, 'Feature'), (260, 'S7 1200'), (300, 'S7 1500')],
      [['Local I/O', '8 signal modules', 'Thousands via remote I/O'], ['Languages', 'LAD, FBD, SCL', 'Adds STL and GRAPH'],
       ['Redundancy', 'Not available', 'CPU redundancy, R CPU'], ['PROFIBUS DP', 'Not native', 'On select CPUs'],
       ['Safety', 'Basic F CPU models', 'SIL 3 and PLe, safe motion'], ['Software', 'Step 7 Basic', 'Step 7 Professional'],
       ['Speed', 'Standard', 'Up to about 8x faster']], A, A2, L, 46, 17)
s.box(25, 438, 360, 110, ['Code moves up', 'S7 1200 to S7 1500', 'with little change'], '#ecfdf5', GREEN, size=17)
s.box(415, 438, 360, 110, ['Moving down is hard', 'STL, GRAPH and PROFIBUS', 'must be rewritten or dropped'], '#fff1f2', RED, size=17)
fig(slug, 's7-1200-vs-s7-1500-comparison-chart-infographic',
    'S7-1200 vs S7-1500 comparison chart of I/O, languages, redundancy, safety and software',
    'Diagram by Instrumentation Blog comparing the S7 1200 and S7 1500 on I/O, languages, redundancy, PROFIBUS, safety, software and speed, plus code migration direction.',
    'Comparison Table', s.svg())

# ================= 7. Lock up valve =================
slug = 'lock-up-valve-pneumatic-actuator'
A, A2, L = '#be123c', '#881337', '#fff1f2'

s = S(560, 'Lock up valve piping between positioner and actuator with supply sensing diaphragm and spring')
s.head('Lock Up Valve Piping on a Pneumatic Actuator', A2)
s.ar(10, 108, 38, 108, INK, 2.5); lab(s, 10, 92, 'Air', INK, 'start', 17, 'bold')
s.box(40, 80, 150, 56, ['Filter', 'regulator'], '#ffffff', A2, size=17)
s.pl([(190, 108), (380, 108), (380, 218)], BLUE, 3)
lab(s, 390, 170, 'Supply to sensing', BLUE, 'start', 17, 'bold')
lab(s, 285, 98, 'Supply air', BLUE, 'middle', 17, 'bold')
s.ar(115, 136, 115, 248, BLUE, 3)
s.box(40, 250, 150, 64, ['Positioner'], '#ffffff', A2, size=17)
s.ar(115, 362, 115, 316, GREY, 2, '6 4'); lab(s, 115, 384, '4 to 20 mA', GREY, 'middle', 17, 'bold')
s.pl([(190, 282), (240, 282), (240, 325), (288, 325)], A, 3)
rect(s, 290, 220, 180, 200, L, A2, 2.5, 10)
s.box(300, 228, 160, 52, ['Diaphragm', 'supply force'], '#ffffff', BLUE, size=17)
s.box(300, 360, 160, 52, ['Spring', 'trip setting'], '#ffffff', A2, size=17)
s.ln(290, 325, 470, 325, A, 3)
valve_h(s, 380, 325, A2, '#ffffff')
s.ar(340, 282, 340, 314, BLUE, 2.5); s.ar(420, 358, 420, 336, A2, 2.5)
lab(s, 380, 448, 'Lock up valve', A2, 'middle', 18, 'bold')
s.pl([(470, 325), (520, 325), (520, 205), (558, 205)], A, 3)
s.ln(520, 265, 537, 265, A, 2); circ(s, 552, 265, 15, '#ffffff', A2, 2); lab(s, 552, 271, 'PI', A2, 'middle', 17, 'bold')
s.box(560, 170, 180, 70, ['Actuator'], '#ffffff', A2, size=18)
s.ln(650, 240, 650, 368, INK, 3)
s.ln(580, 380, 635, 380, INK, 5); s.ln(665, 380, 750, 380, INK, 5); valve_h(s, 650, 380, A2)
lab(s, 650, 420, 'Control valve', INK, 'middle', 17, 'bold')
s.box(25, 480, 755, 64, ['Supply below the trip point: the spring closes the path', 'and actuator air is trapped, so the valve stays put'], A, A2, '#ffffff', 17)
fig(slug, 'lock-up-valve-positioner-actuator-piping-diagram',
    'Lock up valve piping diagram between positioner and actuator with supply sensing port',
    'Diagram by Instrumentation Blog of a lock up valve where supply air on the diaphragm holds the path open from positioner to actuator until the spring closes it on air loss.',
    'How a Lock Up Valve Works Inside', s.svg())

s = S(560, 'Lock up valve installation and setting flowchart with trip, reset and leak test steps')
s.head('Lock Up Valve Installation and Setting Steps', A2)
X, W = 30, 340
s.box(X, 60, W, 64, ['1. Check the design', 'Fail last approved in hazard study'], L, A2, size=17)
s.ar(200, 124, 200, 142)
s.box(X, 144, W, 64, ['2. Mount close', 'Short rigid tubing on the yoke'], L, A2, size=17)
s.ar(200, 208, 200, 226)
s.box(X, 228, W, 80, ['3. Pipe correctly', 'Positioner to inlet, outlet to', 'actuator, supply to sensing'], L, A2, size=17)
s.ar(200, 308, 200, 326)
s.box(X, 328, W, 64, ['4. Add gauges', 'Actuator or volume tank gauge'], L, A2, size=17)
s.pl([(370, 360), (395, 360), (395, 92), (428, 92)], GREY, 2)
X2 = 430
s.box(X2, 60, W, 64, ['5. Set the trip', 'Lower supply slowly to 3.8 bar'], L, A2, size=17)
s.ar(600, 124, 600, 142)
s.box(X2, 144, W, 64, ['6. Check the reset', 'Opens between 4.28 and 5.05 bar'], L, A2, size=17)
s.ar(600, 208, 600, 226)
s.box(X2, 228, W, 64, ['7. Leak test', 'Lock and watch for 10 minutes'], L, A2, size=17)
s.ar(600, 292, 600, 312)
s.dia(600, 360, 300, 92, ['Actuator pressure', 'holds steady?'], '#fff7e6', A2, 17)
s.ar(600, 406, 600, 444); lab(s, 612, 432, 'Yes', GREEN, 'start', 17, 'bold')
s.box(X2, 446, W, 64, ['Record trip and reset', 'on a tag and the data sheet'], '#ecfdf5', GREEN, size=17)
s.pl([(450, 360), (418, 360), (418, 470), (372, 470)], RED, 2.5); lab(s, 436, 350, 'No', RED, 'middle', 17, 'bold')
s.box(X, 430, W, 80, ['Soap test tubing and', 'fittings, check diaphragm', 'or piston seals'], '#fff1f2', RED, size=17)
fig(slug, 'lock-up-valve-installation-setting-steps-flowchart',
    'Lock up valve installation flowchart with trip at 3.8 bar, reset check and leak test',
    'Diagram by Instrumentation Blog of the seven steps to install and set a lock up valve, from design check and piping to a 3.8 bar trip, reset check and 10 minute leak test.',
    '7 Proven Steps to Install and Set a Lock Up Valve', s.svg())

s = S(570, 'Lock up valve trip point, reset band and trapped air hold time example')
s.head('Lock Up Valve Trip Point and Hold Time Example', A2)
def py(p): return 500 - 60 * p
rect(s, 130, py(7), 40, 420, '#f3f4f6', GREY, 2, 0)
rect(s, 130, py(7), 40, 60, '#dbeafe', BLUE, 1.5, 0)
rect(s, 130, py(5.05), 40, py(4.28) - py(5.05), '#dcfce7', GREEN, 1.5, 0)
for p in range(8):
    s.ln(120, py(p), 130, py(p), INK, 2); lab(s, 114, py(p) + 6, str(p), INK, 'end', 17)
lab(s, 60, 66, 'bar', INK, 'start', 17, 'bold')
for p, t, c in [(6.5, 'Header 6 to 7 bar', BLUE), (5.5, 'Supply 5.5 bar', BLUE), (4.66, 'Reset 4.28 to 5.05 bar', GREEN),
                (3.8, 'Trip set 3.8 bar', A), (3.0, 'Actuator needs 3.0 bar', INK)]:
    s.ln(170, py(p), 186, py(p), c, 2.5); lab(s, 192, py(p) + 6, t, c, 'start', 17, 'bold')
s.ln(130, py(3.8), 170, py(3.8), A, 4); s.ln(130, py(5.5), 170, py(5.5), BLUE, 4); s.ln(130, py(3.0), 170, py(3.0), INK, 4)
card(s, 450, 60, 330, ['t = V × ΔP ÷ (Pa × Q)', 'V = 10 L, ΔP = 0.3 bar', 'Q = 0.05 NL/min', 'Pa × Q = 0.0507', '*t = 59.2 min'], A2, L, 18, 32, 'Hold time, trapped air')
card(s, 450, 286, 330, ['Max trip = 0.72 × 5.5', '= 3.96 bar, set 3.8 bar', '*Reset 12.5 to 33 % above'], A2, L, 18, 32, 'Fisher 377 style rule')
s.box(450, 448, 330, 96, ['Trapped air leaks slowly,', 'so the valve may drift', 'after minutes or hours'], '#ffffff', A2, size=17)
fig(slug, 'lock-up-valve-trip-point-hold-time-infographic',
    'Lock up valve trip point 3.8 bar, reset band and 59.2 min hold time',
    'Diagram by Instrumentation Blog of a lock up valve pressure scale with 5.5 bar supply, 3.8 bar trip and reset band, plus the trapped air hold time of 59.2 minutes.',
    'Second Worked Example: Choosing a Trip Point', s.svg())

# ================= 8. Flow control vs needle valve =================
slug = 'flow-control-vs-needle-valve'
A, A2, L = '#4d7c0f', '#365314', '#f7fee7'
def needle(s, x, yt, c):
    rect(s, x - 30, 112, 60, 14, c, A2, 1.5, 3)
    s.ln(x, 126, x, 186, A2, 5)
    poly(s, [(x - 10, 186), (x + 10, 186), (x, 214)], '#ffffff', A2, 2)
def wall(s, x, yt):
    rect(s, x - 6, yt, 12, 14, A2, A2, 1, 0); rect(s, x - 6, yt + 30, 12, 14, A2, A2, 1, 0)

s = S(560, 'Needle valve and flow control valve cross section showing the built in bypass check valve')
s.head('Flow Control vs Needle Valve Internal Difference', A2)
for x0, t in [(25, 'Needle valve'), (415, 'Flow control valve')]:
    rect(s, x0, 60, 360, 420, '#ffffff', A2, 2, 12)
    lab(s, x0 + 180, 90, t, A2, 'middle', 20, 'bold')
rect(s, 45, 198, 320, 44, L, A, 2, 0); wall(s, 205, 198); needle(s, 205, 198, A)
lab(s, 60, 188, 'A', INK, 'middle', 18, 'bold'); lab(s, 350, 188, 'B', INK, 'middle', 18, 'bold')
s.ar(60, 280, 350, 280, A, 3); lab(s, 205, 306, 'A to B: throttled', A2, 'middle', 17, 'bold')
s.ar(350, 336, 60, 336, A, 3); lab(s, 205, 362, 'B to A: throttled', A2, 'middle', 17, 'bold')
lab(s, 205, 420, 'No bypass path,', INK, 'middle', 17); lab(s, 205, 444, 'same restriction both ways', INK, 'middle', 17)
rect(s, 435, 198, 320, 44, L, A, 2, 0); wall(s, 595, 198); needle(s, 595, 198, A)
rect(s, 445, 242, 20, 68, L, A, 2, 0); rect(s, 725, 242, 20, 68, L, A, 2, 0)
rect(s, 445, 310, 300, 40, L, A, 2, 0)
s.raw(f'<rect x="447" y="236" width="16" height="12" fill="{L}"/><rect x="727" y="236" width="16" height="12" fill="{L}"/>')
s.raw(f'<rect x="447" y="304" width="16" height="12" fill="{L}"/><rect x="727" y="304" width="16" height="12" fill="{L}"/>')
s.pl([(603, 314), (619, 330), (603, 346)], A2, 3, False)
circ(s, 595, 330, 10, '#fde68a', A2, 2)
lab(s, 450, 188, 'A', INK, 'middle', 18, 'bold'); lab(s, 740, 188, 'B', INK, 'middle', 18, 'bold')
s.ar(470, 220, 570, 220, A2, 3); s.ar(710, 330, 630, 330, GREEN, 3)
lab(s, 595, 290, 'Check valve bypass', A2, 'middle', 17, 'bold')
lab(s, 595, 384, 'A to B: throttled by the needle', A2, 'middle', 17, 'bold')
lab(s, 595, 414, 'B to A: free through the check', GREEN, 'middle', 17, 'bold')
lab(s, 595, 444, 'valve in the bypass', GREEN, 'middle', 17, 'bold')
s.box(25, 494, 750, 50, ['Same tapered stem and orifice: the check valve is the only difference'], A, A2, '#ffffff', 17)
fig(slug, 'flow-control-vs-needle-valve-internal-check-valve-diagram',
    'Flow control vs needle valve diagram showing tapered stem, orifice and bypass check valve',
    'Diagram by Instrumentation Blog of a needle valve that throttles both ways beside a flow control valve whose bypass check valve lets reverse flow pass freely.',
    'The One Difference That Actually Matters', s.svg())

s = S(560, 'Selection flowchart for needle valve or flow control valve and meter in or meter out')
s.head('Needle Valve or Flow Control Valve Selection Flow', A2)
s.dia(210, 115, 340, 96, ['Same restriction in', 'both directions?'], '#fff7e6', A2, 17)
s.ar(380, 115, 438, 115, GREEN, 2.5); lab(s, 409, 105, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(440, 80, 340, 70, ['Needle valve', 'Gauge, sample, purge lines'], L, A2, size=17)
s.ar(210, 163, 210, 190); lab(s, 222, 182, 'No', RED, 'start', 17, 'bold')
s.box(40, 192, 340, 64, ['Flow control valve', 'Speed set in one direction'], L, A2, size=17)
s.ar(210, 256, 210, 270)
s.dia(210, 322, 360, 100, ['Spring return or', 'vertical hanging load?'], '#fff7e6', A2, 17)
s.ar(390, 322, 438, 322, GREEN, 2.5); lab(s, 414, 312, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(440, 287, 340, 70, ['Meter in', 'Restrict the supply air'], '#ffffff', A2, size=17)
s.ar(210, 372, 210, 400); lab(s, 222, 392, 'No', RED, 'start', 17, 'bold')
s.box(40, 402, 340, 70, ['Meter out, the default', 'Restrict exhaust, smooth'], '#ecfdf5', GREEN, size=17)
s.ar(210, 472, 210, 494); s.ar(610, 357, 610, 494)
s.box(40, 496, 740, 48, ['Then confirm required flow, body material and pressure rating'], A, A2, '#ffffff', 17)
fig(slug, 'flow-control-vs-needle-valve-selection-flowchart',
    'Needle valve or flow control valve selection flowchart with meter in and meter out choice',
    'Diagram by Instrumentation Blog of choosing a needle valve for equal restriction or a flow control valve for one way speed control, then meter out or meter in.',
    'Selecting the Right Valve for the Job', s.svg())

def cyl(s, x0, fc_cap):
    rect(s, x0 + 30, 130, 260, 70, '#ffffff', A2, 2.5, 4)
    rect(s, x0 + 130, 132, 14, 66, A2, A2, 1, 0); s.ln(x0 + 144, 165, x0 + 340, 165, A2, 8)
    s.ar(x0 + 220, 115, x0 + 300, 115, GREY, 2); lab(s, x0 + 214, 121, 'Extend', GREY, 'end', 17, 'bold')
    for px, fc in [(x0 + 60, fc_cap), (x0 + 260, not fc_cap)]:
        s.ln(px, 200, px, 330, INK, 2.5)
        if fc:
            rect(s, px - 20, 240, 40, 40, '#fde68a', A2, 2, 4); lab(s, px, 266, 'FC', A2, 'middle', 17, 'bold')
s = S(560, 'Meter in vs meter out flow control on a double acting cylinder with supply and exhaust paths')
s.head('Flow Control Valve Meter Out vs Meter In', A2)
for x0, t in [(25, 'Meter out, the default'), (415, 'Meter in, special case')]:
    rect(s, x0, 60, 360, 440, L, A2, 2, 12); lab(s, x0 + 180, 92, t, A2, 'middle', 19, 'bold')
cyl(s, 25, False); cyl(s, 415, True)
s.ar(107, 330, 107, 210, GREEN, 3); s.ar(307, 210, 307, 330, A, 3)
lab(s, 85, 360, 'Supply in,', GREEN, 'middle', 17, 'bold'); lab(s, 85, 384, 'free', GREEN, 'middle', 17, 'bold')
lab(s, 285, 360, 'Exhaust', A, 'middle', 17, 'bold'); lab(s, 285, 384, 'throttled', A, 'middle', 17, 'bold')
lab(s, 205, 432, 'Exhaust backpressure', INK, 'middle', 17); lab(s, 205, 456, 'cushions the piston: smooth', INK, 'middle', 17)
s.ar(497, 330, 497, 210, A, 3); s.ar(697, 210, 697, 330, GREEN, 3)
lab(s, 475, 360, 'Supply', A, 'middle', 17, 'bold'); lab(s, 475, 384, 'throttled', A, 'middle', 17, 'bold')
lab(s, 675, 360, 'Exhaust,', GREEN, 'middle', 17, 'bold'); lab(s, 675, 384, 'free', GREEN, 'middle', 17, 'bold')
lab(s, 595, 424, 'Stick slip on standard', INK, 'middle', 17); lab(s, 595, 448, 'cylinders; suits spring return', INK, 'middle', 17)
lab(s, 595, 472, 'or hanging loads', INK, 'middle', 17)
lab(s, 400, 534, 'FC = flow control valve, needle plus bypass check valve', A2, 'middle', 17, 'bold')
fig(slug, 'flow-control-vs-needle-valve-meter-in-meter-out-infographic',
    'Meter out vs meter in flow control valve on a double acting cylinder',
    'Diagram by Instrumentation Blog of a flow control valve in meter out, throttling exhaust for smooth motion, and in meter in, throttling supply for spring return loads.',
    'Meter In and Meter Out, Explained', s.svg())

# ================= 9. Applications of RTD =================
slug = 'applications-of-rtd-and-thermocouples'
RG, TC, A2, L = '#15803d', '#c2410c', '#14532d', '#f0fdf4'

s = S(530, 'RTD with copper cable and thermocouple with extension cable wired to temperature transmitters')
s.head('Applications of RTD vs Thermocouple Wiring', A2)
lab(s, 30, 84, 'RTD (Pt100)', RG, 'start', 19, 'bold')
rect(s, 30, 110, 170, 40, '#e5e7eb', GREY, 2, 18)
s.pl([(60, 130), (70, 118), (80, 142), (90, 118), (100, 142), (110, 118), (120, 142), (130, 130)], RG, 2.5, False)
lab(s, 115, 176, 'Platinum element', INK, 'middle', 17)
for k, y in enumerate((122, 130, 138)):
    s.ln(200, y, 480, y + (k - 1) * 8, '#b45309', 2.5)
lab(s, 340, 106, 'Standard copper cable', '#92400e', 'middle', 17, 'bold')
s.box(480, 90, 230, 80, ['RTD transmitter', 'Supplies excitation'], '#ffffff', RG, size=17)
s.ar(710, 130, 770, 130, INK, 2.5); lab(s, 740, 164, '4 to 20', INK, 'middle', 17); lab(s, 740, 186, 'mA', INK, 'middle', 17)
lab(s, 30, 254, 'Thermocouple (Type K)', TC, 'start', 19, 'bold')
rect(s, 30, 280, 170, 40, '#e5e7eb', GREY, 2, 18)
circ(s, 52, 300, 6, TC, TC, 1)
s.pl([(52, 300), (90, 292), (200, 292)], '#facc15', 3, False); s.pl([(52, 300), (90, 308), (200, 308)], '#dc2626', 3, False)
lab(s, 115, 346, 'Measurement junction', INK, 'middle', 17)
s.ln(200, 292, 480, 292, '#facc15', 4); s.ln(200, 308, 480, 308, '#dc2626', 4)
lab(s, 340, 276, 'Extension cable, correct type', TC, 'middle', 17, 'bold')
s.box(480, 260, 230, 80, ['TC transmitter', 'Reads millivolts'], '#ffffff', TC, size=17)
s.ar(710, 300, 770, 300, INK, 2.5); lab(s, 740, 334, '4 to 20', INK, 'middle', 17); lab(s, 740, 356, 'mA', INK, 'middle', 17)
s.box(25, 400, 365, 110, ['RTD', '±0.1 to 0.3 °C, below 600 °C', 'Needs excitation current', 'Fragile under vibration'], L, RG, size=17)
s.box(410, 400, 365, 110, ['Thermocouple', '±1 to 2 °C, up to about 1700 °C', 'Self powered mV signal', 'Faster, survives vibration'], '#fff7ed', TC, size=17)
fig(slug, 'applications-of-rtd-vs-thermocouple-wiring-diagram',
    'Applications of RTD and thermocouple wiring diagram with copper cable and extension cable',
    'Diagram by Instrumentation Blog of a Pt100 RTD on standard copper cable and a thermocouple on matching extension cable, each wired to its own temperature transmitter.',
    'Applications of RTD vs Thermocouple: Key Differences at a Glance', s.svg())

s = S(560, 'Flowchart for choosing RTD or thermocouple by temperature, vibration and accuracy')
s.head('RTD or Thermocouple Selection Flowchart', A2)
qs = [['Process above', '600 °C?'], ['Vibration, thermal shock', 'or fast response?'], ['Accuracy better than', '1 °C or validated?']]
outs = [(['Thermocouple', 'K or N; S or R near 1600 °C'], '#fff7ed', TC), (['Thermocouple', 'MI sheath, Type N over K'], '#fff7ed', TC),
        (['RTD, Pt100 or Pt1000', 'Pharma, food, HVAC'], L, RG)]
for i, (q, (o, f, c)) in enumerate(zip(qs, outs)):
    cy = 110 + 122 * i
    s.dia(210, cy, 360, 96, q, '#fff7e6', A2, 17)
    s.ar(390, cy, 438, cy, GREEN, 2.5); lab(s, 414, cy - 10, 'Yes', GREEN, 'middle', 17, 'bold')
    s.box(440, cy - 36, 340, 72, o, f, c, size=17)
    s.ar(210, cy + 48, 210, cy + 72); lab(s, 222, cy + 66, 'No', RED, 'start', 17, 'bold')
s.box(40, 476, 340, 64, ['Either sensor works', 'Compare cost and wiring'], '#ffffff', A2, size=17)
s.box(440, 440, 340, 100, ['Overlap 400 to 600 °C:', 'RTD when accuracy leads,', 'thermocouple for vibration'], '#ffffff', A2, size=17)
fig(slug, 'applications-of-rtd-or-thermocouple-selection-flowchart',
    'RTD or thermocouple selection flowchart by temperature, vibration and accuracy needs',
    'Diagram by Instrumentation Blog of choosing a sensor: thermocouple above 600 °C or under vibration, RTD for accuracy better than 1 °C and validated processes.',
    'Quick Selection Guide: Which Sensor for Your Application?', s.svg())

s = S(560, 'Temperature range chart of RTD, Type K and Type S or R with industry applications')
s.head('Applications of RTD and Thermocouple Ranges Chart', A2)
def tx(t): return 180 + (t + 200) * 580 / 1900
rect(s, tx(400), 92, tx(600) - tx(400), 376, '#fef9c3', '#fef9c3', 0, 0)
lab(s, tx(500), 84, 'Overlap', '#a16207', 'middle', 17, 'bold')
rows = [('RTD Pt100', -200, 600, RG), ('Type K', -200, 1260, TC), ('Type S or R', 0, 1700, TC), ('Food lines', -20, 150, RG),
        ('Fired heaters', 400, 1100, TC), ('Superheater', 600, 900, TC), ('Steel furnace', 1200, 1600, TC), ('Cement kiln', 1400, 1500, TC)]
for i, (n, a, b, c) in enumerate(rows):
    y = 100 + 46 * i
    lab(s, 20, y + 23, n, INK, 'start', 17, 'bold' if i < 3 else 'normal')
    rect(s, tx(a), y + 4, tx(b) - tx(a), 26, c, c, 1, 4)
s.ln(180, 472, 762, 472, INK, 2)
for t, n in [(-200, 'minus 200'), (0, '0'), (400, '400'), (600, '600'), (1000, '1000'), (1400, '1400'), (1700, '1700')]:
    s.ln(tx(t), 472, tx(t), 480, INK, 2); lab(s, tx(t), 500, n, INK, 'middle', 17)
lab(s, 470, 524, 'Temperature, °C', INK, 'middle', 17, 'bold')
rect(s, 30, 532, 22, 16, RG, RG, 1, 3); lab(s, 60, 546, 'RTD', INK, 'start', 17)
rect(s, 640, 532, 22, 16, TC, TC, 1, 3); lab(s, 670, 546, 'TC', INK, 'start', 17)
fig(slug, 'applications-of-rtd-and-thermocouple-temperature-range-chart',
    'RTD and thermocouple temperature range chart with food, fired heater, steel and kiln uses',
    'Diagram by Instrumentation Blog of temperature ranges for Pt100 RTDs, Type K and Type S or R thermocouples against food, heater, boiler, steel and kiln applications.',
    'RTD vs Thermocouple: Full Application Comparison', s.svg())

# ================= 10. MSG instructions =================
slug = 'msg-instructions-in-plc-programming'
A, A2, L = '#c026d3', '#701a75', '#fdf4ff'

s = S(550, 'MSG instruction message paths from a Logix controller to controllers, drives, legacy PLCs and remote I/O')
s.head('MSG Instructions in PLC Programming: Message Paths', A2)
s.box(30, 180, 200, 140, ['Local Logix', 'controller', 'MSG in a rung'], L, A2, size=18)
s.ln(230, 250, 300, 250, INK, 3)
s.box(300, 220, 120, 60, ['Switch'], '#ffffff', A2, size=18)
tg = [(['Logix controller', 'CIP Data Table R/W'], 70), (['Drive or module', 'CIP Generic service'], 170),
      (['Legacy PLC5 or SLC', 'PLC5/SLC typed'], 270), (['Remote I/O block', 'Block transfer R/W'], 370)]
for t, y in tg:
    s.pl([(420, 250), (470, y + 35), (518, y + 35)], A, 2.5)
    s.box(520, y, 260, 70, t, '#ffffff', A2, size=17)
s.box(30, 350, 200, 110, ['Communication', 'tab sets path:', 'slot, IP, bridge'], '#ffffff', A2, size=17)
s.box(30, 484, 750, 50, ['Explicit request on demand, not a scheduled implicit exchange'], A, A2, '#ffffff', 17)
fig(slug, 'msg-instructions-in-plc-programming-message-types-diagram',
    'MSG instructions in PLC programming diagram with four message types and network paths',
    'Diagram by Instrumentation Blog of a Logix controller sending MSG instructions through a switch to a controller, a drive, a legacy PLC5 or SLC and remote I/O.',
    '4 Message Types Behind MSG Instructions in PLC Programming', s.svg())

s = S(580, 'MSG instruction trigger flowchart with one shot, DN, ER and TO status bit checks')
s.head('MSG Instruction Trigger and Status Bit Flowchart', A2)
X, W = 40, 340
s.box(X, 60, W, 56, ['1. Event fires a one shot', 'rung transition'], L, A2, size=17)
s.ar(210, 116, 210, 134)
s.box(X, 136, W, 56, ['2. EN sets, ST sets when the', 'message is accepted'], L, A2, size=17)
s.ar(210, 192, 210, 214)
s.dia(210, 256, 240, 80, ['DN', 'set?'], '#fff7e6', A2, 18)
s.ar(330, 256, 438, 256, GREEN, 2.5); lab(s, 384, 246, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(440, 220, 340, 72, ['Use the data, then allow', 'the next trigger'], '#ecfdf5', GREEN, size=17)
s.ar(210, 296, 210, 334); lab(s, 222, 322, 'No', RED, 'start', 17, 'bold')
s.dia(210, 378, 240, 84, ['ER or TO', 'set?'], '#fff7e6', A2, 18)
s.ar(330, 378, 438, 378, RED, 2.5); lab(s, 384, 368, 'Yes', RED, 'middle', 17, 'bold')
s.box(440, 333, 340, 90, ['Log error code with a', 'timestamp, reset the', 'enable bit, then retry'], '#fff1f2', RED, size=17)
s.ar(210, 420, 210, 456); lab(s, 222, 444, 'No', RED, 'start', 17, 'bold')
s.box(X, 458, W, 56, ['3. Still in flight: wait,', 'do not retrigger'], L, A2, size=17)
s.pl([(40, 486), (22, 486), (22, 256), (88, 256)], GREY, 2)
s.box(440, 448, 340, 90, ['Checking DN alone treats a', 'failed message the same', 'as one that succeeded'], '#ffffff', A2, size=17)
fig(slug, 'msg-instructions-in-plc-programming-trigger-flowchart',
    'MSG instruction trigger flowchart with one shot rung, DN check and ER or TO error handling',
    'Diagram by Instrumentation Blog of reliable MSG triggering: fire on a one shot, wait for DN or ER and TO, log errors with a timestamp and never retrigger mid flight.',
    'Triggering Habits That Avoid Duplicate Sends', s.svg())

s = S(560, 'MSG instruction status bits table, connected vs unconnected messaging and cache connections rule')
s.head('MSG Instruction Status Bits and Connections', A2)
table(s, 25, 60, [(100, 'Bit'), (360, 'What it means')],
      [['EN', 'Rung enabling it is true'], ['ST', 'Accepted for sending'], ['DN', 'Completed successfully'],
       ['ER', 'Failed, error code set'], ['TO', 'No reply in the time window']], A, A2, L, 48, 17)
s.box(505, 60, 275, 128, ['Connected', 'Dedicated resource,', 'predictable timing,', 'for frequent exchange'], L, A2, size=17)
s.box(505, 200, 275, 128, ['Unconnected', 'Shared message pool,', 'less overhead, for', 'occasional exchange'], '#ffffff', A2, size=17)
s.box(25, 360, 755, 80, ['Cache Connections: enable when a message runs more', 'often than about once every 60 s'], A, A2, '#ffffff', 18)
s.box(25, 456, 755, 80, ['Controllers commonly support about 256 cached connections;', 'forgotten one time cached messages crowd out the pool'], '#ffffff', A2, size=17)
fig(slug, 'msg-instructions-in-plc-programming-status-bits-infographic',
    'MSG instruction status bits EN, ST, DN, ER and TO with connected vs unconnected messaging',
    'Diagram by Instrumentation Blog of the MSG status bits, the difference between connected and unconnected messaging and the 60 second Cache Connections rule.',
    'Status and Error Bits That Tell the Real Story', s.svg())

main()
