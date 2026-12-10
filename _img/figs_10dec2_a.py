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

# ================= 1. HART IP =================
slug = 'hart-ip-protocol-explained'
A, A2, L = '#0f766e', '#134e4a', '#f0fdfa'

s = S(560, 'HART IP network architecture with host, firewall, WirelessHART gateway, HART multiplexer and Ethernet APL instruments')
s.head('HART IP Network Architecture in a Plant', A2)
s.box(250, 54, 300, 66, ['Asset management host', 'HART IP client'], L, A2, size=17)
s.ar(400, 120, 400, 146)
s.box(230, 148, 340, 52, ['Firewall: allow port 5094 only'], '#ffffff', RED, size=17)
s.ln(400, 200, 400, 236, A2, 3)
s.ln(140, 236, 660, 236, A2, 5)
lab(s, 150, 226, 'Plant Ethernet', A2, 'start', 17, 'bold')
for x in (140, 400, 660): s.ar(x, 236, x, 266, A2)
s.box(30, 268, 220, 72, ['WirelessHART', 'gateway'], L, A2, size=17)
s.box(290, 268, 220, 72, ['HART multiplexer', 'HART IP server'], L, A2, size=17)
s.box(550, 268, 220, 72, ['Ethernet APL switch', '10 Mb/s, 10BASE T1L'], L, A2, size=17)
# wireless devices
for i, x in enumerate((60, 140, 220)):
    s.ln(140, 340, x, 400, A, 2, '5,5')
    circ(s, x, 414, 16, '#ffffff', A2, 2.5)
lab(s, 140, 460, 'Wireless field', INK, 'middle', 17)
lab(s, 140, 482, 'devices', INK, 'middle', 17)
# multiplexer loops
for x in (320, 400, 480):
    s.ln(x, 340, x, 398, INK, 2.5)
    rect(s, x - 22, 398, 44, 32, '#ffffff', A2, 2.5, 6)
lab(s, 400, 460, '4 to 20 mA HART', INK, 'middle', 17)
lab(s, 400, 482, 'loops, 1200 bit/s', INK, 'middle', 17)
# APL spurs
for x in (600, 720):
    s.ln(x, 340, x, 398, A, 4)
    circ(s, x, 414, 16, L, A2, 2.5)
lab(s, 660, 460, 'APL instruments', INK, 'middle', 17)
lab(s, 660, 482, 'spur up to 200 m', INK, 'middle', 17)
s.box(60, 500, 680, 46, ['Same HART commands end to end, only the transport becomes IP'], A, A2, '#ffffff', 17)
fig(slug, 'hart-ip-network-architecture-gateway-multiplexer-apl-diagram',
    'HART IP network diagram with host, firewall port 5094, gateway, multiplexer and Ethernet APL',
    'Diagram by Instrumentation Blog of a HART IP network where a host reaches WirelessHART gateways, HART multiplexers and Ethernet APL instruments through port 5094.',
    'Where HART IP Is Used in Plants', s.svg())

s = S(540, 'HART IP session sequence: session initiate on port 5094, port handover, TLS or DTLS handshake, HART commands, keep alive and close')
s.head('HART IP Session Steps on UDP and TCP Port 5094', A2)
steps = [('1. Session initiate', 'Client request to port 5094'), ('2. Port handover', 'Over UDP the server moves port'),
         ('3. Secure handshake', 'TLS or DTLS, key or password'), ('4. HART commands', 'Normal command and reply frames'),
         ('5. Keep alive and close', 'Session timers, clean close')]
notes = {0: ['Firewall must pass', 'port 5094'], 2: ['TLS and DTLS 1.2, 1.3', 'AES 128 and SHA 2'], 3: ['PV, SV, TV and QV', 'stay the same'], 4: ['Audit log keeps', 'the last 128 sessions']}
for i, (a, b) in enumerate(steps):
    y = 60 + i * 92
    s.box(40, y, 400, 66, [a, b], L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 4: s.ar(240, y + 66, 240, y + 90)
    if i in notes:
        s.ln(440, y + 33, 486, y + 33, A, 2, '5,4')
        s.box(488, y + 3, 280, 60, notes[i], '#ffffff', A, size=17, bold_first=False)
lab(s, 400, 528, 'Inside every frame sits an ordinary HART command', A2, 'middle', 18, 'bold')
fig(slug, 'hart-ip-port-5094-session-sequence-flowchart',
    'HART IP session flowchart on port 5094 with TLS handshake, HART commands and close',
    'Diagram by Instrumentation Blog of a HART IP session: request to port 5094, UDP port handover, TLS or DTLS handshake, HART command frames and a clean close.',
    'How HART IP Works on UDP and TCP Port 5094', s.svg())

s = S(560, 'HART IP versus loop HART transfer time: 1000 kB takes 111.1 min at 1200 bit/s and 0.80 s at 10 Mb/s')
s.head('HART IP vs Loop HART: Data Transfer Time', A2)
s.box(110, 52, 580, 52, ['Time (s) = Data (kB) × 1000 × 8 ÷ Bit rate'], L, A2, size=18)
card(s, 25, 124, 360, ['8,000,000 bits ÷ 1200', '= 6666.7 s', '*111.1 minutes'], A2, '#ffffff', 18, 34, 'Loop HART, 1200 bit/s')
card(s, 415, 124, 360, ['8,000,000 bits ÷ 10,000,000', '= 0.80 s', '*under one second'], A2, L, 18, 34, 'HART IP on APL, 10 Mb/s')
lab(s, 400, 318, 'Data = 1000 kB = 8,000,000 bits', INK, 'middle', 18)
s.box(170, 336, 460, 62, ['Speed ratio = 10,000,000 ÷ 1200', 'about 8333 times faster'], A, A2, '#ffffff', 18)
card(s, 25, 418, 750, ['500 instruments × 5 min = 2500 min, about 41 h on the loop', '*About 30 s for the same data at 10 Mb/s'], A2, L, 18, 32, 'Commissioning example')
fig(slug, 'hart-ip-vs-hart-loop-transfer-time-infographic',
    'HART IP vs loop HART transfer time: 111.1 min versus 0.80 s for 1000 kB',
    'Diagram by Instrumentation Blog of the transfer time formula: 1000 kB needs 111.1 minutes at 1200 bit/s but 0.80 s at 10 Mb/s, about 8333 times faster.',
    'Data Transfer Time Formula', s.svg())

# ================= 2. What is reactance =================
slug = 'what-is-reactance'
A, A2, L = '#4338ca', '#312e81', '#eef2ff'

s = S(470, 'Reactance phasor diagrams: current lags voltage by 90 degrees in an inductor and leads by 90 degrees in a capacitor')
s.head('Reactance Phasor Diagrams: Inductor and Capacitor', A2)
rect(s, 25, 56, 365, 400, L, A2, 2, 12); rect(s, 410, 56, 365, 400, '#ffffff', A2, 2, 12)
lab(s, 207, 88, 'Pure inductor', A2, 'middle', 19, 'bold'); lab(s, 207, 114, 'XL = 2πfL', INK, 'middle', 18)
lab(s, 592, 88, 'Pure capacitor', A2, 'middle', 19, 'bold'); lab(s, 592, 114, 'Xc = 1 ÷ (2πfC)', INK, 'middle', 18)
# inductor phasors
ox, oy = 100, 200
s.ar(ox, oy, 320, oy, A2, 3.5); lab(s, 330, oy + 6, 'V', A2, 'start', 20, 'bold')
s.ar(ox, oy, ox, 370, RED, 3.5); lab(s, ox + 12, 372, 'I', RED, 'start', 20, 'bold')
arc(s, f'M{ox+55},{oy} A55,55 0 0 1 {ox},{oy+55}', A, 2)
lab(s, ox + 52, oy + 56, '90°', A, 'start', 18, 'bold')
dot(s, ox, oy, INK, 5)
lab(s, 207, 412, 'Current lags voltage', RED, 'middle', 18, 'bold'); lab(s, 207, 436, 'by 90 degrees', RED, 'middle', 18, 'bold')
# capacitor phasors
ox, oy = 485, 360
s.ar(ox, oy, 705, oy, A2, 3.5); lab(s, 715, oy + 6, 'V', A2, 'start', 20, 'bold')
s.ar(ox, oy, ox, 150, GREEN, 3.5); lab(s, ox + 12, 160, 'I', GREEN, 'start', 20, 'bold')
arc(s, f'M{ox+55},{oy} A55,55 0 0 0 {ox},{oy-55}', A, 2)
lab(s, ox + 52, oy - 50, '90°', A, 'start', 18, 'bold')
dot(s, ox, oy, INK, 5)
lab(s, 592, 412, 'Current leads voltage', GREEN, 'middle', 18, 'bold'); lab(s, 592, 436, 'by 90 degrees', GREEN, 'middle', 18, 'bold')
fig(slug, 'what-is-reactance-inductor-capacitor-phasor-diagram',
    'What is reactance phasor diagram showing current lagging in an inductor and leading in a capacitor',
    'Diagram by Instrumentation Blog of reactance phasors: in a pure inductor current lags voltage by 90 degrees, in a pure capacitor current leads voltage by 90 degrees.',
    'Capacitive Circuit Phasor Diagram', s.svg())

s = S(560, 'Reactance calculation flowchart with capacitive reactance 265.3 ohm at 60 Hz and inductive reactance 31.4 ohm at 50 Hz')
s.head('How to Calculate Capacitive and Inductive Reactance', A2)
s.box(200, 56, 400, 52, ['1. Identify the component'], L, A2, size=18)
s.ar(400, 108, 400, 124)
s.dia(400, 168, 240, 84, ['Capacitor?'], '#fff7e6', A2, 18)
s.pl([(280, 168), (200, 168), (200, 214)], INK); lab(s, 240, 158, 'Yes', GREEN, 'middle', 17, 'bold')
s.pl([(520, 168), (600, 168), (600, 214)], INK); lab(s, 560, 158, 'No', RED, 'middle', 17, 'bold')
s.box(30, 216, 340, 74, ['2. Xc = 1 ÷ (2πfC)', 'C in farads, 10 µF = 0.00001 F'], '#ffffff', A2, size=17)
s.box(430, 216, 340, 74, ['2. XL = 2πfL', 'L in henries, 100 mH = 0.1 H'], '#ffffff', A2, size=17)
s.ar(200, 290, 200, 312); s.ar(600, 290, 600, 312)
s.box(30, 314, 340, 104, ['3. Example', 'f = 60 Hz, C = 10 µF', 'Xc = 1 ÷ (2π × 60 × 0.00001)', '= 265.3 Ω'], L, A2, size=17)
s.box(430, 314, 340, 104, ['3. Example', 'f = 50 Hz, L = 0.1 H', 'XL = 2 × 3.14 × 50 × 0.1', '= 31.4 Ω'], L, A2, size=17)
s.pl([(200, 418), (200, 448), (390, 448)], INK, 2.5, False); s.pl([(600, 418), (600, 448), (410, 448)], INK, 2.5, False)
s.ar(400, 448, 400, 470)
s.box(110, 472, 580, 64, ['4. Check the trend', 'Xc falls and XL rises as frequency rises'], A, A2, '#ffffff', 17)
fig(slug, 'what-is-reactance-formula-calculation-flowchart',
    'Reactance formula flowchart: capacitive reactance 265.3 ohm at 60 Hz, inductive 31.4 ohm',
    'Diagram by Instrumentation Blog of the reactance calculation steps with Xc = 1 ÷ (2πfC) giving 265.3 Ω and XL = 2πfL giving 31.4 Ω.',
    'Reactance Formulas', s.svg())

s = S(560, 'Reactance vs frequency graph for 10 microfarad and 100 millihenry: Xc falls, XL rises, resonance at 159 Hz and 100 ohm')
s.head('Reactance vs Frequency: Xc Falls, XL Rises', A2)
X0, XW, Y0, YH = 100, 420, 470, 380
fx = lambda f: X0 + f / 1000 * XW
fy = lambda v: Y0 - v / 700 * YH
s.ln(X0, Y0, X0 + XW + 10, Y0, INK, 2); s.ln(X0, Y0, X0, 80, INK, 2)
for f in (0, 250, 500, 750, 1000):
    s.ln(fx(f), Y0, fx(f), Y0 + 7, INK, 2); lab(s, fx(f), Y0 + 27, str(f), INK, 'middle', 17)
for v in (200, 400, 600):
    s.ln(X0 - 7, fy(v), X0, fy(v), INK, 2); lab(s, X0 - 12, fy(v) + 6, str(v), INK, 'end', 17)
    s.ln(X0, fy(v), X0 + XW, fy(v), '#e5e7eb', 1)
lab(s, X0 - 12, Y0 + 6, '0', INK, 'end', 17)
lab(s, 310, Y0 + 52, 'Frequency, Hz', INK, 'middle', 17, 'bold')
lab(s, 112, 82, 'Reactance, Ω', INK, 'start', 17, 'bold')
s.pl([(fx(0), fy(0)), (fx(1000), fy(628.3))], RED, 3.5, False)
pts = [(fx(f), fy(15915 / f)) for f in range(25, 1001, 5)]
s.pl([(round(a, 1), round(b, 1)) for a, b in pts], GREEN, 3.5, False)
for f, v, c in ((60, 265.3, GREEN), (1000, 15.9, GREEN), (60, 37.7, RED), (1000, 628.3, RED)): dot(s, fx(f), fy(v), c, 6)
lab(s, 380, 200, 'XL, 100 mH', RED, 'end', 18, 'bold')
lab(s, 150, 150, 'Xc, 10 µF', GREEN, 'start', 18, 'bold')
fr = 159.2; dot(s, fx(fr), fy(100), A2, 7)
s.ln(fx(fr), fy(100), 250, 140, A2, 1.5, '4,4')
lab(s, 250, 128, 'Resonance 159 Hz, 100 Ω', A2, 'start', 17, 'bold')
card(s, 548, 80, 232, ['Xc at 60 Hz: 265 Ω', 'Xc at 1 kHz: 16 Ω', 'XL at 60 Hz: 37.7 Ω', 'XL at 1 kHz: 628 Ω'], A2, L, 18, 36, '10 µF and 100 mH')
s.box(548, 330, 232, 140, ['At resonance', 'Xc equals XL and', 'they cancel, only', 'resistance remains'], '#ffffff', A, size=17)
fig(slug, 'what-is-reactance-vs-frequency-graph-infographic',
    'Reactance vs frequency graph: capacitive reactance falls and inductive reactance rises with frequency',
    'Diagram by Instrumentation Blog of reactance against frequency for 10 µF and 100 mH, with values at 60 Hz and 1 kHz and the 159 Hz resonance point.',
    'Reactance vs Frequency', s.svg())

# ================= 3. Thermowell 45 degree =================
slug = 'thermowell-45-degree-angle-installation'
A, A2, L = '#b45309', '#78350f', '#fffbeb'

def well(s, x1, y1, x2, y2):
    s.raw(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{A2}" stroke-width="18" stroke-linecap="round"/>')
    s.raw(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#d1d5db" stroke-width="10" stroke-linecap="round"/>')

s = S(540, 'Thermowell installation angles: 90 degree radial, 45 degree into the flow and 0 degree axial at an elbow')
s.head('Thermowell Installation Angles: 90°, 45° and Axial', A2)
for x0 in (20, 285, 550):
    rect(s, x0, 190, 230 if x0 < 550 else 210, 120, '#e0f2fe', '#e0f2fe', 0, 0)
for x0 in (20, 285):
    s.ln(x0, 190, x0 + 230, 190, INK, 4); s.ln(x0, 310, x0 + 230, 310, INK, 4)
    s.ar(x0 + 10, 280, x0 + 70, 280, BLUE, 3); lab(s, x0 + 12, 270, 'V', BLUE, 'start', 18, 'bold')
# panel 1
rect(s, 125, 150, 30, 40, '#ffffff', INK, 2.5); well(s, 140, 140, 140, 262)
lab(s, 135, 80, '90°, radial', A2, 'middle', 19, 'bold')
# panel 2
poly(s, [(430, 160), (452, 182), (432, 202), (410, 180)], '#ffffff', INK, 2)
well(s, 441, 171, 368, 244)
arc(s, 'M468,190 A40,40 0 0 0 441,166', A, 2)
lab(s, 400, 80, '45°, into flow', A2, 'middle', 19, 'bold')
lab(s, 478, 172, '45°', A, 'start', 17, 'bold')
# panel 3: elbow, flow turns up
x0 = 550
rect(s, 640, 110, 120, 80, '#e0f2fe', '#e0f2fe', 0, 0)
s.ln(x0, 310, 760, 310, INK, 4); s.ln(x0, 190, 640, 190, INK, 4)
s.ln(640, 190, 640, 110, INK, 4); s.ln(760, 310, 760, 110, INK, 4)
s.ar(x0 + 10, 280, x0 + 70, 280, BLUE, 3); lab(s, x0 + 12, 270, 'V', BLUE, 'start', 18, 'bold')
s.ar(700, 230, 700, 150, BLUE, 3)
rect(s, 760, 236, 30, 30, '#ffffff', INK, 2.5); well(s, 780, 251, 610, 251)
lab(s, 665, 80, '0°, axial at elbow', A2, 'middle', 19, 'bold')
for x, ls in ((135, ['V effective = V', 'Full cross flow', 'Highest f_w']),
              (400, ['V effective = 0.707V', 'Cross flow cut 29%', 'f_w 29% lower']),
              (665, ['V effective = 0', 'No cross flow', 'No vortex shedding'])):
    for i, t in enumerate(ls): lab(s, x, 350 + i * 28, t, A2 if i == 0 else INK, 'middle', 17, 'bold' if i == 0 else 'normal')
s.box(80, 450, 640, 66, ['Wake frequency f_w = S × V effective ÷ d', 'S = 0.22, V effective = V × sin θ'], L, A2, size=18)
fig(slug, 'thermowell-installation-angle-90-45-axial-diagram',
    'Thermowell installation angle diagram comparing 90 degree, 45 degree and axial elbow mounting',
    'Diagram by Instrumentation Blog of thermowell installation angles: at 90 degrees full velocity acts on the stem, at 45 degrees 0.707V, and axial mounting has no cross flow.',
    'Three Thermowell Installation Angles Compared', s.svg())

s = S(600, 'ASME PTC 19.3 TW thermowell resonance check flowchart with 90 degree fail at 50 Hz and 45 degree pass at 35.4 Hz')
s.head('Thermowell Resonance Check to ASME PTC 19.3 TW', A2)
s.box(170, 54, 400, 54, ['1. V eff = V × sin θ'], L, A2, size=18)
s.ar(370, 108, 370, 130)
s.box(170, 132, 400, 54, ['2. f_w = 0.22 × V eff ÷ d'], L, A2, size=18)
s.ar(370, 186, 370, 208)
s.box(170, 210, 400, 54, ['3. f_n from U length, bore, material'], L, A2, size=17)
s.ar(370, 264, 370, 280)
s.dia(370, 328, 260, 96, ['f_w ÷ f_n', 'below 0.8?'], '#fff7e6', A2, 18)
s.ar(370, 376, 370, 398); lab(s, 382, 394, 'Yes', GREEN, 'start', 17, 'bold')
s.box(170, 400, 400, 46, ['Pass, safe from resonance'], '#ecfdf5', GREEN, size=18)
s.ar(500, 328, 588, 328); lab(s, 540, 318, 'No', RED, 'middle', 17, 'bold')
s.box(590, 290, 190, 76, ['Set 45° or', 'redesign well'], '#ffffff', RED, size=17, bold_first=False)
s.pl([(685, 290), (685, 81), (572, 81)], INK)
card(s, 20, 466, 370, ['V = 5 m/s, d = 0.022 m', 'f_w = 0.22 × 5 ÷ 0.022 = 50 Hz', '*50 ÷ 55 = 0.91, FAIL'], A2, '#ffffff', 17, 28, 'At 90°, f_n = 55 Hz')
card(s, 410, 466, 370, ['V eff = 0.707 × 5 = 3.54 m/s', 'f_w = 0.22 × 3.54 ÷ 0.022 = 35.4 Hz', '*35.4 ÷ 55 = 0.64, PASS'], A2, L, 17, 28, 'At 45°, same thermowell')
fig(slug, 'thermowell-asme-ptc-19-3-tw-resonance-check-flowchart',
    'Thermowell resonance check flowchart to ASME PTC 19.3 TW with 90 and 45 degree example',
    'Diagram by Instrumentation Blog of the ASME PTC 19.3 TW resonance check: at 90 degrees the ratio is 0.91 and fails, at 45 degrees it is 0.64 and passes.',
    'ASME PTC 19.3 TW Thermo-well Resonance Check', s.svg())

s = S(560, 'Thermowell wake frequency versus installation angle for 5 m/s and 0.022 m tip: 50, 35.4, 25 and 0 Hz')
s.head('Thermowell Wake Frequency vs Installation Angle', A2)
B0, k = 420, 5.8
s.ln(110, B0, 660, B0, INK, 2.5)
s.ln(110, B0 - 55 * k, 660, B0 - 55 * k, RED, 2, '8,5'); lab(s, 668, B0 - 55 * k + 6, 'f_n = 55 Hz', RED, 'start', 17, 'bold')
s.ln(110, B0 - 44 * k, 660, B0 - 44 * k, A, 2, '8,5'); lab(s, 668, B0 - 44 * k + 6, 'Limit 44 Hz', A, 'start', 17, 'bold')
for x, ang, fac, fw in ((185, '90°', 'V eff = 1.000V', 50.0), (325, '45°', 'V eff = 0.707V', 35.4), (465, '30°', 'V eff = 0.500V', 25.0), (605, '0°', 'V eff = 0', 0.0)):
    if fw > 0:
        rect(s, x - 45, B0 - fw * k, 90, fw * k, A if fw < 44 else RED, A2, 2, 4)
        lab(s, x, B0 - 16, f'{fw:g} Hz', '#ffffff', 'middle', 18, 'bold')
    else:
        lab(s, x, B0 - 12, '0 Hz', A2, 'middle', 18, 'bold')
    lab(s, x, B0 + 28, ang, A2, 'middle', 19, 'bold')
    lab(s, x, B0 + 52, fac, INK, 'middle', 17)
s.box(60, 488, 680, 56, ['f_w = 0.22 × V × sin θ ÷ d, V = 5 m/s, d = 0.022 m'], L, A2, size=18)
fig(slug, 'thermowell-wake-frequency-strouhal-number-infographic',
    'Thermowell wake frequency chart by installation angle using Strouhal number 0.22',
    'Diagram by Instrumentation Blog of thermowell wake frequency at 90, 45, 30 and 0 degrees for 5 m/s, showing 50 Hz failing and 35.4 Hz passing against 55 Hz.',
    'The Engineering Physics: Strouhal Number and Wake Frequency', s.svg())

# ================= 4. Conductivity to TDS =================
slug = 'conductivity-to-tds-conversion'
A, A2, L = '#0369a1', '#0c4a6e', '#f0f9ff'

s = S(520, 'Conductivity to TDS measurement chain from conductivity cell and temperature sensor to 25 degree compensation, k factor and DCS')
s.head('Conductivity to TDS Measurement Chain', A2)
rect(s, 30, 190, 230, 90, '#e0f2fe', '#e0f2fe', 0, 0)
s.ln(30, 190, 260, 190, INK, 4); s.ln(30, 280, 260, 280, INK, 4)
s.ar(40, 262, 100, 262, BLUE, 3); lab(s, 42, 238, 'Water', BLUE, 'start', 17, 'bold')
rect(s, 120, 110, 90, 80, '#ffffff', A2, 2.5, 6)
s.ln(140, 190, 140, 245, INK, 5); s.ln(165, 190, 165, 245, INK, 5)
rect(s, 184, 190, 14, 40, A, A2, 2, 3)
lab(s, 165, 90, 'Conductivity cell', A2, 'middle', 17, 'bold')
lab(s, 220, 310, 'Electrodes and', INK, 'middle', 17); lab(s, 220, 332, 'temperature sensor', INK, 'middle', 17)
s.ln(210, 140, 330, 140, INK, 2.5)
s.box(332, 80, 200, 120, ['Transmitter', 'EC T = 1200 µS/cm', 'T = 32 °C'], L, A2, size=17)
s.ar(532, 140, 578, 140)
s.box(580, 80, 200, 120, ['Compensate', 'α = 2 % per °C', 'to 25 °C'], '#ffffff', A2, size=17)
s.pl([(680, 200), (680, 348), (120, 348)], INK, 2.5, False); s.ar(120, 348, 120, 368)
s.box(20, 370, 200, 96, ['EC25', '1200 ÷ 1.14', '= 1053 µS/cm'], L, A2, size=17)
s.ar(220, 418, 272, 418)
s.box(274, 370, 232, 96, ['TDS = k × EC25', '0.65 × 1053', '= 684 mg/L'], A, A2, '#ffffff', 17)
s.ar(506, 418, 548, 418)
s.box(550, 370, 230, 96, ['To DCS', '4 to 20 mA signal,', 'k is a multiplier'], '#ffffff', A, size=17)
lab(s, 400, 500, 'Always report the k factor beside the TDS value', A2, 'middle', 18, 'bold')
fig(slug, 'conductivity-to-tds-measurement-chain-diagram',
    'Conductivity to TDS measurement chain from conductivity cell to 25 °C compensation and k factor',
    'Diagram by Instrumentation Blog of the conductivity to TDS chain: 1200 µS/cm at 32 °C is compensated to 1053 µS/cm and multiplied by k = 0.65 to give 684 mg/L.',
    'What Is Conductivity to TDS Conversion?', s.svg())

s = S(600, 'How to convert conductivity to TDS in five steps: measure EC, correct to 25 degrees, pick k, multiply and report')
s.head('How to Convert Conductivity to TDS in 5 Steps', A2)
steps = [('1. Measure EC', 'Read EC and temperature together'), ('2. Correct to 25 °C', 'EC25 = EC T ÷ [1 + α (T minus 25)]'),
         ('3. Pick k', 'From the table or a lab test'), ('4. Multiply', 'TDS mg/L = k × EC25 µS/cm'), ('5. Report', 'Write the k factor beside TDS')]
ex = ['1200 µS/cm at 32 °C', '1 + 0.02 × 7 = 1.14, so 1053', 'k = 0.65, natural water', '0.65 × 1053 = 684 mg/L', '684 mg/L, k = 0.65']
for i, (a, b) in enumerate(steps):
    y = 80 + i * 88
    s.box(30, y, 420, 66, [a, b], L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 4: s.ar(240, y + 66, 240, y + 86)
    s.ln(450, y + 33, 478, y + 33, A, 2, '5,4')
    s.box(480, y + 6, 300, 54, [ex[i]], '#ffffff', A, size=17, bold_first=False)
lab(s, 630, 70, 'Solved example', A2, 'middle', 17, 'bold')
s.box(30, 522, 750, 62, ['Skip step 2 and 0.65 × 1200 = 780 mg/L', 'about 14 % too high'], A, A2, '#ffffff', 17)
fig(slug, 'conductivity-to-tds-conversion-steps-flowchart',
    'Conductivity to TDS conversion flowchart with temperature compensation and 684 mg/L example',
    'Diagram by Instrumentation Blog of the five conversion steps with the solved example: 1200 µS/cm at 32 °C becomes 1053 µS/cm and 684 mg/L at k = 0.65.',
    'How to Convert Conductivity to TDS', s.svg())

s = S(560, 'TDS factor k by dissolved salt: NaCl 0.49, Na2SO4 0.67, CaSO4 0.74, NaHCO3 0.91, and 1000 microsiemens per cm in ppm')
s.head('TDS Factor k by Dissolved Salt', A2)
X0, k = 200, 480
for i, (nm, v) in enumerate((('NaCl', 0.49), ('Na2SO4', 0.67), ('CaSO4', 0.74), ('NaHCO3', 0.91))):
    y = 70 + i * 54
    lab(s, X0 - 14, y + 26, nm, A2, 'end', 18, 'bold')
    rect(s, X0, y + 4, v * k, 34, A if i % 2 == 0 else '#38bdf8', A2, 2, 4)
    lab(s, X0 + v * k + 10, y + 27, f'k = {v:.2f}', INK, 'start', 18, 'bold')
s.ln(X0, 66, X0, 290, INK, 2)
lab(s, 400, 320, 'Heavier, less mobile ions carry less current per mg, so k rises', INK, 'middle', 17)
lab(s, 400, 362, '1000 µS/cm at 25 °C shows as', A2, 'middle', 19, 'bold')
for i, (kk, v) in enumerate((('k = 0.5', '500 mg/L'), ('k = 0.65', '650 mg/L'), ('k = 0.7', '700 mg/L'))):
    s.box(30 + i * 255, 378, 230, 74, [kk, v], L if i != 1 else A, A2, '#ffffff' if i == 1 else A2, 18)
s.box(30, 470, 740, 66, ['IS 10500 desirable limit 500 mg/L', 'about 770 µS/cm at k = 0.65'], '#ffffff', A, size=17)
fig(slug, 'conductivity-to-tds-k-factor-chart-infographic',
    'Conductivity to TDS k factor chart by salt and 1000 µS/cm converted to ppm',
    'Diagram by Instrumentation Blog of TDS factors for NaCl, Na2SO4, CaSO4 and NaHCO3, and how 1000 µS/cm reads 500, 650 or 700 mg/L by k.',
    'What Is the TDS Factor?', s.svg())

# ================= 5. Neutral conductor sizing =================
slug = 'neutral-conductor-sizing-harmonics'
A, A2, L = '#b91c1c', '#7f1d1d', '#fef2f2'

s = S(580, 'Triplen harmonics in a 3 phase 4 wire circuit: fundamentals cancel in the neutral while third harmonics add to 46.8 A')
s.head('Why Triplen Harmonics Add in the Neutral', A2)
circ(s, 75, 165, 44, L, A2, 2.5); lab(s, 75, 171, 'Source', A2, 'middle', 17, 'bold')
for y, ph, c in ((90, 'R', '#b45309'), (140, 'Y', '#ca8a04'), (190, 'B', BLUE)):
    s.pl([(75, 121), (75, 90), (560, 90)] if y == 90 else [(111, y), (560, y)], c, 3.5, False)
    lab(s, 135, y - 8, ph, c, 'start', 18, 'bold')
    lab(s, 340, y - 8, 'Ib = 39 A, I3 = 15.6 A', INK, 'middle', 17)
s.pl([(560, 250), (75, 250), (75, 209)], A, 5)
lab(s, 135, 242, 'N', A, 'start', 18, 'bold')
lab(s, 340, 242, 'In = 3 × 15.6 = 46.8 A', A, 'middle', 18, 'bold')
s.box(562, 70, 218, 200, ['Nonlinear loads', 'SMPS units', 'LED drivers', 'Small UPS', 'h = 40 %'], L, A2, size=17)
import math as _m
def waves(x0, y0, w, amp, ph_list, cols, harm=1, wd=3):
    for ph, c in zip(ph_list, cols):
        pts = [(round(x0 + t / 360 * w, 1), round(y0 - amp * _m.sin(_m.radians(harm * (t - ph))), 1)) for t in range(0, 361, 6)]
        s.pl(pts, c, wd, False)
rect(s, 20, 296, 370, 230, '#ffffff', A2, 2, 10); rect(s, 410, 296, 370, 230, L, A2, 2, 10)
lab(s, 205, 324, 'Fundamentals, 120° apart', A2, 'middle', 18, 'bold')
s.ln(45, 420, 365, 420, '#9ca3af', 1.5)
waves(45, 420, 320, 50, (0, 120, 240), ('#b45309', '#ca8a04', BLUE))
lab(s, 205, 508, 'Sum in neutral = 0', INK, 'middle', 18, 'bold')
lab(s, 595, 324, 'Third harmonics, in step', A2, 'middle', 18, 'bold')
s.ln(435, 405, 755, 405, '#9ca3af', 1.5)
waves(435, 405, 320, 60, (0,), (A,), 3, 2.5)
waves(435, 405, 320, 20, (0,), (INK,), 3, 3)
lab(s, 595, 492, 'Dark: I3 of each phase, red: sum', INK, 'middle', 17)
lab(s, 595, 518, 'In = 3 × I3', A, 'middle', 18, 'bold')
fig(slug, 'neutral-conductor-sizing-triplen-harmonics-diagram',
    'Neutral conductor sizing diagram showing third harmonic currents adding in a 3 phase 4 wire neutral',
    'Diagram by Instrumentation Blog of a 3 phase 4 wire circuit where fundamentals cancel but third harmonics add, so 15.6 A per phase gives 46.8 A in the neutral.',
    'Why Triplen Harmonics Add in the Neutral', s.svg())

s = S(620, 'Neutral conductor sizing step by step flowchart with IEC 60364 5 52 Annex E bands and reduction factors')
s.head('Neutral Conductor Sizing Step by Step', A2)
s.box(170, 52, 460, 50, ['1. List linear and nonlinear loads'], L, A2, size=17)
s.ar(400, 102, 400, 118)
s.box(170, 120, 460, 50, ['2. Estimate third harmonic content h'], L, A2, size=17)
s.ar(400, 170, 400, 186)
s.box(170, 188, 460, 50, ['3. Neutral current In = 3 × h × Ib'], L, A2, size=17)
s.ln(400, 238, 400, 256, INK, 2.5); s.ln(107, 256, 693, 256, INK, 2.5)
bands = [('0 to 15 %', 'Size on Ib', 'factor 1.0'), ('15 to 33 %', 'Size on Ib', '÷ 0.86'), ('33 to 45 %', 'Size on In', '÷ 0.86'), ('Above 45 %', 'Size on In', 'factor 1.0')]
for i, b in enumerate(bands):
    x = 15 + i * 195
    s.ar(x + 92, 256, x + 92, 280)
    s.box(x, 282, 185, 96, list(b), '#ffffff' if i in (0, 3) else L, A2, size=17)
    s.ln(x + 92, 378, x + 92, 398, INK, 2.5)
s.ln(107, 398, 693, 398, INK, 2.5); s.ar(400, 398, 400, 418)
s.box(170, 420, 460, 50, ['4. Apply ambient and grouping factors'], L, A2, size=17)
s.ar(400, 470, 400, 486)
s.box(170, 488, 460, 50, ['5. Verify voltage drop and protection'], L, A2, size=17)
lab(s, 400, 576, 'Annex E bands apply to 4 core and 5 core cables', A2, 'middle', 18, 'bold')
lab(s, 400, 602, 'with all conductors the same size', A2, 'middle', 18, 'bold')
fig(slug, 'neutral-conductor-sizing-annex-e-steps-flowchart',
    'Neutral conductor sizing flowchart with IEC Annex E harmonic bands and 0.86 factor',
    'Diagram by Instrumentation Blog of the sizing steps: find third harmonic content, compute In = 3 × h × Ib, pick the Annex E band, then apply other factors.',
    'Neutral Conductor Sizing Step by Step', s.svg())

s = S(580, 'Neutral current versus third harmonic content In = 3 h Ib with Annex E bands and examples 54.42 A and 45.35 A')
s.head('Neutral Current vs Third Harmonic Content', A2)
PX, PW, PB, PH = 90, 432, 480, 330
hx = lambda h: PX + h / 60 * PW
ry = lambda r: PB - r / 1.8 * PH
for (h1, h2), fc in (((0, 15), '#ffffff'), ((15, 33), L), ((33, 45), '#fee2e2'), ((45, 60), '#fecaca')):
    rect(s, hx(h1), ry(1.8), hx(h2) - hx(h1), PH, fc, fc, 0, 0)
for (h1, h2), t, row in (((0, 15), 'Ib ÷ 1.0', 0), ((15, 33), 'Ib ÷ 0.86', 1), ((33, 45), 'In ÷ 0.86', 0), ((45, 60), 'In ÷ 1.0', 1)):
    lab(s, (hx(h1) + hx(h2)) / 2, 108 + row * 26, t, A2, 'middle', 17, 'bold')
s.ln(PX, PB, PX + PW, PB, INK, 2); s.ln(PX, PB, PX, ry(1.8), INK, 2)
for h in (0, 15, 33, 45, 60):
    s.ln(hx(h), PB, hx(h), PB + 7, INK, 2); lab(s, hx(h), PB + 27, str(h), INK, 'middle', 17)
for r in (0.6, 1.2, 1.8):
    s.ln(PX - 7, ry(r), PX, ry(r), INK, 2); lab(s, PX - 12, ry(r) + 6, f'{r:.1f}', INK, 'end', 17)
lab(s, PX - 12, PB + 6, '0', INK, 'end', 17)
s.ln(PX, ry(1.0), PX + PW, ry(1.0), GREY, 2, '6,5'); lab(s, PX + PW - 4, ry(1.0) + 22, 'In = Ib', GREY, 'end', 17, 'bold')
s.pl([(hx(0), ry(0)), (hx(60), ry(1.8))], A, 3.5, False)
lab(s, hx(38), ry(1.45), 'In ÷ Ib = 3h', A, 'end', 18, 'bold')
dot(s, hx(20), ry(0.6), A2, 7); dot(s, hx(40), ry(1.2), A2, 7)
lab(s, hx(20) - 12, ry(0.6) - 10, '20 %, 0.6', A2, 'end', 17, 'bold')
lab(s, hx(40) - 12, ry(1.2) - 10, '40 %, 1.2', A2, 'end', 17, 'bold')
lab(s, 306, PB + 56, 'Ratio In ÷ Ib vs third harmonic h, % of Ib', INK, 'middle', 17, 'bold')
card(s, 548, 64, 232, ['Ib = 39 A, h = 40 %', 'In = 46.8 A', '*46.8 ÷ 0.86', '*= 54.42 A'], A2, L, 17, 34, 'Example 1')
card(s, 548, 290, 232, ['Ib = 39 A, h = 20 %', 'In = 23.4 A', '*39 ÷ 0.86', '*= 45.35 A'], A2, '#ffffff', 17, 34, 'Example 2')
fig(slug, 'neutral-conductor-sizing-harmonic-current-chart-infographic',
    'Neutral current vs third harmonic chart with IEC Annex E bands and two cable sizing examples',
    'Diagram by Instrumentation Blog of neutral to phase current ratio 3h across the Annex E bands, with 40 percent giving 54.42 A and 20 percent giving 45.35 A.',
    '4 Proven Rules From IEC 60364 5 52 Annex E', s.svg())

# ================= 6. Valve positioner troubleshooting =================
slug = 'valve-positioner-troubleshooting'
A, A2, L = '#15803d', '#14532d', '#f0fdf4'

def num2(s, x, y, n): num(s, x, y, n, A, 15)
s = S(580, 'Valve positioner troubleshooting check points on the signal, air supply, output, solenoid, feedback linkage and valve stem')
s.head('Valve Positioner Troubleshooting Check Points', A2)
s.box(20, 64, 170, 70, ['DCS AO card', '4 to 20 mA'], L, A2, size=17)
s.ln(190, 99, 330, 99, INK, 3); lab(s, 260, 90, 'Signal, HART', INK, 'middle', 17)
s.box(330, 60, 190, 110, ['Positioner', 'I/P and relay'], L, A2, size=18)
num2(s, 305, 130, 1)
s.box(20, 200, 150, 50, ['Air header'], '#ffffff', A2, size=17)
s.ln(170, 225, 210, 225, BLUE, 3)
s.box(210, 200, 120, 50, ['Filter reg'], '#ffffff', A2, size=17)
num2(s, 270, 188, 2)
s.pl([(330, 225), (380, 225), (380, 172)], BLUE, 3)
s.pl([(520, 115), (580, 115)], BLUE, 3, False)
num2(s, 545, 92, 3)
s.box(580, 92, 120, 46, ['Solenoid'], '#ffffff', A2, size=17)
num2(s, 715, 115, 4)
s.pl([(640, 138), (640, 196)], BLUE, 3)
s.raw(f'<path d="M560,250 Q640,180 720,250 Z" fill="{L}" stroke="{A2}" stroke-width="2.5"/>')
lab(s, 640, 240, 'Actuator', A2, 'middle', 17, 'bold')
s.ln(640, 250, 640, 430, INK, 5)
s.pl([(640, 330), (460, 330), (460, 172)], A, 3, False, '7,5')
lab(s, 548, 320, 'Feedback arm', A, 'middle', 17, 'bold')
num2(s, 432, 250, 5)
poly(s, [(590, 430), (640, 460), (590, 490)], '#ffffff', A2); poly(s, [(690, 430), (640, 460), (690, 490)], '#ffffff', A2)
s.ln(540, 460, 590, 460, INK, 6); s.ln(690, 460, 780, 460, INK, 6)
lab(s, 640, 520, 'Valve', A2, 'middle', 17, 'bold')
num2(s, 670, 390, 6)
items = ['1  Terminals: at least 4.0 mA and 10 V', '2  Supply 0.3 bar above need, max 10 bar', '3  Output pressure follows the mA',
         '4  Solenoid not tripped', '5  Arm: no slip, right pin hole', '6  Handwheel, stem, packing free']
rect(s, 20, 286, 410, 236, '#ffffff', A2, 2, 10)
for i, t in enumerate(items): lab(s, 36, 318 + i * 36, t, INK, 'start', 17)
fig(slug, 'valve-positioner-troubleshooting-check-points-diagram',
    'Valve positioner troubleshooting diagram of signal, air supply, solenoid, feedback arm and valve checks',
    'Diagram by Instrumentation Blog of the six positioner check points: loop current and voltage, supply air, output pressure, solenoid, feedback arm and the valve stem.',
    'What Is Valve Positioner Troubleshooting?', s.svg())

s = S(620, 'Valve positioner not moving troubleshooting flowchart: signal, loop voltage, supply air, output pressure and stem checks')
s.head('Valve Not Moving: Positioner Fault Finding Flow', A2)
qs = [(['At least 4.0 mA', 'at terminals?'], 'Fix AO card or wiring'), (['10 V or more', 'at 20 mA?'], 'Cut resistance or raise V'),
      (['Supply steady,', '0.3 bar spare?'], 'Fix regulator, tubing, leaks'), (['Output follows', 'the mA signal?'], ['I/P, relay, wet air', 'or solenoid tripped']),
      (['Stem moves', 'with output?'], ['Handwheel, seized', 'stem or tight packing'])]
for i, (q, fx) in enumerate(qs):
    cy = 98 + i * 94
    s.dia(270, cy, 300, 76, q, '#fff7e6' if i % 2 == 0 else L, A2, 17)
    s.ar(420, cy, 498, cy); lab(s, 458, cy - 8, 'No', RED, 'middle', 17, 'bold')
    s.box(500, cy - 28, 280, 56, fx if isinstance(fx, list) else [fx], '#ffffff', RED, size=17, bold_first=False)
    s.ar(270, cy + 38, 270, cy + 56 if i < 4 else cy + 58); lab(s, 282, cy + 54, 'Yes', GREEN, 'start', 17, 'bold')
s.box(60, 536, 420, 62, ['Check linkage, then auto calibrate', 'and run a five point test'], A, A2, '#ffffff', 17)
fig(slug, 'valve-positioner-troubleshooting-not-moving-flowchart',
    'Valve positioner troubleshooting flowchart for a valve that does not move on signal',
    'Diagram by Instrumentation Blog of the positioner fault finding order: current, loop voltage, supply air, output pressure, then stem and linkage checks.',
    'Positioner Not Responding to 4 to 20 mA Signal', s.svg())

s = S(560, 'Valve positioner loop voltage budget: 15.19 V available normally and 9.93 V behind a 250 ohm barrier against 10 V needed')
s.head('Positioner Loop Voltage Budget at 21.05 mA', A2)
X0, k = 190, 30
def seg(x, y, v, fc, t, tc='#ffffff'):
    rect(s, x, y, v * k, 50, fc, A2, 1.5, 0)
    if t: lab(s, x + v * k / 2, y + 31, t, tc, 'middle', 17, 'bold')
    return x + v * k
lab(s, X0 - 12, 128, 'Normal loop', A2, 'end', 18, 'bold')
x = seg(X0, 98, 15.19, A, '15.19 V available'); x = seg(x, 98, 2.3, '#9ca3af', '2.3'); seg(x, 98, 1.01, '#f59e0b', '')
lab(s, x + 15, 90, '1.01', INK, 'middle', 17)
lab(s, X0 - 12, 238, 'With barrier', A2, 'end', 18, 'bold')
x = seg(X0, 208, 9.93, RED, '9.93 V'); x = seg(x, 208, 2.3, '#9ca3af', '2.3'); seg(x, 208, 6.27, '#f59e0b', '6.27', INK)
s.ln(X0 + 10 * k, 76, X0 + 10 * k, 282, INK, 2.5, '7,5')
lab(s, X0 + 10 * k, 304, 'Positioner needs 10 V', INK, 'middle', 17, 'bold')
lab(s, X0, 304, '0 V', INK, 'middle', 17); lab(s, X0 + 18.5 * k, 304, '18.5 V', INK, 'middle', 17)
lab(s, 290, 336, 'Grey: HART filter drop', GREY, 'middle', 17); lab(s, 560, 336, 'Amber: cable and barrier drop', '#b45309', 'middle', 17)
card(s, 20, 356, 370, ['Cable 48 Ω × 0.02105 = 1.01 V', '18.5 minus 2.3 minus 1.01', '*= 15.19 V, margin 5.19 V'], A2, L, 17, 30, 'Normal loop')
card(s, 410, 356, 370, ['(48 + 250) × 0.02105 = 6.27 V', '18.5 minus 2.3 minus 6.27', '*= 9.93 V, short by 0.07 V'], A2, '#ffffff', 17, 30, 'Behind a 250 Ω barrier')
fig(slug, 'valve-positioner-troubleshooting-loop-voltage-budget-infographic',
    'Positioner loop voltage budget showing 15.19 V normally and 9.93 V behind a barrier',
    'Diagram by Instrumentation Blog of the loop voltage at a positioner: 18.5 V minus 2.3 V and cable drop leaves 15.19 V, but a 250 Ω barrier leaves only 9.93 V.',
    'Valve Positioner Troubleshooting Calculator for Loop Voltage', s.svg())

# ================= 7. Historian data compression =================
slug = 'historian-data-compression-swinging-door'
A, A2, L = '#0e7490', '#164e63', '#ecfeff'

def sig(t): return 0 if t <= 3 else (t - 3 if t <= 11 else 8)
s = S(560, 'Deadband versus swinging door historian compression on a ramp: deadband stores five points, swinging door stores three')
s.head('Deadband vs Swinging Door on a Ramp Signal', A2)
for px, title, stored, note in ((20, 'Deadband, band 1.5', [0, 5, 7, 9, 11], ['5 values stored,', 'one each time the band is crossed']),
                               (410, 'Swinging door', [0, 3, 11], ['3 values stored,', 'only the corners of the ramp'])):
    rect(s, px, 56, 370, 400, L if px > 100 else '#ffffff', A2, 2, 10)
    lab(s, px + 185, 86, title, A2, 'middle', 19, 'bold')
    gx = lambda t: px + 30 + t / 14 * 310
    gy = lambda v: 330 - v / 8 * 190
    s.ln(gx(0), gy(0) + 14, gx(14), gy(0) + 14, INK, 2)
    lab(s, gx(14), gy(0) + 40, 'time', INK, 'end', 17)
    s.pl([(round(gx(t), 1), round(gy(sig(t)), 1)) for t in stored], A, 3, False)
    for t in range(15):
        st = t in stored
        circ(s, round(gx(t), 1), round(gy(sig(t)), 1), 7 if st else 4.5, A2 if st else '#ffffff', A2, 2)
    for i, n in enumerate(note): lab(s, px + 185, 400 + i * 26, n, INK, 'middle', 17, 'bold' if i == 0 else 'normal')
lab(s, 120, 486, 'Filled dot: archived value', A2, 'start', 17, 'bold')
lab(s, 120, 512, 'Open dot: raw sample, discarded', INK, 'start', 17)
lab(s, 450, 486, 'Line: trend rebuilt by', A, 'start', 17, 'bold')
lab(s, 450, 512, 'straight line interpolation', INK, 'start', 17)
fig(slug, 'historian-data-compression-deadband-vs-swinging-door-diagram',
    'Historian data compression diagram comparing deadband and swinging door on a ramp signal',
    'Diagram by Instrumentation Blog of a ramp signal where deadband compression archives a value at each band crossing while the swinging door keeps only the ramp corners.',
    'Deadband Versus Swinging Door Compression', s.svg())

s = S(600, 'Swinging door algorithm flowchart: hinge at the last archived value, doors at plus and minus CompDev, archive the previous held value when doors cross')
s.head('How the Swinging Door Algorithm Works', A2)
s.box(80, 54, 440, 54, ['1. Last archived value is the hinge'], L, A2, size=17)
s.ar(300, 108, 300, 126)
s.box(80, 128, 440, 54, ['2. Open doors at plus and minus CompDev'], L, A2, size=17)
s.ar(300, 182, 300, 200)
s.box(80, 202, 440, 54, ['3. New value arrives, doors narrow'], L, A2, size=17)
s.ar(300, 256, 300, 268)
s.dia(300, 320, 360, 100, ['One line still fits', 'inside both doors?'], '#fff7e6', A2, 17)
s.ar(480, 320, 578, 320); lab(s, 528, 310, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(580, 284, 200, 72, ['Hold it,', 'store nothing'], '#ffffff', GREEN, size=17, bold_first=False)
s.pl([(680, 284), (680, 229), (522, 229)], INK)
s.ar(300, 370, 300, 394); lab(s, 312, 390, 'No', RED, 'start', 17, 'bold')
s.box(80, 396, 440, 54, ['4. Archive the previous held value'], A, A2, '#ffffff', 17)
s.ar(300, 450, 300, 468)
s.box(80, 470, 440, 54, ['5. That value becomes the new hinge'], L, A2, size=17)
s.pl([(80, 497), (40, 497), (40, 155), (78, 155)], INK)
lab(s, 400, 566, 'CompMax, often 28800 s, forces a value on flat tags', A2, 'middle', 18, 'bold')
fig(slug, 'historian-data-compression-swinging-door-algorithm-flowchart',
    'Swinging door algorithm flowchart for historian data compression with CompDev doors',
    'Diagram by Instrumentation Blog of the swinging door steps: doors open at plus and minus CompDev, narrow with each value, and the previous held value is archived when they cross.',
    'How the Swinging Door Algorithm Works', s.svg())

s = S(520, 'Historian storage example: 5000 tags at 1 s scan give 1576.8 GB raw and 157.7 GB stored at 10 percent kept, with PI settings')
s.head('Historian Storage With and Without Compression', A2)
s.box(60, 52, 680, 46, ['5000 tags, 1 s scan, 10 bytes per value, 10 % kept'], L, A2, size=18)
X0, k = 180, 0.355
lab(s, X0 - 12, 146, 'Raw', A2, 'end', 18, 'bold')
rect(s, X0, 120, 1576.8 * k, 44, '#9ca3af', A2, 2, 4); lab(s, X0 + 1576.8 * k / 2, 149, '1576.8 GB per year', '#ffffff', 'middle', 18, 'bold')
lab(s, X0 - 12, 206, 'Stored', A2, 'end', 18, 'bold')
rect(s, X0, 180, 157.7 * k, 44, A, A2, 2, 4); lab(s, X0 + 157.7 * k + 12, 209, '157.7 GB per year', A2, 'start', 18, 'bold')
lab(s, 400, 256, 'Raw = 5000 × 31,536,000 × 10 bytes, saved 1419.1 GB', INK, 'middle', 17)
card(s, 20, 280, 370, ['ExcDev 0.1 %, CompDev 0.2 %', 'ExcMax 600 s', 'CompMax 28800 s, 8 h', '*ExcDev = CompDev ÷ 2'], A2, L, 17, 32, 'PI default settings')
card(s, 410, 280, 370, ['0 to 40 bar, loop 0.25 % of span', 'Tolerance = 0.1 bar', 'CompDev 0.1 bar', '*ExcDev = 0.05 bar'], A2, '#ffffff', 17, 32, 'Pressure tag example')
lab(s, 400, 494, 'Keep CompDev at or below instrument tolerance', A2, 'middle', 18, 'bold')
fig(slug, 'historian-data-compression-storage-settings-infographic',
    'Historian storage calculation showing 1576.8 GB raw and 157.7 GB stored with compression settings',
    'Diagram by Instrumentation Blog of the storage example: 5000 tags at 1 s give 1576.8 GB a year raw and 157.7 GB stored, with ExcDev and CompDev settings.',
    'Historian Storage Calculator', s.svg())

# ================= 8. Temperature data logger =================
slug = 'temperature-data-logger-guide'
A, A2, L = '#be185d', '#831843', '#fdf2f8'

s = S(520, 'Temperature data logger block diagram: sensor, front end and ADC, CPU and real time clock, memory, interface, battery and software')
s.head('Inside a Temperature Data Logger', A2)
rect(s, 170, 62, 470, 330, '#ffffff', A2, 3, 16)
lab(s, 405, 90, 'Logger housing', A2, 'middle', 18, 'bold')
s.box(190, 110, 130, 84, ['Front end', 'and ADC'], L, A2, size=17)
s.box(340, 110, 130, 84, ['CPU and', 'clock'], L, A2, size=17)
s.box(490, 110, 130, 84, ['Memory', 'readings'], L, A2, size=17)
s.ar(320, 152, 338, 152); s.ar(470, 152, 488, 152)
s.ar(555, 194, 555, 268)
s.box(490, 270, 130, 100, ['Interface', 'USB, Wi Fi,', 'radio'], L, A2, size=17)
s.box(190, 270, 130, 100, ['Battery', 'powers all', 'blocks'], '#ffffff', A, size=17)
s.ln(320, 320, 400, 320, A, 2, '5,4'); s.ln(400, 320, 400, 196, A, 2, '5,4')
lab(s, 410, 290, 'Power', A, 'start', 17)
# sensor probe
rect(s, 30, 140, 22, 140, A, A2, 2, 10)
s.pl([(41, 140), (41, 120), (150, 120), (150, 152), (188, 152)], INK, 2.5)
lab(s, 90, 312, 'Sensor', A2, 'middle', 18, 'bold')
lab(s, 90, 336, 'thermistor,', INK, 'middle', 17)
lab(s, 90, 358, 'RTD or', INK, 'middle', 17)
lab(s, 90, 380, 'thermocouple', INK, 'middle', 17)
s.ar(620, 320, 658, 320)
s.box(660, 270, 125, 100, ['Software', 'report,', 'alarms,', 'audit trail'], '#ffffff', A2, size=17)
s.box(40, 418, 720, 74, ['At each interval the clock wakes the CPU', 'sample, time stamp, check limits, store, sleep'], A, A2, '#ffffff', 17)
fig(slug, 'temperature-data-logger-block-diagram',
    'Temperature data logger block diagram with sensor, ADC, clock, memory, battery and interface',
    'Diagram by Instrumentation Blog of the parts inside a temperature data logger, from the sensor and ADC through the CPU, clock and memory to the interface and software.',
    'Inside the Logger: Signal Path From Sensor to Report', s.svg())

s = S(580, 'Seven step temperature data logger mapping study flowchart with WHO requirements for calibration, grid, interval and duration')
s.head('7 Step Temperature Mapping Study', A2)
steps = ['1. Write the protocol', '2. Check calibration', '3. Draw the grid', '4. Program and synchronise', '5. Place and label', '6. Run the study', '7. Analyse and report']
notes = {1: ['3 points, error at most', 'plus or minus 0.5 °C'], 2: ['Every 5 to 10 m, at floor,', '1.2 m and 3.0 m'], 3: ['Interval 1 to 15 min,', 'same start time'],
         4: ['Away from walls, lights', 'and air jets'], 5: ['Warehouse at least 7 days,', 'cold rooms 24 to 72 h'], 6: ['Find hot and cold spots,', 'set monitor points']}
for i, t in enumerate(steps):
    y = 54 + i * 74
    s.box(30, y, 360, 54, [t], L if i % 2 == 0 else '#ffffff', A2, size=18)
    if i < 6: s.ar(210, y + 54, 210, y + 72)
    if i in notes:
        s.ln(390, y + 27, 418, y + 27, A, 2, '5,4')
        s.box(420, y, 360, 54, notes[i], '#ffffff', A, size=17, bold_first=False)
s.box(420, 54, 360, 54, ['WHO mapping guidance', 'notes per step'], A, A2, '#ffffff', 17)
fig(slug, 'temperature-data-logger-mapping-study-flowchart',
    'Temperature data logger mapping study flowchart with WHO grid, interval and calibration rules',
    'Diagram by Instrumentation Blog of the seven mapping steps with WHO notes: 0.5 °C calibration, 5 to 10 m grid, 1 to 15 minute interval and 7 day warehouse run.',
    '7 Steps to Run a Temperature Data Logger Mapping Study', s.svg())

s = S(560, 'Temperature data logger memory duration: 32000 readings at 5 min last 111.1 days, 16000 readings on 2 channels last 5.6 or 27.8 days')
s.head('Logger Memory Duration by Interval and Channels', A2)
s.box(80, 52, 640, 66, ['Readings per day = 1440 ÷ interval in minutes', 'Days = memory ÷ (channels × readings per day)'], L, A2, size=17)
X0, k = 270, 3.6
rows = [('32000, 5 min, 1 ch', 111.1, A, '32000 ÷ 288'), ('16000, 1 min, 2 ch', 5.6, RED, '16000 ÷ 2880'), ('16000, 5 min, 2 ch', 27.8, A, '16000 ÷ 576')]
for i, (nm, d, c, f) in enumerate(rows):
    y = 150 + i * 80
    lab(s, X0 - 12, y + 22, nm, A2, 'end', 18, 'bold')
    lab(s, X0 - 12, y + 46, f, INK, 'end', 17)
    rect(s, X0, y + 4, d * k, 46, c, A2, 2, 4)
    lab(s, X0 + d * k + 10, y + 34, f'{d} days', A2, 'start', 18, 'bold')
s.ln(X0, 140, X0, 400, INK, 2)
s.ln(X0 + 7 * k, 140, X0 + 7 * k, 400, INK, 2, '6,5')
lab(s, X0 + 7 * k + 8, 418, '7 day study', INK, 'start', 17, 'bold')
s.box(40, 440, 720, 96, ['Second channel halves the duration', '1 min fills in 5.6 days, too short for 7 days', '5 min lasts 27.8 days, enough with spare'], '#ffffff', A, size=17)
fig(slug, 'temperature-data-logger-memory-duration-infographic',
    'Temperature data logger memory duration chart: 111.1 days, 5.6 days and 27.8 days examples',
    'Diagram by Instrumentation Blog of logger memory duration: 32000 readings at 5 minutes last 111.1 days, while 16000 readings on two channels last 5.6 or 27.8 days.',
    'Sampling Interval and Memory Formula', s.svg())

# ================= 9. Fill fluid selection =================
slug = 'fill-fluid-selection-for-diaphragm-seals'
A, A2, L = '#a16207', '#713f12', '#fefce8'
FL = '#fcd34d'

s = S(520, 'Diaphragm seal with capillary cross section showing process side, diaphragm, fill fluid, capillary and transmitter')
s.head('Diaphragm Seal Fill Fluid and Capillary', A2)
rect(s, 80, 360, 70, 46, '#e5e7eb', INK, 2.5, 2); rect(s, 230, 360, 70, 46, '#e5e7eb', INK, 2.5, 2)
rect(s, 100, 290, 180, 62, FL, INK, 2.5, 4)
s.raw(f'<path d="M100,352 Q122,340 145,352 T190,352 T235,352 T280,352" fill="none" stroke="{RED}" stroke-width="3.5"/>')
s.ar(190, 470, 190, 366, BLUE, 3.5)
lab(s, 205, 462, 'Process pressure', BLUE, 'start', 17, 'bold')
lab(s, 310, 388, 'Flange', INK, 'start', 17)
lab(s, 300, 342, 'Diaphragm', RED, 'start', 17, 'bold')
s.raw(f'<polyline points="190,290 190,140 520,140 520,265 558,265" fill="none" stroke="{INK}" stroke-width="11"/>')
s.raw(f'<polyline points="190,290 190,140 520,140 520,265 558,265" fill="none" stroke="{FL}" stroke-width="6"/>')
lab(s, 355, 126, 'Capillary filled with fluid', A2, 'middle', 17, 'bold')
lab(s, 64, 300, 'Fill', A2, 'end', 17, 'bold'); lab(s, 64, 322, 'fluid', A2, 'end', 17, 'bold')
s.ln(70, 312, 98, 312, A2, 2)
s.box(560, 200, 200, 130, ['Transmitter', 'or gauge', 'measuring', 'element'], L, A2, size=17)
s.box(250, 180, 250, 76, ['Sealed at about 20 °C', 'reference temperature'], '#ffffff', A, size=17, bold_first=False)
s.box(380, 380, 400, 110, ['Temperature swing', 'fluid expands or contracts', 'longer capillary, more fluid,', 'bigger zero shift'], L, A, size=17)
fig(slug, 'fill-fluid-selection-for-diaphragm-seals-capillary-diagram',
    'Fill fluid selection for diaphragm seals: seal cross section with diaphragm, capillary and transmitter',
    'Diagram by Instrumentation Blog of a diaphragm seal where the fill fluid carries process pressure through a capillary, and temperature swings cause zero shift.',
    'Why the Fluid Inside Matters as Much as the Diaphragm Itself', s.svg())

s = S(590, 'Fill fluid selection for diaphragm seals flowchart: temperature range, vacuum or capillary, food or pharma, oxygen or chlorine, capillary length')
s.head('Fill Fluid Selection Flowchart for Diaphragm Seals', A2)
qs = [(['Range covers worst', 'case temperatures?'], ['No: choose a fluid', 'with a wider range'], RED, 'No'),
      (['Vacuum service or', 'capillary fitted?'], ['No glycerin, use', 'silicone 510 or 704'], A, 'Yes'),
      (['Food, beverage', 'or pharma?'], ['FDA white oil or', 'food grade silicone'], A, 'Yes'),
      (['Oxygen or', 'chlorine service?'], ['Halocarbon or', 'Fluorolube, inert'], A, 'Yes'),
      (['Long capillary,', 'wide swing?'], ['Low Et fluid, short', 'capillary, check shift'], A, 'Yes')]
for i, (q, n, c, w) in enumerate(qs):
    cy = 96 + i * 92
    s.dia(240, cy, 320, 76, q, '#fff7e6' if i % 2 == 0 else L, A2, 17)
    s.ar(400, cy, 488, cy, INK, 2.5, '6,4'); lab(s, 444, cy - 8, w, c, 'middle', 17, 'bold')
    s.box(490, cy - 30, 290, 60, n, '#ffffff', c, size=17, bold_first=False)
    s.ar(240, cy + 38, 240, cy + 54)
    lab(s, 252, cy + 52, 'Yes' if i == 0 else 'Next', GREEN if i == 0 else GREY, 'start', 17, 'bold')
s.box(40, 520, 720, 50, ['Confirm the final choice on the maker datasheet'], A, A2, '#ffffff', 17)
fig(slug, 'fill-fluid-selection-for-diaphragm-seals-decision-flowchart',
    'Fill fluid selection flowchart for temperature, vacuum, capillary, food and oxygen service',
    'Diagram by Instrumentation Blog of fill fluid selection checks: temperature range, vacuum or capillary, food and pharma, oxygen or chlorine, then capillary zero shift.',
    'Selecting Fill Fluid the Right Way: A Quick Checklist', s.svg())

s = S(560, 'Fill fluid thermal expansion coefficient Et per degree F from the NOSHOK table: glycerin lowest, Syltherm 800 highest')
s.head('Fill Fluid Thermal Expansion, Et per °F', A2)
rows = [('Glycerin', '60 to 462 °F', 0.000294), ('Mineral oil', 'minus 4 to 482 °F', 0.000356), ('Silicone 710', '0 to 500 °F', 0.000430),
        ('Silicone 510', 'minus 60 to 400 °F', 0.000533), ('Silicone 200, 5 cSt', 'minus 130 to 356 °F', 0.000588), ('Syltherm 800', 'minus 40 to 750 °F', 0.000962)]
X0, k = 240, 380000
for i, (nm, rg, v) in enumerate(rows):
    y = 58 + i * 62
    lab(s, 224, y + 24, nm, A2, 'end', 18, 'bold')
    lab(s, 224, y + 47, rg, GREY, 'end', 17)
    rect(s, X0, y + 10, v * k, 38, RED if v > 0.0009 else A, A2, 2, 4)
    lab(s, X0 + v * k + 10, y + 36, f'{v:.6f}', INK, 'start', 18, 'bold')
s.ln(X0, 56, X0, 436, INK, 2)
lab(s, 20, 458, 'Grey: pressure range, NOSHOK', GREY, 'start', 17)
s.box(40, 472, 720, 74, ['Syltherm 800 has the widest range but nearly', 'double the expansion, so a larger zero shift'], L, A2, size=17)
fig(slug, 'fill-fluid-selection-for-diaphragm-seals-expansion-chart-infographic',
    'Fill fluid thermal expansion chart comparing glycerin, silicone oils and Syltherm 800',
    'Diagram by Instrumentation Blog of NOSHOK expansion coefficients per °F, from 0.000294 for glycerin to 0.000962 for Syltherm 800, with each pressure range.',
    'Manufacturer Reference: NOSHOK Fill Fluid Temperature Table', s.svg())

# ================= 10. Transformer vector group =================
slug = 'transformer-vector-group-explained'
A, A2, L = '#4d7c0f', '#365314', '#f7fee7'

s = S(540, 'Transformer vector group Dyn11 phasor diagram: HV delta at 12 o clock and LV star with neutral at 11 o clock, 30 degree lead')
s.head('Transformer Vector Group Dyn11 Phasor Diagram', A2)
lab(s, 145, 86, 'HV delta, D', A2, 'middle', 19, 'bold')
P = {'A': (145, 150), 'B': (231.6, 300), 'C': (58.4, 300)}
poly(s, list(P.values()), L, A2, 3)
for nm, (x, y), dx, dy in (('A', P['A'], 0, -12), ('B', P['B'], 14, 22), ('C', P['C'], -14, 22)): lab(s, x + dx, y + dy, nm, A2, 'middle', 19, 'bold')
lab(s, 400, 86, 'Clock notation', A2, 'middle', 19, 'bold')
cx, cy, R = 400, 270, 105
circ(s, cx, cy, R, '#ffffff', A2, 3)
for h in range(12):
    a = _m.radians(h * 30)
    s.ln(round(cx + (R - 12) * _m.sin(a), 1), round(cy - (R - 12) * _m.cos(a), 1), round(cx + R * _m.sin(a), 1), round(cy - R * _m.cos(a), 1), A2, 2)
for h, t in ((0, '12'), (3, '3'), (6, '6'), (9, '9'), (11, '11')):
    a = _m.radians(h * 30)
    lab(s, round(cx + (R + 20) * _m.sin(a), 1), round(cy - (R + 20) * _m.cos(a) + 7, 1), t, A2 if h != 11 else A, 'middle', 18, 'bold')
s.ar(cx, cy, cx, cy - 88, INK, 4)
s.ar(cx, cy, round(cx - 88 * _m.sin(_m.radians(30)), 1), round(cy - 88 * _m.cos(_m.radians(30)), 1), A, 4)
dot(s, cx, cy, INK, 6)
lab(s, 655, 86, 'LV star, yn', A2, 'middle', 19, 'bold')
nx, ny, r = 655, 255, 100
for nm, ang in (('a', 330), ('b', 90), ('c', 210)):
    ex, ey = nx + r * _m.sin(_m.radians(ang)), ny - r * _m.cos(_m.radians(ang))
    s.ar(nx, ny, round(ex, 1), round(ey, 1), A, 3.5)
    lab(s, round(nx + (r + 20) * _m.sin(_m.radians(ang)), 1), round(ny - (r + 20) * _m.cos(_m.radians(ang)) + 7, 1), nm, A, 'middle', 19, 'bold')
dot(s, nx, ny, INK, 7); lab(s, nx + 14, ny + 26, 'n', INK, 'start', 19, 'bold')
lab(s, 250, 422, 'Dark hand: HV at 12', INK, 'middle', 17, 'bold'); lab(s, 560, 422, 'Green hand: LV at 11', A, 'middle', 17, 'bold')
s.box(60, 436, 680, 86, ['D delta HV, y star LV, n neutral brought out', '11 × 30° = 330° lag, so LV leads HV by 30°'], L, A2, size=17)
fig(slug, 'transformer-vector-group-dyn11-phasor-clock-diagram',
    'Transformer vector group Dyn11 phasor and clock diagram with LV 30 degrees ahead of HV',
    'Diagram by Instrumentation Blog of the Dyn11 vector group: HV delta phasor at 12 o clock, LV star with neutral at 11 o clock, a 30 degree lead.',
    'The Clock Notation, Visually', s.svg())

s = S(620, 'How to decode a transformer vector group label in five steps and check parallel operation, with Dyn11 as the example')
s.head('How to Decode a Transformer Vector Group', A2)
steps = [('1. First letter, capital', 'D delta or Y star, HV'), ('2. Second letter, lowercase', 'd delta or y star, LV'), ('3. Trailing n?', 'LV star point brought out'),
         ('4. Clock number × 30°', 'Phase displacement'), ('5. Check nameplate diagram', 'Never decode from memory')]
ex = ['D: HV is delta', 'y: LV is star', 'n: neutral available', '11 × 30° = 330°', 'Phasor diagram agrees']
for i, (a, b) in enumerate(steps):
    y = 72 + i * 76
    s.box(30, y, 400, 58, [a, b], L if i % 2 == 0 else '#ffffff', A2, size=17)
    s.ar(230, y + 58, 230, y + 74)
    s.ln(430, y + 29, 478, y + 29, A, 2, '5,4')
    s.box(480, y + 6, 300, 46, [ex[i]], '#ffffff', A, size=17, bold_first=False)
lab(s, 630, 66, 'Example: Dyn11', A2, 'middle', 17, 'bold')
s.dia(230, 494, 360, 76, ['Same displacement as', 'the other transformer?'], '#fff7e6', A2, 17)
s.ar(230, 532, 230, 554); lab(s, 242, 550, 'Yes', GREEN, 'start', 17, 'bold')
s.box(30, 556, 400, 50, ['Parallel after ratio and impedance check'], '#ecfdf5', GREEN, size=17, bold_first=False)
s.ar(410, 494, 478, 494); lab(s, 444, 484, 'No', RED, 'middle', 17, 'bold')
s.box(480, 458, 300, 72, ['Never parallel', 'Dyn11 with Yyn0'], '#ffffff', RED, size=17)
fig(slug, 'transformer-vector-group-decode-label-flowchart',
    'Flowchart to decode a vector group label like Dyn11 and check parallel operation',
    'Diagram by Instrumentation Blog of the five steps to read a vector group label, using Dyn11 as the example, then the phase displacement check before paralleling.',
    '5 Steps to Decode a Vector Group Label', s.svg())

s = S(540, 'Transformer vector group clock number to phase displacement table: 0, 1, 5, 6 and 11 times 30 degrees')
s.head('Vector Group Clock Number to Degrees', A2)
s.box(150, 52, 500, 50, ['Phase displacement = clock number × 30°'], L, A2, size=18)
table(s, 40, 122, [(160, 'Clock number'), (150, 'Angle'), (410, 'LV compared with HV')],
      [('0', '0°', 'in phase, e.g. Yyn0'), ('1', '30°', 'lags 30°, e.g. Dyn1'), ('5', '150°', 'lags 150°'), ('6', '180°', 'opposite, 180°'), ('11', '330°', 'lags 330° = leads 30°, Dyn11')], A, A2, L, 50, 17)
s.box(40, 432, 720, 86, ['Parallel only with the same clock number', 'Dyn11 with Dyn11 is fine, Dyn11 with Yyn0 never'], A, A2, '#ffffff', 17)
fig(slug, 'transformer-vector-group-clock-number-degrees-infographic',
    'Vector group clock number to phase angle table for 0, 1, 5, 6 and 11',
    'Diagram by Instrumentation Blog of vector group clock numbers converted to phase displacement at 30 degrees each, with Dyn11 at 330 degrees lag, a 30 degree lead.',
    'Converting Clock Number to Degrees', s.svg())


main()
