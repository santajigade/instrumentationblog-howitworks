import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'
BLUE = '#2563eb'

def dot(s, x, y, c='#1a2b4a', r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def rect(s, x, y, w, h, fill='#ffffff', stroke='#1a2b4a', sw=2.5, rx=0):
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def circ(s, x, y, r, fill='#ffffff', stroke='#1a2b4a', sw=2.5):
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def inst(s, x, y, tag, c, r=28):
    circ(s, x, y, r, '#ffffff', c, 2.5); s.t(x, y + 6, tag, 17, c, 'bold')
def resistor(s, x, y1, y2, c='#1a2b4a'):
    # vertical resistor body between y1 and y2 (zigzag in middle)
    m = (y1 + y2) / 2; s.ln(x, y1, x, m - 30, c, 2.5); s.ln(x, m + 30, x, y2, c, 2.5)
    pts = [(x, m - 30)] + [(x + (12 if i % 2 == 0 else -12), m - 25 + i * 10) for i in range(6)] + [(x, m + 30)]
    s.pl(pts, c, 2.5, False)
def gnd(s, x, y, c='#1a2b4a'):
    s.ln(x - 16, y, x + 16, y, c, 2.5); s.ln(x - 10, y + 6, x + 10, y + 6, c, 2.5); s.ln(x - 4, y + 12, x + 4, y + 12, c, 2.5)

# ================= 1. HART process variables =================
slug = 'process-variables-in-hart-transmitters'
A, A2, L = '#4338ca', '#312e81', '#eef2ff'

s = S(520, 'Multivariable HART DP flow transmitter sending PV on 4 to 20 mA and PV SV TV QV digitally')
s.head('One HART Transmitter, Four Process Variables', A2)
s.box(30, 80, 190, 60, ['Differential', 'pressure'], L, A, size=17)
s.box(30, 160, 190, 60, ['Static pressure'], L, A, size=17)
s.box(30, 240, 190, 60, ['Temperature'], L, A, size=17)
rect(s, 280, 70, 220, 240, '#ffffff', A2, 2.5, 12)
s.t(390, 110, 'HART transmitter', 18, A2, 'bold')
for i, (v, d) in enumerate([('PV', '= DP'), ('SV', '= static P'), ('TV', '= temperature'), ('QV', '= mass flow')]):
    s.t(310, 150 + i * 40, v, 18, A, 'bold', 'start'); s.t(350, 150 + i * 40, d, 17, GREY, 'normal', 'start')
for y in (110, 190, 270): s.ar(220, y, 278, y, A)
s.box(570, 80, 200, 90, ['Analog 4 to 20 mA', 'PV only'], '#ffffff', A, size=17)
s.box(570, 210, 200, 100, ['Digital HART', 'PV, SV, TV, QV', 'plus diagnostics'], L, A, size=17)
s.ar(500, 125, 568, 125, RED, 3); s.ar(500, 260, 568, 260, A, 3, '7 5')
rect(s, 280, 360, 490, 70, '#ffffff', A2, 2, 10)
s.t(525, 390, 'Same two wires to DCS, PLC or', 17, A2, 'bold'); s.t(525, 414, 'HART communicator', 17, A2, 'bold')
s.ln(670, 310, 670, 358, A2, 2.5); s.ln(670, 170, 670, 208, A2, 2.5)
s.t(400, 480, 'No extra transmitter or wiring for SV, TV and QV', 17, GREY)
fig(slug, 'process-variables-hart-multivariable-transmitter-diagram',
    'Process variables PV SV TV QV sent by a multivariable HART DP transmitter',
    'Diagram by Instrumentation Blog of a multivariable HART transmitter: only PV rides on the 4 to 20 mA signal, while PV, SV, TV and QV travel digitally on the same two wires.',
    'What Makes HART Transmitters Different?', s.svg())

s = S(560, 'Flowchart of how a smart DP flow transmitter builds QV mass flow from PV SV and TV')
s.head('How QV Mass Flow Is Calculated', A2)
s.box(40, 70, 220, 80, ['PV', 'differential pressure'], L, A, size=17)
s.box(290, 70, 220, 80, ['SV', 'static pressure'], L, A, size=17)
s.box(540, 70, 220, 80, ['TV', 'temperature'], L, A, size=17)
s.box(220, 200, 360, 80, ['Compensate density', 'and viscosity'], '#ffffff', A2, size=18)
for x in (150, 400, 650): s.ln(x, 150, x, 175, A)
s.ln(150, 175, 650, 175, A); s.ar(400, 175, 400, 198, A)
s.box(220, 320, 360, 80, ['QV = mass flow', 'ready to use engineering value'], A, A2, '#ffffff', size=17)
s.ar(400, 280, 400, 318, A)
s.box(40, 450, 220, 70, ['Energy calculations'], '#ffffff', A, size=17)
s.box(290, 450, 220, 70, ['Advanced analytics'], '#ffffff', A, size=17)
s.box(540, 450, 220, 70, ['Predictive maintenance'], '#ffffff', A, size=17)
s.ln(400, 400, 400, 425, A); s.ln(150, 425, 650, 425, A)
for x in (150, 400, 650): s.ar(x, 425, x, 448, A)
fig(slug, 'process-variables-hart-qv-mass-flow-flowchart',
    'flowchart of HART transmitter combining DP, static pressure and temperature into mass flow',
    'Diagram by Instrumentation Blog of a smart DP flow transmitter using PV, SV and TV to compensate density and report QV as mass flow.',
    '4. QV – Quaternary Variable (The Smart Result)', s.svg())

s = S(500, 'Graph of PV mapping for a 0 to 100 mbar DP transmitter to 4 to 20 mA')
s.head('PV Mapping: 0 to 100 mbar to 4 to 20 mA', A2)
ox, oy, gw, gh = 110, 420, 380, 320
s.ln(ox, oy, ox + gw, oy, A2, 2.5); s.ln(ox, oy, ox, oy - gh, A2, 2.5)
for i, ma in enumerate([4, 8, 12, 16, 20]):
    y = oy - i * gh / 4; s.ln(ox - 6, y, ox, y, A2, 2); s.t(ox - 12, y + 6, str(ma), 17, GREY, 'normal', 'end')
    s.ln(ox, y, ox + gw, y, '#e5e7eb', 1)
for i, mb in enumerate([0, 25, 50, 75, 100]):
    x = ox + i * gw / 4; s.ln(x, oy, x, oy + 6, A2, 2); s.t(x, oy + 26, str(mb), 17, GREY)
s.t(ox + gw / 2, oy + 52, 'DP, mbar', 17, A2, 'bold')
s.t(45, 230, 'mA', 17, A2, 'bold')
s.ln(ox, oy, ox + gw, oy - gh, A, 4)
for (mb, ma) in [(0, 4), (50, 12), (100, 20)]:
    dot(s, ox + mb / 100 * gw, oy - (ma - 4) / 16 * gh, RED, 7)
s.t(ox + gw / 2 + 14, oy - gh / 2 + 6, '50 mbar = 12 mA', 17, RED, 'bold', 'start')
s.box(530, 80, 240, 120, ['Analog loop', 'carries PV only', '4 mA at 0 mbar', '20 mA at 100 mbar'], L, A, size=17)
s.box(530, 215, 240, 100, ['HART digital', 'PV = actual DP', 'plus SV, TV, QV'], L, A, size=17)
s.box(530, 330, 240, 90, ['DCS uses PV for', 'PID, alarms, interlocks'], '#ffffff', A2, size=17)
fig(slug, 'process-variables-hart-pv-4-20ma-mapping-chart',
    'PV of a 0 to 100 mbar DP transmitter mapped linearly to 4 to 20 mA',
    'Diagram by Instrumentation Blog of the primary variable of a 0 to 100 mbar DP transmitter: 4 mA at 0 mbar, 12 mA at 50 mbar and 20 mA at 100 mbar.',
    '1. PV – Primary Variable (The Main Measurement)', s.svg())

# ================= 2. Pull up pull down =================
slug = 'pull-up-pull-down-resistor-values'
A, A2, L = '#0369a1', '#0c4a6e', '#f0f9ff'

s = S(540, 'Pull up and pull down resistor circuits with push button and microcontroller input pin')
s.head('Pull Up vs Pull Down Resistor', A2)
for k, (ttl, up) in enumerate([('Pull up: idles HIGH', True), ('Pull down: idles LOW', False)]):
    x0 = 40 + k * 380
    rect(s, x0, 60, 340, 440, L if up else '#ffffff', A, 2, 12)
    s.t(x0 + 170, 92, ttl, 19, A2, 'bold')
    rx = x0 + 90; px = x0 + 250
    s.t(rx, 128, 'Vcc', 18, RED, 'bold'); s.ln(rx - 25, 136, rx + 25, 136, RED, 3)
    gnd(s, rx, 460, A2)
    node = 300
    if up:
        resistor(s, rx, 136, node, A2); s.t(rx + 22, 226, '10 kΩ', 17, A2, 'bold', 'start')
        s.ln(rx, node, rx, 340, A2); s.ln(rx, 400, rx, 460, A2)
        s.ln(rx, 340, rx + 30, 360, A2); dot(s, rx, 340, A2, 4); dot(s, rx, 400, A2, 4)
        s.t(rx - 16, 378, 'button', 17, GREY, 'normal', 'end')
    else:
        s.ln(rx, 136, rx, 180, A2); s.ln(rx, 240, rx, node, A2)
        s.ln(rx, 180, rx + 30, 200, A2); dot(s, rx, 180, A2, 4); dot(s, rx, 240, A2, 4)
        s.t(rx - 16, 218, 'button', 17, GREY, 'normal', 'end')
        resistor(s, rx, node, 460, A2); s.t(rx + 22, 386, '10 kΩ', 17, A2, 'bold', 'start')
    dot(s, rx, node, A2)
    s.ln(rx, node, px - 40, node, A2)
    s.box(px - 40, node - 30, 110, 60, ['MCU pin'], '#ffffff', A2, size=17)
    s.t(px + 15, node + 60, 'open: ' + ('1' if up else '0'), 17, A, 'bold')
    s.t(px + 15, node + 84, 'pressed: ' + ('0' if up else '1'), 17, A, 'bold')
fig(slug, 'pull-up-pull-down-resistor-circuit-comparison-diagram',
    'pull up pull down resistor circuits with push button and microcontroller pin',
    'Diagram by Instrumentation Blog of a 10 kΩ pull up holding a pin high until the button grounds it, and a pull down holding it low until the button connects Vcc.',
    'Pull Up vs Pull Down Resistor', s.svg())

s = S(600, 'Flowchart of six rules for choosing pull up and pull down resistor values')
s.head('6 Rules for Choosing the Value', A2)
steps = [(['1  Find the safe default', 'idle high or idle low?']), (['2  Check leakage', '1 µA × 100 kΩ = 0.1 V drop']),
         (['3  Limit the current', 'I = Vcc ÷ R, 5 V ÷ 5 kΩ = 1 mA']), (['4  Check the speed', '10 kΩ × 100 pF = 1 µs']),
         (['5  Mind the battery', 'larger R on always low lines']), (['6  Pick a standard value', 'E12: 4.7k, 10k or 47k'])]
for i, ln in enumerate(steps):
    col, row = i % 2, i // 2
    x = 40 + col * 380; y = 70 + row * 170
    s.box(x, y, 340, 100, ln, L if (i % 2 == 0) else '#ffffff', A, size=17)
s.ar(380, 120, 418, 120, A); s.pl([(590, 170), (590, 205), (210, 205), (210, 238)], A)
s.ar(380, 290, 418, 290, A); s.pl([(590, 340), (590, 375), (210, 375), (210, 408)], A)
s.ar(380, 460, 418, 460, A)
s.t(400, 560, 'Small R: fast and noise proof. Large R: low power but slow.', 17, GREY)
fig(slug, 'pull-up-pull-down-resistor-6-rules-selection-flowchart',
    'flowchart of six rules for choosing a pull up or pull down resistor value',
    'Diagram by Instrumentation Blog of six steps to size a pull up: safe default, leakage drop, low state current, RC rise time, battery drain and a standard E12 value.',
    '6 Simple Rules for Choosing Values', s.svg())

s = S(560, 'I2C pull up resistor formula card with 3.3 V and 200 pF worked example')
s.head('I2C Pull Up Range: Worked Example', A2)
s.box(60, 60, 680, 50, ['Vcc = 3.3 V, VOL = 0.4 V, IOL = 3 mA, Cb = 200 pF'], A, A2, '#ffffff', size=18)
s.box(40, 135, 350, 170, ['Rp min', '(Vcc minus VOL) ÷ IOL', '(3.3 minus 0.4) ÷ 3 mA', '= 0.97 kΩ'], L, A, size=17)
s.box(410, 135, 350, 170, ['Rp max', 'tr ÷ (0.8473 × Cb)', '1000 ns ÷ (0.8473 × 200 pF)', '= 5.90 kΩ'], L, A, size=17)
# range bar
bx, bw, by = 80, 640, 370
s.ln(bx, by, bx + bw, by, '#d1d5db', 10)
def px(k): return bx + k / 7 * bw
s.ln(px(0.97), by, px(5.90), by, GREEN, 10)
s.ln(px(0.97), by, px(1.77), by - 0, '#0369a1', 10)
for k, lab in [(0.97, '0.97k'), (1.77, '1.77k'), (4.7, '4.7k'), (5.90, '5.90k')]:
    s.ln(px(k), by - 14, px(k), by + 14, A2, 2.5)
s.t(px(0.97) - 4, by + 38, '0.97k', 17, A2, 'bold'); s.t(px(1.77) + 20, by + 38, '1.77k', 17, A, 'bold')
s.t(px(4.7), by + 38, '4.7k', 17, GREEN, 'bold'); s.t(px(5.90) + 10, by + 38, '5.90k', 17, A2, 'bold')
s.box(40, 440, 350, 90, ['100 kHz, tr = 1000 ns', '4.7 kΩ fits'], '#f0fdf4', GREEN, size=17)
s.box(410, 440, 350, 90, ['400 kHz, tr = 300 ns', 'max 1.77 kΩ, use 1.5 kΩ'], L, A, size=17)
fig(slug, 'pull-up-pull-down-resistor-i2c-rp-min-max-infographic',
    'I2C pull up resistor minimum and maximum calculation at 3.3 V and 200 pF',
    'Diagram by Instrumentation Blog of the I2C pull up window at 3.3 V and 200 pF: 0.97 kΩ to 5.90 kΩ for 100 kHz, and 1.77 kΩ maximum at 400 kHz.',
    'I2C Pull Up Resistor Formula', s.svg())

# ================= 3. Safety signal override =================
slug = 'safety-signal-override-explained'
A, A2, L = '#b91c1c', '#7f1d1d', '#fef2f2'

s = S(540, 'Safety instrumented function with maintenance override switch, master enable key, alarm and log')
s.head('Where a Safety Signal Override Sits', A2)
s.box(30, 200, 170, 90, ['Sensor', 'transmitter'], L, A, size=17)
s.box(310, 200, 180, 90, ['Logic solver', 'SIS'], '#ffffff', A2, size=17)
s.box(600, 200, 170, 90, ['Final element', 'trip valve'], L, A, size=17)
s.ar(200, 245, 308, 245, A2, 3); s.ar(490, 245, 598, 245, A2, 3)
s.box(230, 70, 150, 80, ['MOS or POS', 'switch'], '#fef9c3', '#a16207', size=17)
s.box(420, 70, 150, 80, ['Master', 'enable key'], '#fef9c3', '#a16207', size=17)
s.ar(305, 150, 360, 198, '#a16207', 2.5); s.ar(495, 150, 440, 198, '#a16207', 2.5)
s.t(255, 236, 'bypass', 17, '#a16207', 'bold')
s.box(160, 360, 220, 90, ['Operator display', 'persistent alarm'], '#ffffff', A, size=17)
s.box(420, 360, 220, 90, ['Event log', 'who, when, why'], '#ffffff', A, size=17)
s.ar(370, 290, 290, 358, A, 2.5, '6 4'); s.ar(430, 290, 520, 358, A, 2.5, '6 4')
s.t(400, 490, 'Override disables one signal only, for a limited time', 17, GREY)
s.t(400, 516, 'under IEC 61511 controls', 17, GREY)
fig(slug, 'safety-signal-override-sif-bypass-switch-diagram',
    'Safety signal override switch and master key bypassing one SIS input with alarm and log',
    'Diagram by Instrumentation Blog of a safety instrumented function where an override switch and master enable key bypass one signal while an alarm and event log stay active.',
    'Safety Signal Override', s.svg())

s = S(600, 'Lifecycle flowchart of a safety signal override from request to close out')
s.head('Lifecycle of an Override', A2)
seq = [['Written request', 'signal, reason, duration, owner'], ['Authorization', 'by a qualified person'],
       ['Apply with key and switch', 'alarm shown, event timestamped'], ['Compensating measure', 'extra rounds or backup reading']]
for i, ln in enumerate(seq):
    s.box(200, 60 + i * 100, 400, 72, ln, L if i % 2 == 0 else '#ffffff', A, size=17)
    if i: s.ar(400, 60 + i * 100 - 28, 400, 60 + i * 100 - 2, A2)
s.dia(400, 495, 340, 80, ['Original condition', 'cleared?'], '#fff7e6', A2, 17)
s.ar(400, 432, 400, 453, A2)
s.ar(570, 495, 628, 495, A2); s.t(600, 485, 'yes', 17, GREEN, 'bold')
s.box(630, 455, 150, 80, ['Close out', 'switch normal'], '#f0fdf4', GREEN, size=17)
s.pl([(230, 495), (130, 495), (130, 396), (198, 396)], A2); s.t(180, 485, 'no', 17, RED, 'bold')
s.t(400, 575, 'Review override logs on a schedule, not just after incidents', 17, GREY)
fig(slug, 'safety-signal-override-lifecycle-flowchart',
    'flowchart of a safety override lifecycle from written request to authorized close out',
    'Diagram by Instrumentation Blog of the override lifecycle: written request, authorization, key and switch with alarm and log, compensating measure, then authorized close out.',
    'The Full Lifecycle of an Override', s.svg())

s = S(520, 'Infographic of how 2oo3 and 1oo2 voting groups tolerate one overridden channel')
s.head('Voting Architecture and Overrides', A2)
for k, (ttl, n, sub, fill) in enumerate([('2 out of 3 voting', 3, ['Two channels still vote', 'override often acceptable'], '#f0fdf4'),
                                         ('1 out of 2 voting', 2, ['Redundancy lost at once', 'stricter conditions needed'], L)]):
    x0 = 40 + k * 380
    rect(s, x0, 60, 340, 400, fill, A2, 2, 12)
    s.t(x0 + 170, 96, ttl, 20, A2, 'bold')
    w = 80; gap = (340 - n * w) / (n + 1)
    for j in range(n):
        cx = x0 + gap + j * (w + gap)
        byp = (j == 0)
        s.box(cx, 130, w, 70, ['Ch ' + str(j + 1)], '#ffffff' if not byp else '#fef9c3', '#a16207' if byp else A2, size=17)
        s.t(cx + w / 2, 226, 'bypassed' if byp else 'active', 17, '#a16207' if byp else GREEN, 'bold')
        s.ar(cx + w / 2, 236, x0 + 170, 286, GREY, 2)
    s.box(x0 + 80, 290, 180, 50, ['Vote'], '#ffffff', A2, size=17)
    s.box(x0 + 20, 365, 300, 75, sub, '#ffffff', A if k else GREEN, size=17)
s.t(400, 495, 'Check the exact voting before authorizing any override', 17, GREY)
fig(slug, 'safety-signal-override-2oo3-1oo2-voting-infographic',
    'override rules for 2oo3 and 1oo2 voting groups with one channel bypassed',
    'Diagram by Instrumentation Blog of one channel overridden in a 2oo3 group, where two channels still protect, and in a 1oo2 group, where redundancy is lost.',
    'Voting Architecture and Override Rules', s.svg())

# ================= 4. SCADA historian =================
slug = 'scada-historian-integration-osisoft-pi-aveva-architecture'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'

s = S(560, 'AVEVA PI System SCADA historian architecture with interface node, buffer and data archive')
s.head('PI System SCADA Historian Integration', A2)
s.box(30, 90, 200, 130, ['SCADA or DCS', 'OPC UA server', 'port 4840'], L, A, size=17)
rect(s, 290, 70, 230, 210, '#ffffff', A2, 2.5, 12)
s.t(405, 102, 'PI Interface Node', 18, A2, 'bold')
s.box(310, 120, 190, 60, ['PI Interfaces'], L, A, size=17)
s.box(310, 195, 190, 70, ['PI BufSS', '72 h local buffer'], '#fef9c3', '#a16207', size=17)
s.box(580, 70, 190, 90, ['PI Data Archive', 'time series'], L, A, size=17)
s.box(580, 185, 190, 90, ['PI Asset', 'Framework AF'], '#ffffff', A, size=17)
s.ar(230, 155, 308, 150, A, 3); s.ar(405, 180, 405, 193, A, 2.5)
s.ar(500, 230, 578, 125, A, 3)
s.ln(675, 160, 675, 185, A2, 2.5)
s.box(580, 340, 190, 100, ['Clients', 'PI Web API', 'analytics, reports'], '#ffffff', A2, size=17)
s.ar(675, 275, 675, 338, A2)
s.box(30, 340, 490, 100, ['Three layers: data source, collection node', 'with store and forward, historian server'], L, A2, size=17)
s.t(400, 500, 'Keep the Interface Node on the SCADA network segment', 17, GREY)
fig(slug, 'scada-historian-pi-system-interface-node-architecture-diagram',
    'SCADA historian architecture with PI Interface Node, PI BufSS buffer and PI Data Archive',
    'Diagram by Instrumentation Blog of PI System integration: SCADA over OPC UA to a PI Interface Node with PI BufSS, then to the PI Data Archive and Asset Framework.',
    'AVEVA PI System: SCADA Historian Integration Architecture', s.svg())

s = S(580, 'Store and forward flowchart for SCADA historian collection nodes')
s.head('Store and Forward: No Data Gaps', A2)
s.box(250, 60, 300, 64, ['Collector reads SCADA tags'], L, A, size=17)
s.dia(400, 190, 340, 90, ['Historian server', 'reachable?'], '#fff7e6', A2, 17)
s.ar(400, 124, 400, 143, A2)
s.box(600, 160, 180, 60, ['Send live'], '#f0fdf4', GREEN, size=17)
s.ar(570, 190, 598, 190, A2); s.t(590, 170, 'yes', 17, GREEN, 'bold')
s.box(250, 280, 300, 70, ['Buffer data locally', 'on the collection node'], '#fef9c3', '#a16207', size=17)
s.ar(400, 235, 400, 278, A2); s.t(420, 262, 'no', 17, RED, 'bold', 'start')
s.dia(400, 410, 340, 80, ['Connection', 'restored?'], '#fff7e6', A2, 17)
s.ar(400, 350, 400, 368, A2)
s.pl([(230, 410), (120, 410), (120, 315), (248, 315)], A2); s.t(180, 400, 'no', 17, RED, 'bold')
s.box(220, 490, 360, 64, ['Forward in timestamp order'], A, A2, '#ffffff', size=17)
s.ar(400, 450, 400, 488, A2); s.t(420, 474, 'yes', 17, GREEN, 'bold', 'start')
s.box(600, 300, 180, 110, ['PI: PI BufSS', 'AVEVA:', 'Store Forward', 'service'], L, A, size=17)
fig(slug, 'scada-historian-store-and-forward-buffer-flowchart',
    'store and forward flowchart buffering SCADA historian data during network outages',
    'Diagram by Instrumentation Blog of store and forward: the collection node buffers data while the historian is unreachable and forwards it in timestamp order once connected.',
    'AVEVA Historian: SCADA Integration Architecture', s.svg())

s = S(560, 'Comparison of AVEVA PI System and AVEVA Historian for SCADA historian integration')
s.head('PI System vs AVEVA Historian', A2)
rows = [('', 'PI System', 'AVEVA Historian'), ('Database', 'PI Data Archive', 'SQL Server based'),
        ('Collector', 'PI Interface Node', 'Historian Agent'), ('Protocol', 'OPC DA or UA', 'SuiteLink, OPC'),
        ('Buffer', 'PI BufSS', 'Store Forward'), ('Metadata', 'Asset Framework', 'System Platform'),
        ('Client access', 'PI Web API', 'standard SQL'), ('Best fit', 'multi vendor sites', 'AVEVA HMI sites')]
for i, r in enumerate(rows):
    y = 60 + i * 58
    fills = [A, A, A] if i == 0 else ([L, '#ffffff', '#ffffff'] if i % 2 else ['#ede9fe', L, L])
    for j, (x, w) in enumerate([(30, 200), (240, 260), (510, 260)]):
        tc = '#ffffff' if i == 0 else A2
        s.box(x, y, w, 50, [r[j]] if r[j] else [' '], fills[j], A2, tc, size=17, bold_first=(i == 0 or j == 0), r=6)
s.t(400, 540, 'New projects: use OPC UA, not OPC DA', 17, GREY)
fig(slug, 'scada-historian-pi-system-vs-aveva-historian-infographic',
    'SCADA historian comparison of PI System and AVEVA Historian components and access',
    'Diagram by Instrumentation Blog comparing PI System and AVEVA Historian by database, collector, protocol, buffer, metadata, client access and best fit SCADA platform.',
    'PI System vs AVEVA Historian: SCADA Integration Comparison', s.svg())

# ================= 5. Schmitt trigger =================
slug = 'schmitt-trigger-hysteresis'
A, A2, L = '#c2410c', '#7c2d12', '#fff7ed'

s = S(500, 'Inverting op amp Schmitt trigger circuit with R1 to ground and R2 feedback')
s.head('Inverting Op Amp Schmitt Trigger', A2)
# op amp triangle
s.raw(f'<polygon points="300,120 300,300 460,210" fill="{L}" stroke="{A2}" stroke-width="2.5"/>')
s.t(318, 166, '−', 22, A2, 'bold', 'start'); s.t(318, 262, '+', 22, A2, 'bold', 'start')
s.t(110, 166, 'V in', 18, A2, 'bold'); s.ln(150, 160, 300, 160, A2)
dot(s, 150, 160, A2)
s.ln(460, 210, 620, 210, A2); dot(s, 560, 210, A2); s.t(680, 216, 'V out', 18, A2, 'bold')
s.t(680, 244, '±12 V', 17, GREY)
# feedback R2 horizontal from output to + node
fy = 380
s.ln(560, 210, 560, fy, A2); s.ln(560, fy, 480, fy, A2)
s.pl([(480, fy)] + [(470 - i * 10, fy + (12 if i % 2 == 0 else -12)) for i in range(6)] + [(410, fy)], A2, 2.5, False)
s.ln(410, fy, 250, fy, A2); s.t(445, fy - 22, 'R2 = 100 kΩ', 17, A, 'bold')
s.ln(250, 260, 300, 260, A2); s.ln(250, 260, 250, fy, A2); dot(s, 250, fy, A2)
resistor(s, 250, fy, 470, A2); s.t(230, 430, 'R1 = 10 kΩ', 17, A, 'bold', 'end')
gnd(s, 250, 470, A2)
s.box(590, 280, 190, 70, ['Positive feedback', 'to + input'], '#ffffff', A, size=17)
fig(slug, 'schmitt-trigger-inverting-op-amp-circuit-diagram',
    'Schmitt trigger inverting op amp circuit with R1 to ground and R2 feedback resistor',
    'Diagram by Instrumentation Blog of an inverting op amp Schmitt trigger where R2 of 100 kΩ feeds the output back to the non inverting input with R1 of 10 kΩ to ground.',
    '3 Brilliant Hysteresis Circuit Designs', s.svg())

s = S(560, 'Flowchart of how hysteresis ignores noise between the upper and lower thresholds')
s.head('How Hysteresis Ignores Noise', A2)
s.box(250, 60, 300, 64, ['Slow noisy input rises'], L, A, size=17)
s.dia(400, 180, 320, 90, ['Above upper', 'threshold?'], '#fff7e6', A2, 17)
s.ar(400, 124, 400, 133, A2)
s.pl([(240, 180), (130, 180), (130, 92), (248, 92)], A2); s.t(185, 170, 'no', 17, RED, 'bold')
s.box(250, 260, 300, 70, ['Output switches', 'threshold drops to LTP'], '#ffffff', A, size=17)
s.ar(400, 225, 400, 258, A2); s.t(420, 248, 'yes', 17, GREEN, 'bold', 'start')
s.dia(400, 400, 320, 90, ['Below lower', 'threshold?'], '#fff7e6', A2, 17)
s.ar(400, 330, 400, 353, A2)
s.box(590, 365, 190, 70, ['Small dips', 'ignored'], '#f0fdf4', GREEN, size=17)
s.ar(560, 400, 588, 400, A2); s.t(575, 390, 'no', 17, RED, 'bold')
s.box(230, 480, 340, 64, ['Switch back, UTP returns'], A, A2, '#ffffff', size=17)
s.ar(400, 445, 400, 478, A2); s.t(420, 468, 'yes', 17, GREEN, 'bold', 'start')
fig(slug, 'schmitt-trigger-hysteresis-noise-rejection-flowchart',
    'flowchart of hysteresis switching at the upper and lower thresholds while ignoring noise',
    'Diagram by Instrumentation Blog of hysteresis: the output switches at the upper threshold, ignores dips above the lower threshold, then switches back below it.',
    'How Hysteresis Removes Noise', s.svg())

s = S(560, 'Schmitt trigger worked example with hysteresis loop of plus and minus 1.09 V')
s.head('Threshold Formula with Worked Example', A2)
# loop graph left
cx, cy = 230, 300; sx = 70; sy = 10  # 1 V = 70 px, 1 V out = 10 px
s.ln(cx - 190, cy, cx + 190, cy, GREY, 2); s.ln(cx, cy - 150, cx, cy + 150, GREY, 2)
s.t(cx + 190, cy + 26, 'V in', 17, GREY, 'bold', 'end'); s.t(cx + 10, cy - 136, 'V out', 17, GREY, 'bold', 'start')
u = 1.09 * sx
hi, lo = cy - 12 * sy, cy + 12 * sy
s.pl([(cx - 180, hi), (cx + u, hi), (cx + u, lo), (cx + 180, lo)], A, 3.5, False)
s.pl([(cx + u, lo), (cx - u, lo), (cx - u, hi)], A, 3.5, False, '8 5')
s.ar(cx + u, hi + 30, cx + u, lo - 30, A2, 2.5); s.ar(cx - u, lo - 30, cx - u, hi + 30, A2, 2.5)
s.t(cx - 150, hi - 12, '+12 V', 17, A2, 'bold'); s.t(cx + 150, lo + 28, 'minus 12 V', 17, A2, 'bold')
s.t(cx + u + 8, cy + 26, '1.09', 17, A, 'bold', 'start'); s.t(cx - u - 6, cy - 12, 'minus 1.09', 17, A, 'bold', 'end')
s.box(460, 60, 310, 70, ['R1 = 10 kΩ, R2 = 100 kΩ', 'Vsat = 12 V'], A, A2, '#ffffff', size=17)
s.box(460, 150, 310, 70, ['β = R1 ÷ (R1 + R2)', '= 10 ÷ 110 = 0.0909'], L, A, size=17)
s.box(460, 240, 310, 70, ['UTP = β × Vsat', '= 0.0909 × 12 = 1.09 V'], L, A, size=17)
s.box(460, 330, 310, 50, ['LTP = minus 1.09 V'], L, A, size=17)
s.box(460, 400, 310, 70, ['Hysteresis = 2 × β × Vsat', '= 2.18 V window'], '#ffffff', A2, size=17)
s.t(400, 530, 'Set the window wider than the peak to peak noise', 17, GREY)
fig(slug, 'schmitt-trigger-threshold-formula-hysteresis-loop-infographic',
    'Schmitt trigger thresholds of plus and minus 1.09 V with hysteresis loop and formula',
    'Diagram by Instrumentation Blog of the inverting Schmitt trigger example: R1 10 kΩ, R2 100 kΩ and 12 V saturation give thresholds of 1.09 V and minus 1.09 V.',
    'Inverting Schmitt Trigger Threshold Formula', s.svg())

# ================= 6. Thermostat =================
slug = 'thermostat-working-principle'
A, A2, L = '#0e7490', '#164e63', '#ecfeff'

s = S(500, 'Mechanical bimetallic thermostat with strip straight when cold and bent open when hot')
s.head('Bimetallic Strip: Cold vs Hot', A2)
for k, (ttl, hot) in enumerate([('Cold: contact closed', False), ('Hot: contact open', True)]):
    x0 = 40 + k * 380
    rect(s, x0, 60, 340, 340, L if not hot else '#fff7ed', A if not hot else '#c2410c', 2, 12)
    s.t(x0 + 170, 94, ttl, 19, A2 if not hot else '#7c2d12', 'bold')
    # fixed anchor
    rect(s, x0 + 30, 150, 30, 80, '#9ca3af', '#4b5563', 2)
    if not hot:
        rect(s, x0 + 60, 172, 200, 14, '#b45309', '#78350f', 1.5); rect(s, x0 + 60, 186, 200, 14, '#64748b', '#334155', 1.5)
        dot(s, x0 + 262, 200, A2, 7); dot(s, x0 + 262, 214, A2, 7)
    else:
        s.raw(f'<path d="M{x0+60},172 Q{x0+170},164 {x0+255},118" fill="none" stroke="#b45309" stroke-width="14"/>')
        s.raw(f'<path d="M{x0+60},186 Q{x0+175},178 {x0+262},130" fill="none" stroke="#64748b" stroke-width="14"/>')
        dot(s, x0 + 262, 140, A2, 7); dot(s, x0 + 262, 214, A2, 7)
    s.ln(x0 + 262, 221, x0 + 262, 260, A2)
    s.box(x0 + 200, 262, 124, 54, ['Heater ' + ('ON' if not hot else 'OFF')], '#ffffff', GREEN if not hot else RED, size=17)
    s.t(x0 + 120, 280, 'brass', 17, '#b45309', 'bold'); s.t(x0 + 120, 304, 'steel or Invar', 17, '#334155', 'bold')
    s.t(x0 + 170, 360, 'strip straight' if not hot else 'brass expands more, bends', 17, GREY)
s.t(400, 445, 'The strip both senses temperature and switches the contact,', 17, GREY)
s.t(400, 471, 'so a mechanical thermostat needs no external power', 17, GREY)
fig(slug, 'thermostat-working-principle-bimetallic-strip-diagram',
    'Thermostat working principle with bimetallic strip straight when cold and bent open when hot',
    'Diagram by Instrumentation Blog of a mechanical thermostat: the cold bimetallic strip keeps the heater contact closed, and when heated the faster expanding metal bends it open.',
    '1. Mechanical Thermostats', s.svg())

s = S(600, 'On off thermostat control flowchart with differential around the setpoint')
s.head('On Off Control with a Differential', A2)
s.box(240, 60, 320, 64, ['Read thermistor or RTD'], L, A, size=17)
s.dia(400, 190, 380, 96, ['Below setpoint', 'minus differential?'], '#fff7e6', A2, 17)
s.ar(400, 124, 400, 140, A2)
s.box(600, 155, 180, 70, ['Heater ON'], '#f0fdf4', GREEN, size=18)
s.ar(590, 190, 598, 190, A2); s.t(594, 150, 'yes', 17, GREEN, 'bold')
s.dia(400, 340, 380, 96, ['Above setpoint', 'plus differential?'], '#fff7e6', A2, 17)
s.ar(400, 238, 400, 290, A2); s.t(420, 270, 'no', 17, RED, 'bold', 'start')
s.box(600, 305, 180, 70, ['Heater OFF'], '#fef2f2', RED, size=18)
s.ar(590, 340, 598, 340, A2); s.t(594, 300, 'yes', 17, GREEN, 'bold')
s.box(240, 440, 320, 70, ['Keep last state', 'inside the gap'], '#ffffff', A, size=17)
s.ar(400, 388, 400, 438, A2); s.t(420, 420, 'no', 17, RED, 'bold', 'start')
s.pl([(240, 475), (100, 475), (100, 92), (238, 92)], A2)
s.t(400, 560, 'Narrow gap: tighter control. Wide gap: less cycling.', 17, GREY)
fig(slug, 'thermostat-working-principle-on-off-differential-flowchart',
    'flowchart of thermostat on off control switching outside a differential around setpoint',
    'Diagram by Instrumentation Blog of on off thermostat control: heating starts below setpoint minus the differential and stops above setpoint plus the differential.',
    'How On Off Control Works', s.svg())

s = S(560, 'Infographic comparing mechanical, electronic, smart and industrial thermostat types')
s.head('Four Thermostat Types at a Glance', A2)
cards = [('Mechanical', ['Bimetallic strip', 'or liquid fill', 'snap on off'], '#fff7ed', '#c2410c'),
         ('Electronic', ['Thermistor or RTD', 'MCU drives', 'relay or triac'], L, A),
         ('Smart', ['Thermistor or RTD', 'plus scheduling', 'and WiFi'], '#f5f3ff', '#7c3aed'),
         ('Industrial', ['RTD or', 'thermocouple', 'PLC or DCS loop', 'PID control'], '#f0fdf4', GREEN)]
for i, (ttl, ln, f, c) in enumerate(cards):
    x = 30 + i * 187
    s.box(x, 70, 175, 60, [ttl], c, c, '#ffffff', size=18)
    s.box(x, 140, 175, 130, ln, f, c, bold_first=False, size=17)
s.ln(60, 330, 740, 330, A2, 3); s.ar(700, 330, 740, 330, A2, 3)
s.t(60, 360, 'lower accuracy', 17, GREY, 'normal', 'start'); s.t(740, 360, 'tighter tolerance', 17, GREY, 'normal', 'end')
s.box(60, 400, 330, 120, ['Wall units', 'on off with a differential', 'comfort, a few degrees'], '#ffffff', A, size=17)
s.box(410, 400, 330, 120, ['Process units', 'proportional or full PID', 'quality and safety'], '#ffffff', A2, size=17)
fig(slug, 'thermostat-working-principle-four-types-comparison-infographic',
    'comparison of mechanical, electronic, smart and industrial process thermostat types',
    'Diagram by Instrumentation Blog comparing the sensing element and control style of mechanical, electronic, smart and industrial process thermostats.',
    'Comparing All Four Types at a Glance', s.svg())

# ================= 7. TOC analyzer =================
slug = 'toc-analyzer-working-principle-water-quality'
A, A2, L = '#15803d', '#14532d', '#f0fdf4'

s = S(560, 'UV persulfate TOC analyzer flow path from IC removal to NDIR CO2 detection')
s.head('Inside a UV Persulfate TOC Analyzer', A2)
s.box(20, 90, 140, 70, ['Water', 'sample'], '#e0f2fe', '#0369a1', size=17)
s.box(200, 80, 170, 90, ['1 IC removal', 'acid + N2 sparge'], L, A, size=17)
s.box(410, 80, 170, 90, ['Persulfate', 'injection'], '#ffffff', A, size=17)
rect(s, 610, 70, 170, 110, '#fef9c3', '#a16207', 2.5, 10)
s.t(695, 102, '2 UV reactor', 17, '#a16207', 'bold')
s.raw(f'<path d="M640,130 q14,-20 28,0 t28,0 t28,0 t28,0" fill="none" stroke="#a16207" stroke-width="3"/>')
s.t(695, 166, 'quartz coil', 17, GREY)
s.ar(160, 125, 198, 125, A2); s.ar(370, 125, 408, 125, A2); s.ar(580, 125, 608, 125, A2)
s.t(285, 200, 'CO2 from IC vented', 17, GREY)
s.box(560, 260, 220, 80, ['Gas liquid', 'separator'], '#ffffff', A, size=17)
s.ar(695, 180, 695, 258, A2)
s.box(250, 250, 250, 100, ['3 NDIR cell', 'CO2 absorbs at', '4.26 microns'], L, A2, size=17)
s.ar(560, 300, 502, 300, A2); s.t(530, 288, 'CO2', 17, A2, 'bold')
s.box(20, 260, 180, 80, ['4 to 20 mA', 'to DCS'], '#ffffff', A2, size=17)
s.ar(250, 300, 202, 300, A2)
s.box(120, 410, 560, 100, ['Carrier gas strips CO2 to the detector;', 'calibration curve converts CO2 to TOC'], '#ffffff', A, bold_first=False, size=17)
fig(slug, 'toc-analyzer-uv-persulfate-ndir-flow-path-diagram',
    'TOC analyzer flow path with IC removal, UV persulfate reactor and NDIR detector',
    'Diagram by Instrumentation Blog of a TOC analyzer: acid and sparge remove IC, persulfate and UV oxidise organics to CO2, and an NDIR cell measures CO2 at 4.26 microns.',
    'Three Steps Every TOC Analyzer Follows', s.svg())

s = S(600, 'TOC analyzer calibration and USP 643 system suitability flowchart')
s.head('Calibration and System Suitability', A2)
s.box(200, 60, 400, 70, ['Zero: ultrapure water', 'below 0.1 ppb TOC'], L, A, size=17)
s.box(200, 160, 400, 70, ['Span: KHP standard', '200 to 400 ppb for 0 to 500 ppb'], L, A, size=17)
s.ar(400, 130, 400, 158, A2)
s.box(200, 260, 400, 90, ['USP 643 tests', 'reagent water, standard recovery', '85 to 115%, sucrose test'], '#ffffff', A2, size=17)
s.ar(400, 230, 400, 258, A2)
s.dia(400, 420, 300, 80, ['All tests', 'passed?'], '#fff7e6', A2, 17)
s.ar(400, 350, 400, 378, A2)
s.box(600, 385, 180, 70, ['Analyzer in', 'service'], '#f0fdf4', GREEN, size=17)
s.ar(550, 420, 598, 420, A2); s.t(575, 410, 'yes', 17, GREEN, 'bold')
s.box(120, 500, 560, 80, ['Low on sucrose only: oxidation', 'efficiency problem, not calibration'], '#fef2f2', RED, size=17)
s.ar(400, 460, 400, 498, A2); s.t(420, 486, 'no', 17, RED, 'bold', 'start')
fig(slug, 'toc-analyzer-calibration-usp-643-flowchart',
    'TOC analyzer calibration flowchart with zero, KHP span and USP 643 checks',
    'Diagram by Instrumentation Blog of TOC analyzer calibration: zero with ultrapure water, span with a KHP standard, then USP 643 system suitability tests before service.',
    'TOC Analyzer Calibration and Validation', s.svg())

s = S(540, 'TOC equals TC minus IC worked example and water quality TOC limits')
s.head('TOC = TC minus IC', A2)
s.box(40, 70, 200, 110, ['TC', '5 mg/L', 'all carbon'], '#e0f2fe', '#0369a1', size=18)
s.t(270, 132, 'minus', 18, A2, 'bold')
s.box(300, 70, 200, 110, ['IC', '3 mg/L', 'CO2, carbonates'], '#fef9c3', '#a16207', size=18)
s.t(530, 132, '=', 26, A2, 'bold')
s.box(560, 70, 200, 110, ['TOC', '2 mg/L', 'organic carbon'], A, A2, '#ffffff', size=18)
s.t(400, 230, 'Typical TOC limits', 20, A2, 'bold')
lims = [('Semiconductor UPW', 'below 1 ppb', 0.12), ('Pharma PW and WFI, USP 643', 'below 500 ppb', 0.55), ('Potable water', 'below 2 mg/L', 0.95)]
for i, (n, v, f) in enumerate(lims):
    y = 260 + i * 80
    s.t(40, y + 26, n, 17, A2, 'bold', 'start')
    rect(s, 40, y + 38, 560, 22, '#e5e7eb', '#e5e7eb', 1, 6); rect(s, 40, y + 38, 560 * f, 22, A, A, 1, 6)
    s.t(760, y + 56, v, 17, A2, 'bold', 'end')
s.t(400, 520, 'Bars are illustrative, not to scale: 1 mg/L = 1000 ppb', 17, GREY)
fig(slug, 'toc-analyzer-tc-ic-formula-water-limits-infographic',
    'TOC equals TC minus IC example with ultrapure, pharmaceutical and potable water limits',
    'Diagram by Instrumentation Blog of TOC as TC minus IC, 5 minus 3 giving 2 mg/L, with limits for ultrapure, pharmaceutical and potable water.',
    'What Is TOC and How Does It Differ from TC and IC?', s.svg())

# ================= 8. Cascade control =================
slug = 'what-is-cascade-control'
A, A2, L = '#1d4ed8', '#1e3a8a', '#eff6ff'

s = S(560, 'Cascade control of tank temperature with master TIC setting the slave FIC setpoint')
s.head('Cascade Control: Tank Heating Example', A2)
# tank
rect(s, 470, 260, 220, 220, '#e0f2fe', '#0369a1', 2.5, 8)
s.t(580, 400, 'Water tank', 17, '#0369a1', 'bold'); s.t(580, 424, 'SP 60 °C', 17, '#0369a1', 'bold')
# hot water line
s.ln(40, 300, 470, 300, '#c2410c', 4); s.t(60, 290, 'hot water', 17, '#c2410c', 'bold', 'start')
# valve
s.raw('<polygon points="300,286 300,314 330,300" fill="#ffffff" stroke="#1a2b4a" stroke-width="2.5"/>')
s.raw('<polygon points="360,286 360,314 330,300" fill="#ffffff" stroke="#1a2b4a" stroke-width="2.5"/>')
s.ln(330, 300, 330, 268, A2, 2.5); rect(s, 314, 252, 32, 16, '#ffffff', A2, 2)
# FT
inst(s, 200, 220, 'FT', A); s.ln(200, 248, 200, 300, A, 2.5)
inst(s, 330, 160, 'FIC', A, 30)
s.ln(228, 220, 300, 170, A, 2.5, '6 4'); s.ln(330, 190, 330, 252, A, 2.5, '6 4')
inst(s, 740, 380, 'TT', A2); s.ln(690, 380, 712, 380, A2, 2.5)
inst(s, 580, 120, 'TIC', A2, 30)
s.pl([(740, 352), (740, 120), (612, 120)], A2, 2.5, False, '6 4')
s.pl([(550, 120), (362, 150)], A2, 3, True, '6 4')
s.t(456, 118, 'remote SP', 17, A2, 'bold')
s.box(30, 380, 400, 110, ['Master TIC: slow outer loop', 'sets flow setpoint', 'Slave FIC: fast inner loop'], L, A, size=17)
s.t(400, 530, 'TIC never drives the valve directly', 17, GREY)
fig(slug, 'cascade-control-tank-temperature-flow-loop-diagram',
    'Cascade control loop where tank temperature controller sets hot water flow controller setpoint',
    'Diagram by Instrumentation Blog of cascade control holding a tank at 60 °C: the master TIC sets the setpoint of the slave FIC, which moves the hot water valve.',
    'A Simple Example to Understand Cascade Control', s.svg())

s = S(580, 'Flowchart of how a cascade loop rejects a supply disturbance before it upsets temperature')
s.head('How Cascade Control Rejects a Disturbance', A2)
seq = [(['Disturbance', 'sudden supply pressure change'], '#fef2f2', RED), (['Secondary sensor', 'flow changes at once'], L, A),
       (['Secondary controller', 'corrects the valve quickly'], L, A), (['Primary variable', 'temperature barely moves'], '#f0fdf4', GREEN),
       (['Primary controller', 'trims the secondary setpoint'], '#ffffff', A2)]
for i, (ln, f, c) in enumerate(seq):
    s.box(200, 60 + i * 100, 400, 72, ln, f, c, size=17)
    if i: s.ar(400, 60 + i * 100 - 28, 400, 60 + i * 100 - 2, A2)
s.pl([(600, 496), (700, 496), (700, 296), (602, 296)], A2); s.t(710, 400, 'new SP', 17, A2, 'bold', 'start')
s.box(20, 180, 160, 130, ['Inner loop', 'fast', 'seconds'], '#ffffff', A, size=17)
s.box(20, 370, 160, 130, ['Outer loop', 'slow', 'long lag'], '#ffffff', A2, size=17)
fig(slug, 'cascade-control-disturbance-rejection-flowchart',
    'flowchart of cascade control inner loop correcting a disturbance before temperature changes',
    'Diagram by Instrumentation Blog of cascade control: the fast secondary loop corrects a supply disturbance before the slow primary temperature drifts, and the primary trims its setpoint.',
    'How Cascade Control Works?', s.svg())

s = S(560, 'Four rules for successful cascade control with advantages and limitations')
s.head('4 Rules for Successful Cascade Control', A2)
rules = [['1  Inner loop faster', 'at least 5 times faster', 'than the outer loop'], ['2  Tune inner first', 'then tune the', 'outer loop'],
         ['3  Direct effect', 'secondary variable', 'drives the primary'], ['4  Good sensor', 'secondary sensor', 'reliable and fast']]
for i, ln in enumerate(rules):
    x = 30 + (i % 2) * 380; y = 60 + (i // 2) * 140
    s.box(x, y, 360, 120, ln, L if i % 3 == 0 else '#ffffff', A, size=17)
s.box(30, 360, 360, 160, ['Advantages', 'faster disturbance rejection', 'less lag and dead time effect', 'stable, accurate control'], '#f0fdf4', GREEN, size=17)
s.box(410, 360, 360, 160, ['Limitations', 'two sensors, two controllers', 'more tuning effort', 'needs process knowledge'], '#fef2f2', RED, size=17)
fig(slug, 'cascade-control-rules-advantages-limitations-infographic',
    'Cascade control rules with advantages and limitations of two loop control',
    'Diagram by Instrumentation Blog of four cascade control rules, an inner loop at least 5 times faster and tuned first, with the main advantages and limitations.',
    'Rules for Successful Cascade Control', s.svg())

if __name__ == '__main__': main()
