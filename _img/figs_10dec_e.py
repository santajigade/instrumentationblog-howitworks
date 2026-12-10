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
def lab(s, x, y, t, c=INK, anchor='middle', size=17, w='normal'): s.t(x, y, t, size, c, w, anchor)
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

# ================= 1. COD analyzer =================
slug = 'cod-analyzer-wastewater'
A, A2, L = '#0d9488', '#134e4a', '#f0fdfa'

s = S(560, 'Optical COD analyzer UV254 probe with lamp, sample path, detector and CPCB data path')
s.head('Optical COD Analyzer UV254 Probe Working Diagram', A2)
s.box(30, 80, 160, 100, ['UV lamp', '254 nm and', 'reference'], L, A2, size=17)
rect(s, 240, 70, 140, 120, '#dbeafe', BLUE, 2, 6)
lab(s, 310, 116, 'Effluent in', BLUE, 'middle', 17, 'bold')
lab(s, 310, 140, 'fixed path', BLUE, 'middle', 17)
s.ar(190, 166, 410, 166, '#7c3aed', 3, '8 5')
s.box(410, 80, 160, 100, ['Detector', 'measures', 'absorbance'], L, A2, size=17)
s.ar(570, 130, 606, 130, A2, 2.5)
s.box(608, 80, 172, 100, ['Controller', 'absorbance', 'x site factor'], A, A2, '#ffffff', 17)
rect(s, 236, 200, 148, 16, '#9ca3af', GREY, 1.5, 4)
lab(s, 310, 240, 'Wiper keeps windows', GREY, 'middle', 17, 'bold')
lab(s, 310, 262, 'clean', GREY, 'middle', 17, 'bold')
lab(s, 310, 60, 'UV beam crosses the sample', '#7c3aed', 'middle', 17, 'bold')
s.box(30, 290, 360, 80, ['254 nm measuring wavelength', 'aromatic organics absorb UV'], '#ffffff', A2, size=17)
s.box(410, 290, 370, 80, ['Reference wavelength corrects', 'turbidity and lamp ageing'], '#ffffff', A2, size=17)
s.box(30, 400, 220, 70, ['COD equivalent', 'mg/L'], L, A2, size=17)
s.ar(250, 435, 288, 435, A2, 2.5)
s.box(290, 400, 220, 70, ['Data logger', 'Modbus or 4 to 20 mA'], L, A2, size=17)
s.ar(510, 435, 548, 435, A2, 2.5)
s.box(550, 400, 230, 70, ['CPCB and SPCB', 'servers every 15 min'], L, A2, size=17)
s.box(30, 492, 750, 50, ['Correlate with lab COD using 10 to 15 paired samples per site'], A, A2, '#ffffff', 17)
fig(slug, 'cod-analyzer-uv254-optical-probe-working-diagram',
    'COD analyzer UV254 optical probe diagram with lamp, sample path, detector and data logger',
    'Diagram by Instrumentation Blog of an optical COD analyzer: UV light at 254 nm and a reference wavelength cross the effluent, and the reading goes to the CPCB server.',
    'How an Optical COD Analyzer Works', s.svg())

s = S(560, 'Laboratory COD test flowchart with dichromate digestion at 150 C for two hours')
s.head('COD Lab Test Procedure Flowchart, Dichromate Method', A2)
X, W = 30, 370
steps = [['1. Collect sample', 'representative, acid preserved'], ['2. Add reagents', 'dichromate, acid, Ag and Hg salts'],
         ['3. Digest', 'about two hours at 150 °C'], ['4. Measure leftover dichromate', 'titration or colorimetry'],
         ['5. Calculate', 'oxygen equivalent in mg/L']]
for i, st in enumerate(steps):
    y = 62 + i * 92
    s.box(X, y, W, 66, st, L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 4: s.ar(X + W / 2, y + 66, X + W / 2, y + 90, A2, 2.5)
card(s, 430, 62, 350, ['*Potassium dichromate', 'strong oxidant', '*Sulphuric acid', 'acid medium', '*Silver sulphate', 'catalyst',
                       '*Mercuric sulphate', 'masks chloride'], A2, L, 17, 30, 'Reagents and roles')
s.box(430, 410, 350, 94, ['Reference methods', 'IS 3025 Part 58', 'APHA 5220'], A, A2, '#ffffff', 17)
lab(s, 400, 540, 'Every online COD analyzer is judged against this lab result', A2, 'middle', 17, 'bold')
fig(slug, 'cod-analyzer-lab-dichromate-test-procedure-flowchart',
    'Chemical oxygen demand lab test flowchart with dichromate reagents, digestion and titration',
    'Diagram by Instrumentation Blog of the dichromate COD test: collect, add reagents, digest two hours at 150 °C, measure by titration and calculate mg/L.',
    'How Chemical Oxygen Demand Is Measured in the Lab', s.svg())

s = S(560, 'COD load and BOD to COD ratio worked example with biodegradability scale')
s.head('COD Load and BOD to COD Ratio Worked Example', A2)
card(s, 25, 60, 360, ['COD = 400 mg/L', 'BOD = 160 mg/L', 'Flow = 750 m³/day'], A2, L, 18, 34, 'Plant data')
card(s, 415, 60, 360, ['Load = COD x flow ÷ 1000', '= 400 x 750 ÷ 1000', '*= 300.0 kg/day'], A2, L, 18, 34, 'COD load')
x0, x1, y = 60, 740, 330
def px(r): return x0 + (x1 - x0) * r / 0.8
lab(s, 400, 262, 'BOD to COD ratio = 160 ÷ 400 = 0.40', A2, 'middle', 20, 'bold')
for a, b, c, t in [(0, 0.3, '#fecaca', 'Poorly'), (0.3, 0.5, '#fde68a', 'Moderately'), (0.5, 0.8, '#bbf7d0', 'Readily')]:
    rect(s, px(a), y, px(b) - px(a), 50, c, GREY, 1.5, 0)
    lab(s, (px(a) + px(b)) / 2, y + 31, t, INK, 'middle', 17, 'bold')
for v in (0, 0.3, 0.5, 0.8):
    s.ln(px(v), y + 50, px(v), y + 60, INK, 2); lab(s, px(v), y + 82, f'{v:.1f}', INK, 'middle', 17)
xm = px(0.4)
poly(s, [(xm - 12, y - 22), (xm + 12, y - 22), (xm, y - 4)], A, A2, 2)
lab(s, 400, 438, 'biodegradable', GREY, 'middle', 17)
s.box(25, 460, 750, 80, ['0.40 is moderately biodegradable:', 'biological treatment works but needs closer control'], A, A2, '#ffffff', 17)
fig(slug, 'cod-analyzer-load-bod-cod-ratio-infographic',
    'COD load 300 kg per day and BOD to COD ratio 0.40 on a biodegradability scale',
    'Diagram by Instrumentation Blog of the worked example: 400 mg/L COD at 750 m³/day gives 300.0 kg/day, and BOD 160 mg/L gives a 0.40 ratio.',
    'BOD to COD Ratio and Pollution Load', s.svg())

# ================= 2. Temperature transmitter configuration =================
slug = 'temperature-transmitter-configuration-ranging'
A, A2, L = '#ea580c', '#7c2d12', '#fff7ed'

s = S(560, 'Temperature transmitter HART loop wiring with Pt100 RTD, 24 V DC supply and 250 ohm resistor')
s.head('Temperature Transmitter HART Loop Wiring Diagram', A2)
# RTD
rect(s, 40, 120, 40, 200, '#e5e7eb', GREY, 2, 6)
lab(s, 60, 104, 'Pt100', A2, 'middle', 17, 'bold')
lab(s, 60, 348, '3 wire RTD', A2, 'middle', 17)
for i, (y, c) in enumerate([(160, RED), (200, RED), (260, '#ffffff')]):
    s.ln(80, y, 230, y, '#111827' if c == '#ffffff' else c, 3)
s.box(230, 120, 170, 180, ['Temperature', 'transmitter', '2 wire HART', 'TT 101'], L, A2, size=17)
# loop
s.ln(400, 160, 620, 160, INK, 3); s.ln(400, 260, 620, 260, INK, 3)
lab(s, 430, 150, '+', RED, 'middle', 20, 'bold'); lab(s, 430, 284, '−', INK, 'middle', 22, 'bold')
# communicator in parallel
s.ln(470, 160, 470, 360, GREY, 2, '6 4'); s.ln(530, 260, 530, 360, GREY, 2, '6 4')
dot(s, 470, 160); dot(s, 530, 260)
s.box(420, 362, 160, 70, ['HART', 'communicator'], '#ffffff', A, size=17)
# DCS side
rect(s, 620, 90, 160, 260, '#f3f4f6', GREY, 2, 8)
lab(s, 700, 116, 'DCS AI card', GREY, 'middle', 17, 'bold')
s.box(640, 140, 120, 60, ['24 V DC', 'supply'], '#ffffff', A2, size=17)
rect(s, 670, 226, 60, 24, '#fde68a', '#92400e', 2, 2)
lab(s, 700, 278, '250 Ω', '#92400e', 'middle', 17, 'bold')
s.ln(620, 160, 640, 160, INK, 3); s.ln(620, 260, 640, 260, INK, 3); s.ln(640, 260, 640, 238, INK, 3); s.ln(640, 238, 670, 238, INK, 3)
s.ln(730, 238, 760, 238, INK, 3); s.ln(760, 238, 760, 200, INK, 3)
lab(s, 700, 316, 'burden resistor', GREY, 'middle', 17)
s.box(600, 380, 180, 70, ['4 to 20 mA', 'plus 1200 Hz FSK'], '#ffffff', A2, size=17)
s.box(30, 470, 750, 70, ['At least 250 Ω must sit between the communicator', 'connection and the power supply for HART to work'], A, A2, '#ffffff', 17)
fig(slug, 'temperature-transmitter-hart-loop-250-ohm-wiring-diagram',
    'Temperature transmitter HART loop wiring diagram with Pt100, 24 V supply and 250 ohm resistor',
    'Diagram by Instrumentation Blog of a 2 wire HART temperature transmitter loop with a 3 wire Pt100, a 24 V DC supply, a 250 Ω burden resistor and a communicator.',
    'Temperature Transmitter Configuration Parameters Explained', s.svg())

s = S(600, 'Temperature transmitter configuration flowchart in seven steps from HART connection to verification')
s.head('Temperature Transmitter Configuration Steps Flowchart', A2)
left = [['1. Connect HART communicator', 'check 250 Ω and 24 V DC'], ['2. Set sensor type', 'Pt100, type K, J and wires'],
        ['3. Enter LRV for 4 mA', 'example 0 °C'], ['4. Enter URV for 20 mA', 'example 300 °C']]
right = [['5. Set damping', '0 to 2 s default, 4 to 8 s noisy'], ['6. Set burnout direction', '3.6 mA down or 21.5 mA up'],
         ['7. Write and verify', 'simulate input, check mA']]
for i, st in enumerate(left):
    y = 62 + i * 112
    s.box(30, y, 340, 80, st, L, A2, size=17)
    if i < 3: s.ar(200, y + 80, 200, y + 110, A2, 2.5)
for i, st in enumerate(right):
    y = 62 + i * 112
    s.box(430, y, 350, 80, st, L if i < 2 else A, A2, INK if i < 2 else '#ffffff', 17)
    if i < 2: s.ar(605, y + 80, 605, y + 110, A2, 2.5)
s.pl([(370, 438), (400, 438), (400, 102), (428, 102)], A2, 2.5)
s.box(430, 400, 350, 80, ['Span = URV minus LRV', 'Pt100 minimum 10 to 25 °C'], '#ffffff', A, size=17)
lab(s, 400, 540, 'Record the as left configuration on the data sheet', A2, 'middle', 18, 'bold')
lab(s, 400, 570, 'Re ranging is not calibration: trim corrects errors', GREY, 'middle', 17)
fig(slug, 'temperature-transmitter-configuration-steps-flowchart',
    'Temperature transmitter configuration flowchart: sensor type, LRV, URV, damping and burnout',
    'Diagram by Instrumentation Blog of the seven configuration steps for a HART temperature transmitter, from connecting the communicator to writing and verifying the output.',
    'Step-by-Step Temperature Transmitter Configuration', s.svg())

s = S(560, 'Temperature transmitter 4 to 20 mA output graph for 0 to 300 C range with 150 C giving 12 mA')
s.head('Temperature to 4 to 20 mA Output Calculation Graph', A2)
ox, oy, gw, gh = 90, 460, 380, 360
def gx(T): return ox + gw * T / 300
def gy(mA): return oy - gh * (mA - 0) / 24
s.ln(ox, oy, ox + gw + 20, oy, INK, 2.5); s.ln(ox, oy, ox, 76, INK, 2.5)
for mA in (4, 8, 12, 16, 20):
    s.ln(ox - 8, gy(mA), ox, gy(mA), INK, 2); lab(s, ox - 12, gy(mA) + 6, str(mA), INK, 'end', 17)
for T in (0, 150, 300):
    s.ln(gx(T), oy, gx(T), oy + 8, INK, 2); lab(s, gx(T), oy + 30, f'{T}', INK, 'middle', 17)
lab(s, ox + gw / 2, oy + 56, 'Temperature °C', INK, 'middle', 17, 'bold')
lab(s, 30, 70, 'mA', INK, 'start', 17, 'bold')
s.ln(gx(0), gy(4), gx(300), gy(20), A, 4)
s.ln(gx(150), oy, gx(150), gy(12), GREY, 2, '6 4'); s.ln(ox, gy(12), gx(150), gy(12), GREY, 2, '6 4')
circ(s, gx(150), gy(12), 8, A, A2, 2)
lab(s, gx(150) + 14, gy(12) + 30, '150 °C gives 12 mA', A2, 'start', 17, 'bold')
s.ln(ox, gy(3.6), ox + gw, gy(3.6), RED, 2, '3 4'); lab(s, ox + gw, gy(3.6) - 8, '3.6 mA burnout down', RED, 'end', 17)
s.ln(ox, gy(21.5), ox + gw, gy(21.5), RED, 2, '3 4'); lab(s, ox + gw, gy(21.5) - 8, '21.5 mA burnout up', RED, 'end', 17)
card(s, 510, 80, 270, ['I = 4 + 16 x (T minus LRV)', '÷ (URV minus LRV)', '*LRV 0, URV 300, T 150', '= 4 + 16 x 0.5', '*= 12 mA'], A2, L, 17, 34, 'Formula')
s.box(510, 356, 270, 100, ['Works in reverse:', 'measure mA to get', 'the temperature'], '#ffffff', A2, size=17)
fig(slug, 'temperature-transmitter-4-20ma-output-calculation-infographic',
    'Temperature transmitter output graph: 0 to 300 °C range, 150 °C gives 12 mA',
    'Diagram by Instrumentation Blog of the 4 to 20 mA output line for a 0 to 300 °C range, the 150 °C to 12 mA example and the NAMUR burnout levels.',
    '4-20 mA Output Calculation for a Given Temperature', s.svg())

# ================= 3. Electronic pressure switch =================
slug = 'electronic-pressure-switch-io-link'
A, A2, L = '#2563eb', '#1e3a8a', '#eff6ff'

s = S(560, 'Electronic pressure switch PNP and NPN output wiring with brown, blue and black wires to PLC input')
s.head('Electronic Pressure Switch PNP vs NPN Wiring Diagram', A2)
for k, (x0, typ) in enumerate([(20, 'PNP'), (410, 'NPN')]):
    lab(s, x0 + 185, 76, f'{typ} output', A2, 'middle', 20, 'bold')
    s.ln(x0 + 10, 110, x0 + 360, 110, RED, 3); lab(s, x0 + 360, 100, '+24 V', RED, 'end', 17, 'bold')
    s.ln(x0 + 10, 420, x0 + 360, 420, '#1d4ed8', 3); lab(s, x0 + 360, 448, '0 V', '#1d4ed8', 'end', 17, 'bold')
    s.box(x0 + 20, 180, 150, 170, [f'Switch', f'{typ} output', 'switches BK', 'to +24 V' if typ == 'PNP' else 'to 0 V'], L, A2, size=17)
    s.ln(x0 + 60, 110, x0 + 60, 180, '#92400e', 3); dot(s, x0 + 60, 110); lab(s, x0 + 68, 152, 'BN', '#92400e', 'start', 17, 'bold')
    s.ln(x0 + 60, 350, x0 + 60, 420, '#1d4ed8', 3); dot(s, x0 + 60, 420); lab(s, x0 + 68, 392, 'BU', '#1d4ed8', 'start', 17, 'bold')
    s.ln(x0 + 170, 265, x0 + 270, 265, '#111827', 3); lab(s, x0 + 200, 255, 'BK', '#111827', 'middle', 17, 'bold')
    if typ == 'PNP':
        s.ln(x0 + 270, 265, x0 + 270, 290, '#111827', 3)
        s.box(x0 + 215, 290, 110, 66, ['PLC input', 'sinking'], '#ffffff', A, size=17)
        s.ln(x0 + 270, 356, x0 + 270, 420, '#111827', 3); dot(s, x0 + 270, 420)
        lab(s, x0 + 270, 186, 'current flows', GREY, 'middle', 17); lab(s, x0 + 270, 208, 'out of BK', GREY, 'middle', 17)
    else:
        s.ln(x0 + 270, 110, x0 + 270, 150, '#111827', 3); dot(s, x0 + 270, 110)
        s.box(x0 + 215, 150, 110, 66, ['PLC input', 'sourcing'], '#ffffff', A, size=17)
        s.ln(x0 + 270, 216, x0 + 270, 265, '#111827', 3)
        lab(s, x0 + 270, 316, 'current flows', GREY, 'middle', 17); lab(s, x0 + 270, 338, 'into BK', GREY, 'middle', 17)
s.ln(400, 66, 400, 456, '#cbd5e1', 2, '6 4')
s.box(20, 476, 760, 64, ['Each output is rated 250 mA: enough for a PLC input or small', 'relay coil, use an interposing relay for solenoids and contactors'], A, A2, '#ffffff', 17)
fig(slug, 'electronic-pressure-switch-pnp-npn-wiring-diagram',
    'Electronic pressure switch PNP and NPN wiring diagram with brown, blue and black wires',
    'Diagram by Instrumentation Blog of PNP and NPN outputs: brown to plus 24 V, blue to 0 V and black output to a sinking or sourcing PLC input.',
    'PNP and NPN Switching Outputs', s.svg())

s = S(600, 'Electronic pressure switch setup flowchart in seven steps from range check to lock and record')
s.head('Electronic Pressure Switch Setup Steps Flowchart', A2)
st = [['1. Check the range', 'normal pressure near mid range'], ['2. Select output type', 'PNP or NPN to match PLC'],
      ['3. Choose the mode', 'hysteresis or window'], ['4. Set NO or NC', 'NC for fail safe alarms'],
      ['5. Enter SP and RP', 'or FH and FL'], ['6. Add delays', '0 to 65 s, ignore spikes'], ['7. Lock and record', 'keypad lock, data sheet']]
pos = [(30, 62), (30, 162), (30, 262), (30, 362), (430, 62), (430, 162), (430, 262)]
for i, ((x, y), t) in enumerate(zip(pos, st)):
    s.box(x, y, 340, 74, t, L if i < 6 else A, A2, INK if i < 6 else '#ffffff', 17)
    if i in (0, 1, 2, 4, 5): s.ar(x + 170, y + 74, x + 170, y + 98, A2, 2.5)
s.pl([(370, 399), (400, 399), (400, 99), (428, 99)], A2, 2.5)
s.box(430, 362, 340, 74, ['Verify with a calibrator', 'hand pump and reference gauge'], '#ffffff', A, size=17)
s.ar(600, 336, 600, 360, A2, 2.5)
s.box(30, 470, 740, 100, ['VDMA 24574 menu names: SP1, rP1, FH1, FL1', 'IO Link 1.1 lets the PLC change switch points and', 'download saved settings to a replacement switch'], '#ffffff', A2, size=17)
fig(slug, 'electronic-pressure-switch-setup-steps-flowchart',
    'Electronic pressure switch setup flowchart: output type, mode, NO or NC, SP, RP and delays',
    'Diagram by Instrumentation Blog of the seven setup steps for an electronic pressure switch, from checking the range to locking the keypad and recording settings.',
    '7 Essential Setup Steps for an Electronic Pressure Switch', s.svg())

s = S(580, 'Electronic pressure switch hysteresis mode SP 6.0 RP 5.4 bar and window mode FL 4.5 FH 6.5 bar')
s.head('Electronic Pressure Switch Hysteresis and Window Modes', A2)
# left: hysteresis 4..7 bar
lx, rx, base, top = 60, 370, 330, 170
def hx(p): return lx + (rx - lx) * (p - 4) / 3
lab(s, 215, 80, 'Hysteresis mode', A2, 'middle', 19, 'bold')
s.ln(lx, base, rx + 10, base, INK, 2.5); s.ln(lx, base, lx, 110, INK, 2.5)
lab(s, lx - 8, top + 6, 'ON', GREEN, 'end', 17, 'bold'); lab(s, lx - 8, base + 6, 'OFF', GREY, 'end', 17, 'bold')
for p in (4, 5, 6, 7):
    s.ln(hx(p), base, hx(p), base + 8, INK, 2); lab(s, hx(p), base + 30, str(p), INK, 'middle', 17)
s.ln(hx(4), base - 2, hx(6), base - 2, A, 4); s.ln(hx(6), base, hx(6), top, A, 4)
s.ln(hx(5.4), top, hx(7), top, A, 4); s.ln(hx(5.4), top, hx(5.4), base, A, 4, '7 4')
s.ar(hx(4.4), base - 14, hx(5.2), base - 14, GREEN, 2); s.ar(hx(6.8), top - 14, hx(6.2), top - 14, RED, 2)
lab(s, hx(6), 140, 'SP 6.0', A2, 'middle', 17, 'bold'); lab(s, hx(5.4) - 6, 220, 'RP 5.4', A2, 'end', 17, 'bold')
lab(s, 215, base + 56, 'Pressure, bar', INK, 'middle', 17, 'bold')
# right: window 3..8 bar
lx2, rx2 = 460, 770
def wx(p): return lx2 + (rx2 - lx2) * (p - 3) / 5
lab(s, 615, 80, 'Window mode', A2, 'middle', 19, 'bold')
s.ln(lx2, base, rx2 + 10, base, INK, 2.5); s.ln(lx2, base, lx2, 110, INK, 2.5)
lab(s, lx2 - 8, top + 6, 'ON', GREEN, 'end', 17, 'bold'); lab(s, lx2 - 8, base + 6, 'OFF', GREY, 'end', 17, 'bold')
for p in (3, 4, 5, 6, 7, 8):
    s.ln(wx(p), base, wx(p), base + 8, INK, 2); lab(s, wx(p), base + 30, str(p), INK, 'middle', 17)
s.pl([(wx(3), base - 2), (wx(4.5), base - 2), (wx(4.5), top), (wx(6.5), top), (wx(6.5), base - 2), (wx(8), base - 2)], '#7c3aed', 4, False)
lab(s, wx(4.5), 140, 'FL 4.5', '#7c3aed', 'middle', 17, 'bold'); lab(s, wx(6.5), 140, 'FH 6.5', '#7c3aed', 'middle', 17, 'bold')
lab(s, wx(5.5), 250, '2.0 bar', '#7c3aed', 'middle', 17, 'bold')
lab(s, 615, base + 56, 'Pressure, bar', INK, 'middle', 17, 'bold')
card(s, 30, 412, 360, ['Range 0 to 10 bar', '6.0 minus 5.4 = 0.6 bar', '*= 6.0 percent of span'], A2, L, 17, 30)
card(s, 410, 412, 360, ['Lube oil header, 0 to 10 bar', 'window 2.0 bar = 20 % of span', '*2 s delay rides through changeover'], A2, L, 17, 30)
fig(slug, 'electronic-pressure-switch-hysteresis-window-mode-infographic',
    'Pressure switch hysteresis SP 6.0, RP 5.4 bar versus window FL 4.5 to FH 6.5 bar',
    'Diagram by Instrumentation Blog of hysteresis mode switching on at 6.0 bar and off at 5.4 bar, and window mode staying on between 4.5 and 6.5 bar.',
    'Hysteresis and Window Switching Modes', s.svg())

# ================= 4. Types of temperature calibrators =================
slug = 'types-of-temperature-calibrators'
A, A2, L = '#be123c', '#881337', '#fff1f2'

s = S(540, 'Temperature calibrator simulator versus physical source showing which part of the loop each tests')
s.head('Temperature Calibrators: Simulator vs Physical Source', A2)
lab(s, 30, 84, 'Sensor simulator', A2, 'start', 19, 'bold')
s.box(30, 100, 160, 70, ['Sensor', 'not tested'], '#f3f4f6', '#9ca3af', '#6b7280', 17)
s.box(300, 100, 200, 70, ['Transmitter', 'tested'], L, A2, size=17)
s.box(590, 100, 180, 70, ['Display', 'tested'], L, A2, size=17)
s.ln(190, 135, 298, 135, '#9ca3af', 2.5, '6 4')
s.ar(500, 135, 588, 135, A2, 2.5)
s.box(210, 200, 200, 64, ['Simulator injects', 'ohms or mV'], '#ffffff', A, size=17)
s.ar(310, 200, 330, 172, A, 2.5)
lab(s, 30, 320, 'Physical source', A2, 'start', 19, 'bold')
s.box(30, 336, 160, 90, ['Dry block,', 'bath or', 'blackbody'], A, A2, '#ffffff', 17)
s.ar(190, 381, 226, 381, RED, 3)
lab(s, 208, 410, 'heat', RED, 'middle', 17, 'bold')
s.box(228, 346, 150, 70, ['Sensor', 'tested'], L, A2, size=17)
s.ar(378, 381, 418, 381, A2, 2.5)
s.box(420, 346, 170, 70, ['Transmitter', 'tested'], L, A2, size=17)
s.ar(590, 381, 618, 381, A2, 2.5)
s.box(620, 346, 150, 70, ['Display', 'tested'], L, A2, size=17)
s.box(30, 450, 740, 70, ['A physical source catches sensor level faults that a', 'simulator never sees, because it calibrates the whole sensor'], '#ffffff', A2, size=17)
fig(slug, 'types-of-temperature-calibrators-simulator-vs-source-diagram',
    'Types of temperature calibrators: simulator testing the transmitter versus a source heating the sensor',
    'Diagram by Instrumentation Blog comparing a sensor simulator that injects ohms or millivolts with a physical source that heats the real sensor and tests the full loop.',
    'Simulators Versus Physical Sources', s.svg())

s = S(600, 'Temperature calibrator selection flowchart for infrared, liquid in glass, field and lab work')
s.head('Choosing a Temperature Calibrator Flowchart', A2)
s.dia(190, 110, 300, 84, ['Infrared thermometer', 'or pyrometer?'], '#fff7e6', A2, 17)
s.ar(340, 110, 478, 110, A2, 2.5); lab(s, 400, 100, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(480, 78, 300, 64, ['Blackbody source', 'cavity or flat plate'], A, A2, '#ffffff', 17)
s.ar(190, 152, 190, 186); lab(s, 202, 176, 'No', RED, 'start', 17, 'bold')
s.dia(190, 230, 300, 84, ['Liquid in glass or', 'odd shaped sensor?'], '#fff7e6', A2, 17)
s.ar(340, 230, 478, 230, A2, 2.5); lab(s, 400, 220, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(480, 198, 300, 64, ['Liquid bath', 'best stability, lab'], A, A2, '#ffffff', 17)
s.ar(190, 272, 190, 306); lab(s, 202, 296, 'No', RED, 'start', 17, 'bold')
s.dia(190, 350, 300, 84, ['Field work', 'on site?'], '#fff7e6', A2, 17)
s.ar(340, 350, 478, 350, A2, 2.5); lab(s, 400, 340, 'No', RED, 'middle', 17, 'bold')
s.box(480, 318, 300, 64, ['Lab: liquid bath, or fixed', 'point cell for one point'], A, A2, '#ffffff', 17)
s.ar(190, 392, 190, 426); lab(s, 202, 416, 'Yes', GREEN, 'start', 17, 'bold')
s.dia(190, 470, 300, 84, ['Need bath grade', 'accuracy?'], '#fff7e6', A2, 17)
s.ar(340, 470, 478, 470, A2, 2.5); lab(s, 400, 460, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(480, 438, 300, 64, ['Microbath', 'portable liquid bath'], A, A2, '#ffffff', 17)
s.ar(190, 512, 190, 534); lab(s, 202, 528, 'No', RED, 'start', 17, 'bold')
s.box(40, 536, 740, 54, ['Dry block, or a thermocouple furnace above 500 °C'], L, A2, size=17)
fig(slug, 'types-of-temperature-calibrators-selection-flowchart',
    'Temperature calibrator selection flowchart: blackbody, liquid bath, microbath or dry block',
    'Diagram by Instrumentation Blog of how to pick a temperature calibrator for infrared sensors, liquid in glass thermometers, lab reference work and field checks.',
    'Matching the Calibrator to the Job', s.svg())

s = S(580, 'Temperature calibrator ranges compared for dry block, liquid bath, microbath and blackbody source')
s.head('Temperature Calibrator Types and Typical Ranges', A2)
x0, x1 = 230, 760
def tx(T): return x0 + (x1 - x0) * (T + 200) / 3200
rows = [('Dry block', -95, 700, 'minus 95 to 700 °C'), ('Liquid bath', -100, 300, 'minus 100 to 300 °C'),
        ('Microbath', -30, 200, 'minus 30 to 200 °C'), ('Blackbody', -40, 3000, 'minus 40 to 3000 °C')]
for i, (n, a, b, t) in enumerate(rows):
    y = 80 + i * 70
    lab(s, 30, y + 30, n, A2, 'start', 18, 'bold')
    rect(s, tx(a), y + 10, tx(b) - tx(a), 30, A if i % 2 == 0 else '#fb7185', A2, 1.5, 4)
    lab(s, tx(b) + 10 if b < 1500 else tx(a) + 12, y + 32, t, INK if b < 1500 else '#ffffff', 'start', 17, 'bold')
yb = 370
s.ln(x0, yb, x1, yb, INK, 2)
for T in (0, 1000, 2000, 3000):
    s.ln(tx(T), yb, tx(T), yb + 8, INK, 2); lab(s, tx(T), yb + 30, str(T), INK, 'middle', 17)
s.ln(tx(0), 76, tx(0), yb, GREY, 1.5, '4 4')
lab(s, (x0 + x1) / 2, yb + 56, 'Typical range, °C', INK, 'middle', 17, 'bold')
s.box(30, 450, 360, 110, ['Fixed point cells', 'Ice point: 0 °C, a few tenths', 'Triple point of water: 0.01 °C'], L, A2, size=17)
s.box(410, 450, 360, 110, ['Blackbody tip', '1 % emissivity error gives', 'about 7 °C error at 500 °C'], '#ffffff', A, size=17)
fig(slug, 'types-of-temperature-calibrators-range-chart',
    'Temperature calibrators range chart: dry block, liquid bath, microbath and blackbody source',
    'Diagram by Instrumentation Blog of typical ranges for dry blocks, liquid baths, microbaths and blackbody sources, plus ice point and triple point of water cells.',
    'Range and Application at a Glance', s.svg())

# ================= 5. CAN bus =================
slug = 'can-bus-canopen-industrial'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'

def res_h(s, x, y, c):
    s.raw(f'<rect x="{x-12}" y="{y-26}" width="24" height="52" fill="#fde68a" stroke="{c}" stroke-width="2"/>')

s = S(560, 'CAN bus network wiring with CAN_H and CAN_L twisted pair, nodes on short stubs and 120 ohm terminators')
s.head('CAN Bus Wiring Diagram With 120 Ω Termination', A2)
yH, yL = 250, 300
s.ln(80, yH, 720, yH, RED, 4); s.ln(80, yL, 720, yL, '#111827', 4)
lab(s, 305, yH - 12, 'CAN_H', RED, 'middle', 17, 'bold'); lab(s, 305, yL + 28, 'CAN_L', '#111827', 'middle', 17, 'bold')
for x in (60, 740):
    s.ln(x, yH, 80 if x < 400 else 720, yH, RED, 4); s.ln(x, yL, 80 if x < 400 else 720, yL, '#111827', 4)
    s.ln(x, yH, x, yH + 1, INK, 1)
    res_h(s, x, (yH + yL) / 2, '#92400e')
    s.ln(x, yH, x, (yH + yL) / 2 - 26, '#92400e', 2.5); s.ln(x, (yH + yL) / 2 + 26, x, yL, '#92400e', 2.5)
    lab(s, x, yL + 34, '120 Ω', '#92400e', 'middle', 18, 'bold')
for i, x in enumerate((210, 400, 590)):
    s.box(x - 75, 90, 150, 76, [f'Node {i + 1}', ['Drive', 'I/O module', 'Sensor'][i]], L, A2, size=17)
    s.ln(x - 15, 166, x - 15, yH, RED, 3); dot(s, x - 15, yH, RED)
    s.ln(x + 15, 166, x + 15, yL, '#111827', 3); dot(s, x + 15, yL, '#111827')
lab(s, 400, 384, 'Short stubs, line topology', GREY, 'middle', 17)
s.box(240, 400, 320, 70, ['Power off check:', 'about 60 Ω across H and L'], '#ffffff', A, size=17)
s.box(30, 490, 740, 56, ['About 120 Ω measured means one terminator is missing'], A, A2, '#ffffff', 17)
fig(slug, 'can-bus-wiring-120-ohm-termination-diagram',
    'CAN bus wiring diagram with CAN_H, CAN_L, three nodes and 120 ohm resistors at both ends',
    'Diagram by Instrumentation Blog of a CAN bus line with a CAN_H and CAN_L pair, short node stubs and a 120 Ω terminator at each end, about 60 Ω measured.',
    'What Is CAN Bus?', s.svg())

s = S(600, 'CAN bus arbitration flowchart where the lowest message ID wins without collision')
s.head('CAN Bus Arbitration Flowchart, Lowest ID Wins', A2)
X, W = 40, 340
s.box(X, 60, W, 60, ['1. Bus idle', 'any node may start'], L, A2, size=17)
s.ar(210, 120, 210, 140)
s.box(X, 142, W, 60, ['2. Send next ID bit', 'and read back the bus'], L, A2, size=17)
s.ar(210, 202, 210, 216)
s.dia(210, 266, 320, 96, ['Sent recessive but', 'read dominant?'], '#fff7e6', A2, 17)
s.ar(370, 266, 448, 266, RED, 2.5); lab(s, 408, 256, 'Yes', RED, 'middle', 17, 'bold')
s.box(450, 226, 330, 80, ['Lose gracefully', 'stop sending, become a', 'receiver, retry later'], '#fff1f2', RED, size=17)
s.ar(210, 314, 210, 342); lab(s, 222, 334, 'No', GREEN, 'start', 17, 'bold')
s.dia(210, 390, 300, 90, ['Last ID bit', 'sent?'], '#fff7e6', A2, 17)
s.pl([(60, 390), (22, 390), (22, 172), (38, 172)], GREY, 2.5); lab(s, 40, 380, 'No', GREY, 'middle', 17, 'bold')
s.ar(210, 435, 210, 466); lab(s, 222, 458, 'Yes', GREEN, 'start', 17, 'bold')
s.box(X, 468, W, 64, ['3. Winner sends the frame', 'with no delay'], A, A2, '#ffffff', 17)
s.box(450, 360, 330, 110, ['Dominant bit 0 overwrites', 'recessive bit 1, so the', 'lowest ID has priority'], '#ffffff', A2, size=17)
lab(s, 400, 570, 'No time is lost to collisions, unlike classic Ethernet', A2, 'middle', 17, 'bold')
fig(slug, 'can-bus-arbitration-flowchart',
    'CAN bus arbitration flowchart with dominant and recessive bits, lowest identifier wins',
    'Diagram by Instrumentation Blog of CAN arbitration: nodes send ID bits, read back the bus, and a node reading dominant over its recessive bit stops.',
    'How CAN Bus Arbitration Works', s.svg())

s = S(560, 'CAN bus bit rate versus maximum cable length chart from 1 Mbit per s to 50 kbit per s')
s.head('CAN Bus Bit Rate vs Cable Length Chart', A2)
x0, x1 = 230, 640
rows = [('1 Mbit/s', 40), ('500 kbit/s', 100), ('250 kbit/s', 250), ('125 kbit/s', 500), ('50 kbit/s', 1000)]
for i, (n, m) in enumerate(rows):
    y = 72 + i * 62
    lab(s, 210, y + 30, n, A2, 'end', 18, 'bold')
    w = (x1 - x0) * m / 1000
    rect(s, x0, y + 8, w, 34, A if i % 2 == 0 else '#a78bfa', A2, 1.5, 4)
    lab(s, x0 + w + 10, y + 32, f'about {m} m', INK, 'start', 17, 'bold')
s.ln(x0, 70, x0, 384, INK, 2)
s.box(30, 400, 360, 140, ['Bus load example', '2000 msg/s x 125 bits', '÷ 500000 bit/s x 100', '= 50 percent'], L, A2, size=17)
s.box(410, 400, 360, 140, ['Keep average load', 'below 60 to 70 percent', 'Classic frame: 8 bytes,', 'CAN FD: 64 bytes'], '#ffffff', A2, size=17)
fig(slug, 'can-bus-bit-rate-vs-cable-length-chart',
    'CAN bus bit rate vs cable length chart from 1 Mbit/s down to 50 kbit/s',
    'Diagram by Instrumentation Blog of CAN bus maximum cable length for each bit rate, plus the 50 percent bus load example at 500 kbit/s.',
    'Bit Rate vs Cable Length', s.svg())

# ================= 6. SPD selection =================
slug = 'spd-selection-iec-61643'
A, A2, L = '#b45309', '#78350f', '#fffbeb'
T1, T2, T3 = '#dc2626', '#d97706', '#16a34a'

s = S(560, 'SPD Type 1, Type 2 and Type 3 installation locations in a building with coordination distances')
s.head('Where SPD Type 1, Type 2 and Type 3 Are Installed', A2)
poly(s, [(60, 110), (80, 70), (70, 100), (92, 96), (66, 150), (74, 112)], '#facc15', '#a16207', 2)
lab(s, 76, 178, 'Lightning', '#a16207', 'middle', 17, 'bold')
lab(s, 76, 200, '50 to 200 kA', '#a16207', 'middle', 17)
s.ln(110, 140, 686, 140, INK, 4)
for x, n, c, loc, up in [(170, 'Type 1', T1, 'Main board', 'Up about 3 kV'), (420, 'Type 2', T2, 'Sub board', 'Up about 1.5 kV'), (640, 'Type 3', T3, 'Socket', 'Up about 1.0 kV')]:
    s.box(x - 75, 210, 150, 70, [n, loc], '#ffffff', c, c, 17)
    s.ln(x, 140, x, 210, c, 3); dot(s, x, 140, c)
    lab(s, x, 306, up, c, 'middle', 17, 'bold')
    s.ln(x, 280, x, 288, c, 2)
for xa, xb, t in [(170, 420, 'at least 10 m or 1.5 µH'), (420, 640, 'at least 5 m')]:
    s.ln(xa, 118, xb, 118, GREY, 2, '5 4'); lab(s, (xa + xb) / 2, 108, t, GREY, 'middle', 17, 'bold')
s.box(686, 118, 90, 44, ['Load'], '#e5e7eb', GREY, size=17)
s.ln(640, 104, 686, 104, GREY, 2, '5 4'); lab(s, 663, 90, 'under 10 m', GREY, 'middle', 17, 'bold')
s.box(30, 340, 240, 110, ['Type 1', 'Iimp 12.5 to 100 kA', '10/350 µs, spark gap'], '#fef2f2', T1, size=17)
s.box(280, 340, 240, 110, ['Type 2', 'In 5 to 20 kA', '8/20 µs, MOV'], '#fffbeb', T2, size=17)
s.box(530, 340, 240, 110, ['Type 3', 'Uoc 1 to 10 kV', 'combination wave'], '#f0fdf4', T3, size=17)
s.box(30, 470, 740, 70, ['Up must fall from stage to stage so the upstream', 'SPD conducts first and absorbs most of the energy'], A, A2, '#ffffff', 17)
fig(slug, 'spd-type-1-type-2-type-3-installation-diagram',
    'SPD Type 1, Type 2 and Type 3 installation diagram from main board to socket outlet',
    'Diagram by Instrumentation Blog of Type 1, Type 2 and Type 3 SPDs at the main board, sub board and socket, with 10 m and 5 m coordination distances.',
    'Where Each SPD Type Is Installed in the Building', s.svg())

s = S(600, 'SPD selection flowchart by installation point, lightning risk and Uc rating to IEC 61643')
s.head('SPD Selection Flowchart to IEC 61643 11', A2)
s.box(250, 56, 300, 56, ['Where will the SPD go?'], L, A2, size=18)
s.pl([(400, 112), (400, 130), (140, 130), (140, 150)], A2, 2.5); s.ar(400, 130, 400, 150, A2, 2.5); s.pl([(400, 130), (660, 130), (660, 150)], A2, 2.5)
s.box(30, 152, 220, 60, ['Service entrance', 'or main board'], '#ffffff', A2, size=17)
s.box(290, 152, 220, 60, ['Sub distribution', 'board'], '#ffffff', A2, size=17)
s.box(550, 152, 220, 60, ['Equipment or', 'socket outlet'], '#ffffff', A2, size=17)
s.ar(140, 212, 140, 330, A2, 2.5)
s.ar(400, 212, 400, 228, A2, 2.5)
s.dia(400, 276, 260, 92, ['Lightning risk', 'on supply?'], '#fff7e6', A2, 17)
s.ar(270, 276, 246, 334, T1, 2.5); lab(s, 236, 296, 'Yes', T1, 'end', 17, 'bold')
s.ar(400, 322, 400, 330, A2, 2.5); lab(s, 412, 328, 'No', GREEN, 'start', 17, 'bold')
s.ar(660, 212, 660, 330, A2, 2.5)
s.box(30, 332, 230, 86, ['Type 1', 'Iimp, 10/350 µs', 'plus Type 2 after'], '#fef2f2', T1, size=17)
s.box(290, 332, 220, 86, ['Type 2', 'In and Imax', '8/20 µs'], '#fffbeb', T2, size=17)
s.box(550, 332, 220, 86, ['Type 3', 'only downstream', 'of Type 1 or 2'], '#f0fdf4', T3, size=17)
s.ar(140, 418, 140, 446, A2, 2.5); s.ar(400, 418, 400, 446, A2, 2.5); s.ar(660, 418, 660, 446, A2, 2.5)
s.box(30, 448, 740, 64, ['Check Uc: at least 1.1 x 230 = 253 V, use 275 V or 320 V'], A, A2, '#ffffff', 17)
s.ar(400, 512, 400, 530, A2, 2.5)
s.box(30, 532, 740, 56, ['Coordinate: 10 m to Type 2, 5 m to Type 3, under 10 m to load'], L, A2, size=17)
fig(slug, 'spd-selection-iec-61643-flowchart',
    'SPD selection flowchart by location, lightning risk and Uc rating to IEC 61643',
    'Diagram by Instrumentation Blog of how to choose a Type 1, Type 2 or Type 3 SPD by installation point and lightning risk, then check Uc and coordination.',
    'SPD Selection Tool', s.svg())

s = S(560, 'SPD voltage protection level Up for Type 1, Type 2 and Type 3 with test waveforms compared')
s.head('SPD Type 1 vs Type 2 vs Type 3 Parameters Compared', A2)
ox, oy = 90, 380
s.ln(ox, oy, 470, oy, INK, 2.5); s.ln(ox, oy, ox, 80, INK, 2.5)
def uy(kv): return oy - 70 * kv
for kv in (1, 2, 3, 4):
    s.ln(ox - 8, uy(kv), ox, uy(kv), INK, 2); lab(s, ox - 12, uy(kv) + 6, f'{kv} kV', INK, 'end', 17)
for i, (n, c, lo, hi) in enumerate([('Type 1', T1, 2, 4), ('Type 2', T2, 0.9, 2.5), ('Type 3', T3, 0, 1.5)]):
    x = 130 + i * 115
    rect(s, x, uy(hi), 80, uy(lo) - uy(hi), c, c, 1.5, 4)
    lab(s, x + 40, oy + 28, n, c, 'middle', 18, 'bold')
lab(s, 280, oy + 58, 'Typical Up range, lower protects better', INK, 'middle', 17, 'bold')
lab(s, 168, uy(4) - 10, '2 to 4', T1, 'middle', 17, 'bold')
lab(s, 283, uy(2.5) - 10, '0.9 to 2.5', T2, 'middle', 17, 'bold')
lab(s, 398, uy(1.5) - 10, 'below 1.5', T3, 'middle', 17, 'bold')
card(s, 500, 70, 280, ['*Type 1: 10/350 µs', 'lightning impulse', '*Type 2: 8/20 µs', 'induced or switching surge', '*Type 3: 1.2/50 + 8/20 µs', 'combination wave'], A2, L, 17, 32, 'Test waveform')
s.box(500, 380, 280, 80, ['10/350 µs carries about', '10 x the energy of 8/20 µs'], '#ffffff', A, size=17)
s.box(30, 470, 750, 70, ['Never fit a Type 2 alone at the service entrance:', 'real lightning energy destroys it on the first surge'], A, A2, '#ffffff', 17)
fig(slug, 'spd-type-1-2-3-parameters-comparison-infographic',
    'SPD Up voltage protection level and test waveform comparison for Type 1, 2 and 3',
    'Diagram by Instrumentation Blog comparing typical Up ranges of 2 to 4 kV, 0.9 to 2.5 kV and below 1.5 kV with the 10/350 µs, 8/20 µs and combination wave tests.',
    'Key SPD Parameters Compared', s.svg())

# ================= 7. 4 to 20 mA current loop =================
slug = '4-to-20-ma-current-loop-explained'
A, A2, L = '#0369a1', '#0c4a6e', '#f0f9ff'

s = S(560, '4 to 20 mA current loop wiring with sensor, 2 wire transmitter, junction box, 24 V DC supply and 250 ohm resistor')
s.head('4 to 20 mA Current Loop Wiring Diagram', A2)
s.box(30, 160, 110, 90, ['Sensor', 'RTD or', 'diaphragm'], '#ffffff', A2, size=17)
s.ar(140, 205, 178, 205, A2, 2.5)
s.box(180, 140, 150, 130, ['2 wire', 'transmitter', 'sets the', 'current'], L, A2, size=17)
s.ln(330, 165, 620, 165, RED, 3.5); s.ln(330, 245, 640, 245, INK, 3.5)
rect(s, 410, 130, 90, 150, '#f3f4f6', GREY, 2, 6, '6 4')
lab(s, 455, 306, 'Junction box', GREY, 'middle', 17, 'bold')
for x in (370, 550):
    s.ar(x + 20, 165, x - 20, 165, RED, 2.5); s.ar(x - 20, 245, x + 20, 245, INK, 2.5)
lab(s, 370, 150, '12 mA', RED, 'middle', 17, 'bold'); lab(s, 550, 150, '12 mA', RED, 'middle', 17, 'bold')
lab(s, 550, 274, '12 mA', INK, 'middle', 17, 'bold')
rect(s, 600, 80, 180, 280, '#f8fafc', A2, 2, 8)
lab(s, 690, 106, 'DCS AI card', A2, 'middle', 18, 'bold')
s.box(620, 126, 140, 60, ['24 V DC', 'loop power'], '#ffffff', A2, size=17)
rect(s, 660, 220, 60, 50, '#fde68a', '#92400e', 2, 2)
lab(s, 690, 252, '250 Ω', '#92400e', 'middle', 17, 'bold')
lab(s, 610, 156, '+', RED, 'middle', 20, 'bold'); lab(s, 756, 214, '−', INK, 'middle', 22, 'bold')
s.pl([(640, 245), (640, 204), (690, 204), (690, 220)], INK, 3, False)
s.pl([(690, 270), (690, 300), (740, 300), (740, 186)], INK, 3, False)
lab(s, 690, 334, 'to ADC', A2, 'middle', 17)
s.box(30, 380, 360, 80, ['Cable: 1000 m of 0.5 mm²', 'is about 70 Ω, current unchanged'], '#ffffff', A2, size=17)
s.box(410, 380, 370, 80, ['250 Ω turns 4 mA into 1.000 V', 'and 20 mA into 5.000 V'], '#ffffff', A2, size=17)
s.box(30, 480, 750, 60, ['Same current at every point, so the DCS reads what the transmitter set'], A, A2, '#ffffff', 17)
fig(slug, '4-to-20-ma-current-loop-wiring-diagram',
    '4 to 20 mA current loop wiring diagram with transmitter, junction box and 250 ohm',
    'Diagram by Instrumentation Blog of a two wire 4 to 20 mA loop: sensor, transmitter, junction box and a DCS AI card with 24 V DC and a 250 Ω resistor.',
    'The Complete 4-20 mA Loop: How It All Connects', s.svg())

s = S(580, 'mA to engineering units conversion flowchart for a 4 to 20 mA signal with worked examples')
s.head('Converting mA to Engineering Units Flowchart', A2)
X, W = 30, 380
st = [['1. Read the loop current', 'example 12.000 mA'], ['2. Subtract the live zero', '12 minus 4 = 8 mA'],
      ['3. Divide by the 16 mA span', '8 ÷ 16 = 0.5 = 50 %'], ['4. Multiply by the range span', '0.5 x 200 °C = 100 °C'],
      ['5. Add the LRV', '0 + 100 = 100.0 °C']]
for i, t in enumerate(st):
    y = 60 + i * 96
    s.box(X, y, W, 70, t, L if i < 4 else A, A2, INK if i < 4 else '#ffffff', 17)
    if i < 4: s.ar(X + W / 2, y + 70, X + W / 2, y + 94, A2, 2.5)
card(s, 440, 60, 340, ['% = (mA minus 4) ÷ 16 x 100', 'Value = LRV + (mA minus 4)', '÷ 16 x span'], A2, L, 17, 32, 'Formulas')
card(s, 440, 270, 340, ['0 to 10 bar at 6 bar', 'I = 4 + 16 x 0.6', '*= 13.6 mA'], A2, '#ffffff', 17, 32, 'Reverse example')
lab(s, 610, 450, 'Left example: range', GREY, 'middle', 17)
lab(s, 610, 474, '0 to 200 °C, LRV 0 °C', GREY, 'middle', 17)
fig(slug, '4-to-20-ma-current-loop-ma-to-engineering-units-flowchart',
    'mA to engineering units flowchart: 12 mA on 0 to 200 °C range is 100 °C',
    'Diagram by Instrumentation Blog of the five steps to convert a loop current to an engineering value, plus the 6 bar to 13.6 mA reverse example.',
    'The 4-20 mA Formula: Converting mA to Engineering Units', s.svg())

s = S(560, '4 to 20 mA scale with percent of range and NAMUR NE43 fault and saturation zones')
s.head('4 to 20 mA Scale and NAMUR NE43 Fault Zones', A2)
x0, x1 = 60, 740
def mx(mA): return x0 + (x1 - x0) * mA / 23
y = 200
zones = [(0, 3.6, '#fecaca'), (3.6, 3.8, '#fed7aa'), (4, 20, '#bae6fd'), (20.5, 21, '#fed7aa'), (21, 23, '#fecaca')]
for a, b, c in zones: rect(s, mx(a), y, mx(b) - mx(a), 60, c, GREY, 1, 0)
for mA, p in [(4, '0 %'), (8, '25 %'), (12, '50 %'), (16, '75 %'), (20, '100 %')]:
    s.ln(mx(mA), y - 10, mx(mA), y + 60, A2, 2)
    lab(s, mx(mA), y - 18, f'{mA} mA', A2, 'middle', 17, 'bold'); lab(s, mx(mA), y + 88, p, INK, 'middle', 17)
lab(s, mx(1.8), y + 37, 'Fault', RED, 'middle', 17, 'bold')
lab(s, mx(22), y + 37, 'Fault', RED, 'middle', 17, 'bold')
lab(s, mx(12), 124, 'Normal measurement 4.0 to 20.0 mA', A2, 'middle', 18, 'bold')
table(s, 40, 330, [(210, 'mA'), (250, '0 to 10 bar'), (260, '0 to 200 °C')],
      [['8.000', '2.5 bar', '50.0 °C'], ['16.000', '7.5 bar', '150.0 °C']], A, A2, L, 44, 17)
s.box(40, 470, 720, 70, ['Below 3.6 mA: broken wire or failed transmitter', '20.5 to 21.0 mA: saturated, above 21.0 mA: fault'], '#ffffff', A2, size=17)
fig(slug, '4-to-20-ma-current-loop-namur-ne43-scale-infographic',
    '4 to 20 mA current loop scale with percent of range and NAMUR NE43 fault zones',
    'Diagram by Instrumentation Blog of the 4 to 20 mA scale from 0 to 100 percent with NAMUR NE43 zones below 3.6 mA and above 21.0 mA.',
    'NAMUR NE43: The Standard for Fault Signalling', s.svg())

# ================= 8. Transformer cooling methods =================
slug = 'transformer-cooling-methods-onan-onaf'
A, A2, L = '#4d7c0f', '#365314', '#f7fee7'

s = S(560, 'Oil filled transformer heat flow with windings, rising hot oil, radiator, fans and cool oil return')
s.head('ONAN and ONAF Transformer Cooling Heat Flow Diagram', A2)
rect(s, 60, 90, 300, 380, '#fef3c7', '#92400e', 3, 6)
lab(s, 210, 494, 'Tank filled with mineral oil', '#92400e', 'middle', 17, 'bold')
rect(s, 150, 200, 120, 200, '#9ca3af', GREY, 2, 4)
for yy in range(214, 392, 22):
    s.ln(140, yy, 160, yy, '#b45309', 6); s.ln(260, yy, 280, yy, '#b45309', 6)
lab(s, 210, 296, 'Core', '#ffffff', 'middle', 17, 'bold'); lab(s, 210, 318, 'and', '#ffffff', 'middle', 17, 'bold')
lab(s, 210, 340, 'windings', '#ffffff', 'middle', 17, 'bold')
s.ar(110, 380, 110, 140, RED, 3); s.ar(310, 380, 310, 140, RED, 3)
lab(s, 210, 130, 'Hot oil rises', RED, 'middle', 17, 'bold')
# pipes and radiator
s.ln(360, 120, 450, 120, RED, 6); s.ln(360, 440, 450, 440, BLUE, 6)
for i in range(5):
    x = 450 + i * 22
    rect(s, x, 110, 14, 340, '#e5e7eb', GREY, 1.5, 3)
s.ar(504, 150, 504, 410, BLUE, 3)
lab(s, 504, 96, 'Radiator', A2, 'middle', 17, 'bold')
s.ar(450, 440, 368, 440, BLUE, 3)
lab(s, 400, 470, 'Cool oil returns at the bottom', BLUE, 'start', 17, 'bold')
# fan
circ(s, 650, 280, 50, L, A2, 2.5)
for a in (0, 120, 240):
    r = math.radians(a)
    poly(s, [(650, 280), (650 + 44 * math.cos(r - 0.35), 280 + 44 * math.sin(r - 0.35)), (650 + 44 * math.cos(r + 0.35), 280 + 44 * math.sin(r + 0.35))], A, A2, 1.5)
lab(s, 650, 360, 'Fan for ONAF', A2, 'middle', 17, 'bold')
s.ar(596, 260, 568, 260, A, 3); s.ar(596, 300, 568, 300, A, 3)
s.box(600, 90, 180, 110, ['ONAN', 'oil and air', 'natural'], '#ffffff', A2, size=17)
s.box(600, 380, 180, 70, ['ONAF', 'air forced'], A, A2, '#ffffff', 17)
fig(slug, 'transformer-cooling-methods-onan-onaf-heat-flow-diagram',
    'Transformer cooling methods diagram: hot oil rises, cools in radiators, fans add ONAF cooling',
    'Diagram by Instrumentation Blog of heat flow in an oil filled transformer: hot oil rises from the windings, cools down the radiator and returns at the tank bottom.',
    'Heat Flow Inside an Oil Filled Transformer', s.svg())

s = S(580, 'Reading a transformer cooling code letter by letter with ONAF as the example')
s.head('How to Read a Transformer Cooling Code, ONAF', A2)
steps = [('O', '1. Internal medium', 'O mineral oil, K high fire', 'point liquid, L no fire point'),
         ('N', '2. Internal circulation', 'N natural, F forced,', 'D directed through windings'),
         ('A', '3. External medium', 'A air, W water', ''),
         ('F', '4. External circulation', 'N natural convection,', 'F forced by fans or pumps')]
for i, (letter, h, l1, l2) in enumerate(steps):
    y = 60 + i * 110
    circ(s, 80, y + 40, 36, A, A2, 2.5); lab(s, 80, y + 50, letter, '#ffffff', 'middle', 28, 'bold')
    lines = [h, l1] + ([l2] if l2 else [])
    s.box(140, y, 400, 80, lines, L, A2, size=17)
    if i < 3: s.ar(80, y + 76, 80, y + 108, A2, 2.5)
s.box(570, 60, 210, 190, ['ONAF =', 'oil natural,', 'air forced', 'fans blow across', 'the radiators'], A, A2, '#ffffff', 17)
s.box(570, 270, 210, 120, ['ONAN =', 'no fans or', 'pumps at all'], '#ffffff', A2, size=17)
s.box(570, 410, 210, 110, ['IEC 60076 2,', 'IEEE C57.12.00,', 'old code FA'], '#ffffff', GREY, size=17)
lab(s, 340, 560, 'Dual nameplate ratings such as ONAN/ONAF match cooling stages', A2, 'middle', 17, 'bold')
fig(slug, 'transformer-cooling-methods-code-letters-flowchart',
    'Transformer cooling code decoding flowchart, ONAF read letter by letter as oil natural air forced',
    'Diagram by Instrumentation Blog of the four letters of an IEC 60076 transformer cooling code: internal medium, internal circulation, external medium and external circulation.',
    '4 Letters of a Cooling Code', s.svg())

s = S(560, 'Transformer loss at 10 MVA ONAN and 12.5 MVA ONAF with fan stage rating increases')
s.head('Transformer Loss and Cooling Stage Rating Example', A2)
card(s, 25, 60, 360, ['Total loss = P0 + Pk x (S ÷ Sr)²', 'P0 = 8 kW, Pk = 60 kW', 'At 10 MVA: 8 + 60 x 1²', '*= 68 kW'], A2, L, 17, 32, '10 MVA ONAN')
card(s, 415, 60, 360, ['(12.5 ÷ 10)² = 1.5625', '8 + 60 x 1.5625', 'Load up 25 percent', '*= 101.75 kW'], A2, L, 17, 32, '12.5 MVA ONAF')
ox, oy = 70, 410
def ly(kw): return oy - kw * 1.2
s.ln(ox, oy, 380, oy, INK, 2)
for x, kw, c, t in [(120, 68, A, '68 kW'), (250, 101.75, RED, '101.75 kW')]:
    rect(s, x, ly(kw), 90, oy - ly(kw), c, c, 1.5, 3); lab(s, x + 45, ly(kw) - 8, t, c, 'middle', 17, 'bold')
lab(s, 165, oy + 26, '10 MVA', INK, 'middle', 17); lab(s, 295, oy + 26, '12.5 MVA', INK, 'middle', 17)
table(s, 410, 270, [(150, 'Size'), (110, 'Stage 1'), (105, 'Stage 2')],
      [['Under 2500 kVA', '+15 %', 'none'], ['2500 to 10000', '+25 %', 'none'], ['Over 10000 kVA', '+33 %', '+67 %']], A, A2, L, 44, 17)
s.box(25, 470, 750, 70, ['About 50 percent more heat for 25 percent more load, so', 'the fan stage must run above the ONAN rating'], A, A2, '#ffffff', 17)
fig(slug, 'transformer-cooling-methods-loss-rating-infographic',
    'Transformer loss 68 kW at 10 MVA ONAN versus 101.75 kW at 12.5 MVA ONAF',
    'Diagram by Instrumentation Blog of the loss formula with P0 8 kW and Pk 60 kW, giving 68 kW at 10 MVA and 101.75 kW at 12.5 MVA, plus fan stage gains.',
    'Transformer Loss and Heat Formula', s.svg())

# ================= 9. IPsec protocol =================
slug = 'ipsec-protocol'
A, A2, L = '#4338ca', '#312e81', '#eef2ff'

s = S(540, 'IPsec site to site VPN tunnel between a remote RTU site and the SCADA control room carrying Modbus and DNP3')
s.head('IPsec Protocol Site to Site VPN for Modbus and DNP3', A2)
rect(s, 20, 70, 220, 290, '#f8fafc', GREY, 2, 10, '6 4'); lab(s, 130, 96, 'Remote RTU site', GREY, 'middle', 18, 'bold')
s.box(40, 116, 180, 64, ['RTU or PLC', 'Modbus, DNP3'], '#ffffff', A2, size=17)
s.ar(130, 180, 130, 236, A2, 2.5); lab(s, 140, 214, 'plain text', RED, 'start', 17, 'bold')
s.box(40, 238, 180, 70, ['IPsec gateway', 'firewall'], A, A2, '#ffffff', 17)
rect(s, 560, 70, 220, 290, '#f8fafc', GREY, 2, 10, '6 4'); lab(s, 670, 96, 'Control room', GREY, 'middle', 18, 'bold')
s.box(580, 116, 180, 64, ['SCADA', 'server'], '#ffffff', A2, size=17)
s.ar(670, 236, 670, 182, A2, 2.5); lab(s, 680, 214, 'plain text', RED, 'start', 17, 'bold')
s.box(580, 238, 180, 70, ['IPsec gateway', 'firewall'], A, A2, '#ffffff', 17)
rect(s, 220, 256, 360, 34, L, A, 3, 17)
lab(s, 400, 279, 'ESP tunnel mode, encrypted', A2, 'middle', 17, 'bold')
lab(s, 400, 236, 'WAN or public internet', GREY, 'middle', 17, 'bold')
s.box(235, 316, 330, 50, ['Observer sees two gateways only'], '#ffffff', GREY, size=17)
s.box(20, 390, 370, 130, ['Why it fits OT', 'No change to RTU or PLC', 'firmware: encryption runs at', 'the network layer'], L, A2, size=17)
s.box(410, 390, 370, 130, ['Ports to allow', 'UDP 500: IKE', 'UDP 4500: NAT traversal', 'IP protocol 50: ESP'], '#ffffff', A2, size=17)
fig(slug, 'ipsec-protocol-site-to-site-vpn-scada-diagram',
    'IPsec protocol site to site VPN diagram between RTU site and SCADA control room',
    'Diagram by Instrumentation Blog of an IPsec tunnel between two gateways that protects Modbus and DNP3 traffic from a remote RTU site to the SCADA server.',
    'Why OT Networks Lean on IPsec for Modbus and DNP3', s.svg())

s = S(600, 'IKE flowchart for setting up an IPsec tunnel with Phase 1, NAT detection and Phase 2')
s.head('How IKE Sets Up an IPsec Tunnel Flowchart', A2)
X, W = 30, 380
s.box(X, 58, W, 64, ['1. Start IKE on UDP 500', 'gateways exchange proposals'], L, A2, size=17)
s.ar(220, 122, 220, 140)
s.box(X, 142, W, 72, ['2. Phase 1: authenticate peers', 'agree algorithms, secure channel'], L, A2, size=17)
s.ar(220, 214, 220, 230)
s.dia(220, 276, 300, 88, ['NAT device', 'detected?'], '#fff7e6', A2, 17)
s.ar(370, 276, 448, 276, A2, 2.5); lab(s, 408, 266, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(450, 240, 330, 72, ['Move to UDP 4500', 'ESP wrapped in UDP'], '#ffffff', A, size=17)
s.ar(220, 320, 220, 350); lab(s, 232, 340, 'No', RED, 'start', 17, 'bold')
s.box(X, 352, W, 64, ['ESP stays as raw', 'IP protocol 50'], '#ffffff', A2, size=17)
s.pl([(615, 312), (615, 448), (412, 448)], A2, 2.5)
s.ar(220, 416, 220, 430)
s.box(X, 432, W, 72, ['3. Phase 2: build the SA pair,', 'traffic selectors, optional PFS'], L, A2, size=17)
s.ar(220, 504, 220, 520)
s.box(X, 522, W, 60, ['4. Data flows, rekey on interval'], A, A2, '#ffffff', 17)
s.box(450, 60, 330, 120, ['IKEv2 finishes Phase 1', 'in 4 messages, IKEv1', 'Main Mode needs 6'], '#ffffff', A2, size=17)
s.box(450, 480, 330, 100, ['Each SA is one way;', 'the SPI picks the key', 'for every packet'], L, A2, size=17)
fig(slug, 'ipsec-protocol-ike-tunnel-setup-flowchart',
    'IKE Phase 1 and Phase 2 flowchart with NAT traversal on UDP 4500 in IPsec',
    'Diagram by Instrumentation Blog of IKE tunnel setup: Phase 1 on UDP 500, NAT detection and a move to UDP 4500, then Phase 2 security associations.',
    'How Internet Key Exchange Sets Up the Tunnel', s.svg())

s = S(560, 'IPsec ESP packet structure in tunnel mode and transport mode showing which parts are encrypted')
s.head('What IPsec ESP Encrypts: Tunnel vs Transport Mode', A2)
def seg(s, x, y, w, t, fill, stroke=A2, tc=INK):
    rect(s, x, y, w, 56, fill, stroke, 2, 0)
    for i, ln in enumerate(t): lab(s, x + w / 2, y + 24 + i * 22, ln, tc, 'middle', 17, 'bold' if i == 0 else 'normal')
ENC = '#c7d2fe'
lab(s, 30, 86, 'Original packet', A2, 'start', 18, 'bold')
seg(s, 30, 98, 150, ['IP header', 'internal'], '#ffffff'); seg(s, 180, 98, 150, ['TCP or UDP', 'ports'], '#ffffff'); seg(s, 330, 98, 200, ['Data', 'Modbus, DNP3'], '#ffffff')
lab(s, 30, 200, 'Tunnel mode', A2, 'start', 18, 'bold')
seg(s, 30, 212, 120, ['New IP', 'gateways'], '#ffffff'); seg(s, 150, 212, 90, ['ESP', 'SPI'], L)
seg(s, 240, 212, 110, ['IP header', 'internal'], ENC); seg(s, 350, 212, 110, ['TCP or', 'UDP'], ENC); seg(s, 460, 212, 110, ['Data'], ENC)
seg(s, 570, 212, 100, ['Trailer', 'padding'], ENC); seg(s, 670, 212, 100, ['ESP', 'auth'], L)
s.ln(240, 284, 670, 284, A, 3); lab(s, 455, 306, 'encrypted', A, 'middle', 17, 'bold')
lab(s, 30, 354, 'Transport mode', A2, 'start', 18, 'bold')
seg(s, 30, 366, 150, ['IP header', 'visible'], '#ffffff'); seg(s, 180, 366, 90, ['ESP', 'SPI'], L)
seg(s, 270, 366, 130, ['TCP or', 'UDP'], ENC); seg(s, 400, 366, 130, ['Data'], ENC); seg(s, 530, 366, 120, ['Trailer', 'padding'], ENC); seg(s, 650, 366, 100, ['ESP', 'auth'], L)
s.ln(270, 438, 650, 438, A, 3); lab(s, 460, 460, 'encrypted', A, 'middle', 17, 'bold')
rect(s, 600, 100, 24, 24, ENC, A2, 2, 0); lab(s, 632, 118, 'Encrypted part', INK, 'start', 17)
s.box(30, 480, 740, 64, ['Tunnel mode hides internal hosts, ports and data: the one', 'that matters for a plant site to site VPN'], A, A2, '#ffffff', 17)
fig(slug, 'ipsec-protocol-esp-packet-tunnel-vs-transport-infographic',
    'IPsec ESP packet structure in tunnel mode versus transport mode with encrypted fields',
    'Diagram by Instrumentation Blog of an original packet and its ESP form in tunnel and transport mode, showing the new IP header, SPI, encrypted part and trailer.',
    'What Actually Gets Encrypted Inside a Packet', s.svg())

# ================= 10. Diaphragm vs piston actuator =================
slug = 'diaphragm-actuator-vs-piston-actuator'
A, A2, L = '#c2410c', '#7c2d12', '#fff7ed'

def spring_v(s, x, y1, y2, w, c, n=7):
    st = (y2 - y1) / n
    pts = [(x, y1)] + [(x + (w if i % 2 == 0 else -w), y1 + st * (i + 0.5)) for i in range(n)] + [(x, y2)]
    s.pl(pts, c, 2.5, False)

s = S(580, 'Diaphragm actuator and piston actuator cross section with spring, stem, air port and seals')
s.head('Diaphragm Actuator vs Piston Actuator Cross Section', A2)
# diaphragm actuator
lab(s, 200, 76, 'Diaphragm actuator', A2, 'middle', 19, 'bold')
s.raw(f'<path d="M50 200 Q200 90 350 200 Z" fill="#fde68a" stroke="{A2}" stroke-width="2.5"/>')
s.raw(f'<path d="M50 200 Q200 310 350 200 Z" fill="#ffffff" stroke="{A2}" stroke-width="2.5"/>')
s.ln(50, 200, 350, 200, '#111827', 5)
rect(s, 130, 204, 140, 12, '#9ca3af', GREY, 1.5, 2)
spring_v(s, 200, 216, 290, 22, '#15803d')
s.ln(200, 290, 200, 410, INK, 6)
s.ln(200, 120, 200, 98, BLUE, 4); lab(s, 212, 106, 'Air, up to 4 bar', BLUE, 'start', 17, 'bold')
lab(s, 200, 172, 'Large area', A2, 'middle', 17, 'bold')
s.ln(80, 204, 80, 318, GREY, 1.5); lab(s, 30, 340, 'Rubber diaphragm', INK, 'start', 17)
lab(s, 250, 270, 'Spring', '#15803d', 'start', 17, 'bold')
lab(s, 212, 390, 'Stem', INK, 'start', 17, 'bold')
# piston actuator
lab(s, 600, 76, 'Piston actuator', A2, 'middle', 19, 'bold')
rect(s, 540, 100, 120, 260, '#f3f4f6', A2, 3, 4)
rect(s, 544, 104, 112, 70, '#fde68a', '#fde68a', 0, 0)
rect(s, 544, 174, 112, 22, '#9ca3af', GREY, 2, 2)
s.ln(544, 180, 544, 190, RED, 6); s.ln(656, 180, 656, 190, RED, 6)
spring_v(s, 600, 196, 350, 18, '#15803d', 9)
s.ln(600, 360, 600, 410, INK, 6)
s.ln(600, 100, 600, 84, BLUE, 4)
lab(s, 676, 120, 'Air, 2.8 to', BLUE, 'start', 17, 'bold'); lab(s, 676, 142, '8.3 bar', BLUE, 'start', 17, 'bold')
lab(s, 676, 192, 'Piston seals', RED, 'start', 17, 'bold')
lab(s, 676, 280, 'Spring or', '#15803d', 'start', 17, 'bold'); lab(s, 676, 302, 'double acting', '#15803d', 'start', 17, 'bold')
lab(s, 612, 400, 'Stem', INK, 'start', 17, 'bold')
lab(s, 600, 150, 'Small area', A2, 'middle', 17, 'bold')
s.box(30, 430, 360, 130, ['Diaphragm', 'Low friction, good precision', 'Stroke under about 4 in', 'Inherent spring return'], L, A2, size=17)
s.box(410, 430, 360, 130, ['Piston', 'Higher thrust, longer stroke', 'Stiff, fast response', 'Seal friction: use a positioner'], L, A2, size=17)
fig(slug, 'diaphragm-actuator-vs-piston-actuator-cross-section-diagram',
    'Diaphragm actuator vs piston actuator cross section with spring, stem, seals and air supply',
    'Diagram by Instrumentation Blog comparing a diaphragm actuator with a large area at up to 4 bar and a piston actuator with seals at 2.8 to 8.3 bar.',
    'Diaphragm vs Piston Actuator', s.svg())

s = S(600, 'Control valve actuator selection flowchart for choosing a diaphragm or piston actuator')
s.head('Diaphragm or Piston Actuator Selection Flowchart', A2)
s.box(30, 56, 360, 60, ['Size thrust at maximum', 'shutoff pressure'], L, A2, size=17)
s.ar(210, 116, 210, 132)
s.dia(210, 180, 320, 92, ['Thrust beyond', 'about 125 kN?'], '#fff7e6', A2, 17)
s.ar(370, 180, 448, 180, A2, 2.5); lab(s, 408, 170, 'Yes', GREEN, 'middle', 17, 'bold')
s.ar(210, 226, 210, 250); lab(s, 222, 244, 'No', RED, 'start', 17, 'bold')
s.dia(210, 298, 320, 92, ['Stroke longer', 'than about 4 in?'], '#fff7e6', A2, 17)
s.ar(370, 298, 448, 298, A2, 2.5); lab(s, 408, 288, 'Yes', GREEN, 'middle', 17, 'bold')
s.ar(210, 344, 210, 368); lab(s, 222, 362, 'No', RED, 'start', 17, 'bold')
s.dia(210, 416, 320, 92, ['Pulsating service,', 'high precision?'], '#fff7e6', A2, 17)
s.ar(370, 416, 448, 416, A2, 2.5); lab(s, 408, 406, 'Yes', GREEN, 'middle', 17, 'bold')
s.ar(210, 462, 210, 486); lab(s, 222, 480, 'No', RED, 'start', 17, 'bold')
s.box(30, 488, 360, 70, ['Diaphragm actuator', 'lower cost, the default'], A, A2, '#ffffff', 17)
s.box(450, 150, 330, 300, ['Piston actuator', '', 'higher thrust and', 'longer stroke,', 'stiff against the', 'waterbed effect,', 'always with a positioner'], '#ffffff', A2, size=17)
s.box(450, 488, 330, 70, ['Both need a positioner', 'for a 4 to 20 mA signal'], L, A2, size=17)
fig(slug, 'diaphragm-actuator-vs-piston-actuator-selection-flowchart',
    'Piston actuator or diaphragm actuator selection flowchart by thrust, stroke and precision',
    'Diagram by Instrumentation Blog of how to choose a control valve actuator: check thrust at shutoff, stroke length and pulsating service before defaulting to a diaphragm.',
    'Sizing Considerations in Practice', s.svg())

s = S(560, 'Force comparison of a 14 inch diaphragm at 35 psi and a same size piston at 150 psi using F = P x A')
s.head('Diaphragm vs Piston Actuator Force, F = P x A', A2)
card(s, 25, 60, 360, ['F = P x A', '14 in diameter: A ≈ 153.9 in²', '*Diaphragm: 35 psi x A', '*≈ 5,388 lb', '*Piston: 150 psi x A', '*≈ 23,091 lb'], A2, L, 17, 32, 'Same footprint')
ox, oy = 450, 420
def fy(lb): return oy - lb / 25000 * 300
s.ln(ox, oy, 770, oy, INK, 2)
for x, lb, c, t, n in [(480, 5388, '#fb923c', '5,388 lb', 'Diaphragm'), (630, 23091, A, '23,091 lb', 'Piston')]:
    rect(s, x, fy(lb), 110, oy - fy(lb), c, A2, 1.5, 3)
    lab(s, x + 55, fy(lb) - 10, t, A2, 'middle', 18, 'bold'); lab(s, x + 55, oy + 26, n, INK, 'middle', 17, 'bold')
lab(s, 610, 80, 'Over 4 times the force', A2, 'middle', 18, 'bold')
table(s, 25, 330, [(180, 'Actuator'), (200, 'Air pressure')], [['Diaphragm', 'up to 4 bar'], ['Piston', '2.8 to 8.3 bar']], A, A2, L, 44, 17)
s.box(25, 476, 750, 64, ['Higher pressure on the same area, not a larger actuator,', 'is where the piston gets its extra thrust'], A, A2, '#ffffff', 17)
fig(slug, 'diaphragm-actuator-vs-piston-actuator-force-comparison-infographic',
    'Actuator force comparison: diaphragm 5,388 lb at 35 psi versus piston 23,091 lb at 150 psi',
    'Diagram by Instrumentation Blog of F equals P times A for a 14 inch footprint: a diaphragm at 35 psi gives about 5,388 lb and a piston at 150 psi about 23,091 lb.',
    'Force Comparison at Equal Footprint', s.svg())

main()
