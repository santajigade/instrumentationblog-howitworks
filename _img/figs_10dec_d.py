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
def vflow(s, x, y0, w, h, gap, items, A, A2, L, size=17):
    y = y0
    for i, it in enumerate(items):
        fill, tc = (A, '#ffffff') if i == len(items) - 1 else (L, A2)
        s.box(x, y, w, h, it, fill, A2, tc, size)
        if i < len(items) - 1: s.ar(x + w / 2, y + h, x + w / 2, y + h + gap - 2)
        y += h + gap
    return y

# ================= 1. Vibration switch =================
slug = 'vibration-switch-machine-protection'
A, A2, L = '#c2410c', '#7c2d12', '#fff7ed'

s = S(540, 'Vibration switch types: mechanical inertia latch and electronic accelerometer switch')
s.head('Vibration Switch Types: Mechanical vs Electronic', A2)
# mechanical panel
rect(s, 25, 60, 365, 400, L, A, 2.5, 14)
lab(s, 207, 90, 'Mechanical inertia switch', A2, 'middle', 19, 'bold')
rect(s, 60, 110, 290, 230, '#ffffff', INK, 3, 8)
rect(s, 80, 180, 60, 60, '#9ca3af', INK, 2, 4); lab(s, 110, 216, 'N S', '#ffffff', 'middle', 17, 'bold')
lab(s, 110, 262, 'Magnet', INK, 'middle', 17, 'bold')
rect(s, 140, 196, 120, 28, '#fed7aa', A2, 2, 4)
lab(s, 200, 168, 'Armature', A2, 'middle', 17, 'bold')
s.ln(260, 210, 280, 210, INK, 3); s.ln(280, 196, 280, 224, INK, 3)
s.ln(296, 196, 296, 224, INK, 3); s.ln(296, 210, 316, 210, INK, 3)
lab(s, 288, 262, 'Contact', INK, 'middle', 17, 'bold')
rect(s, 190, 340, 50, 22, A, A2, 2, 4); lab(s, 215, 388, 'Manual reset button', A2, 'middle', 17, 'bold')
lab(s, 207, 418, 'About 0 to 60 Hz, up to 16 g peak', INK, 'middle', 17)
lab(s, 207, 444, 'Shock overcomes the latch', INK, 'middle', 17)
# electronic panel
rect(s, 410, 60, 365, 400, '#ffffff', A, 2.5, 14)
lab(s, 592, 90, 'Electronic switch', A2, 'middle', 19, 'bold')
s.box(445, 110, 295, 50, ['Accelerometer, g'], L, A2, A2, 17)
s.ar(592, 160, 592, 178)
s.box(445, 180, 295, 50, ['Integrate to mm/s RMS'], L, A2, A2, 17)
s.ar(592, 230, 592, 248)
s.box(445, 250, 295, 50, ['Compare with set point'], L, A2, A2, 17)
s.ar(592, 300, 592, 318)
s.box(445, 320, 140, 56, ['Relay', 'trip'], A, A2, '#ffffff', 17)
s.box(600, 320, 140, 56, ['4 to 20', 'mA out'], A, A2, '#ffffff', 17)
lab(s, 592, 418, 'About 2 to 1000 Hz velocity', INK, 'middle', 17)
lab(s, 592, 444, 'Start delay and alarm delay', INK, 'middle', 17)
s.box(25, 476, 750, 48, ['Both mount on the bearing housing and open a contact to alarm or trip'], A, A2, '#ffffff', 17)
fig(slug, 'vibration-switch-mechanical-vs-electronic-diagram',
    'Vibration switch diagram comparing mechanical magnet latch and electronic accelerometer switch',
    'Diagram by Instrumentation Blog of a mechanical inertia vibration switch with magnet, armature and reset next to an electronic switch that integrates acceleration to velocity.',
    'Mechanical Inertia Switches', s.svg())

s = S(580, 'Vibration switch setting procedure flowchart from mounting to trip test')
s.head('How to Set a Vibration Switch: Step by Step', A2)
X, W = 30, 350
s.box(X, 60, W, 56, ['1. Mount rigidly on the', 'bearing housing'], L, A2, size=17)
s.ar(205, 116, 205, 132)
s.box(X, 134, W, 56, ['2. Align the sensitive axis', 'with worst vibration'], L, A2, size=17)
s.ar(205, 190, 205, 206)
s.box(X, 208, W, 56, ['3. Record the normal', 'running baseline'], L, A2, size=17)
s.ar(205, 264, 205, 280)
s.box(X, 282, W, 56, ['4. Alarm above baseline,', 'trip near zone C to D'], L, A2, size=17)
s.ar(205, 338, 205, 354)
s.box(X, 356, W, 56, ['5. Add start delay and', 'alarm delay'], L, A2, size=17)
s.ar(205, 412, 205, 428)
s.box(X, 430, W, 56, ['6. Test the full trip', 'circuit at each outage'], A, A2, '#ffffff', 17)
s.dia(590, 170, 300, 96, ['Velocity above', 'set point?'], '#fff7e6', A2, 17)
s.ar(590, 218, 590, 262); lab(s, 604, 246, 'Yes', GREEN, 'start', 17, 'bold')
s.dia(590, 310, 300, 96, ['Still high after', 'the delay?'], '#fff7e6', A2, 17)
s.ar(590, 358, 590, 404); lab(s, 604, 388, 'Yes', GREEN, 'start', 17, 'bold')
s.box(450, 406, 280, 64, ['Contact opens: alarm', 'or stop the motor'], A, A2, '#ffffff', 17)
s.box(450, 58, 280, 46, ['Keep monitoring'], '#ffffff', GREY, GREY, 17)
s.ar(590, 104, 590, 120)
s.pl([(740, 170), (770, 170), (770, 81)], GREY, 2, False)
lab(s, 756, 160, 'No', RED, 'middle', 17, 'bold')
s.pl([(740, 310), (770, 310), (770, 81), (732, 81)], GREY, 2)
lab(s, 756, 300, 'No', RED, 'middle', 17, 'bold')
lab(s, 400, 540, 'Wire the trip through the starter or a safety relay', A2, 'middle', 18, 'bold')
fig(slug, 'vibration-switch-setting-and-trip-logic-flowchart',
    'Vibration switch setting flowchart with mounting, baseline, alarm and trip delays and testing',
    'Diagram by Instrumentation Blog of the six steps for setting a vibration switch and the trip logic that opens the contact only when velocity stays above the set point.',
    '6 Vital Tips for Setting a Vibration Switch', s.svg())

s = S(560, 'ISO 20816 vibration zones in mm/s RMS with worked g to mm/s conversion example')
s.head('ISO Vibration Zones and g to mm/s Conversion', A2)
lab(s, 205, 78, 'Group 2 rigid, 15 to 300 kW', A2, 'middle', 18, 'bold')
x0, y0, sc = 40, 470, 340 / 6.0
zones = [(0, 1.4, '#16a34a', 'A  New'), (1.4, 2.8, '#84cc16', 'B  Long running'), (2.8, 4.5, '#f59e0b', 'C  Alarm'), (4.5, 6.0, '#dc2626', 'D  Trip')]
for lo, hi, c, t in zones:
    yt, yb = y0 - hi * sc, y0 - lo * sc
    rect(s, x0 + 50, yt, 120, yb - yt, c, '#ffffff', 2, 0)
    lab(s, x0 + 180, ((yt + yb) / 2 + 6) if lo != 1.4 else yb - 10, t, INK, 'start', 17, 'bold')
for v in [0, 1.4, 2.8, 4.5]:
    lab(s, x0 + 42, y0 - v * sc + 6, f'{v:g}', INK, 'end', 17)
lab(s, x0 + 110, 500, 'mm/s RMS', INK, 'middle', 17, 'bold')
yv = y0 - 2.21 * sc
s.ln(x0 + 40, yv, x0 + 180, yv, INK, 3, '6 4')
poly(s, [(x0 + 180, yv), (x0 + 194, yv - 8), (x0 + 194, yv + 8)], INK, INK, 1)
lab(s, x0 + 200, yv + 6, '2.21 example', INK, 'start', 17, 'bold')
card(s, 410, 60, 365, ['v peak = a / (2 x pi x f)', 'v RMS = v peak x 0.707', '*a = 0.1 g = 0.981 m/s2', '*f = 50 Hz', '0.981 / 314.16 = 3.12 mm/s', '3.12 x 0.707 = 2.21 mm/s', '*Zone B, acceptable'], A2, L, 18, 34, 'Worked example')
s.box(410, 388, 365, 90, ['Group 1 rigid, above 300 kW', 'A to 2.3, B to 4.5,', 'C to 7.1, D above 7.1'], '#ffffff', A2, size=17)
s.box(25, 510, 750, 40, ['Valid for one sinusoidal frequency'], L, A2, A2, 17)
fig(slug, 'vibration-switch-iso-zones-mm-s-conversion-infographic',
    'Vibration switch ISO 20816 zones A to D with 0.1 g at 50 Hz example',
    'Diagram by Instrumentation Blog of ISO 20816 zones for Group 2 rigid machines and the worked example converting 0.1 g at 50 Hz into 2.21 mm/s RMS, zone B.',
    'Converting g to mm/s', s.svg())

# ================= 2. Capacitor ESR =================
slug = 'capacitor-esr-equivalent-series-resistance'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'

s = S(520, 'Capacitor ESR equivalent circuit with ideal capacitance, series resistance and ESL')
s.head('Capacitor ESR Equivalent Circuit: Ideal vs Real', A2)
lab(s, 150, 84, 'Ideal capacitor', A2, 'middle', 19, 'bold')
s.ln(150, 110, 150, 190, INK, 3); s.ln(115, 190, 185, 190, INK, 4); s.ln(115, 206, 185, 206, INK, 4); s.ln(150, 206, 150, 290, INK, 3)
dot(s, 150, 110, INK, 6); dot(s, 150, 290, INK, 6)
lab(s, 200, 204, 'C', INK, 'start', 18, 'bold')
lab(s, 150, 330, 'No loss, no heating', GREY, 'middle', 17)
lab(s, 545, 84, 'Real capacitor model', A2, 'middle', 19, 'bold')
y = 150
s.ln(330, y, 380, y, INK, 3); dot(s, 330, y, INK, 6)
# ESL coil
s.raw(f'<path d="M380 {y} a12 12 0 0 1 24 0 a12 12 0 0 1 24 0 a12 12 0 0 1 24 0 a12 12 0 0 1 24 0" fill="none" stroke="{INK}" stroke-width="3"/>')
lab(s, 428, y - 26, 'ESL', INK, 'middle', 17, 'bold')
s.ln(476, y, 506, y, INK, 3)
rect(s, 506, y - 16, 100, 32, '#ede9fe', A, 3, 2)
lab(s, 556, y - 26, 'ESR', A, 'middle', 18, 'bold')
s.ln(606, y, 650, y, INK, 3); s.ln(650, y - 34, 650, y + 34, INK, 4); s.ln(666, y - 34, 666, y + 34, INK, 4)
lab(s, 658, y - 44, 'C', INK, 'middle', 18, 'bold')
s.ln(666, y, 760, y, INK, 3); dot(s, 760, y, INK, 6)
s.ar(420, 210, 700, 210, A, 2.5)
lab(s, 560, 236, 'Ripple current I rms flows through ESR', A2, 'middle', 17, 'bold')
s.box(330, 262, 430, 100, ['ESR lumps every loss', 'metal and lead resistance,', 'leakage and dielectric loss'], L, A2, size=17)
s.box(30, 390, 230, 100, ['Heat', 'P = I squared', 'x ESR'], A, A2, '#ffffff', 17)
s.box(285, 390, 230, 100, ['Ripple', 'delta V = delta I', 'x ESR'], A, A2, '#ffffff', 17)
s.box(540, 390, 230, 100, ['Life', 'heat dries the', 'electrolyte'], A, A2, '#ffffff', 17)
fig(slug, 'capacitor-esr-equivalent-circuit-model-diagram',
    'Capacitor ESR equivalent circuit diagram showing ESL, ESR and ideal capacitance in series',
    'Diagram by Instrumentation Blog of a real capacitor modelled as ESL, ESR and ideal capacitance in series, with ripple current heating, ripple voltage and shorter life.',
    'What Is Capacitor ESR?', s.svg())

s = S(560, 'How to measure capacitor ESR with an ESR meter or LCR meter, step by step')
s.head('How to Measure Capacitor ESR: Bench Steps', A2)
X, W = 40, 330
s.box(X, 62, W, 56, ['1. Discharge the', 'capacitor first'], L, A2, size=17)
s.ar(205, 118, 205, 134)
s.box(X, 136, W, 56, ['2. Pick the test frequency,', 'usually 100 kHz for SMPS'], L, A2, size=17)
s.ar(205, 192, 205, 208)
s.box(X, 210, W, 56, ['3. ESR or LCR meter injects', 'a small AC signal'], L, A2, size=17)
s.ar(205, 266, 205, 282)
s.box(X, 284, W, 56, ['4. Meter separates the', 'resistive part'], L, A2, size=17)
s.ar(205, 340, 205, 356)
s.box(X, 358, W, 56, ['5. Compare with datasheet', 'or a new part'], L, A2, size=17)
s.ar(370, 386, 418, 386)
s.dia(590, 386, 330, 110, ['ESR much higher', 'than a good part?'], '#fff7e6', A2, 17)
s.ar(590, 331, 590, 300); lab(s, 604, 322, 'No', GREEN, 'start', 17, 'bold')
s.box(440, 230, 300, 68, ['Part is healthy,', 'keep in service'], '#ecfdf5', GREEN, size=17)
s.ar(590, 441, 590, 466); lab(s, 604, 460, 'Yes', RED, 'start', 17, 'bold')
s.box(440, 468, 300, 68, ['Replace, consider polymer', 'or parallel capacitors'], A, A2, '#ffffff', 17)
s.box(440, 70, 300, 120, ['In circuit is often OK', 'the low test voltage does', 'not turn on semiconductors'], '#ffffff', A, size=17)
lab(s, 205, 470, 'Same value and voltage', A2, 'middle', 17, 'bold')
lab(s, 205, 496, 'for the known good part', A2, 'middle', 17, 'bold')
fig(slug, 'capacitor-esr-measurement-steps-flowchart',
    'How to measure capacitor ESR with an ESR meter flowchart from discharge to replace decision',
    'Diagram by Instrumentation Blog of capacitor ESR measurement: discharge, choose 100 kHz, inject a small AC signal, read the resistive part and compare with a good part.',
    'How to Measure Capacitor ESR', s.svg())

s = S(560, 'Capacitor ESR formula from dissipation factor with 1000 uF worked example and typical ESR by type')
s.head('Capacitor ESR Formula and Typical Values by Type', A2)
card(s, 25, 60, 360, ['ESR = DF / (2 pi f C)', 'P = I rms squared x ESR', 'delta V = delta I x ESR', '*1000 uF, DF 0.12, 120 Hz', 'ESR = 0.12 / 0.754', '*ESR = 0.159 ohm', '2 A rms: P = 4 x 0.159', '*P = 0.64 W', '2 A step: about 0.32 V'], A2, L, 18, 34, 'Worked example')
table(s, 405, 60, [(200, 'Type'), (170, 'Typical ESR')],
      [['Al electrolytic', '10s mOhm to ohms'], ['Al polymer', '5 to 30 mOhm'], ['Tantalum MnO2', '0.1 to 1 ohm'], ['MLCC ceramic', 'A few mOhm'], ['Film', 'Low mOhm']], A, A2, L, 50, 17)
s.box(405, 380, 370, 90, ['Very low is not always best', 'some linear regulators need', 'a minimum ESR for stability'], '#ffffff', A, size=17)
s.box(25, 490, 750, 50, ['Electrolytic ESR rises with age and in the cold'], A, A2, '#ffffff', 17)
fig(slug, 'capacitor-esr-formula-dissipation-factor-infographic',
    'Capacitor ESR formula card with 1000 uF example at 0.159 ohm and ESR by type',
    'Diagram by Instrumentation Blog of the ESR from dissipation factor formula with a 1000 uF, DF 0.12 example giving 0.159 ohm and 0.64 W, plus typical ESR by type.',
    'ESR Formulas With Example', s.svg())

# ================= 3. EtherNet/IP vs EtherCAT =================
slug = 'ethernet-ip-vs-ethercat'
A, A2, L = '#0369a1', '#0c4a6e', '#f0f9ff'
A3, L3 = '#15803d', '#f0fdf4'

s = S(560, 'EtherNet/IP star topology through a switch versus EtherCAT line daisy chain topology')
s.head('EtherNet/IP vs EtherCAT Network Topology', A2)
rect(s, 25, 60, 365, 420, L, A, 2.5, 14)
lab(s, 207, 92, 'EtherNet/IP: star or tree', A2, 'middle', 19, 'bold')
s.box(120, 120, 175, 50, ['Scanner PLC'], '#ffffff', A2, A2, 17)
s.ln(207, 170, 207, 236, INK, 3)
s.box(120, 236, 175, 56, ['Ethernet switch'], A, A2, '#ffffff', 17)
for x, nm in [(80, 'Device A'), (207, 'Device B'), (334, 'Device C')]:
    s.ln(207 if x == 207 else (160 if x < 207 else 254), 292, x, 360, INK, 3)
    s.box(x - 50, 360, 100, 44, [nm], '#ffffff', A2, A2, 17)
lab(s, 207, 434, 'Each device has an IP address', A2, 'middle', 17, 'bold')
lab(s, 207, 460, 'Standard NIC hardware', INK, 'middle', 17)
rect(s, 410, 60, 365, 420, L3, A3, 2.5, 14)
lab(s, 592, 92, 'EtherCAT: line or ring', '#14532d', 'middle', 19, 'bold')
s.box(505, 120, 175, 50, ['Master'], '#ffffff', '#14532d', '#14532d', 17)
ys = [196, 258, 320]
for i, y in enumerate(ys):
    s.box(505, y, 175, 44, [f'Slave {i + 1}'], A3, '#14532d', '#ffffff', 17)
s.ar(560, 170, 560, 194, A3); s.ar(560, 240, 560, 256, A3); s.ar(560, 302, 560, 318, A3)
s.pl([(680, 342), (712, 342), (712, 146), (682, 146)], '#14532d', 2.5)
lab(s, 724, 246, 'Back', '#14532d', 'start', 17, 'bold')
lab(s, 592, 396, 'One frame passes every slave', '#14532d', 'middle', 17, 'bold')
lab(s, 592, 434, 'Layer 2, no IP addresses', '#14532d', 'middle', 17, 'bold')
lab(s, 592, 460, 'Slave controller chip needed', INK, 'middle', 17)
s.box(25, 496, 750, 48, ['A gateway is needed to bridge the two networks'], A2, A2, '#ffffff', 17)
fig(slug, 'ethernet-ip-vs-ethercat-star-vs-line-topology-diagram',
    'EtherNet/IP vs EtherCAT topology diagram: star through a switch versus daisy chain of slaves',
    'Diagram by Instrumentation Blog comparing an EtherNet/IP star network where each device has an IP address with an EtherCAT line where one frame passes every slave.',
    'Network Topology: Star vs Line', s.svg())

s = S(560, 'EtherCAT processing on the fly flowchart: one frame from master through every slave and back')
s.head('How EtherCAT Processing on the Fly Works', A2)
X, W = 40, 400
s.box(X, 62, W, 70, ['1. Master sends one frame', 'with data for every slave'], L, A2, size=17)
s.ar(240, 132, 240, 152)
s.box(X, 154, W, 70, ['2. Frame passes through each', 'slave without stopping'], L, A2, size=17)
s.ar(240, 224, 240, 244)
s.box(X, 246, W, 70, ['3. Each slave reads its outputs', 'and writes its inputs on the fly'], L, A2, size=17)
s.ar(240, 316, 240, 336)
s.box(X, 338, W, 70, ['4. Frame returns to the master', 'with updated data'], A, A2, '#ffffff', 17)
s.pl([(40, 373), (20, 373), (20, 97), (38, 97)], GREY, 2)
lab(s, 240, 438, 'Next cycle starts', GREY, 'middle', 17, 'bold')
# frame graphic
lab(s, 615, 86, 'One Ethernet frame', A2, 'middle', 18, 'bold')
rect(s, 475, 104, 280, 44, '#ffffff', A2, 2, 4)
for i, (lbl, c) in enumerate([('Hdr', '#e5e7eb'), ('S1', '#bae6fd'), ('S2', '#bbf7d0'), ('S3', '#fde68a'), ('FCS', '#e5e7eb')]):
    rect(s, 475 + i * 56, 104, 56, 44, c, A2, 1.5, 0); lab(s, 503 + i * 56, 132, lbl, A2, 'middle', 17, 'bold')
s.box(475, 180, 280, 120, ['EtherNet/IP instead', 'producer consumer CIP', 'messages over TCP/IP', 'and UDP/IP'], '#ffffff', A2, size=17)
s.box(475, 320, 280, 88, ['Result', 'very low latency and', 'high bandwidth use'], '#f0fdf4', '#15803d', size=17)
s.box(25, 470, 750, 64, ['Each slave adds only a small processing delay, typically', 'sub microsecond to a few microseconds'], L, A2, A2, 17, False)
fig(slug, 'ethernet-ip-vs-ethercat-processing-on-the-fly-flowchart',
    'EtherCAT processing on the fly flowchart with one frame through every slave and back',
    'Diagram by Instrumentation Blog of the four EtherCAT steps: the master sends one frame, each slave reads and writes on the fly and the frame returns to the master.',
    "How EtherCAT's Processing-on-the-Fly Works: 4 Steps", s.svg())

s = S(560, 'EtherCAT cycle time estimate example and EtherNet/IP vs EtherCAT comparison table')
s.head('EtherCAT Cycle Time and Protocol Comparison', A2)
card(s, 25, 60, 330, ['Cycle = overhead +', 'slaves x delay per slave', '*50 slaves, 0.5 µs each', '*20 µs fixed overhead', '20 + (50 x 0.5)', '*= 45 µs', 'well inside 1 ms'], A2, L, 18, 34, 'Cycle time estimate')
table(s, 375, 60, [(130, 'Feature'), (135, 'EtherNet/IP'), (135, 'EtherCAT')],
      [['OSI layer', 'TCP/IP stack', 'Layer 2'], ['Addressing', 'IP address', 'Position'], ['Data model', 'CIP objects', 'Telegrams'],
       ['Latency', 'Higher', 'Very low'], ['Topology', 'Star, tree', 'Line, ring'], ['Hardware', 'Standard NIC', 'Slave chip']], A, A2, L, 48, 17)
s.box(25, 420, 360, 110, ['EtherCAT fits', 'robotics, packaging,', 'CNC synchronized axes'], '#f0fdf4', '#15803d', size=17)
s.box(415, 420, 360, 110, ['EtherNet/IP fits', 'plant SCADA, MES and ERP', 'links, simple I/O'], L, A2, size=17)
fig(slug, 'ethernet-ip-vs-ethercat-cycle-time-comparison-infographic',
    'EtherNet/IP vs EtherCAT comparison chart with 50 slave cycle time example of 45 microseconds',
    'Diagram by Instrumentation Blog of the EtherCAT cycle time estimate, 20 µs plus 50 slaves at 0.5 µs giving 45 µs, and a feature comparison with EtherNet/IP.',
    'EtherCAT Cycle Time Estimate', s.svg())

# ================= 4. Battery charger =================
slug = 'industrial-battery-charger-float-boost'
A, A2, L = '#15803d', '#14532d', '#f0fdf4'

s = S(560, 'Substation DC system block diagram with battery charger, battery bank and DC distribution board')
s.head('Battery Charger in a Substation DC System', A2)
s.box(25, 90, 150, 80, ['AC input', '415 V 3 ph', 'or 230 V'], '#ffffff', A2, size=17)
s.ar(175, 130, 203, 130)
s.box(205, 90, 150, 80, ['Rectifier', 'thyristor or', 'SMPS'], L, A2, size=17)
s.ar(355, 130, 383, 130)
s.box(385, 90, 150, 80, ['Filter', 'choke and', 'capacitor'], L, A2, size=17)
rect(s, 195, 72, 350, 116, 'none', A, 2, 10, '8 5')
lab(s, 370, 212, 'Battery charger', A, 'middle', 17, 'bold')
s.ln(535, 130, 620, 130, A2, 5)
lab(s, 620, 112, 'DC bus', A2, 'middle', 17, 'bold')
s.ln(620, 130, 700, 130, A2, 5)
s.ar(700, 130, 700, 268, A2)
s.ln(620, 130, 620, 250, A2, 4)
# battery symbol
for i in range(3):
    yy = 262 + i * 26
    s.ln(590, yy, 650, yy, INK, 4); s.ln(605, yy + 10, 635, yy + 10, INK, 6)
s.ln(620, 250, 620, 262, INK, 3)
lab(s, 540, 300, 'Battery', A2, 'end', 18, 'bold')
lab(s, 540, 324, '55 cells for 110 V', INK, 'end', 17)
s.box(645, 270, 130, 60, ['DCDB'], A, A2, '#ffffff', 18)
loads = ['Trip and close coils', 'Protective relays', 'SCADA RTU', 'Emergency lighting']
for i, ld in enumerate(loads):
    y = 380 + i * 40
    s.box(480, y, 295, 34, [ld], '#ffffff', A2, A2, 17)
s.ln(710, 330, 710, 380, A2, 2.5)
s.box(25, 380, 420, 154, ['Normal: charger feeds the', 'load plus a small float', 'current into the battery.', 'AC fail: battery takes over', 'with no break.'], L, A2, size=17, bold_first=False)
fig(slug, 'battery-charger-substation-dc-system-block-diagram',
    'Battery charger block diagram for a substation DC system with rectifier, filter, battery and DCDB',
    'Diagram by Instrumentation Blog of a substation DC system where the battery charger rectifies the AC supply, floats the battery on the DC bus and feeds the DCDB loads.',
    'Inside a Substation DC System', s.svg())

s = S(600, 'Float cum boost battery charger mode change flowchart for lead acid cells')
s.head('Float and Boost Charging Mode Flowchart', A2)
X, W = 40, 340
s.box(X, 60, W, 70, ['Float mode', '2.20 to 2.25 V per cell'], L, A2, size=17)
s.ar(210, 130, 210, 150)
s.dia(210, 198, 290, 92, ['AC supply', 'failed?'], '#fff7e6', A2, 17)
s.ar(355, 198, 438, 198); lab(s, 396, 188, 'Yes', RED, 'middle', 17, 'bold')
s.box(440, 160, 330, 76, ['Battery feeds DC loads', 'with no break'], '#fff1f2', RED, size=17)
s.ar(605, 236, 605, 270)
s.box(440, 272, 330, 64, ['AC restored'], '#ffffff', A2, A2, 17)
s.pl([(440, 304), (210, 304), (210, 322)], A2, 2.5)
s.pl([(65, 198), (22, 198), (22, 95), (38, 95)], GREY, 2)
lab(s, 44, 186, 'No', GREEN, 'middle', 17, 'bold')
s.box(X, 324, W, 70, ['Boost stage 1: constant', 'current, 0.1 to 0.2 C'], L, A2, size=17)
s.ar(210, 394, 210, 414)
s.box(X, 416, W, 70, ['Boost stage 2: constant', 'voltage 2.30 to 2.40 V'], L, A2, size=17)
s.ar(380, 451, 438, 451)
s.box(440, 410, 330, 82, ['Current below set level', 'or timer expired'], '#ffffff', A2, size=17)
s.pl([(770, 451), (788, 451), (788, 95), (382, 95)], A, 2.5)
lab(s, 410, 532, 'Flooded lead acid values, confirm with the battery data sheet', A2, 'middle', 17, 'bold')
lab(s, 410, 562, 'Boost voltage is too high for some loads: isolate or use dropper diodes', INK, 'middle', 17)
fig(slug, 'battery-charger-float-and-boost-mode-flowchart',
    'Float and boost battery charger flowchart with constant current and constant voltage stages',
    'Diagram by Instrumentation Blog of float cum boost charger operation: float at 2.20 to 2.25 V per cell, battery takes over on AC fail, then boost and return to float.',
    'Float and Boost Charging Modes Explained', s.svg())

s = S(560, 'Battery charger current sizing formula with two worked examples, 50 A and 150 A charger')
s.head('Battery Charger Sizing: Two Worked Examples', A2)
s.box(25, 58, 750, 54, ['A = (L + 1.15 x C / H) / k'], A, A2, '#ffffff', 22)
card(s, 25, 130, 360, ['L = 20 A, C = 200 Ah', 'H = 10 h, k = 0.9', '1.15 x 200 / 10 = 23 A', '20 + 23 = 43 A', '43 / 0.9 = 47.78 A', '*Choose a 50 A charger'], A2, L, 18, 34, 'Substation example')
card(s, 415, 130, 360, ['Continuous load 60 A', 'Float current 2 A', 'Largest DC motor 40 A', 'Total = 102 A', '102 x 1.25 = 127.5 A', '*Choose a 150 A unit'], A2, L, 18, 34, '220 V plant, BHEL rule')
s.box(25, 410, 240, 120, ['1.15', 'covers charging', 'losses'], '#ffffff', A2, size=17)
s.box(280, 410, 240, 120, ['H = 8 to 10 h', 'usual recharge', 'time'], '#ffffff', A2, size=17)
s.box(535, 410, 240, 120, ['k derating', '0.8 at 55 °C', '0.9 at 1500 m'], '#ffffff', A2, size=17)
fig(slug, 'battery-charger-current-sizing-formula-infographic',
    'Battery charger sizing formula card with 47.78 A and 127.5 A worked examples',
    'Diagram by Instrumentation Blog of battery charger sizing: 20 A load with 200 Ah over 10 h and k 0.9 gives 47.78 A, and the 220 V plant example gives 127.5 A.',
    '5 Steps to Size a Battery Charger', s.svg())

# ================= 5. Level measurement in corrosive chemicals =================
slug = 'level-measurement-in-corrosive-chemicals'
A, A2, L = '#be123c', '#881337', '#fff1f2'

s = S(580, 'Remote diaphragm seal level transmitter on a corrosive chemical tank with capillary and fill fluid')
s.head('Remote Diaphragm Seal on a Corrosive Chemical Tank', A2)
# tank
rect(s, 60, 80, 240, 330, '#ffffff', INK, 3, 6)
rect(s, 63, 200, 234, 207, '#fde68a', '#ffffff', 0, 0)
s.ln(63, 200, 297, 200, '#b45309', 2.5)
lab(s, 180, 140, 'Vapor space', GREY, 'middle', 17, 'bold')
lab(s, 180, 300, 'Hypochlorite', '#92400e', 'middle', 17, 'bold')
# seal at bottom nozzle
s.ln(300, 370, 330, 370, INK, 6)
rect(s, 330, 346, 16, 48, A, A2, 2, 2)
lab(s, 180, 440, 'Seal diaphragm on the nozzle', A2, 'middle', 17, 'bold')
lab(s, 180, 464, 'is the only wetted part', A2, 'middle', 17, 'bold')
# capillary down to transmitter
s.pl([(346, 370), (420, 370), (420, 500), (520, 500)], '#f59e0b', 4, False)
lab(s, 432, 418, 'Capillary,', '#92400e', 'start', 17, 'bold')
lab(s, 432, 442, 'inert fill', '#92400e', 'start', 17, 'bold')
rect(s, 520, 470, 90, 60, L, A2, 2.5, 8); lab(s, 565, 506, 'LT', A2, 'middle', 20, 'bold')
rect(s, 500, 455, 130, 90, 'none', GREY, 2, 6, '8 5')
lab(s, 565, 570, 'Ventilated cabinet', GREY, 'middle', 17, 'bold')
# elevation dimension
s.ln(650, 370, 650, 500, INK, 2); s.ln(640, 370, 660, 370, INK, 2); s.ln(640, 500, 660, 500, INK, 2)
s.ln(350, 370, 640, 370, GREY, 1.5, '4 4')
lab(s, 668, 430, 'h = 2.2 m', INK, 'start', 18, 'bold')
lab(s, 668, 456, 'seal above LT', INK, 'start', 17)
s.box(430, 80, 345, 120, ['Why remote seals', 'transmitter body is kept', 'away from the chemical', 'and its fumes'], L, A2, size=17)
s.box(430, 220, 345, 110, ['Fill fluid head', 'must be corrected in', 'the zero setting'], '#ffffff', A, size=17)
fig(slug, 'level-measurement-in-corrosive-chemicals-remote-seal-diagram',
    'Level measurement in corrosive chemicals with a remote diaphragm seal, capillary and transmitter',
    'Diagram by Instrumentation Blog of a sodium hypochlorite tank where only the seal diaphragm is wetted and a capillary carries pressure to a transmitter 2.2 m below.',
    'Why Remote Diaphragm Seals Are the Go-To for Aggressive Chemicals', s.svg())

s = S(580, 'Six step level sensor selection flowchart for corrosive chemical tanks')
s.head('Level Sensor Selection for Corrosive Chemicals', A2)
steps = [['1. Document the chemical,', 'concentration and temperature'], ['2. Check a verified', 'compatibility chart'],
         ['3. Favor non contact or', 'remote seal designs'], ['4. Rate the housing for', 'vapor exposure'],
         ['5. Avoid dissimilar metal', 'contact at joints'], ['6. Plan a periodic', 'inspection schedule']]
for i, st in enumerate(steps):
    col, row = i // 3, i % 3
    x = 40 + col * 400; y = 70 + row * 110
    s.box(x, y, 320, 70, st, A if i == 5 else L, A2, '#ffffff' if i == 5 else A2, 17)
    if row < 2: s.ar(x + 160, y + 70, x + 160, y + 108)
s.pl([(200, 360), (200, 384), (400, 384), (400, 48), (600, 48), (600, 68)], A2, 2.5)
s.dia(400, 470, 330, 100, ['Material rated at actual', 'concentration and temp?'], '#fff7e6', A2, 17)
s.box(25, 430, 180, 80, ['No: pick', 'another material'], '#fff1f2', RED, size=17)
s.ar(235, 470, 207, 470)
s.box(595, 430, 180, 80, ['Yes: install', 'and inspect'], '#ecfdf5', GREEN, size=17)
s.ar(565, 470, 593, 470)
lab(s, 400, 556, 'Apply this check at step 2 for every wetted part', A2, 'middle', 17, 'bold')
fig(slug, 'level-measurement-in-corrosive-chemicals-selection-flowchart',
    'Corrosive tank level sensor selection flowchart with chemical data, compatibility chart and housing rating',
    'Diagram by Instrumentation Blog of the six step selection approach for corrosive chemical level sensors, from documenting the chemical to planning inspections.',
    'A Step-by-Step Sensor Selection Approach', s.svg())

s = S(560, 'Diaphragm seal elevation correction example 980 kg/m3 fill at 2.2 m and level technology verdicts')
s.head('Remote Seal Elevation Correction Worked Example', A2)
card(s, 25, 60, 340, ['delta P = rho x 9.81 x h', '*rho fill = 980 kg/m3', '*h = 2.2 m, seal above LT', '980 x 9.81 x 2.2', '*= 21.15 kPa', '21.15 x 0.1450377', '*= 3.068 psi', 'Add to the zero setting'], A2, L, 18, 34, 'Sodium hypochlorite tank')
table(s, 385, 60, [(185, 'Technology'), (205, 'Verdict')],
      [['Non contact radar', 'Strongly recommended'], ['DP, remote seal', 'Strongly recommended'], ['Guided wave', 'Good, PFA probe'],
       ['Ultrasonic', 'Good, vapor rated'], ['Capacitance', 'Caution, PTFE'], ['Magnetic gauge', 'Caution, float']], A, A2, L, 48, 17)
s.box(25, 430, 750, 100, ['Skip the correction and the transmitter reads about 3 psi', 'off at every point, an error from capillary mounting,', 'not sensor accuracy'], '#ffffff', A, size=17, bold_first=False)
fig(slug, 'level-measurement-in-corrosive-chemicals-seal-correction-infographic',
    'Diaphragm seal elevation correction example: 980 kg/m3 fill fluid, 2.2 m, 21.15 kPa or 3.068 psi',
    'Diagram by Instrumentation Blog of the remote seal correction 980 x 9.81 x 2.2 giving 21.15 kPa or 3.068 psi, beside level technology verdicts for corrosive service.',
    'Let Us Take an Example', s.svg())

# ================= 6. Dissolved oxygen sensor calibration =================
slug = 'dissolved-oxygen-sensor-calibration'
A, A2, L = '#0e7490', '#164e63', '#ecfeff'

s = S(560, 'Dissolved oxygen sensor air calibration setup with vented cup, water and transmitter')
s.head('Dissolved Oxygen Sensor Air Calibration Setup', A2)
s.pl([(160, 200), (160, 470), (380, 470), (380, 200)], INK, 3, False)
rect(s, 163, 410, 214, 57, '#bae6fd', '#ffffff', 0, 0)
lab(s, 270, 446, 'About 3 cm water', '#075985', 'middle', 17, 'bold')
rect(s, 150, 186, 96, 16, '#d1d5db', INK, 2, 2); rect(s, 294, 186, 26, 16, '#d1d5db', INK, 2, 2); rect(s, 350, 186, 40, 16, '#d1d5db', INK, 2, 2)
s.ar(335, 196, 335, 150, GREY, 2)
lab(s, 335, 140, 'Vent hole', GREY, 'middle', 17, 'bold')
rect(s, 246, 92, 48, 208, '#e5e7eb', INK, 2.5, 6)
rect(s, 246, 300, 48, 40, A, A2, 2.5, 4)
s.ln(248, 342, 292, 342, '#f59e0b', 4)
lab(s, 150, 300, 'Sensor tip', A2, 'end', 17, 'bold')
lab(s, 150, 324, 'above water', A2, 'end', 17, 'bold')
lab(s, 150, 372, 'Water saturated', INK, 'end', 17)
lab(s, 150, 396, 'air = 100 %', INK, 'end', 17, 'bold')
s.pl([(270, 92), (270, 66), (420, 66), (420, 115), (447, 115)], INK, 2.5)
s.box(450, 80, 320, 70, ['DO transmitter', 'slope at 100 % saturation'], A, A2, '#ffffff', 17)
s.box(450, 170, 320, 56, ['Barometric pressure, mbar'], L, A2, A2, 17)
s.box(450, 240, 320, 56, ['Salinity, ppt'], L, A2, A2, 17)
s.box(450, 310, 320, 56, ['Temperature, steady'], L, A2, A2, 17)
s.box(450, 390, 320, 90, ['Zero point if needed', 'nitrogen or oxygen', 'free solution'], '#ffffff', A2, size=17)
lab(s, 400, 530, 'Never seal the cup, it must vent to the atmosphere', A2, 'middle', 18, 'bold')
fig(slug, 'dissolved-oxygen-sensor-calibration-air-cup-setup-diagram',
    'Dissolved oxygen sensor calibration in a vented cup with water saturated air and site pressure entry',
    'Diagram by Instrumentation Blog of DO air calibration: the sensor sits above about 3 cm of water in a vented cup while pressure, salinity and temperature are entered.',
    'What Is Dissolved Oxygen Sensor Calibration?', s.svg())

s = S(600, 'Dissolved oxygen sensor calibration eight step flowchart with air point and optional zero')
s.head('DO Sensor Calibration Steps: Air and Zero', A2)
steps = [['1. Inspect', 'membrane or optical cap'], ['2. Polarise', 'polarographic sensor'], ['3. Rinse and dry', 'blot the membrane'],
         ['4. Prepare air', 'vented cup above water'], ['5. Enter conditions', 'pressure and salinity'], ['6. Stabilise', 'reading and temperature'],
         ['7. Accept air point', '100 % saturation, slope']]
for i, st in enumerate(steps):
    col = 0 if i < 4 else 1
    row = i if i < 4 else i - 4
    x = 40 + col * 400; y = 70 + row * 100
    s.box(x, y, 320, 72, st, A if i == 6 else L, A2, '#ffffff' if i == 6 else A2, 17)
    if i not in (3, 6): s.ar(x + 160, y + 72, x + 160, y + 98)
s.pl([(200, 442), (200, 462), (380, 462), (380, 54), (600, 54), (600, 68)], A2, 2.5)
s.ar(600, 342, 600, 352)
s.dia(600, 400, 300, 96, ['Low range work,', 'boiler feedwater?'], '#fff7e6', A2, 17)
s.ar(600, 448, 600, 474); lab(s, 614, 466, 'Yes', GREEN, 'start', 17, 'bold')
s.box(440, 476, 320, 64, ['8. Zero with nitrogen', 'read after 2 to 3 min'], A, A2, '#ffffff', 17)
s.pl([(750, 400), (782, 400), (782, 572), (200, 572)], GREY, 2, False)
s.ln(600, 540, 600, 572, GREY, 2)
s.ar(200, 572, 200, 542, GREY, 2)
lab(s, 766, 390, 'No', RED, 'middle', 17, 'bold')
s.box(40, 490, 320, 50, ['Record as found and as left'], '#ffffff', A2, A2, 17)
fig(slug, 'dissolved-oxygen-sensor-calibration-steps-flowchart',
    'DO sensor calibration flowchart: inspect, polarise, prepare air, enter pressure, accept slope, zero',
    'Diagram by Instrumentation Blog of the eight dissolved oxygen sensor calibration steps, from inspecting the membrane to accepting the air point and an optional nitrogen zero.',
    'Dissolved Oxygen Sensor Calibration Steps: Zero and Air', s.svg())

s = S(560, 'Dissolved oxygen saturation versus temperature and solved site example at 950 mbar')
s.head('DO Saturation Curve and 950 mbar Site Example', A2)
ox, oy, gw, gh = 80, 450, 300, 330
s.ln(ox, oy, ox + gw, oy, INK, 2.5); s.ln(ox, oy, ox, oy - gh, INK, 2.5)
data = [(0, 14.62), (5, 12.77), (10, 11.29), (15, 10.08), (20, 9.09), (25, 8.26), (30, 7.56), (35, 6.95), (40, 6.41)]
X = lambda T: ox + T / 40 * gw
Y = lambda c: oy - (c - 4) / 12 * gh
s.pl([(X(T), Y(c)) for T, c in data], A, 3.5, False)
for T, c in data: dot(s, X(T), Y(c), A2, 4)
for T in (0, 20, 40): lab(s, X(T), oy + 26, str(T), INK, 'middle', 17)
for c in (6, 10, 14): lab(s, ox - 10, Y(c) + 6, str(c), INK, 'end', 17); s.ln(ox, Y(c), ox + gw, Y(c), '#e5e7eb', 1)
lab(s, ox + gw / 2, oy + 52, 'Water temperature, °C', INK, 'middle', 17, 'bold')
lab(s, ox - 50, 90, 'mg/L, fresh water, 760 mmHg', A2, 'start', 17, 'bold')
lab(s, X(0) + 14, Y(14.62) + 4, '14.62', A2, 'start', 17, 'bold')
lab(s, X(40), Y(6.41) - 14, '6.41', A2, 'middle', 17, 'bold')
lab(s, X(25) + 10, Y(8.26) - 12, '8.26', A2, 'start', 17, 'bold')
card(s, 420, 60, 355, ['25 °C, 950 mbar, fresh', 'reading 7.20 mg/L', '8.26 x 950 / 1013.25 = 7.74', 'exact with vapour = 7.73', '7.20 / 7.73 x 100', '*= 93.1 % saturation', 'Pressure left at 1013.25:', '*87.2 %, about 6 points off'], A2, L, 18, 34, 'Solved site example')
fig(slug, 'dissolved-oxygen-sensor-calibration-saturation-example-infographic',
    'Oxygen saturation mg/L versus temperature chart with 950 mbar example giving 93.1 percent',
    'Diagram by Instrumentation Blog of oxygen solubility from 14.62 mg/L at 0 °C to 6.41 mg/L at 40 °C and the site example where 950 mbar gives 93.1 % saturation.',
    'Solved Example: Dissolved Oxygen Sensor Calibration at a Site', s.svg())

# ================= 7. SCADA SQL database logging =================
slug = 'scada-sql-database-logging'
A, A2, L = '#4338ca', '#312e81', '#eef2ff'

s = S(560, 'SCADA SQL database logging architecture from PLCs through SCADA server to SQL tables and reports')
s.head('SCADA SQL Database Logging Architecture', A2)
for i, nm in enumerate(['PLC 1', 'PLC 2', 'PLC 3']):
    y = 90 + i * 90
    s.box(25, y, 120, 56, [nm], '#ffffff', A2, A2, 17)
    s.ar(145, y + 28, 203, 200 if i == 1 else (170 if i == 0 else 230))
rect(s, 205, 70, 230, 290, L, A, 2.5, 12)
lab(s, 320, 100, 'SCADA server', A2, 'middle', 19, 'bold')
s.box(220, 120, 200, 64, ['Tag history', 'own timestamp'], '#ffffff', A2, size=17)
s.box(220, 196, 200, 64, ['Transaction', 'groups, trigger'], '#ffffff', A2, size=17)
s.box(220, 272, 200, 64, ['Store and', 'forward buffer'], '#ffffff', A2, size=17)
s.ar(435, 215, 488, 215, A2, 3)
# database cylinder
s.raw(f'<path d="M490 110 v200 a75 20 0 0 0 150 0 v-200" fill="{L}" stroke="{A2}" stroke-width="2.5"/>')
s.raw(f'<ellipse cx="565" cy="110" rx="75" ry="20" fill="#c7d2fe" stroke="{A2}" stroke-width="2.5"/>')
lab(s, 565, 170, 'SQL Server,', A2, 'middle', 17, 'bold')
lab(s, 565, 194, 'MySQL or', A2, 'middle', 17, 'bold')
lab(s, 565, 218, 'PostgreSQL', A2, 'middle', 17, 'bold')
lab(s, 565, 262, 'Tall and', INK, 'middle', 17)
lab(s, 565, 286, 'wide tables', INK, 'middle', 17)
s.ar(640, 215, 668, 215, A2, 3)
for i, nm in enumerate(['Excel', 'Power BI', 'MES', 'Web pages']):
    s.box(670, 110 + i * 56, 110, 44, [nm], A, A2, '#ffffff', 17)
s.box(25, 390, 365, 140, ['Tag history', 'Tag A every 10 s,', 'Tag B twice a day,', 'best for trends'], '#ffffff', A2, size=17)
s.box(410, 390, 365, 140, ['Transaction group', 'many items share one', 'timestamp, best for', 'batches and audits'], '#ffffff', A2, size=17)
fig(slug, 'scada-sql-database-logging-architecture-diagram',
    'SCADA SQL database logging architecture diagram with PLCs, SCADA server, SQL tables and reports',
    'Diagram by Instrumentation Blog of SCADA SQL logging where the SCADA server bridges PLCs and a SQL database through tag history or transaction groups for reports.',
    'What Is SCADA SQL Logging?', s.svg())

s = S(590, 'Seven practical steps for SCADA SQL logging from questions to backups')
s.head('7 Steps for SCADA SQL Logging Setup', A2)
steps = [['1. Define the questions', 'reports and queries needed'], ['2. Pick the method', 'tag history or groups'],
         ['3. Design the tables', 'tall or wide, data types'], ['4. Add indexes', 'timestamp plus tag or batch'],
         ['5. Set rates and deadbands', 'log as fast as it changes'], ['6. Plan retention', 'monthly partitions, drop old'],
         ['7. Secure and back up', 'least privilege, nightly']]
for i, st in enumerate(steps):
    col = 0 if i < 4 else 1
    row = i if i < 4 else i - 4
    x = 40 + col * 400; y = 66 + row * 104
    s.box(x, y, 320, 74, st, A if i == 6 else L, A2, '#ffffff' if i == 6 else A2, 17)
    if i not in (3, 6): s.ar(x + 160, y + 74, x + 160, y + 102)
s.pl([(200, 452), (200, 476), (380, 476), (380, 50), (600, 50), (600, 64)], A2, 2.5)
s.box(440, 380, 320, 120, ['Step 5 sets the size', 'a slow temperature every', 'second stores repeated', 'rows, use deadbands'], '#ffffff', A, size=17)
s.box(40, 500, 320, 72, ['Store time in UTC,', 'convert to IST in reports'], '#ffffff', A2, size=17, bold_first=False)
s.box(440, 520, 320, 52, ['Turn on store and forward'], '#ffffff', A2, A2, 17, False)
fig(slug, 'scada-sql-database-logging-setup-steps-flowchart',
    'SCADA SQL logging setup flowchart: method, table design, indexes, deadbands, retention and backup',
    'Diagram by Instrumentation Blog of the seven steps for SCADA SQL logging, from defining report questions and table design to deadbands, partitions and secure backups.',
    '7 Practical Steps for SCADA SQL Logging', s.svg())

s = S(560, 'SCADA SQL storage sizing tall table 25.23 GB versus wide table 2.55 GB for 200 tags at 10 s')
s.head('SQL Storage Sizing: Tall vs Wide Table, 1 Year', A2)
card(s, 25, 60, 370, ['200 tags, 10 s, 40 bytes, 365 d', '200 x 86400 / 10', '*= 1728000 rows a day', 'x 40 = 69.1 MB a day', '*x 365 = 25.23 GB'], A2, L, 18, 34, 'Tall table')
card(s, 405, 60, 370, ['One row of 200 REALs', '8 + 200 x 4 = 808 bytes', '*8640 rows a day', '808 x 8640 = 6.98 MB', '*x 365 = 2.55 GB'], A2, L, 18, 34, 'Wide table')
ox, oy, sc = 130, 500, 620 / 26.0
for i, (nm, v, c) in enumerate([('Tall', 25.23, A), ('Wide', 2.55, '#16a34a')]):
    y = 340 + i * 70
    lab(s, ox - 12, y + 30, nm, A2, 'end', 18, 'bold')
    rect(s, ox, y, v * sc, 44, c, c, 1, 4)
    lab(s, ox + v * sc + 8 if v < 20 else ox + v * sc - 10, y + 29, f'{v} GB', '#ffffff' if v > 20 else INK, 'start' if v < 20 else 'end', 18, 'bold')
xl = ox + 10 * sc
s.ln(xl, 318, xl, 470, RED, 3, '8 5')
lab(s, xl + 8, 324, '10 GB SQL Server Express limit', RED, 'start', 17, 'bold')
lab(s, 400, 520, 'Wide layout is about ten times smaller here, before index overhead', A2, 'middle', 17, 'bold')
fig(slug, 'scada-sql-database-logging-storage-sizing-infographic',
    'SCADA SQL database logging storage chart: tall 25.23 GB versus wide 2.55 GB per year',
    'Diagram by Instrumentation Blog of SQL storage for 200 tags at 10 s over 365 days, 25.23 GB in a tall table and 2.55 GB in a wide table, against the 10 GB Express limit.',
    'Storage Sizing Formula', s.svg())

# ================= 8. Network switches =================
slug = 'network-switches-scada-dcs'
A, A2, L = '#b45309', '#78350f', '#fffbeb'

s = S(560, 'Network switches across Purdue levels in SCADA and DCS architecture')
s.head('Network Switches by Purdue Level in SCADA and DCS', A2)
levels = [('Level 4 to 5', 'ERP and business systems', '#f3f4f6'), ('Level 3', 'MES, historians, batch', '#fef3c7'),
          ('Level 2', 'SCADA and DCS supervisory', '#fde68a'), ('Level 0 to 1', 'Field devices, basic control', '#fcd34d')]
for i, (lv, d, c) in enumerate(levels):
    y = 62 + i * 112
    rect(s, 25, y, 750, 96, c, A2, 2, 10)
    lab(s, 45, y + 40, lv, A2, 'start', 19, 'bold')
    lab(s, 45, y + 70, d, INK, 'start', 17)
    rect(s, 360, y + 26, 130, 44, A if i in (1, 2) else '#ffffff', A2, 2, 6)
    lab(s, 425, y + 54, 'Switch' if i in (1, 2) else ('IT switch' if i == 0 else 'I/O'), '#ffffff' if i in (1, 2) else A2, 'middle', 17, 'bold')
    if i < 3: s.ln(425, y + 70, 425, y + 138, INK, 3)
lab(s, 640, 94, 'IT network', GREY, 'middle', 17, 'bold')
lab(s, 640, 208, 'More throughput,', INK, 'middle', 17)
lab(s, 640, 232, 'relaxed timing', INK, 'middle', 17)
lab(s, 640, 320, 'Deterministic, low', INK, 'middle', 17)
lab(s, 640, 344, 'latency, QoS', INK, 'middle', 17)
lab(s, 640, 432, 'GOOSE trip under', INK, 'middle', 17)
lab(s, 640, 456, '4 ms in IEC 61850', INK, 'middle', 17)
fig(slug, 'network-switches-purdue-model-levels-diagram',
    'Network switches in SCADA and DCS architecture diagram across Purdue levels 0 to 5',
    'Diagram by Instrumentation Blog of industrial network switches at Purdue Level 2 and Level 3, with deterministic control traffic below and relaxed historian traffic above.',
    'Latency, Standards Compliance, and the Purdue Model', s.svg())

s = S(580, 'Choosing a network switch redundancy protocol by allowed recovery time')
s.head('Switch Redundancy Protocol Selection Flowchart', A2)
s.box(240, 56, 320, 56, ['How long can the process', 'lose the network?'], L, A2, size=17)
s.ar(400, 112, 400, 132)
s.dia(400, 180, 340, 92, ['No interruption', 'allowed at all?'], '#fff7e6', A2, 17)
s.ar(570, 180, 618, 180); lab(s, 594, 170, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(620, 146, 160, 68, ['PRP or HSR', 'zero, seamless'], A, A2, '#ffffff', 17)
s.ar(400, 226, 400, 250); lab(s, 414, 244, 'No', RED, 'start', 17, 'bold')
s.dia(400, 298, 340, 92, ['30 to 500 ms', 'acceptable?'], '#fff7e6', A2, 17)
s.ar(570, 298, 618, 298); lab(s, 594, 288, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(620, 264, 160, 68, ['MRP ring', '500, 200, 30 ms'], A, A2, '#ffffff', 17)
s.ar(400, 344, 400, 368); lab(s, 414, 362, 'No', RED, 'start', 17, 'bold')
s.dia(400, 416, 340, 92, ['1 to 2 s', 'acceptable?'], '#fff7e6', A2, 17)
s.ar(570, 416, 618, 416); lab(s, 594, 406, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(620, 382, 160, 68, ['RSTP', '1 to 2 s'], A, A2, '#ffffff', 17)
s.ar(400, 462, 400, 484); lab(s, 414, 478, 'No', RED, 'start', 17, 'bold')
s.box(240, 486, 320, 64, ['Classic STP, 30 to 50 s,', 'rarely acceptable'], '#fff1f2', RED, size=17)
s.box(20, 160, 180, 290, ['Also check', 'QoS priority', 'VLAN 802.1Q', 'IGMP snooping', 'ACLs, 802.1X', 'Dual power'], '#ffffff', A2, size=17)
fig(slug, 'network-switches-redundancy-protocol-selection-flowchart',
    'Industrial switch redundancy flowchart choosing PRP, HSR, MRP, RSTP or STP by recovery time',
    'Diagram by Instrumentation Blog of choosing a switch redundancy protocol: PRP or HSR for zero loss, MRP for 30 to 500 ms, RSTP for 1 to 2 s and STP at 30 to 50 s.',
    'Reliability and Redundancy', s.svg())

s = S(560, 'Industrial network switch requirements infographic with recovery times and environmental ratings')
s.head('Industrial Network Switch Specs at a Glance', A2)
ox, y0 = 210, 74
lab(s, 400, y0, 'Recovery time after a fault (log scale)', A2, 'middle', 18, 'bold')
bars = [('STP', 40, '30 to 50 s'), ('RSTP', 1.5, '1 to 2 s'), ('MRP', 0.5, '30 to 500 ms'), ('PRP or HSR', 0.0, 'zero')]
for i, (nm, v, txt) in enumerate(bars):
    y = 94 + i * 50
    lab(s, ox - 12, y + 26, nm, A2, 'end', 17, 'bold')
    w = 0 if v == 0 else (math.log10(v) + 2) / (math.log10(50) + 2) * 360
    if w: rect(s, ox, y + 4, w, 32, A, A2, 1.5, 4)
    lab(s, ox + w + 10, y + 26, txt, INK, 'start', 17, 'bold')
cards = [('Temperature', ''), ('Ingress', 'IP30 panel, IP66', 'or IP67 field'), ('Power', '12 to 48 VDC', 'dual inputs'),
         ('VLAN tag', '4 bytes, ID 1', 'to 4094'), ('Mounting', 'DIN rail', 'in panels'), ('GOOSE', 'Type 1A trip', 'under 4 ms')]
cards[0] = ('Temperature', 'minus 40 °C', 'to plus 75 °C')
for i, (h, a, b) in enumerate(cards):
    col, row = i % 3, i // 3
    s.box(25 + col * 255, 310 + row * 120, 240, 104, [h, a, b], L, A2, size=17)
fig(slug, 'network-switches-industrial-specs-infographic',
    'Industrial switch specs for SCADA and DCS: recovery times, temperature, IP rating, power and VLAN',
    'Diagram by Instrumentation Blog of industrial switch requirements: redundancy recovery from 30 to 50 s down to zero, minus 40 to 75 °C rating, IP30 to IP67 and 12 to 48 VDC.',
    'Management, Monitoring, and Environmental Requirements', s.svg())

# ================= 9. Power quality issues =================
slug = 'power-quality-issues-vfd-plc'
A, A2, L = '#a21caf', '#701a75', '#fdf4ff'

s = S(560, 'Power quality issues entering a VFD DC bus and a PLC 24 VDC supply from the AC network')
s.head('How Power Quality Issues Reach a VFD and a PLC', A2)
s.box(25, 200, 130, 100, ['AC supply', '3 phase'], '#ffffff', A2, size=17)
s.ln(155, 250, 200, 250, INK, 4)
s.ln(200, 150, 200, 400, INK, 4)
# VFD path
s.ar(200, 150, 238, 150, INK, 3)
rect(s, 240, 100, 420, 110, L, A, 2.5, 12)
lab(s, 450, 92, 'VFD', A2, 'middle', 18, 'bold')
s.box(255, 120, 115, 72, ['Rectifier'], '#ffffff', A2, A2, 17)
s.ar(370, 156, 393, 156)
s.box(395, 120, 115, 72, ['DC bus'], A, A2, '#ffffff', 17)
s.ar(510, 156, 533, 156)
s.box(535, 120, 115, 72, ['IGBT', 'inverter'], '#ffffff', A2, size=17)
s.ar(660, 156, 688, 156, INK, 3)
circ(s, 728, 156, 36, '#ffffff', INK, 3); lab(s, 728, 162, 'M', INK, 'middle', 20, 'bold')
# PLC path
s.ar(200, 400, 238, 400, INK, 3)
rect(s, 240, 350, 420, 110, L, A, 2.5, 12)
lab(s, 450, 482, 'PLC panel', A2, 'middle', 18, 'bold')
s.box(255, 370, 175, 72, ['SMPS', '24 VDC'], '#ffffff', A2, size=17)
s.ar(430, 406, 468, 406)
s.box(470, 370, 175, 72, ['CPU and', 'I/O modules'], A, A2, '#ffffff', size=17)
# disturbance labels
dist = ['Sags', 'Surges', 'Harmonics', 'Noise', 'Imbalance', 'Transients']
for i, d in enumerate(dist):
    x = 260 + (i % 3) * 140; y = 248 + (i // 3) * 42
    rect(s, x, y - 22, 120, 32, '#fff1f2', RED, 1.5, 16); lab(s, x + 60, y, d, RED, 'middle', 17, 'bold')
s.ln(25, 520, 775, 520, '#15803d', 3)
lab(s, 400, 548, 'Poor grounding and bonding upsets both reference points', '#15803d', 'middle', 17, 'bold')
s.ln(600, 460, 600, 520, '#15803d', 2, '5 4'); s.ln(700, 192, 700, 520, '#15803d', 2, '5 4')
fig(slug, 'power-quality-issues-vfd-plc-supply-path-diagram',
    'Power quality issues diagram showing sags, surges, harmonics and noise reaching a VFD and a PLC',
    'Diagram by Instrumentation Blog of how supply disturbances reach a VFD rectifier and DC bus and a PLC 24 VDC supply, with grounding as the shared reference.',
    'Why VFDs and PLCs Are So Sensitive to Power Quality Issues', s.svg())

s = S(590, 'PLC tripping and VFD fault power quality troubleshooting flowchart')
s.head('Tracing Power Quality Issues Behind VFD and PLC Trips', A2)
s.box(240, 56, 320, 56, ['VFD trips, PLC resets or', 'comms drop out'], A, A2, '#ffffff', 17)
s.ar(400, 112, 400, 130)
s.box(240, 132, 320, 56, ['Log fault codes and review', 'event logs for patterns'], L, A2, size=17)
s.ar(400, 188, 400, 206)
s.box(240, 208, 320, 56, ['Record voltage over time,', 'not a multimeter spot check'], L, A2, size=17)
s.ar(400, 264, 400, 280)
s.dia(400, 326, 320, 90, ['Faults line up', 'with dips?'], '#fff7e6', A2, 17)
s.ar(560, 326, 608, 326); lab(s, 584, 316, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(610, 296, 170, 60, ['Voltage sags'], '#ffffff', A2, A2, 17)
s.ar(400, 371, 400, 392); lab(s, 414, 386, 'No', RED, 'start', 17, 'bold')
s.box(240, 394, 320, 56, ['Run a harmonic analysis', 'and thermal imaging'], L, A2, size=17)
s.ar(560, 422, 608, 422)
s.box(610, 392, 170, 60, ['Harmonics,', 'heating'], '#ffffff', A2, size=17)
s.ar(400, 450, 400, 468)
s.box(240, 470, 320, 56, ['Inspect grounding and', 'cable shielding'], L, A2, size=17)
s.ar(560, 498, 608, 498)
s.box(610, 468, 170, 60, ['Noise, poor', 'grounding'], '#ffffff', A2, size=17)
s.box(20, 160, 190, 250, ['Surge protection', 'only covers', 'transients, not', 'sags, harmonics,', 'imbalance or', 'grounding'], '#ffffff', A, size=17)
lab(s, 400, 568, 'Sags are the most frequent cause of VFD trips', A2, 'middle', 17, 'bold')
fig(slug, 'power-quality-issues-troubleshooting-flowchart',
    'PLC tripping power quality flowchart: fault logs, voltage recording, harmonics and grounding checks',
    'Diagram by Instrumentation Blog of tracing power quality issues behind VFD trips and PLC resets with fault logs, voltage recording, harmonic analysis and grounding checks.',
    'How to Identify Power Quality Problems Early', s.svg())

s = S(600, 'Seven power quality issues and how each one affects a VFD and a PLC')
s.head('7 Power Quality Issues: Effect on VFD and PLC', A2)
table(s, 25, 56, [(190, 'Issue'), (280, 'On a VFD'), (280, 'On a PLC')],
      [['Voltage sag', 'Under voltage trip', 'Reboot, I/O glitch'], ['Surge, spike', 'IGBT or rectifier damage', 'Power module burns'],
       ['Harmonics', 'Heating, overcurrent', 'Supply noise, unstable I/O'], ['EMI and RFI', 'Erratic speed, encoder', 'False inputs, comms loss'],
       ['Imbalance', 'Motor overheating', 'Hot power supply'], ['Poor grounding', 'Ground fault alarms', 'Dropouts, frozen HMI'],
       ['Transients', 'DC bus overvoltage', 'Reset, corrupt memory']], A, A2, L, 56, 17)
s.box(25, 518, 750, 60, ['A trip, a reset and a dropout can share one power quality cause'], A, A2, '#ffffff', 18)
fig(slug, 'power-quality-issues-vfd-plc-effects-infographic',
    'Power quality issues chart with seven causes and their effects on VFDs and PLCs',
    'Diagram by Instrumentation Blog of seven power quality issues, from sags and surges to grounding and transients, and the typical symptom each causes on a VFD and a PLC.',
    'The 7 Power Quality Issues That Damage VFDs and PLCs', s.svg())

# ================= 10. Dead weight tester calculation =================
slug = 'dead-weight-tester-calculation'
A, A2, L = '#1d4ed8', '#1e3a8a', '#eff6ff'

s = S(580, 'Dead weight tester with weights, piston, oil, screw pump and gauge 0.2 m below the piston')
s.head('Dead Weight Tester Calculation: Forces and Heights', A2)
# weights
for i in range(3):
    rect(s, 150, 70 + i * 30, 140, 26, '#9ca3af', INK, 2, 3)
lab(s, 220, 116, 'm = 20 kg', '#ffffff', 'middle', 17, 'bold')
s.ar(330, 86, 330, 150, RED, 3); lab(s, 342, 112, 'F = m x g', RED, 'start', 17, 'bold')
rect(s, 205, 160, 30, 90, '#d1d5db', INK, 2, 2)
lab(s, 250, 206, 'Piston, A', A2, 'start', 17, 'bold')
rect(s, 190, 250, 60, 60, '#ffffff', INK, 3, 0)
rect(s, 193, 250, 54, 58, '#fde68a', '#fde68a', 0, 0)
# oil line
s.ln(190, 300, 110, 300, '#b45309', 10); s.ln(110, 300, 110, 380, '#b45309', 10)
s.ln(110, 380, 600, 380, '#b45309', 10)
s.box(330, 400, 170, 56, ['Screw pump'], L, A2, A2, 17)
s.ln(415, 385, 415, 400, INK, 3)
s.ln(600, 380, 600, 356, '#b45309', 10)
circ(s, 600, 320, 36, '#ffffff', INK, 3); s.ln(600, 320, 620, 300, RED, 3); dot(s, 600, 320, INK, 5)
lab(s, 600, 272, 'Gauge under test', A2, 'middle', 17, 'bold')
s.ln(250, 250, 720, 250, GREY, 1.5, '4 4')
s.ln(640, 320, 720, 320, GREY, 1.5, '4 4')
s.ln(700, 250, 700, 320, INK, 2); s.ln(690, 250, 710, 250, INK, 2); s.ln(690, 320, 710, 320, INK, 2)
lab(s, 712, 280, 'h =', INK, 'start', 18, 'bold')
lab(s, 712, 304, '0.2 m', INK, 'start', 18, 'bold')
lab(s, 380, 244, 'Piston face', GREY, 'middle', 17)
lab(s, 60, 500, 'P = m x g x (1 minus rho air / rho m) / (A0 x (1 + alpha x delta t))', A2, 'start', 17, 'bold')
lab(s, 60, 534, 'Head = rho oil x g x h, added when the gauge sits below the piston', INK, 'start', 17)
s.box(500, 70, 275, 110, ['Example', '1 cm2 piston at 20 °C', 'piston runs at 25 °C'], L, A2, size=17)
fig(slug, 'dead-weight-tester-calculation-forces-diagram',
    'Dead weight tester calculation diagram with weights, piston area, oil, pump and gauge head height',
    'Diagram by Instrumentation Blog of a dead weight tester where mass times local gravity acts on the piston area, with a screw pump and the gauge head height difference.',
    'Dead Weight Tester Formula P = mg/A', s.svg())

s = S(600, 'Dead weight tester calculation steps at the bench flowchart')
s.head('Dead Weight Tester Calculation at the Bench', A2)
steps = [['1. Read certificates', 'masses, area, tref, g'], ['2. Level the tester', 'piston truly vertical'], ['3. Measure conditions', 'piston and room temp'],
         ['4. Load and spin', 'float at mid stroke'], ['5. Apply corrections', 'gravity, temp, buoyancy, head'], ['6. Record errors', 'device vs corrected value']]
for i, st in enumerate(steps):
    col, row = i // 3, i % 3
    x = 40 + col * 400; y = 66 + row * 110
    s.box(x, y, 320, 74, st, A if i == 5 else L, A2, '#ffffff' if i == 5 else A2, 17)
    if row < 2: s.ar(x + 160, y + 74, x + 160, y + 108)
s.pl([(200, 360), (200, 384), (380, 384), (380, 50), (600, 50), (600, 64)], A2, 2.5)
s.dia(400, 460, 360, 100, ['Weight set made for', 'local gravity?'], '#fff7e6', A2, 17)
s.ar(220, 460, 192, 460); lab(s, 206, 450, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(20, 424, 170, 72, ['Use 9.80665,', 'no g ratio'], '#ecfdf5', GREEN, size=17)
s.ar(580, 460, 608, 460); lab(s, 594, 450, 'No', RED, 'middle', 17, 'bold')
s.box(610, 424, 170, 72, ['Apply ratio', 'g local / g std'], '#fff1f2', RED, size=17)
lab(s, 400, 566, 'Writing every correction keeps the traceability chain intact', A2, 'middle', 17, 'bold')
fig(slug, 'dead-weight-tester-calculation-bench-steps-flowchart',
    'Dead weight tester calculation flowchart from certificates and levelling to corrections and errors',
    'Diagram by Instrumentation Blog of the bench steps for a dead weight tester calculation and the check of whether the weight set already matches local gravity.',
    'Step by Step Dead Weight Tester Calculation at the Bench', s.svg())

s = S(580, 'Dead weight tester solved example in Pune: 19.6133 bar nominal corrected to 19.5666 bar')
s.head('Dead Weight Tester Solved Example: Pune Lab', A2)
card(s, 25, 60, 400, ['Nominal: 20 x 9.80665 / 0.0001', '*= 19.6133 bar', 'Gravity: 20 x 9.7856 = 195.712 N', 'Buoyancy: x (1 minus 1.2/8000)', '= 195.683 N', 'Area: 0.0001 x (1 + 0.000017 x 5)', '195.683 / 0.00010000850', '*P = 19.5666 bar'], A2, L, 17, 34, '20 kg on 1 cm2 at 25 °C')
lab(s, 600, 84, 'Error if ignored, ppm', A2, 'middle', 18, 'bold')
bx, sc = 520, 230 / 2400
for i, (nm, v, c) in enumerate([('Gravity', 2147, A), ('Buoyancy', 150, '#0891b2'), ('Temp', 85, '#7c3aed'), ('Total', 2381, RED)]):
    y = 104 + i * 66
    lab(s, bx - 10, y + 28, nm, A2, 'end', 17, 'bold')
    rect(s, bx, y + 6, v * sc, 34, c, c, 1, 4)
    if v > 1000: lab(s, bx + v * sc - 8, y + 29, str(v), '#ffffff', 'end', 17, 'bold')
    else: lab(s, bx + v * sc + 8, y + 29, str(v), INK, 'start', 17, 'bold')
s.box(25, 400, 360, 90, ['Gauge 0.2 m below piston', '860 x 9.7856 x 0.2 = 16.8 mbar', 'gauge sees 19.5834 bar'], '#ffffff', A2, size=17)
s.box(415, 400, 360, 90, ['About 0.24 % total', 'worse than a 0.1 %', 'accuracy class'], RED, RED, '#ffffff', 17)
s.box(25, 510, 750, 50, ['Mass for 10 bar in Pune: 10.2206 kg, against 10.1972 kg at standard g'], L, A2, A2, 17, False)
fig(slug, 'dead-weight-tester-calculation-pune-example-infographic',
    'Dead weight tester calculation example: gravity, buoyancy and temperature errors, 19.5666 bar result',
    'Diagram by Instrumentation Blog of the Pune example: 20 kg on a 1 cm2 piston reads 19.5666 bar after gravity, buoyancy and temperature corrections, 2381 ppm below nominal.',
    'Dead Weight Tester Calculation Solved Example', s.svg())

main()
