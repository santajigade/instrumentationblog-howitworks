import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'
BLUE = '#2563eb'
INK = '#1a2b4a'

def dot(s, x, y, c=INK, r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def rect(s, x, y, w, h, fill='#ffffff', stroke=INK, sw=2.5, rx=0, dash=None, op=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    o = f' fill-opacity="{op}"' if op else ''
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}{o}/>')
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
        if len(h) * 0.55 * 18 > w - 8: WARN.append(f'head overflow {h!r}')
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
def dim(s, x1, y1, x2, y2, c=INK, w=2):
    s.raw(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" marker-start="url(#ah)" marker-end="url(#ah)"/>')


# ================= 1. Coriolis flow meter uncertainty =================
slug = 'coriolis-flow-meter-uncertainty'
A, A2, L = '#0e7490', '#164e63', '#ecfeff'

s = S(540, 'Coriolis flow meter uncertainty worked example: calibration and operating conditions and four specification terms')
s.head('Coriolis Flow Meter Uncertainty Worked Example', A2)
# meter drawing
s.ln(40, 220, 130, 220, A2, 10); s.ln(290, 220, 380, 220, A2, 10)
for off, col in ((0, A2), (14, A)):
    arc(s, f'M{130},{220} L{140 + off},{220} L{140 + off},{120 + off} Q{140 + off},{100 + off} {160 + off},{100 + off} L{260 - off},{100 + off} Q{280 - off},{100 + off} {280 - off},{120 + off} L{280 - off},{220} L{290},{220}', col, 4)
rect(s, 195, 72, 30, 22, A, A2, 2, 3)
lab(s, 210, 64, 'Drive coil', A2, 'middle', 17, 'bold')
circ(s, 147, 168, 8, '#ffffff', A2, 2); circ(s, 273, 168, 8, '#ffffff', A2, 2)
s.ar(45, 200, 112, 200, A2)
lab(s, 210, 262, 'Max flow 3200 lb/min', A2, 'middle', 17, 'bold')
lab(s, 210, 290, 'vibrating tubes, two pickoffs', INK, 'middle', 17)
# condition cards
s.box(420, 62, 350, 74, ['Calibration conditions', '25 °C and 30 psig'], L, A2, size=17)
s.box(420, 150, 350, 74, ['Operating conditions', '41.67 °C and 250 psig'], '#fff7ed', '#c2410c', size=17)
s.box(420, 238, 350, 52, ['Shift: 16.67 °C and 220 psi'], '#ffffff', A2, size=17, bold_first=False)
# spec cards
specs = [('Base accuracy', '0.1% of rate', ''), ('Zero stability', '0.08 lb/min', 'fixed value'),
         ('Temp effect', '0.0005% of max', 'flow per °C'), ('Pressure effect', '0.0008% of rate', 'per psi')]
for i, (a, b, c) in enumerate(specs):
    x = 30 + i * 187
    s.box(x, 320, 175, 96, [a, b, c] if c else [a, b], L if i % 2 == 0 else '#ffffff', A2, size=17)
s.box(30, 440, 740, 76, ['Temperature term at max flow', '0.0005% × 3200 lb/min × 16.67 °C = 0.267 lb/min, about 0.01% of rate'], '#ffffff', A, size=17)
fig(slug, 'coriolis-flow-meter-uncertainty-worked-example-diagram',
    'Coriolis flow meter uncertainty worked example with calibration and operating conditions and four spec terms',
    'Diagram by Instrumentation Blog of the worked example meter, 3200 lb/min maximum flow, calibrated at 25 °C and 30 psig but run at 41.67 °C and 250 psig.',
    'Worked Example: Calculating Total Uncertainty', s.svg())

s = S(600, 'Flowchart of the root sum square method for Coriolis meter total and expanded uncertainty')
s.head('Root Sum Square Uncertainty Steps for a Coriolis Meter', A2)
steps = ['List base accuracy, zero stability, temp and pressure effects',
         'Convert every term to percent of flow rate',
         'Multiply each term by its sensitivity coefficient c, usually 1',
         'Square, add, take the root: Ux = √Σ(c × Ux)²']
for i, t in enumerate(steps):
    y = 56 + i * 68
    s.box(100, y, 640, 52, [t], L if i % 2 == 0 else '#ffffff', A2, size=17, bold_first=False)
    num(s, 72, y + 26, i + 1, A)
    s.ar(420, y + 52, 420, y + 66 if i < 3 else y + 76)
s.dia(400, 376, 360, 84, ['Vendor states a', 'confidence level?'], '#fff7e6', A2, 17)
s.pl([(220, 376), (165, 376), (165, 438)], A2)
lab(s, 192, 366, 'Yes', GREEN, 'middle', 17, 'bold')
s.pl([(580, 376), (635, 376), (635, 438)], A2)
lab(s, 608, 366, 'No', RED, 'middle', 17, 'bold')
s.box(30, 440, 270, 60, ['Use the stated k', 'k = 2 for 95%, 3 for 99%'], '#ecfdf5', GREEN, size=17)
s.box(500, 440, 270, 60, ['Assume 95% confidence', 'multiply by k = 2'], '#fff7ed', '#c2410c', size=17)
s.ar(165, 500, 165, 528); s.ar(635, 500, 635, 528)
s.box(140, 530, 520, 54, ['Expanded uncertainty, % of mass flow rate'], A, A2, '#ffffff', 18)
fig(slug, 'coriolis-flow-meter-uncertainty-root-sum-square-flowchart',
    'Root sum square flowchart for total Coriolis meter uncertainty and the coverage factor step',
    'Diagram by Instrumentation Blog of the steps to combine Coriolis meter uncertainty terms by root sum square, then expand the result with k = 2 for 95 percent confidence.',
    'How to Calculate Coriolis Flow Meter Uncertainty', s.svg())

s = S(500, 'Typical Coriolis meter uncertainty by turndown ratio for liquid and gas service')
s.head('Coriolis Uncertainty by Turndown, % of Mass Flow', A2)
rows = [('Liquid 1:20', 0.3, A), ('Liquid 1:50', 0.5, A), ('Liquid 1:100', 1.0, A), ('Gas 1:10', 1.0, '#c2410c'), ('Gas 1:20', 2.0, '#c2410c')]
x0, sc = 250, 220
for i, (n, v, c) in enumerate(rows):
    y = 72 + i * 58
    lab(s, 232, y + 24, n, A2, 'end', 18, 'bold')
    rect(s, x0, y, v * sc, 36, c, c, 1, 4)
    lab(s, x0 + v * sc + 10, y + 24, f'{v:g}%', INK, 'start', 18, 'bold')
s.ln(x0, 64, x0, 366, INK, 2); s.ln(x0, 366, x0 + 2 * sc, 366, INK, 2)
for t in (0, 1, 2):
    s.ln(x0 + t * sc, 366, x0 + t * sc, 374, INK, 2); lab(s, x0 + t * sc, 394, f'{t}%', INK, 'middle', 17)
s.box(30, 412, 740, 72, ['Gas carries higher uncertainty', 'lower density means higher velocity for the same mass flow'], L, A2, size=17)
fig(slug, 'coriolis-flow-meter-uncertainty-turndown-ratio-chart',
    'Typical Coriolis meter uncertainty chart from 0.3% at 1:20 liquid to 2% at 1:20 gas',
    'Diagram by Instrumentation Blog of typical Coriolis meter uncertainty by turndown: liquid 0.3, 0.5 and 1 percent, gas 1 and 2 percent of mass flow rate.',
    'Typical Uncertainty by Turndown Ratio', s.svg())


# ================= 2. Coriolis flow meter uncertainty calculation =================
slug = 'coriolis-flow-meter-uncertainty-calculation'
A, A2, L = '#4338ca', '#312e81', '#eef2ff'

s = S(470, 'Four uncertainty sources normalized to percent of rate and combined by root sum square with coverage factor 2')
s.head('Four Sources in a Coriolis Uncertainty Calculation', A2)
src = [('Base accuracy', '0.05 to 0.25% of rate'), ('Zero stability', 'fixed flow, e.g. 0.08 lb/min'),
       ('Temperature effect', '% of max flow per °C'), ('Pressure effect', '% of rate per psi')]
for i, (a, b) in enumerate(src):
    y = 60 + i * 86
    s.box(30, y, 300, 72, [a, b], L if i % 2 == 0 else '#ffffff', A2, size=17)
    s.ar(330, y + 36, 368, y + 36, A2)
s.box(370, 60, 180, 330, ['Normalize', 'every term', 'to percent', 'of flow rate', 'using c'], '#ffffff', A, size=18)
s.ar(550, 165, 583, 165, A2)
s.box(585, 112, 190, 106, ['Root sum square', 'u = √(a²+b²+c²+d²)'], L, A2, size=17)
s.ar(680, 218, 680, 270, A2)
s.box(585, 272, 190, 118, ['Coverage', 'U = 2 × u', 'about 95%', 'confidence'], A, A2, '#ffffff', 18)
s.box(30, 410, 745, 46, ['Each source treated as independent before the root sum square'], '#fff7e6', A2, size=17, bold_first=False)
fig(slug, 'coriolis-flow-meter-uncertainty-calculation-four-sources-diagram',
    'Block diagram of the four Coriolis uncertainty sources normalized and combined by root sum square',
    'Diagram by Instrumentation Blog of base accuracy, zero stability, temperature and pressure effects converted to percent of rate, combined by root sum square, then doubled.',
    'The Four Uncertainty Sources That Go Into the Calculation', s.svg())

s = S(580, 'Flowchart that checks a Coriolis uncertainty budget for the four common calculation mistakes')
s.head('Checking a Coriolis Uncertainty Calculation', A2)
s.box(60, 52, 400, 44, ['Uncertainty budget drafted'], L, A2, size=18)
qs = ['All terms in % of rate?', 'Combined by RSS?', 'Coverage factor k = 2?', 'Installed model and size?']
fx = [('Convert % of max flow', 'to % of rate'), ('Direct sum overstates,', 'redo by RSS'),
      ('Multiply u by 2', 'for about 95%'), ('Use that sensor size', 'data sheet values')]
for i, (q, f) in enumerate(zip(qs, fx)):
    cy = 146 + i * 98
    s.ar(260, cy - 50 if i == 0 else cy - 62, 260, cy - 37)
    s.dia(260, cy, 380, 72, [q], '#fff7e6', A2, 17)
    s.ar(450, cy, 516, cy, A2)
    lab(s, 483, cy - 9, 'No', RED, 'middle', 17, 'bold')
    s.box(518, cy - 28, 260, 56, list(f), '#ffffff', RED, size=17, bold_first=False)
    lab(s, 272, cy + 54, 'Yes', GREEN, 'start', 17, 'bold')
s.ar(260, 476, 260, 510)
s.box(60, 512, 400, 54, ['Report expanded uncertainty', 'at the actual flow rate'], A, A2, '#ffffff', 17)
fig(slug, 'coriolis-flow-meter-uncertainty-calculation-mistakes-check-flowchart',
    'Coriolis flow meter uncertainty calculation check flowchart for units, RSS, coverage factor and data sheet',
    'Diagram by Instrumentation Blog of four checks against common mistakes: unit normalization, root sum square instead of direct addition, the coverage factor and the right data sheet.',
    'Common Mistakes When Calculating Combined Uncertainty', s.svg())

s = S(560, 'Zero stability error of 0.08 lb/min as percent of reading from 3200 down to 32 lb/min')
s.head('Zero Stability Error Grows at Low Flow', A2)
s.box(40, 52, 720, 50, ['Worked example: max flow 3200 lb/min, zero stability 0.08 lb/min'], L, A2, size=17, bold_first=False)
table(s, 60, 120, [(220, 'Flow, lb/min'), (200, '% of max'), (260, 'Zero term')],
      [('3200', '100%', '0.0025% of rate'), ('1600', '50%', '0.005% of rate'), ('320', '10%', '0.025% of rate'),
       ('160', '5%', '0.05% of rate'), ('32', '1%', '0.25% of rate')], A, A2, L, 50, 17)
s.box(60, 434, 680, 50, ['Zero term = 0.08 ÷ flow × 100%'], '#ffffff', A2, size=18, bold_first=False)
s.box(60, 496, 680, 50, ['At 1% flow the zero term is 2.5 times the 0.1% base accuracy'], '#fff7e6', '#b45309', size=17, bold_first=False)
fig(slug, 'coriolis-flow-meter-uncertainty-calculation-zero-stability-infographic',
    'Coriolis zero stability error table for 3200 lb/min meter from full to 1 percent flow',
    'Diagram by Instrumentation Blog of the worked example zero stability, 0.08 lb/min, rising from 0.0025 percent of rate at full flow to 0.25 percent at 1 percent flow.',
    'Worked Example: Calculating Expanded Uncertainty', s.svg())


# ================= 3. PPE detection =================
slug = 'ai-ppe-detection-computer-vision'
A, A2, L = '#c2410c', '#7c2d12', '#fff7ed'

s = S(560, 'Camera pixel density for PPE detection: 1920 px over a 20 m scene gives 96 px per metre and a 28.8 px helmet')
s.head('Camera Pixel Density for PPE Detection', A2)
poly(s, [(400, 470), (100, 170), (700, 170)], '#fff7ed', A, 2)
s.ln(100, 170, 700, 170, A2, 4)
s.ln(100, 160, 100, 180, A2, 3); s.ln(700, 160, 700, 180, A2, 3)
lab(s, 400, 150, 'Scene width W = 2 × 10 × tan 45° = 20 m', A2, 'middle', 18, 'bold')
s.ln(400, 462, 400, 176, INK, 2, '7,5')
lab(s, 412, 330, 'd = 10 m', INK, 'start', 18, 'bold')
for wx in (250, 550):
    circ(s, wx, 196, 10, '#fde68a', INK, 2)
    arc(s, f'M{wx - 13},{192} A13 13 0 0 1 {wx + 13},{192} Z', INK, 2)
    s.raw(f'<path d="M{wx - 13},{192} A13 13 0 0 1 {wx + 13},{192} Z" fill="#facc15" stroke="{INK}" stroke-width="2"/>')
    rect(s, wx - 12, 208, 24, 30, '#fb923c', INK, 2, 3)
lab(s, 250, 262, 'Worker', INK, 'middle', 17)
lab(s, 550, 262, 'Worker', INK, 'middle', 17)
arc(s, 'M357.6,427.6 A60 60 0 0 1 442.4,427.6', A2, 2.5)
rect(s, 378, 474, 44, 30, A2, A2, 2, 4); circ(s, 400, 474, 9, '#ffffff', A2, 2)
lab(s, 400, 528, 'IP camera, 1080p', A2, 'middle', 17, 'bold')
lab(s, 452, 506, 'HFOV 90°', A2, 'start', 17, 'bold')
s.box(20, 360, 210, 104, ['Camera', '1920 px across', 'HFOV 90°, d = 10 m'], L, A2, size=17)
s.box(570, 342, 210, 128, ['PPM = 1920 ÷ 20', '= 96 px per metre', 'Helmet 0.3 m', '= 28.8 px'], L, A2, size=17)
fig(slug, 'ppe-detection-camera-pixel-density-diagram',
    'PPE detection camera pixel density diagram, 1920 px over 20 m gives 96 px per metre',
    'Diagram by Instrumentation Blog of the article example: a 1920 pixel camera with 90 degree view at 10 m covers 20 m, so a 0.3 m helmet gets 28.8 pixels.',
    'Camera Pixel Density for Reliable PPE Detection', s.svg())

s = S(590, 'AI vision pipeline flowchart from camera capture to helmet and vest check, alert and log')
s.head('How AI Checks Helmets and Vests Frame by Frame', A2)
steps = ['Capture: IP cameras stream 1080p video over RTSP',
         'Decode and resize frames to the model input size',
         'Detect persons and PPE items with confidence scores',
         'Associate each helmet or vest box with a person box',
         'Apply zone rules: required gear for area and shift']
for i, t in enumerate(steps):
    y = 56 + i * 70
    s.box(120, y, 560, 52, [t], L if i % 2 == 0 else '#ffffff', A2, size=17, bold_first=False)
    num(s, 96, y + 26, i + 1, A)
    if i < 4: s.ar(400, y + 52, 400, y + 68)
s.ar(400, 388, 400, 410)
s.dia(400, 450, 320, 76, ['Required gear', 'worn?'], '#fff7e6', A2, 17)
s.pl([(240, 450), (180, 450), (180, 506)], A2)
lab(s, 210, 440, 'Yes', GREEN, 'middle', 17, 'bold')
s.pl([(560, 450), (620, 450), (620, 506)], A2)
lab(s, 590, 440, 'No', RED, 'middle', 17, 'bold')
s.box(40, 508, 280, 64, ['Log compliance', 'record for trends'], '#ecfdf5', GREEN, size=17)
s.box(480, 508, 280, 64, ['Alert supervisor', 'with snapshot and log'], '#fef2f2', RED, size=17)
fig(slug, 'ppe-detection-computer-vision-pipeline-flowchart',
    'Computer vision PPE detection flowchart from RTSP camera stream to YOLO detection, zone rules and alert',
    'Diagram by Instrumentation Blog of the six stage pipeline: capture, decode, detect, associate gear with a person, apply zone rules, then alert or log.',
    'How a Vision Model Finds Helmets and Vests', s.svg())

s = S(540, 'Edge GPU sizing for 60 PPE cameras at 25 streams per NVIDIA L4 and network bandwidth')
s.head('Sizing Edge GPUs for 60 PPE Cameras', A2)
stats = [('60 cameras', '1080p at 30 fps'), ('25 streams', 'per NVIDIA L4 GPU'), ('3 GPUs', '60 ÷ 25 = 2.4, round up')]
for i, (a, b) in enumerate(stats):
    s.box(30 + i * 250, 54, 240, 76, [a, b], L if i != 2 else A, A2, INK if i != 2 else '#ffffff', 18)
for g, n in enumerate((25, 25, 10)):
    gx = 40 + g * 250
    rect(s, gx, 150, 220, 210, '#ffffff', A2, 2.5, 10)
    lab(s, gx + 110, 178, f'GPU {g + 1}: {n} streams', A2, 'middle', 18, 'bold')
    for k in range(n):
        r, c = divmod(k, 5)
        cx, cy = gx + 38 + c * 36, 206 + r * 32
        rect(s, cx - 12, cy - 8, 24, 16, A if n == 25 else '#fdba74', A2, 1.5, 3)
        circ(s, cx, cy, 4, '#ffffff', A2, 1)
s.box(40, 380, 720, 66, ['Network: 60 streams × 2 to 5 Mbps', '= 120 to 300 Mbps on a separate camera VLAN'], L, A2, size=17)
s.box(40, 462, 720, 60, ['Check lenses first: fisheye and highly distorted lenses are not supported'], '#ffffff', RED, size=17, bold_first=False)
fig(slug, 'ppe-detection-edge-gpu-sizing-infographic',
    'Edge GPU sizing for 60 PPE cameras, three NVIDIA L4 GPUs and 120 to 300 Mbps',
    'Diagram by Instrumentation Blog of the second worked example: 60 cameras at about 25 streams per NVIDIA L4 need 3 GPUs and 120 to 300 Mbps of network.',
    'Second Worked Example: Sizing Edge GPUs', s.svg())


# ================= 4. Control valve output velocity =================
slug = 'control-valve-output-velocity'
A, A2, L = '#be123c', '#881337', '#fff1f2'

def valve(s, cx, cy, c, h=50):
    poly(s, [(cx - 30, cy - h / 2), (cx - 30, cy + h / 2), (cx, cy)], '#ffffff', c)
    poly(s, [(cx + 30, cy - h / 2), (cx + 30, cy + h / 2), (cx, cy)], '#ffffff', c)
    s.ln(cx, cy, cx, cy - 46, c, 2.5)
    arc(s, f'M{cx - 26},{cy - 46} A26 20 0 0 1 {cx + 26},{cy - 46} Z', c, 2.5)

s = S(560, 'Control valve downstream piping with and without an expander and where the peak exit velocity acts')
s.head('Valve Exit Velocity: Expander or No Expander', A2)
lab(s, 240, 98, 'Line size throughout, no expander', A2, 'start', 18, 'bold')
s.ln(40, 130, 150, 130, INK, 3); s.ln(40, 170, 150, 170, INK, 3)
s.ln(210, 130, 760, 130, INK, 3); s.ln(210, 170, 760, 170, INK, 3)
rect(s, 211, 132, 548, 36, '#fecdd3', '#fecdd3', 0)
lab(s, 480, 156, 'Peak exit velocity along the full run', A2, 'middle', 17, 'bold')
s.ar(50, 150, 120, 150, INK)
valve(s, 180, 150, A2)
lab(s, 40, 268, 'Downstream expander fitted', A2, 'start', 18, 'bold')
s.ln(40, 360, 150, 360, INK, 3); s.ln(40, 400, 150, 400, INK, 3)
s.ln(210, 360, 240, 360, INK, 3); s.ln(210, 400, 240, 400, INK, 3)
poly(s, [(240, 360), (340, 330), (340, 430), (240, 400)], '#fecdd3', INK, 0)
s.ln(240, 360, 340, 330, INK, 3); s.ln(240, 400, 340, 430, INK, 3)
s.ln(340, 330, 760, 330, INK, 3); s.ln(340, 430, 760, 430, INK, 3)
rect(s, 341, 332, 418, 96, '#dcfce7', '#dcfce7', 0)
lab(s, 550, 376, 'Velocity back inside', GREEN, 'middle', 18, 'bold')
lab(s, 550, 400, 'the fluid guideline', GREEN, 'middle', 18, 'bold')
s.ar(50, 380, 120, 380, INK)
valve(s, 180, 380, A2)
lab(s, 290, 318, 'Expander', A2, 'middle', 17, 'bold')
s.box(40, 470, 720, 74, ['Size the expander to the velocity limit for that fluid,', 'not just to match the existing line size'], L, A2, size=17, bold_first=False)
fig(slug, 'control-valve-output-velocity-downstream-expander-diagram',
    'Control valve output velocity diagram comparing line size piping with a downstream expander',
    'Diagram by Instrumentation Blog of a valve feeding line size pipe that sees peak exit velocity, against a valve with an expander that brings velocity back inside limits.',
    'Downstream Piping: Expander or No Expander', s.svg())

s = S(550, 'Flowchart to keep control valve exit velocity inside safe limits at selection and after debottlenecking')
s.head('Keeping Valve Exit Velocity Inside Safe Limits', A2)
s.box(40, 56, 360, 52, ['Calculate exit velocity at selection'], L, A2, size=17, bold_first=False)
s.ar(220, 108, 220, 126)
s.box(40, 128, 360, 58, ['Compare with the fluid guideline', 'sand, pH and pipe material'], '#ffffff', A2, size=17)
s.ar(220, 186, 220, 196)
s.dia(220, 236, 340, 76, ['Above the', 'guideline?'], '#fff7e6', A2, 17)
s.ar(390, 236, 468, 236, A2); lab(s, 429, 226, 'Yes', RED, 'middle', 17, 'bold')
s.box(470, 168, 300, 136, ['Fix before ordering', 'avoid oversizing', 'anti cavitation or low', 'noise trim, expander', 'sized to the limit'], '#fef2f2', RED, size=17)
s.pl([(620, 168), (620, 82), (402, 82)], A2, 2.5, True, '7,5')
lab(s, 630, 132, 'recheck', A2, 'start', 17, 'bold')
s.ar(220, 274, 220, 294); lab(s, 232, 290, 'No', GREEN, 'start', 17, 'bold')
s.box(40, 296, 360, 52, ['Accept and record velocity'], '#ecfdf5', GREEN, size=17, bold_first=False)
s.ar(220, 348, 220, 360)
s.dia(220, 404, 340, 84, ['Sustained flow', 'raised later?'], '#fff7e6', A2, 17)
s.ar(390, 404, 468, 404, A2); lab(s, 429, 394, 'Yes', RED, 'middle', 17, 'bold')
s.box(470, 376, 300, 56, ['Recalculate exit velocity', 'before running higher flow'], '#fef2f2', RED, size=17)
s.ar(220, 446, 220, 470); lab(s, 232, 462, 'No', GREEN, 'start', 17, 'bold')
s.box(40, 472, 360, 58, ['Trend seat leakage, noise', 'and pipe wall thickness'], L, A2, size=17)
fig(slug, 'control-valve-output-velocity-safe-limits-check-flowchart',
    'Flowchart to check control valve exit velocity against the guideline and after debottlenecking',
    'Diagram by Instrumentation Blog of the velocity check at valve selection, the trim and expander fixes, and the recheck whenever a debottlenecking project raises flow.',
    'Keeping Control Valve Output Velocity Inside Safe Limits', s.svg())

s = S(540, 'Erosion velocity guidelines for control valve outlet piping by service and the velocity squared wear rule')
s.head('Erosion Velocity Guidelines by Service', A2)
rows = [('Stainless steel, clean', 3.0, 'about 3.0 m/s'), ('Carbon steel, clean hydrocarbon', 2.5, 'about 2.5 m/s'),
        ('Sand laden crude', 1.4, 'below 1.4 m/s'), ('Acidic or low pH service', 1.0, 'about 1.0 m/s')]
x0, sc = 345, 100
for i, (n, v, t) in enumerate(rows):
    y = 70 + i * 60
    lab(s, 330, y + 25, n, A2, 'end', 17, 'bold')
    rect(s, x0, y, v * sc, 38, A if i < 2 else '#fb7185', A2, 1.5, 4)
    lab(s, x0 + v * sc + 10, y + 25, t, INK, 'start', 17)
s.ln(x0, 62, x0, 316, INK, 2)
lab(s, 400, 344, 'API RP 14E style rule of thumb, validate for each fluid', GREY, 'middle', 17)
s.box(40, 370, 340, 150, ['Wear rises with', 'velocity squared', '1.2 × velocity', '= 1.44 × wear'], L, A2, size=18)
s.box(420, 370, 340, 150, ['Twice as fast', 'is much worse', '2 × velocity', '= 4 to 8 × wear'], A, A2, '#ffffff', 18)
fig(slug, 'control-valve-output-velocity-erosion-limits-chart',
    'Erosion velocity limits chart for valve outlet piping, 3.0, 2.5, 1.4 and 1.0 m/s',
    'Diagram by Instrumentation Blog of erosion velocity guidelines by service and the velocity squared rule, where a 20 percent faster flow wears about 44 percent faster.',
    'Erosion Velocity Guidelines Worth Knowing', s.svg())


# ================= 5. Control valve outlet velocity =================
slug = 'control-valve-outlet-velocity'
A, A2, L = '#1d4ed8', '#1e3a8a', '#eff6ff'

s = S(480, 'Control valve outlet velocity profile: inlet, vena contracta at the trim and the erosion zone of 10 to 15 pipe diameters')
s.head('What Happens at the Control Valve Exit', A2)
rect(s, 360, 171, 340, 98, '#fecaca', '#fecaca', 0)
s.ln(30, 170, 770, 170, INK, 3.5); s.ln(30, 270, 770, 270, INK, 3.5)
poly(s, [(290, 170), (350, 170), (320, 208)], '#cbd5e1', INK, 2.5)
poly(s, [(290, 270), (350, 270), (320, 232)], '#cbd5e1', INK, 2.5)
s.ln(320, 170, 320, 126, A2, 3)
s.raw(f'<path d="M292,126 A28 20 0 0 1 348,126 Z" fill="{L}" stroke="{A2}" stroke-width="2.5"/>')
s.ar(50, 220, 170, 220, A2, 3)
lab(s, 110, 204, 'Flow', A2, 'middle', 17, 'bold')
for dy in (-26, 0, 26):
    s.ln(335, 220, 420, 220 + dy, A, 2, '6,4')
lab(s, 560, 212, 'Erosion zone', '#991b1b', 'middle', 18, 'bold')
lab(s, 560, 240, 'first 10 to 15 D', '#991b1b', 'middle', 18, 'bold')
lab(s, 150, 300, 'Inlet: P1 high,', INK, 'middle', 17)
lab(s, 150, 324, 'velocity low', INK, 'middle', 17)
lab(s, 320, 300, 'Vena contracta:', A2, 'middle', 17, 'bold')
lab(s, 320, 324, 'peak velocity,', A2, 'middle', 17)
lab(s, 320, 348, 'lowest pressure', A2, 'middle', 17)
lab(s, 560, 300, 'Outlet: P2 lower, jets', INK, 'middle', 17)
lab(s, 560, 324, 'strike trim and pipe wall', INK, 'middle', 17)
s.box(40, 386, 720, 74, ['v (m/s) = 354.68 × Q (m³/h) ÷ D² (mm)', 'D is the downstream pipe internal diameter, not the valve size'], L, A2, size=17)
fig(slug, 'control-valve-outlet-velocity-erosion-zone-diagram',
    'Control valve outlet velocity diagram with vena contracta and 10 to 15 D erosion zone',
    'Diagram by Instrumentation Blog of flow accelerating through the valve trim to the vena contracta, then jetting into the first 10 to 15 diameters of downstream pipe.',
    'Control Valve Outlet Velocity: What Happens at the Valve Exit', s.svg())

s = S(580, 'Flowchart to check control valve outlet velocity for liquid or gas and choose a way to reduce it')
s.head('Check and Reduce Control Valve Outlet Velocity', A2)
s.box(150, 52, 500, 52, ['Calculate v = 354.68 × Q ÷ D² with downstream ID'], L, A2, size=17, bold_first=False)
s.ar(400, 104, 400, 124)
s.dia(400, 160, 360, 70, ['Gas or steam?'], '#fff7e6', A2, 17)
s.pl([(220, 160), (180, 160), (180, 223)], A2); lab(s, 198, 150, 'No', A2, 'middle', 17, 'bold')
s.pl([(580, 160), (620, 160), (620, 223)], A2); lab(s, 602, 150, 'Yes', A2, 'middle', 17, 'bold')
s.box(30, 225, 300, 60, ['Liquid limit', '3 to 5 m/s, slurry 1.5 to 3'], '#ffffff', A2, size=17)
s.box(470, 225, 300, 60, ['Gas: Mach = v ÷ a', 'limit Mach 0.3'], '#ffffff', A2, size=17)
s.pl([(180, 285), (180, 298), (620, 298), (620, 285)], A2, 2.5, False)
s.ar(400, 298, 400, 308)
s.dia(400, 345, 340, 70, ['Above the limit?'], '#fff7e6', A2, 17)
s.ar(570, 345, 608, 345, A2); lab(s, 589, 336, 'No', GREEN, 'middle', 17, 'bold')
s.box(610, 318, 160, 54, ['Accept,', 'record v'], '#ecfdf5', GREEN, size=17)
s.ln(400, 380, 400, 406, A2, 2.5); lab(s, 412, 395, 'Yes', RED, 'start', 17, 'bold')
s.ln(210, 406, 590, 406, A2, 2.5)
s.ar(210, 406, 210, 418, A2); s.ar(590, 406, 590, 418, A2)
opts = [('Upsize downstream pipe', 'one size, about 40% lower v'), ('Expander or diffuser', 'angle below 7 degrees'),
        ('Multi stage trim', 'smaller drop per stage'), ('Larger outlet valve body', 'built in expansion')]
for i, (a, b) in enumerate(opts):
    x = 30 + (i % 2) * 380; y = 420 + (i // 2) * 76
    s.box(x, y, 360, 64, [a, b], L if i in (0, 3) else '#ffffff', A2, size=17)
fig(slug, 'control-valve-outlet-velocity-reduction-options-flowchart',
    'Outlet velocity check flowchart for liquid and Mach 0.3 gas limits with four fixes',
    'Diagram by Instrumentation Blog of the outlet velocity limit check for liquid and gas service and the four fixes: larger pipe, expander, multi stage trim or larger outlet body.',
    'How to Reduce Control Valve Outlet Velocity', s.svg())

s = S(560, 'Worked example of control valve outlet velocity for 120 m3/h in DN100 and DN80 pipe against a 5 m/s limit')
s.head('Outlet Velocity Example: DN100 vs DN80', A2)
s.box(40, 50, 720, 48, ['Clean liquid, Q = 120 m³/h, limit 5 m/s'], L, A2, size=18, bold_first=False)
for cx, r, dn, idm, eq, v, c in ((200, 66, 'DN100, ID 102.3 mm', '102.3', '354.68 × 120 ÷ 102.3²', '= 4.07 m/s, within limit', GREEN),
                                 (600, 50, 'DN80, ID 77.9 mm', '77.9', '354.68 × 120 ÷ 77.9²', '= 7.01 m/s, too fast', RED)):
    circ(s, cx, 186, r + 8, '#e5e7eb', INK, 2.5); circ(s, cx, 186, r, '#ffffff', c, 3)
    lab(s, cx, 192, f'ID {idm}', c, 'middle', 17, 'bold')
    lab(s, cx, 290, dn, A2, 'middle', 18, 'bold')
    lab(s, cx, 316, eq, INK, 'middle', 17)
    lab(s, cx, 342, v, c, 'middle', 18, 'bold')
x0, sc = 120, 80
lab(s, 528, 386, 'Limit 5 m/s', RED, 'start', 17, 'bold')
for i, (n, v, c) in enumerate((('DN100', 4.07, GREEN), ('DN80', 7.01, RED))):
    y = 400 + i * 54
    lab(s, 108, y + 25, n, A2, 'end', 17, 'bold')
    rect(s, x0, y, v * sc, 36, c, c, 1, 4)
    lab(s, x0 + v * sc - 8, y + 25, f'{v:.2f} m/s', '#ffffff', 'end', 17, 'bold')
s.ln(x0, 392, x0, 504, INK, 2); s.ln(x0, 504, 760, 504, INK, 2)
s.ln(520, 390, 520, 504, RED, 2.5, '7,5')
for t in (0, 2, 4, 6, 8):
    lab(s, x0 + t * sc, 528, f'{t}', INK, 'middle', 17)
lab(s, 760, 550, 'm/s', INK, 'end', 17)
fig(slug, 'control-valve-outlet-velocity-dn80-vs-dn100-example-infographic',
    'Outlet velocity worked example, 120 m3/h gives 4.07 m/s in DN100 and 7.01 m/s in DN80',
    'Diagram by Instrumentation Blog of the article worked example: 120 cubic metres per hour runs at 4.07 m/s in DN100 but 7.01 m/s in DN80, above 5 m/s.',
    'Calculating Control Valve Outlet Velocity', s.svg())


# ================= 6. MTBF calculation =================
slug = 'mtbf-calculation'
A, A2, L = '#15803d', '#14532d', '#f0fdf4'

s = S(560, 'MTBF, MTTR and MTTF timeline with running periods, failures and repair periods')
s.head('MTBF and MTTR on an Equipment Timeline', A2)
ups = [(40, 230), (270, 470), (510, 720)]; downs = [(230, 270), (470, 510), (720, 760)]
for i, (a, b) in enumerate(ups):
    rect(s, a, 200, b - a, 40, A, A2, 1.5, 0)
    lab(s, (a + b) / 2, 226, 'Running', '#ffffff', 'middle', 17, 'bold')
    dim(s, a + 2, 266, b - 2, 266, A2)
    lab(s, (a + b) / 2, 292, f'Uptime {i + 1}', A2, 'middle', 17, 'bold')
for i, (a, b) in enumerate(downs):
    rect(s, a, 200, b - a, 40, RED, '#991b1b', 1.5, 0)
    poly(s, [(a - 8, 178), (a + 8, 178), (a, 194)], RED, '#991b1b', 1.5)
    lab(s, a, 166, f'Failure {i + 1}', '#991b1b', 'middle', 17, 'bold')
    lab(s, (a + b) / 2, 330, 'Repair', '#991b1b', 'middle', 17)
s.ar(40, 250, 772, 250, INK, 2)
lab(s, 40, 120, 'Repairable item: run, fail, repair, return to service', INK, 'start', 17)
s.box(30, 360, 236, 76, ['MTBF', 'uptime ÷ failures'], L, A2, size=17)
s.box(282, 360, 236, 76, ['MTTR', 'repair hours ÷ repairs'], '#fef2f2', '#991b1b', size=17)
s.box(534, 360, 236, 76, ['Availability', 'MTBF ÷ (MTBF + MTTR)'], A, A2, '#ffffff', 17)
s.box(30, 456, 740, 82, ['MTTF uses the same formula for items replaced, not repaired', 'MDT adds waiting for permits, spares and restart to MTTR'], '#ffffff', A2, size=17, bold_first=False)
fig(slug, 'mtbf-calculation-mtbf-mttr-timeline-diagram',
    'MTBF vs MTTR timeline diagram showing running time, failures, repair periods and availability',
    'Diagram by Instrumentation Blog of a repairable item timeline where uptimes give MTBF, repair periods give MTTR and both together give availability.',
    'MTBF vs MTTF vs MTTR', s.svg())

s = S(560, 'Step by step MTBF calculation flowchart with the one year analyser shelter solved example')
s.head('MTBF Calculation Step by Step, Solved Example', A2)
steps = [('Define failure', 'unplanned stop needing repair'), ('Pick the period', 'one year, one analyser shelter'),
         ('Sum operating time', 'T = 8760 h'), ('Count failures', 'n = 4, repair time 12 h'),
         ('Divide', 'MTBF = 8760 ÷ 4 = 2190 h'), ('Add repair data', 'MTTR = 12 ÷ 4 = 3 h')]
for i, (a, b) in enumerate(steps):
    y = 56 + i * 80
    s.box(70, y, 340, 62, [a, b], L if i % 2 == 0 else '#ffffff', A2, size=17)
    num(s, 46, y + 31, i + 1, A)
    if i < 5: s.ar(240, y + 62, 240, y + 78)
card(s, 450, 110, 320, ['MTBF = 2190 h', 'λ = 1 ÷ 2190', '= 0.000457 per h', '= 456,621 FIT', 'MTTR = 3 h', 'A = 2190 ÷ 2193', '*= 99.863 %'], A2, L, 18, 36, 'Solved example results')
fig(slug, 'mtbf-calculation-step-by-step-flowchart',
    'MTBF calculation flowchart, 8760 operating hours and 4 failures give 2190 h and 99.863% availability',
    'Diagram by Instrumentation Blog of the six MTBF steps on one year of records: 8760 h and 4 failures give 2190 h, failure rate 0.000457 per hour, MTTR 3 h.',
    'How to Do an MTBF Calculation Step by Step', s.svg())

s = S(520, 'FIT to MTBF conversion and reliability curve with 36.8 percent of units still working at t equal to MTBF')
s.head('FIT to MTBF and the 36.8% Reliability Point', A2)
cards = [('500 FIT', '500 failures per 10⁹ h'), ('MTBF = 10⁹ ÷ 500', '= 2,000,000 h'), ('2,000,000 ÷ 8760', '= about 228 years')]
for i, (a, b) in enumerate(cards):
    y = 60 + i * 90
    s.box(30, y, 360, 64, [a, b], L if i % 2 == 0 else '#ffffff', A2, size=17)
    s.ar(210, y + 64, 210, y + 88)
s.box(30, 330, 360, 76, ['Fleet rate, not unit life', 'one failure per 2 million', 'unit hours'], A, A2, '#ffffff', 17)
x0, x1, yt, yb = 460, 760, 90, 390
lab(s, 610, 72, 'R(t) = e raised to (minus t ÷ MTBF)', A2, 'middle', 17, 'bold')
pts = [(x0 + k * 3, yb - math.exp(-k * 3 / 100) * 300) for k in range(101)]
s.pl([(round(a, 1), round(b, 1)) for a, b in pts], A, 3.5, False)
s.ln(x0, yt, x0, yb, INK, 2); s.ln(x0, yb, x1, yb, INK, 2)
yp = yb - math.exp(-1) * 300
s.ln(560, yb, 560, yp, RED, 2, '6,4'); s.ln(x0, yp, 560, yp, RED, 2, '6,4')
dot(s, 560, yp, RED, 6)
lab(s, 572, yp - 12, '36.8% still working', RED, 'start', 17, 'bold')
lab(s, 452, yt + 6, '100%', INK, 'end', 17); lab(s, 452, round(yp + 6, 1), '36.8%', RED, 'end', 17)
lab(s, 452, yb + 6, '0', INK, 'end', 17)
for k, t in ((1, 'MTBF'), (2, '2 MTBF'), (3, '3 MTBF')):
    lab(s, x0 + k * 100, yb + 24, t, INK, 'middle', 17)
s.box(30, 432, 740, 72, ['At t = MTBF, R = e raised to minus 1 = 36.8%', 'so 63.2% of units have already failed'], L, A2, size=17)
fig(slug, 'mtbf-calculation-fit-conversion-reliability-chart',
    'FIT to MTBF conversion, 500 FIT equals 2,000,000 h, and reliability curve at 36.8%',
    'Diagram by Instrumentation Blog of 500 FIT converted to an MTBF of 2,000,000 hours and the reliability curve showing only 36.8 percent of units working at t = MTBF.',
    'Failure Rate, FIT and MTBF Conversion', s.svg())


# ================= 7. Importance of analytical measurements =================
slug = 'importance-of-analytical-measurements'
A, A2, L = '#7e22ce', '#581c87', '#faf5ff'

s = S(480, 'pH, dissolved oxygen and conductivity analysers on a process line sending 4 to 20 mA to the DCS')
s.head('pH, DO and Conductivity Analysers in Process Control', A2)
s.box(230, 50, 340, 46, ['DCS or PLC: control and records'], A, A2, '#ffffff', 17)
rect(s, 40, 270, 720, 60, '#e0f2fe', INK, 0)
s.ln(40, 270, 760, 270, INK, 3); s.ln(40, 330, 760, 330, INK, 3)
lab(s, 275, 306, 'Process stream', '#075985', 'middle', 17, 'bold')
s.ar(680, 300, 750, 300, '#075985', 2.5)
ins = [(150, 'pH analyser', 'acid or alkaline'), (400, 'DO analyser', 'oxygen in water'), (650, 'Conductivity', 'ions and purity')]
for x, a, b in ins:
    s.box(x - 100, 140, 200, 70, [a, b], L, A2, size=17)
    rect(s, x - 7, 210, 14, 92, '#d1d5db', INK, 2, 4)
    circ(s, x, 306, 10, '#bfdbfe' if x == 150 else '#d1d5db', INK, 2)
s.pl([(150, 140), (150, 73), (228, 73)], A2, 2.5)
s.ar(400, 140, 400, 98, A2)
s.pl([(650, 140), (650, 73), (572, 73)], A2, 2.5)
lab(s, 412, 126, '4 to 20 mA', A2, 'start', 17, 'bold')
outs = [('pH uses', 'dosing, fermentation'), ('DO uses', 'aeration, fish farms'), ('Conductivity uses', 'purity and salinity')]
for i, (a, b) in enumerate(outs):
    s.box(35 + i * 250, 366, 230, 80, [a, b], '#ffffff', A, size=17)
fig(slug, 'importance-of-analytical-measurements-ph-do-conductivity-diagram',
    'Importance of analytical measurements diagram with pH, DO and conductivity analysers feeding the DCS',
    'Diagram by Instrumentation Blog of pH, dissolved oxygen and conductivity analysers on a process stream sending 4 to 20 mA signals to the DCS or PLC.',
    'Importance of Analytical Measurements and their applications', s.svg())

s = S(570, 'Flowchart for choosing an analytical instrument from parameter and accuracy to cost and support')
s.head('How to Choose an Analytical Instrument', A2)
steps = [['Define the parameter: pH, DO or conductivity'], ['Accuracy, precision and detection limit'],
         ['Choose the technique', 'electrochemical, spectroscopy, chromatography'], ['Sample: size, viscosity, temperature']]
ys = [56, 122, 188, 264]; hs = [50, 50, 60, 50]
for i, (t, y, h) in enumerate(zip(steps, ys, hs)):
    s.box(110, y, 500, h, t, L if i % 2 == 0 else '#ffffff', A2, size=17, bold_first=len(t) > 1)
    num(s, 84, y + h / 2, i + 1, A)
    s.ar(360, y + h, 360, (ys[i + 1] if i < 3 else 326) - 2)
s.dia(360, 366, 340, 80, ['Meets regulatory', 'standards?'], '#fff7e6', A2, 17)
s.pl([(530, 366), (700, 366), (700, 218), (612, 218)], A2)
lab(s, 615, 356, 'No: pick another', RED, 'middle', 17, 'bold')
s.ar(360, 406, 360, 428); lab(s, 372, 424, 'Yes', GREEN, 'start', 17, 'bold')
s.box(110, 430, 500, 50, ['Compare cost, support, spares and ease of use'], '#ffffff', A2, size=17, bold_first=False)
num(s, 84, 455, 5, A)
s.ar(360, 480, 360, 498)
s.box(110, 500, 500, 54, ['Select and plan calibration and maintenance'], A, A2, '#ffffff', 17, bold_first=False)
num(s, 84, 527, 6, A)
fig(slug, 'importance-of-analytical-measurements-instrument-selection-flowchart',
    'Analytical instrument selection flowchart from accuracy and technique to compliance, cost and support',
    'Diagram by Instrumentation Blog of the selection factors from the article: accuracy, detection limit, technique, sample compatibility, regulatory compliance, cost and manufacturer support.',
    'What to consider while choosing analytical instruments', s.svg())

s = S(490, 'Applications matrix of pH, dissolved oxygen and conductivity measurement by industry')
s.head('Where pH, DO and Conductivity Are Measured', A2)
rows = [('Water and wastewater', (1, 1, 1)), ('Chemical and pharma', (1, 0, 1)), ('Food and beverage', (1, 0, 0)),
        ('Environmental monitoring', (1, 1, 1)), ('Aquaculture, fish farming', (0, 1, 0)), ('Biotech fermentation', (0, 1, 0)),
        ('Power and semiconductor', (0, 0, 1)), ('Agriculture, soil salinity', (0, 0, 1))]
y0, rh = 56, 46
table(s, 40, y0, [(330, 'Application'), (130, 'pH'), (130, 'DO'), (130, 'Conductivity')],
      [(n, '', '', '') for n, _ in rows], A, A2, L, rh, 17)
for i, (_, m) in enumerate(rows):
    cy = y0 + rh * (i + 1) + rh / 2
    for j, on in enumerate(m):
        if on: circ(s, 435 + j * 130, cy, 11, A, A2, 2)
fig(slug, 'importance-of-analytical-measurements-applications-matrix-infographic',
    'pH, DO and conductivity measurement applications matrix for water, pharma, food, aquaculture and agriculture',
    'Diagram by Instrumentation Blog of the applications named in the article for pH, dissolved oxygen and conductivity, from water treatment and pharma to fish farms and soil salinity.',
    'What are analytical instruments applications?', s.svg())


# ================= 8. Capacitance type level transmitter =================
slug = 'capacitance-type-level-transmitter-calibration'
A, A2, L = '#0369a1', '#0c4a6e', '#f0f9ff'

s = S(530, 'Capacitance type level transmitter probe in a tank with LRV 10 in and URV 35 in from the probe bottom')
s.head('Capacitance Level Probe, LRV and URV', A2)
rect(s, 202, 300, 276, 198, '#bae6fd', '#bae6fd', 0)
s.pl([(200, 110), (200, 500), (480, 500), (480, 110)], INK, 4, False)
s.ln(200, 110, 300, 110, INK, 4); s.ln(380, 110, 480, 110, INK, 4)
rect(s, 300, 60, 80, 44, A, A2, 2, 6)
lab(s, 392, 88, 'AC bridge, 4 to 20 mA', A2, 'start', 17, 'bold')
rect(s, 333, 104, 14, 366, '#fde68a', INK, 2, 5)
s.ln(202, 300, 478, 300, '#0284c7', 2.5)
lab(s, 267, 200, 'Air', INK, 'middle', 17, 'bold'); lab(s, 267, 224, 'k = 1', INK, 'middle', 17)
lab(s, 267, 400, 'Liquid', A2, 'middle', 17, 'bold'); lab(s, 267, 424, 'k high', A2, 'middle', 17)
lab(s, 410, 200, 'Probe', INK, 'middle', 17, 'bold')
lab(s, 190, 262, 'Tank wall', INK, 'end', 17, 'bold'); lab(s, 190, 286, 'is plate 2', INK, 'end', 17)
for y in (120, 370, 470):
    s.ln(348, y, 560, y, A2, 2, '6,4')
dim(s, 530, 468, 530, 372, RED); dim(s, 548, 468, 548, 122, GREEN)
lab(s, 566, 126, 'URV 35 in = 20 mA', GREEN, 'start', 17, 'bold')
lab(s, 566, 376, 'LRV 10 in = 4 mA', RED, 'start', 17, 'bold')
lab(s, 566, 476, 'Probe bottom, 0 in', INK, 'start', 17)
s.box(20, 326, 170, 120, ['C = kEA ÷ d', 'C rises as', 'liquid covers', 'the probe'], L, A2, size=17)
fig(slug, 'capacitance-type-level-transmitter-probe-lrv-urv-diagram',
    'Capacitance type level transmitter probe diagram with tank wall, LRV 10 in, URV 35 in',
    'Diagram by Instrumentation Blog of an insulated probe and the tank wall acting as capacitor plates, with LRV 10 in and URV 35 in measured from the probe bottom.',
    'How Capacitance Level Measurement Actually Works', s.svg())

s = S(530, 'Smart capacitance level transmitter calibration flowchart with HART sensor trim, zero trim and span trim')
s.head('Smart Capacitance Level Transmitter Calibration', A2)
steps = ['Isolate, bleed trapped pressure', '24 VDC, mA meter and HART', 'Fill 0 to 100% both ways, record']
for i, t in enumerate(steps):
    y = 56 + i * 66
    s.box(60, y, 380, 50, [t], L if i % 2 == 0 else '#ffffff', A2, size=17, bold_first=False)
    num(s, 36, y + 25, i + 1, A)
    s.ar(250, y + 50, 250, y + 64 if i < 2 else y + 70)
s.dia(250, 290, 340, 72, ['4 mA at 0%?'], '#fff7e6', A2, 17)
s.ar(420, 290, 518, 290, A2); lab(s, 469, 280, 'No', RED, 'middle', 17, 'bold')
s.box(520, 262, 260, 56, ['Drain to 0%, sensor trim', 'then zero trim to 4 mA'], '#fef2f2', RED, size=17)
s.pl([(650, 318), (650, 342), (256, 342)], A2)
s.ar(250, 326, 250, 356); lab(s, 240, 350, 'Yes', GREEN, 'end', 17, 'bold')
s.dia(250, 394, 340, 72, ['20 mA at 100%?'], '#fff7e6', A2, 17)
s.ar(420, 394, 518, 394, A2); lab(s, 469, 384, 'No', RED, 'middle', 17, 'bold')
s.box(520, 366, 260, 56, ['Fill to 100%, sensor trim', 'then span trim to 20 mA'], '#fef2f2', RED, size=17)
s.pl([(650, 422), (650, 484), (442, 484)], A2)
s.ar(250, 430, 250, 456); lab(s, 262, 450, 'Yes', GREEN, 'start', 17, 'bold')
s.box(60, 458, 380, 52, ['Recheck all five points'], A, A2, '#ffffff', 18, bold_first=False)
fig(slug, 'capacitance-type-level-transmitter-smart-calibration-flowchart',
    'Level transmitter calibration flowchart with HART sensor trim, zero trim and span trim',
    'Diagram by Instrumentation Blog of the smart transmitter calibration: isolate, power at 24 VDC, run five points both ways, trim zero and span, then recheck.',
    'Calibrating a Smart Capacitance Level Transmitter', s.svg())

s = S(490, 'Five point table of level percent, level in inches and 4 to 20 mA output for LRV 10 in and URV 35 in')
s.head('Five Point Check: Level to 4 to 20 mA', A2)
table(s, 60, 56, [(200, 'Level %'), (240, 'Level, in'), (240, 'Output, mA')],
      [('0%', '10 (LRV)', '4'), ('25%', '16.25', '8'), ('50%', '22.5', '12'), ('75%', '28.75', '16'), ('100%', '35 (URV)', '20')], A, A2, L, 50, 18)
s.box(60, 382, 330, 90, ['mA to level %', '(mA minus 4) ÷ 16 × 100'], L, A2, size=17)
s.box(410, 382, 330, 90, ['Example: 12 mA', '(12 minus 4) ÷ 16 = 50%'], A, A2, '#ffffff', 17)
fig(slug, 'capacitance-type-level-transmitter-4-20ma-level-table-infographic',
    'Capacitance type level transmitter 4 to 20 mA table for five level points',
    'Diagram by Instrumentation Blog of the article range, LRV 10 in at 4 mA and URV 35 in at 20 mA, with the five calibration points and the mA to level formula.',
    "LRV and URV: Setting the Transmitter's Measurement Range", s.svg())


# ================= 9. Short circuit fault current =================
slug = 'calculate-short-circuit-fault-current'
A, A2, L = '#b91c1c', '#7f1d1d', '#fef2f2'

s = S(540, 'Single line diagram of the series impedance path from grid and transformer through cable to a fault')
s.head('What Limits Short Circuit Fault Current', A2)
circ(s, 90, 190, 36, L, A2, 2.5); lab(s, 90, 196, 'Grid', A2, 'middle', 17, 'bold')
s.ln(126, 190, 222, 190, INK, 3)
circ(s, 250, 190, 28, '#ffffff', A2, 2.5); circ(s, 286, 190, 28, '#ffffff', A2, 2.5)
lab(s, 268, 124, '500 kVA, 400 V', A2, 'middle', 17, 'bold'); lab(s, 268, 148, '4% impedance', A2, 'middle', 17)
s.ln(314, 190, 392, 190, INK, 3)
rect(s, 392, 172, 36, 36, '#ffffff', A2, 2.5)
s.ln(398, 202, 422, 178, A2, 2.5)
lab(s, 410, 158, 'Breaker', A2, 'middle', 17, 'bold')
s.ln(428, 190, 600, 190, '#57534e', 6)
lab(s, 514, 176, 'Cable', '#57534e', 'middle', 17, 'bold')
s.ln(600, 160, 600, 220, INK, 6)
lab(s, 600, 148, 'MCC', A2, 'middle', 17, 'bold')
s.ln(600, 190, 694, 190, INK, 3)
poly(s, [(712, 160), (698, 194), (712, 194), (704, 222), (730, 184), (716, 184), (726, 160)], '#facc15', A2, 2)
lab(s, 714, 148, 'Fault', RED, 'middle', 17, 'bold')
for x, t in ((90, 'Z utility'), (268, 'Z transformer'), (514, 'Z cable')):
    lab(s, x, 248, t, INK, 'middle', 17, 'bold')
s.box(120, 268, 560, 46, ['Z total = Z utility + Z transformer + Z cable'], L, A2, size=18, bold_first=False)
s.box(30, 356, 260, 110, ['Transformer only', 'estimate is the', 'highest, near the', 'transformer'], '#ffffff', A2, size=17)
rect(s, 340, 350, 140, 150, A, A2, 2, 4)
lab(s, 410, 380, '18,043 A', '#ffffff', 'middle', 18, 'bold')
rect(s, 560, 410, 120, 90, '#fca5a5', A2, 2, 4)
lab(s, 620, 462, 'Lower', A2, 'middle', 18, 'bold')
s.ln(320, 500, 720, 500, INK, 2)
lab(s, 410, 524, 'Transformer secondary', INK, 'middle', 17)
lab(s, 620, 524, 'MCC, cable added', INK, 'middle', 17)
fig(slug, 'short-circuit-fault-current-impedance-path-diagram',
    'Short circuit fault current single line diagram with grid, transformer and cable impedance in series',
    'Diagram by Instrumentation Blog of the series impedance path from grid to fault, with 18,043 A at the 500 kVA transformer secondary and a lower value at the MCC.',
    'What Actually Limits Fault Current', s.svg())

s = S(580, 'Four step fault current calculation flowchart for a 500 kVA 400 V transformer with 4 percent impedance')
s.head('4 Steps to Calculate Fault Current', A2)
steps = [('Step 1: read the nameplate', '500 kVA, 400 V, Z = 4%'),
         ('Step 2: full load current', '500 × 1000 ÷ (1.732 × 400) = 721.7 A'),
         ('Step 3: fault current', 'Isc = 721.7 ÷ 0.04 = 18,043 A')]
for i, (a, b) in enumerate(steps):
    y = 56 + i * 80
    s.box(140, y, 520, 62, [a, b], L if i % 2 == 0 else '#ffffff', A2, size=17)
    s.ar(400, y + 62, 400, y + 78 if i < 2 else y + 82)
s.dia(400, 340, 380, 90, ['Step 4: breaker rated', 'at least 18,043 A?'], '#fff7e6', A2, 17)
s.pl([(210, 340), (160, 340), (160, 408)], A2); lab(s, 185, 330, 'Yes', GREEN, 'middle', 17, 'bold')
s.pl([(590, 340), (640, 340), (640, 408)], A2); lab(s, 615, 330, 'No', RED, 'middle', 17, 'bold')
s.box(30, 410, 260, 56, ['Breaker accepted'], '#ecfdf5', GREEN, size=17, bold_first=False)
s.box(510, 410, 260, 56, ['Choose a higher', 'kA rated breaker'], '#fef2f2', RED, size=17)
s.ar(160, 466, 160, 498); s.ar(640, 466, 640, 498)
s.box(140, 500, 520, 62, ['Repeat at every downstream breaker', 'adding cable impedance'], A, A2, '#ffffff', 17)
fig(slug, 'short-circuit-fault-current-calculation-steps-flowchart',
    'Flowchart to calculate short circuit fault current from transformer kVA, voltage and percent impedance',
    'Diagram by Instrumentation Blog of the four steps for a 500 kVA, 400 V, 4 percent transformer: 721.7 A full load, 18,043 A fault current, then the breaker check.',
    'How to Calculate Short Circuit Fault Current: 4 Steps', s.svg())

s = S(500, 'Fault current formula card with full load current 721.7 A and fault current 18,043 A, 25 times higher')
s.head('Fault Current Formulas With a Worked Example', A2)
s.box(30, 52, 360, 60, ['FLC = kVA × 1000 ÷ (√3 × V)'], L, A2, size=18, bold_first=False)
s.box(410, 52, 360, 60, ['Isc = FLC ÷ (%Z ÷ 100)'], L, A2, size=18, bold_first=False)
for i, t in enumerate(['500 kVA, 400 V, 4%', 'FLC = 721.7 A', 'Isc = 18,043 A']):
    x = 30 + i * 260
    s.box(x, 140, 220, 56, [t], '#ffffff' if i < 2 else A, A2, INK if i < 2 else '#ffffff', 18, bold_first=False)
    if i < 2: s.ar(x + 220, 168, x + 258, 168, A2)
x0, sc = 190, 560 / 18043
lab(s, 176, 270, 'Full load', A2, 'end', 18, 'bold')
rect(s, x0, 250, round(721.7 * sc, 1), 34, '#fca5a5', A2, 1.5, 3)
lab(s, x0 + 721.7 * sc + 10, 274, '721.7 A', INK, 'start', 17)
lab(s, 176, 334, 'Fault', A2, 'end', 18, 'bold')
rect(s, x0, 314, 560, 34, A, A2, 1.5, 3)
lab(s, x0 + 552, 338, '18,043 A', '#ffffff', 'end', 17, 'bold')
s.ln(x0, 238, x0, 360, INK, 2)
s.box(30, 388, 740, 90, ['Isc = FLC × 100 ÷ %Z = 25 × FLC at 4% impedance', 'Every downstream breaker must interrupt at least this current'], L, A2, size=17)
fig(slug, 'short-circuit-fault-current-formula-example-infographic',
    'Short circuit fault current formula example, 721.7 A full load current and 18,043 A fault current',
    'Diagram by Instrumentation Blog of the transformer based formulas with the article example, where 4 percent impedance makes fault current 25 times the 721.7 A full load current.',
    'The Fault Current Formulas', s.svg())


# ================= 10. Supercapacitor =================
slug = 'supercapacitor-working-principle'
A, A2, L = '#0f766e', '#134e4a', '#f0fdfa'

def plus(s, x, y, c='#ffffff', r=5):
    s.ln(x - r, y, x + r, y, c, 2.2); s.ln(x, y - r, x, y + r, c, 2.2)
def minus(s, x, y, c='#ffffff', r=5): s.ln(x - r, y, x + r, y, c, 2.2)

s = S(540, 'Supercapacitor cell cross section with carbon electrodes, separator, electrolyte ions and two double layers')
s.head('How a Supercapacitor Stores Charge', A2)
rect(s, 60, 100, 20, 290, '#9ca3af', INK, 2); rect(s, 720, 100, 20, 290, '#9ca3af', INK, 2)
rect(s, 80, 100, 160, 290, '#374151', INK, 2); rect(s, 560, 100, 160, 290, '#374151', INK, 2)
for r in range(7):
    for c in range(3):
        circ(s, 110 + c * 45 + (r % 2) * 18, 126 + r * 40, 9, '#6b7280', '#6b7280', 1)
        circ(s, 590 + c * 45 + (r % 2) * 18, 126 + r * 40, 9, '#6b7280', '#6b7280', 1)
rect(s, 240, 100, 320, 290, '#ecfeff', INK, 2)
s.ln(400, 100, 400, 390, A2, 3, '8,6')
for k in range(7):
    y = 120 + k * 40
    circ(s, 230, y, 8, '#1d4ed8', '#1d4ed8', 1); minus(s, 230, y)
    circ(s, 256, y, 11, '#f97316', '#c2410c', 1.5); plus(s, 256, y)
    circ(s, 570, y, 8, '#dc2626', '#dc2626', 1); plus(s, 570, y, r=4)
    circ(s, 544, y, 11, '#3b82f6', '#1d4ed8', 1.5); minus(s, 544, y)
for x, y, pos in ((320, 150, 1), (350, 250, 0), (310, 330, 0), (470, 170, 0), (450, 280, 1), (490, 350, 1)):
    if pos:
        circ(s, x, y, 11, '#f97316', '#c2410c', 1.5); plus(s, x, y)
    else:
        circ(s, x, y, 11, '#3b82f6', '#1d4ed8', 1.5); minus(s, x, y)
lab(s, 160, 86, 'Negative electrode', A2, 'middle', 17, 'bold')
lab(s, 400, 86, 'Separator', A2, 'middle', 17, 'bold')
lab(s, 640, 86, 'Positive electrode', A2, 'middle', 17, 'bold')
lab(s, 245, 416, 'Double layer 1', A2, 'middle', 17, 'bold')
lab(s, 400, 440, 'Electrolyte ions', INK, 'middle', 17)
lab(s, 555, 416, 'Double layer 2', A2, 'middle', 17, 'bold')
s.box(30, 462, 740, 66, ['Each layer below 1 nm thick, two capacitors in series', 'activated carbon about 1000 m² per gram, no chemical reaction'], L, A2, size=17)
fig(slug, 'supercapacitor-double-layer-diagram',
    'Supercapacitor working principle diagram with carbon electrodes, separator and electric double layer ions',
    'Diagram by Instrumentation Blog of a charged EDLC cell: positive ions gather at the negative electrode and negative ions at the positive electrode, forming two double layers.',
    'How a Supercapacitor Stores Energy', s.svg())

s = S(540, 'Supercapacitor backup time calculation flowchart for a 10 F module from 5.0 V to 3.0 V at 0.5 W')
s.head('Supercapacitor Backup Time Calculation', A2)
steps = [('Set Vmax and Vmin', '10 F module, 5.0 V to 3.0 V'), ('Stored energy', '½ × 10 × 5.0² = 125 J'),
         ('Usable energy', '½ × 10 × (25 minus 9) = 80 J'), ('Backup time at 0.5 W', 't = 80 ÷ 0.5 = 160 s, 2.67 min')]
for i, (a, b) in enumerate(steps):
    y = 56 + i * 74
    s.box(60, y, 380, 58, [a, b], L if i % 2 == 0 else '#ffffff', A2, size=17)
    num(s, 36, y + 29, i + 1, A)
    s.ar(250, y + 58, 250, y + 72 if i < 3 else y + 82)
s.dia(250, 400, 400, 90, ['Enough at end of life', 'C and converter loss?'], '#fff7e6', A2, 17)
s.ar(450, 400, 488, 400, A2); lab(s, 469, 390, 'No', RED, 'middle', 17, 'bold')
s.box(490, 372, 290, 56, ['Raise C or Vmax, or', 'add a boost converter'], '#fef2f2', RED, size=17)
s.ar(250, 445, 250, 470); lab(s, 262, 464, 'Yes', GREEN, 'start', 17, 'bold')
s.box(60, 472, 380, 52, ['Size accepted'], A, A2, '#ffffff', 18, bold_first=False)
card(s, 490, 130, 290, ['Stored 125 J', 'Usable 80 J = 64%', '45 J stay below 3.0 V', 'Size at 70 to 80% C'], A2, L, 17, 34, 'Why only 64%?')
fig(slug, 'supercapacitor-backup-time-calculation-flowchart',
    'Supercapacitor backup time flowchart, 10 F from 5 V to 3 V gives 160 s',
    'Diagram by Instrumentation Blog of the usable energy method: a 10 F module discharged from 5.0 V to 3.0 V gives 80 J, so 160 seconds at 0.5 W.',
    'Supercapacitor Energy and Usable Energy Formula', s.svg())

s = S(510, 'Supercapacitor vs lithium ion battery vs electrolytic capacitor comparison table')
s.head('Supercapacitor vs Battery vs Electrolytic', A2)
table(s, 30, 56, [(190, 'Property'), (180, 'Electrolytic'), (190, 'Supercapacitor'), (180, 'Li ion battery')],
      [('Capacity', 'µF to mF', '0.1 F to 1000s F', 'Ampere hours'), ('Energy density', 'Very low', '5 to 10 Wh/kg', 'Over 100 Wh/kg'),
       ('Power density', 'Very high', 'High', 'Moderate'), ('Charge time', 'Milliseconds', 'Seconds', 'Hours'),
       ('Cycle life', 'Very high', 'About a million', '100s to 1000s'), ('Cell voltage', 'Up to 100s of V', 'About 2.7 V', 'About 3.6 V')], A, A2, L, 50, 17)
rect(s, 400, 56, 190, 350, 'none', '#f59e0b', 4, 0)
s.box(30, 426, 740, 66, ['Supercapacitor bridges seconds to minutes,', 'the battery covers hours'], '#fff7e6', '#b45309', size=17, bold_first=False)
fig(slug, 'supercapacitor-vs-battery-comparison-infographic',
    'Supercapacitor vs battery vs electrolytic capacitor table of energy density, charge time and cycle life',
    'Diagram by Instrumentation Blog comparing energy density, power density, charge time, cycle life and cell voltage of electrolytic capacitors, supercapacitors and lithium ion batteries.',
    'Supercapacitor vs Battery vs Electrolytic Capacitor', s.svg())


main()
