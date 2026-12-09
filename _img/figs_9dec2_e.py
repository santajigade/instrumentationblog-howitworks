import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'
CB = 'Diagram by Instrumentation Blog'

def dot(s, x, y, c='#1a2b4a', r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def rect(s, x, y, w, h, fill='#ffffff', stroke='#1a2b4a', sw=2.5, rx=0, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def circ(s, x, y, r, fill='#ffffff', stroke='#1a2b4a', sw=2.5):
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def poly(s, pts, fill, stroke, sw=2.5):
    s.raw(f'<polygon points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def path(s, d, fill='none', stroke='#1a2b4a', sw=2.5, dash=None):
    dd = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{dd}/>')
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
            s.t(x + w / 2, y + rh / 2 + 6, v, size, A2, 'bold' if j == 0 else 'normal'); x += w
    x = x0
    for w, _ in cols[:-1]:
        x += w; s.ln(x, y0, x, y0 + rh * (len(rows) + 1), A2, 1.5)
def zz_h(s, x1, x2, y, c, n=6, a=10):
    st = (x2 - x1) / n
    pts = [(x1, y)] + [(x1 + st * (i + 0.5), y + (a if i % 2 == 0 else -a)) for i in range(n)] + [(x2, y)]
    s.pl(pts, c, 2.5, False)
def lab(s, x, y, t, c, anchor='middle', size=17, w='normal'): s.t(x, y, t, size, c, w, anchor)

def decision_chain(s, start, items, final, A, A2, L, cx=200, dw=300, y0=155, step=105, dh=84):
    """start box, then diamonds down the left with Yes boxes to the right."""
    s.box(cx - 150, 48, 300, 44, [start], L, A2, size=18)
    s.ar(cx, 92, cx, y0 - dh / 2 - 2)
    for i, (q, ans) in enumerate(items):
        cy = y0 + i * step
        s.dia(cx, cy, dw, dh, [q], '#fff7e6', A2)
        s.ar(cx + dw / 2, cy, 398, cy, A2)
        lab(s, (cx + dw / 2 + 398) / 2, cy - 8, 'Yes', A2, 'middle', 17, 'bold')
        s.box(400, cy - dh / 2, 380, dh, ans, L, A2, size=17)
        nxt = cy + step - dh / 2 - 2 if i < len(items) - 1 else cy + dh / 2 + 21
        s.ar(cx, cy + dh / 2, cx, nxt, A2)
        lab(s, cx + 10, cy + dh / 2 + 15, 'No', A2, 'start', 17, 'bold')
    yl = y0 + (len(items) - 1) * step + dh / 2 + 23
    s.box(cx - 160, yl, 320, 50, [final], '#ffffff', A2, size=18)


# ================= 1. SCADA time synchronization =================
slug = 'scada-time-synchronization-ntp-ptp'
A, A2, L = '#0f766e', '#134e4a', '#f0fdfa'
NB, NL = '#1d4ed8', '#eff6ff'
IB, IL = '#9a3412', '#fff7ed'

s = S(580, 'SCADA time synchronization architecture with GPS receiver, grandmaster clock, PTP switches, NTP server and IRIG B')
s.head('SCADA Time Synchronization Architecture, NTP and PTP', A2)
s.box(290, 52, 220, 60, ['GPS receiver', 'UTC from satellites'], L, A2)
s.ar(400, 112, 400, 136, A2)
s.box(290, 138, 220, 60, ['Grandmaster clock', 'GPS disciplined'], L, A2)
s.ln(400, 198, 400, 222, A2); s.ln(140, 222, 660, 222, A2)
for x, c in ((140, NB), (400, A2), (660, IB)): s.ar(x, 222, x, 248, c)
s.box(30, 250, 220, 70, ['NTP server', 'software timestamps'], NL, NB)
s.box(290, 250, 220, 70, ['Boundary clock', 'switch re times PTP'], L, A2)
s.box(550, 250, 220, 70, ['IRIG B', 'dedicated cable'], IL, IB)
for x, c in ((140, NB), (400, A2), (660, IB)): s.ar(x, 320, x, 348, c)
s.box(30, 350, 220, 70, ['NTP or SNTP clients', 'servers, HMI, RTUs'], NL, NB)
s.box(290, 350, 220, 70, ['Transparent clock', 'corrects own delay'], L, A2)
s.box(550, 350, 220, 70, ['Legacy relays', 'IRIG B time input'], IL, IB)
s.ar(400, 420, 400, 448, A2)
s.box(290, 450, 220, 70, ['PTP end devices', 'relays, PLCs, IEDs'], L, A2)
lab(s, 140, 455, 'Accuracy 1 to 10 ms', NB, 'middle', 18, 'bold')
lab(s, 140, 482, 'on a LAN', NB)
lab(s, 660, 455, 'Hardwired time code', IB, 'middle', 18, 'bold')
lab(s, 660, 482, 'no network timing', IB)
lab(s, 400, 552, 'Accuracy 1 to 10 µs with hardware timestamps', A2, 'middle', 18, 'bold')
fig(slug, 'scada-time-synchronization-architecture-diagram',
    'SCADA time synchronization architecture diagram with GPS grandmaster clock, PTP switches, NTP server and IRIG B',
    f'{CB} of a SCADA time network: one GPS grandmaster feeds NTP clients at millisecond level, PTP switches at microsecond level and IRIG B to legacy relays.',
    'How NTP and PTP Differ', s.svg())

s = S(500, 'SCADA time synchronization design flowchart with four steps and offset monitoring decision')
s.head('SCADA Time Synchronization Design Steps Flowchart', A2)
steps = [['1 Reference', 'GPS clock,', 'ideally two', 'for backup'], ['2 Methods', 'NTP, SNTP,', 'PTP or IRIG B', 'per device'],
         ['3 Network', 'enable PTP', 'on switches,', 'protect NTP'], ['4 Monitor', 'alarm when', 'offset passes', 'its limit']]
for i, st in enumerate(steps):
    x = 20 + 195 * i
    s.box(x, 60, 170, 140, st, L, A2)
    if i < 3: s.ar(x + 170, 130, x + 193, 130, A2)
s.ar(690, 200, 690, 243, A2)
s.dia(690, 300, 190, 110, ['Offset', 'over limit?'], '#fff7e6', A2)
s.ar(595, 300, 567, 300, RED)
lab(s, 581, 286, 'Yes', RED, 'middle', 17, 'bold')
s.box(345, 255, 220, 90, ['Alarm', 'check GPS, switch', 'or poll interval'], '#fef2f2', RED)
s.ar(690, 355, 690, 398, GREEN)
lab(s, 700, 384, 'No', GREEN, 'start', 17, 'bold')
s.box(590, 400, 190, 70, ['Keep logging', 'all times in UTC'], '#f0fdf4', GREEN, size=17)
s.box(20, 255, 300, 90, ['NTP poll interval', '16 to 1024 s; shorter', 'means less drift'], NL, NB)
s.box(20, 400, 545, 70, ['Free running 20 ppm clock', 'drifts 1.728 s per day without correction'], '#ffffff', A2)
fig(slug, 'scada-time-synchronization-design-flowchart',
    'SCADA time synchronization design flowchart from GPS reference to offset alarm monitoring',
    f'{CB} showing the four design steps for SCADA time synchronization and the monitoring loop that alarms when a device offset passes its limit.',
    '4 Steps to Design SCADA Time Synchronization', s.svg())

s = S(440, 'SCADA clock drift formula worked example for a 20 ppm quartz clock')
s.head('SCADA Clock Drift Formula and Worked Example', A2)
s.box(40, 56, 720, 66, ['Drift = clock error in ppm × elapsed time', '20 ppm quartz clock = 20 µs of error every second'], L, A2)
tiles = [('20 µs', 'per second', 'of running', A2, L), ('1.28 ms', 'between NTP', 'syncs, 64 s', GREEN, '#f0fdf4'),
         ('72 ms', 'per hour,', 'free running', '#b45309', '#fffbeb'), ('1.728 s', 'per day,', 'free running', RED, '#fef2f2')]
for i, (big, l1, l2, c, f) in enumerate(tiles):
    x = 40 + 185 * i
    rect(s, x, 140, 165, 160, f, c, 2.5, 12)
    lab(s, x + 82.5, 195, big, c, 'middle', 30, 'bold')
    lab(s, x + 82.5, 240, l1, '#1a2b4a', 'middle', 18)
    lab(s, x + 82.5, 266, l2, '#1a2b4a', 'middle', 18)
s.box(40, 322, 720, 96, ['Worked steps', '20 µs × 64 s = 1280 µs = 1.28 ms', '20 µs × 3600 = 72 ms;  20 µs × 86400 = 1.728 s'], '#ffffff', A2)
fig(slug, 'scada-time-synchronization-clock-drift-infographic',
    'SCADA clock drift worked example, 20 ppm clock drifts 1.28 ms per sync, 1.728 s daily',
    f'{CB} of the clock drift formula: a 20 ppm quartz clock gains 72 ms per hour and 1.728 s per day, but only 1.28 ms between 64 s NTP syncs.',
    'Clock Drift Formula With a Worked Example', s.svg())


# ================= 2. Synchronous condenser =================
slug = 'synchronous-condenser-working'
A, A2, L = '#4338ca', '#312e81', '#eef2ff'

s = S(540, 'Synchronous condenser connection diagram with grid bus, step up transformer, machine, exciter, AVR, flywheel and SFC')
s.head('Synchronous Condenser Connection Diagram', A2)
s.ln(30, 90, 770, 90, A2, 5)
lab(s, 770, 78, 'Grid bus', A2, 'end', 18, 'bold')
s.ln(400, 90, 400, 128, A2)
circ(s, 400, 150, 22, '#ffffff', A2); circ(s, 400, 182, 22, '#ffffff', A2)
lab(s, 432, 172, 'Step up transformer', A2, 'start')
s.ln(400, 204, 400, 245, A2)
lab(s, 384, 232, 'Reactive power Q', A, 'end', 17, 'bold')
circ(s, 400, 300, 55, L, A2, 3)
lab(s, 400, 309, 'SC', A2, 'middle', 24, 'bold')
s.ln(455, 300, 475, 300, GREY, 6)
rect(s, 475, 255, 30, 90, '#d1d5db', GREY, 2.5, 4)
lab(s, 490, 372, 'Flywheel', GREY, 'middle', 17, 'bold')
lab(s, 490, 394, 'optional', GREY)
s.box(560, 225, 220, 80, ['Overexcited', 'supplies Q, capacitor'], '#f0fdf4', GREEN, size=17)
s.box(560, 320, 220, 80, ['Underexcited', 'absorbs Q, reactor'], '#fef2f2', RED, size=17)
s.box(60, 270, 190, 60, ['Static exciter', 'DC field current'], L, A2, size=17)
s.ar(250, 300, 343, 300, A2)
lab(s, 296, 290, 'Field', A2)
s.box(60, 390, 190, 60, ['AVR', 'sets field current'], L, A2, size=17)
s.ar(155, 390, 155, 333, A2)
s.ln(40, 90, 40, 420, GREY, 2, '6 5'); s.ar(40, 420, 58, 420, GREY, 2)
lab(s, 50, 200, 'Voltage sense', GREY, 'start')
s.ln(400, 355, 400, 440, GREY, 2, '6 5')
s.box(300, 440, 200, 70, ['SFC starting', 'runs up to speed'], '#ffffff', GREY, size=17)
s.box(540, 440, 240, 70, ['No shaft load', 'draws only loss power'], '#ffffff', A2, size=17)
fig(slug, 'synchronous-condenser-connection-diagram',
    'Synchronous condenser connection diagram with step up transformer, static exciter, AVR, flywheel and SFC starting',
    f'{CB} of a synchronous condenser on the grid bus: the AVR sets field current so the unloaded machine supplies or absorbs reactive power.',
    'What Is a Synchronous Condenser?', s.svg())

s = S(500, 'Synchronous condenser selection flowchart for a weak grid using short circuit ratio')
s.head('Synchronous Condenser Selection for a Weak Grid', A2)
s.box(30, 60, 310, 90, ['Short circuit ratio', 'fault level at connection', '÷ inverter or HVDC rating'], L, A2, size=17)
s.ar(340, 105, 368, 105, A2)
s.dia(470, 105, 200, 100, ['SCR', 'below 3?'], '#fff7e6', A2)
s.ar(570, 105, 608, 105, GREEN)
lab(s, 589, 95, 'No', GREEN, 'middle', 17, 'bold')
s.box(610, 65, 170, 80, ['3 or more', 'not low per', 'IEEE 1204'], '#f0fdf4', GREEN, size=17)
s.pl([(470, 155), (470, 182), (88, 182), (88, 207)], RED)
lab(s, 480, 175, 'Yes, weak bus', RED, 'start', 17, 'bold')
steps = [['1 Find gap', 'fault level', 'and inertia', 'vs planned', 'renewables'],
         ['2 Set range', 'supply and', 'absorb limits', 'from voltage', 'studies'],
         ['3 Inertia', 'add flywheel', 'if frequency', 'studies need', 'more energy'],
         ['4 Location', 'weakest bus', 'or near the', 'HVDC', 'terminal'],
         ['5 Protection', 'check relay', 'settings for', 'new fault', 'level']]
for i, st in enumerate(steps):
    x = 20 + 156 * i
    s.box(x, 210, 136, 150, st, L, A2, size=17)
    if i < 4: s.ar(x + 136, 285, x + 154, 285, A2)
s.box(20, 390, 760, 90, ['Study model', 'subtransient reactance, inertia constant H and excitation limits,', 'then test the worst contingency'], '#ffffff', A2, size=17)
fig(slug, 'synchronous-condenser-weak-grid-selection-flowchart',
    'Synchronous condenser selection flowchart for a weak grid, from short circuit ratio to protection check',
    f'{CB} of how planners size a synchronous condenser: a short circuit ratio below 3 marks a weak bus, then range, inertia, location and protection are set.',
    'Selecting a Condenser for a Weak Grid', s.svg())

s = S(480, 'Synchronous condenser reactive power formula with worked example of 75 MVAr')
s.head('Synchronous Condenser Reactive Power Formula', A2)
s.box(40, 52, 720, 58, ['Q = S × V × (E minus V) ÷ Xs'], L, A2, size=22)
s.box(40, 150, 350, 200, ['Worked example', 'S = 100 MVA, V = 1.0 pu', 'E = 2.2 pu, Xs = 1.6 pu', 'Q = 100 × 1.0 × 1.2 ÷ 1.6', 'Q = 75 MVAr supplied'], '#ffffff', A2)
lab(s, 590, 150, 'Q against internal EMF E', A2, 'middle', 18, 'bold')
s.ln(560, 170, 560, 370, GREY, 2)
lab(s, 420, 206, 'E = 2.2', A2, 'start', 18, 'bold')
rect(s, 560, 185, 150, 30, GREEN, GREEN, 1, 3)
lab(s, 635, 206, '+75 MVAr', '#ffffff', 'middle', 17, 'bold')
lab(s, 420, 276, 'E = 1.0', A2, 'start', 18, 'bold')
lab(s, 572, 276, '0, unity point', GREY, 'start')
lab(s, 420, 346, 'E = 0.6', A2, 'start', 18, 'bold')
rect(s, 510, 325, 50, 30, RED, RED, 1, 3)
lab(s, 572, 346, '25 MVAr absorbed', RED, 'start', 17, 'bold')
lab(s, 550, 398, 'Absorbs Q', RED, 'end', 17, 'bold')
lab(s, 570, 398, 'Supplies Q', GREEN, 'start', 17, 'bold')
s.box(40, 415, 720, 50, ['Positive Q: overexcited, supplies. Negative Q: underexcited, absorbs.'], '#ffffff', A2, size=17, bold_first=False)
fig(slug, 'synchronous-condenser-reactive-power-formula-infographic',
    'Synchronous condenser reactive power formula worked example, 100 MVA machine supplies 75 MVAr',
    f'{CB} of the reactive power formula: with E at 2.2 pu the 100 MVA synchronous condenser supplies 75 MVAr, and with E below grid voltage it absorbs.',
    'Reactive Power Formula for a Synchronous Condenser', s.svg())


# ================= 3. Pressure transmitter troubleshooting =================
slug = 'pressure-transmitter-troubleshooting'
A, A2, L = '#c2410c', '#7c2d12', '#fff7ed'

s = S(600, 'Pressure transmitter loop check wiring with 24 V supply, mA meter in series, 250 ohm resistor, HART communicator and voltmeter')
s.head('Pressure Transmitter Loop Check With a Multimeter', A2)
rect(s, 40, 110, 150, 240, L, A2, 2.5, 10)
lab(s, 115, 222, '24 V DC', A2, 'middle', 20, 'bold'); lab(s, 115, 248, 'supply', A2, 'middle', 18)
lab(s, 175, 142, '+', A2, 'middle', 20, 'bold')
s.ln(190, 150, 300, 150, A2); circ(s, 330, 150, 30, '#ffffff', A); lab(s, 330, 157, 'mA', A, 'middle', 18, 'bold')
s.ln(360, 150, 520, 150, A2)
lab(s, 330, 100, 'mA meter in series', A, 'middle', 17, 'bold')
rect(s, 520, 110, 160, 240, L, A2, 2.5, 10)
lab(s, 600, 222, 'Pressure', A2, 'middle', 19, 'bold'); lab(s, 600, 248, 'transmitter', A2, 'middle', 19, 'bold')
lab(s, 538, 142, '+', A2, 'middle', 20, 'bold')
s.ln(480, 150, 480, 204, GREY, 2); circ(s, 480, 230, 26, '#ffffff', GREY); lab(s, 480, 237, 'V', GREY, 'middle', 18, 'bold')
s.ln(480, 256, 480, 310, GREY, 2); dot(s, 480, 150); dot(s, 480, 310)
lab(s, 446, 236, 'Terminal volts', GREY, 'end')
s.ln(520, 310, 440, 310, A2); zz_h(s, 340, 440, 310, A2, 6, 10); s.ln(340, 310, 290, 310, A2)
zz_h(s, 220, 290, 310, A2, 4, 10); s.ln(220, 310, 190, 310, A2)
lab(s, 390, 288, '250 Ω resistor', A2, 'middle', 17, 'bold'); lab(s, 255, 288, '50 Ω cable', A2, 'middle', 17, 'bold')
dot(s, 340, 310); dot(s, 440, 310)
s.ln(340, 310, 340, 400, GREY, 2); s.ln(440, 310, 440, 400, GREY, 2)
s.box(280, 400, 220, 50, ['HART communicator'], '#ffffff', GREY, size=17)
s.box(530, 380, 250, 80, ['Compare with', 'datasheet minimum', 'terminal voltage'], '#ffffff', A2, size=17)
s.box(40, 485, 740, 96, ['At 22.5 mA alarm current, loop R = 250 + 50 = 300 Ω', 'Drop = 0.0225 × 300 = 6.75 V', 'V at transmitter = 24 minus 6.75 = 17.25 V'], L, A2)
fig(slug, 'pressure-transmitter-troubleshooting-multimeter-loop-diagram',
    'Pressure transmitter troubleshooting loop wiring with mA meter in series, 250 ohm resistor and voltmeter',
    f'{CB} of a 4 to 20 mA pressure transmitter loop check: 24 V supply, 300 ohm loop and 17.25 V left at the terminals at 22.5 mA.',
    'Pressure Transmitter Troubleshooting With a Multimeter', s.svg())

s = S(600, 'Pressure transmitter troubleshooting flowchart by loop current symptom')
s.head('Pressure Transmitter Troubleshooting Flowchart', A2)
decision_chain(s, 'Measure loop current', [
    ('Reads 0 mA?', ['No loop current', 'check supply, polarity,', 'fuse and open wiring']),
    ('Fault current?', ['Fault alarm, 3.6 or 21 mA', 'read HART device status,', 'sensor or electronics fault']),
    ('Steady 4 mA?', ['Transmitter sees no pressure', 'check root valve, equalizing', 'valve and LRV setting']),
    ('Near 20 mA?', ['Overrange or blocked line', 'confirm with a test gauge,', 'check low side line and URV'])],
    'Compare with test gauge', A, A2, L)
fig(slug, 'pressure-transmitter-troubleshooting-flowchart',
    'Pressure transmitter troubleshooting flowchart for 0 mA, fault current, stuck at 4 mA and 20 mA',
    f'{CB} that walks through pressure transmitter troubleshooting by loop current: 0 mA, fault alarm current, steady 4 mA, near 20 mA, then a test gauge check.',
    'Pressure Transmitter Troubleshooting Symptom Table', s.svg())

s = S(510, 'NAMUR NE 43 fault current and saturation levels for a pressure transmitter, Rosemount standard and NAMUR settings')
s.head('Pressure Transmitter Fault Currents, NAMUR NE 43', A2)
zones = [(40, 160, '#fee2e2', RED), (160, 240, '#fef3c7', '#b45309'), (240, 560, '#dcfce7', GREEN), (560, 640, '#fef3c7', '#b45309'), (640, 760, '#fee2e2', RED)]
for (x1, x2, f, c), h in zip(zones, ['Low alarm', 'Low sat', 'Measurement', 'High sat', 'High alarm']):
    lab(s, (x1 + x2) / 2, 78, h, c, 'middle', 17, 'bold')
for y, name, vals in ((118, 'Rosemount standard', ['≤ 3.75', '3.9', '4 to 20 mA signal', '20.8', '≥ 21.75']),
                      (228, 'NAMUR compliant', ['≤ 3.6', '3.8', '4 to 20 mA signal', '20.5', '≥ 22.5'])):
    lab(s, 40, y - 10, name, A2, 'start', 18, 'bold')
    for (x1, x2, f, c), v in zip(zones, vals):
        rect(s, x1, y, x2 - x1, 38, f, c, 2, 0)
        lab(s, (x1 + x2) / 2, y + 25, v, c, 'middle', 17, 'bold')
s.box(40, 290, 720, 80, ['NE 43 measurement band: about 3.8 to 20.5 mA', 'failures are driven outside this band'], L, A2)
s.box(40, 385, 720, 110, ['Quick tip for DCS bad PV limits', 'set below 3.6 mA and above 21 mA for a NAMUR device', 'tighter limits flag a real overrange as a broken instrument'], '#ffffff', A2)
fig(slug, 'pressure-transmitter-troubleshooting-namur-ne43-fault-current-chart',
    'NAMUR NE 43 fault current chart with 3.6 mA and 22.5 mA alarm levels',
    f'{CB} comparing Rosemount standard and NAMUR NE 43 alarm and saturation currents, so a fault alarm is not mistaken for a process overrange.',
    'NAMUR NE 43 Fault Currents and Saturation Levels', s.svg())


# ================= 4. Instrument index =================
slug = 'instrument-index-document-guide'
A, A2, L = '#1d4ed8', '#1e3a8a', '#eff6ff'

s = S(540, 'Instrument index in the design document chain from P&ID to datasheets, I/O list, loop drawings and as built records')
s.head('Instrument Index in the Design Document Chain', A2)
s.box(290, 58, 220, 70, ['P&ID', 'tags and philosophy'], '#ffffff', A2)
s.ar(400, 128, 400, 163, A2)
s.box(230, 165, 340, 90, ['Instrument index', 'every tag listed once,', 'one row per tag'], A, A2, '#ffffff')
s.box(20, 165, 190, 90, ['PT 1101', 'created once,', 'used on many docs'], '#fffbeb', '#b45309', size=17)
s.box(590, 165, 190, 90, ['Changes enter', 'here first, then', 'flow down'], '#fffbeb', '#b45309', size=17)
s.ln(400, 255, 400, 280, A2); s.ln(130, 280, 670, 280, A2)
for x in (130, 400, 670): s.ar(x, 280, x, 308, A2)
s.box(20, 310, 220, 90, ['Datasheets', 'purchase spec', 'per tag'], L, A2)
s.box(290, 310, 220, 90, ['I/O list', 'only wired points', 'AI, AO, DI, DO'], L, A2)
s.box(560, 310, 220, 90, ['Loop and hook up', 'wiring and process', 'connection drawings'], L, A2, size=17)
for x in (130, 400, 670): s.ln(x, 400, x, 425, A2)
s.ln(130, 425, 670, 425, A2); s.ar(400, 425, 400, 448, A2)
s.box(250, 450, 300, 70, ['As built records', 'final data for maintenance'], '#ffffff', A2)
fig(slug, 'instrument-index-document-chain-diagram',
    'Instrument index document chain diagram from P&ID to datasheets, I/O list and loop drawings',
    f'{CB} showing the instrument index as the parent document: P&ID tags enter it once and flow down to datasheets, the I/O list and loop drawings.',
    'Where the Index Sits in the Design Document Chain', s.svg())

s = S(590, 'Instrument index build and revision flowchart with six steps and P&ID revision decision')
s.head('Instrument Index Build and Revision Flowchart', A2)
r1 = [['1 Extract tags', 'from P&IDs, including', 'local devices'], ['2 Basic columns', 'service, line number,', 'type, P&ID reference'],
      ['3 Process data', 'ranges and set points', 'from process datasheets']]
r2 = [['4 Assign I/O', 'AI, AO, DI, DO', 'or fieldbus per point'], ['5 Link documents', 'datasheet, loop and', 'hook up drawings'],
      ['6 Control revisions', 'flag every change', 'with A, C or D']]
for i, st in enumerate(r1):
    x = 20 + 260 * i
    s.box(x, 60, 240, 100, st, L, A2, size=17)
    if i < 2: s.ar(x + 240, 110, x + 258, 110, A2)
s.ar(660, 160, 660, 198, A2)
for i, st in enumerate(r2):
    x = 540 - 260 * i
    s.box(x, 200, 240, 100, st, L, A2, size=17)
    if i < 2: s.ar(x, 250, x - 18, 250, A2)
s.ar(140, 300, 140, 343, A2)
s.dia(140, 400, 240, 110, ['P&ID', 'revised?'], '#fff7e6', A2)
s.ar(260, 400, 298, 400, A)
lab(s, 279, 390, 'Yes', A, 'middle', 17, 'bold')
s.box(300, 355, 220, 90, ['Update rows', 'rerun I/O count', 'compare with last'], '#ffffff', A, size=17)
s.ar(520, 400, 558, 400, A)
s.box(560, 355, 220, 90, ['Change report', 'supports change', 'orders to client'], '#ffffff', A, size=17)
s.ar(140, 455, 140, 498, GREEN)
lab(s, 150, 482, 'No', GREEN, 'start', 17, 'bold')
s.box(20, 500, 240, 70, ['Issue for', 'loop checking'], '#f0fdf4', GREEN)
fig(slug, 'instrument-index-build-and-revision-flowchart',
    'Instrument index build flowchart from P&ID tag extraction to revision control and change reports',
    f'{CB} of building an instrument index in six steps, then updating rows, rerunning the I/O count and issuing change reports after each P&ID revision.',
    'Building and Maintaining the Index Through a Project', s.svg())

s = S(545, 'Instrument index I/O count and card estimate worked example with 20 percent spare and 16 channel cards')
s.head('Instrument Index I/O Count and Card Estimate', A2)
s.box(40, 55, 720, 70, ['I/O with spare = count × 1.2, rounded up', 'cards = I/O with spare ÷ 16 channels, rounded up'], L, A2)
table(s, 40, 145, [(140, 'I/O type'), (160, 'Count'), (220, 'With 20% spare'), (200, 'Cards, 16 ch')],
      [['AI', '120', '144', '9'], ['AO', '40', '48', '3'], ['DI', '150', '180', '12, from 11.25'], ['DO', '60', '72', '5, from 4.5'], ['Total', '370', '444', '29']], A, A2, L, 48)
s.box(40, 455, 720, 74, ['Package skid: 36 AI, 10 AO, 44 DI, 18 DO', 'gives 131 points with spare on 10 more cards'], '#fffbeb', '#b45309')
fig(slug, 'instrument-index-io-card-estimate-infographic',
    'I/O card estimate from an instrument index, 444 points with spare on 29 cards',
    f'{CB} of the I/O card estimate from the index: 370 points plus 20 percent spare give 444 I/O on 29 sixteen channel cards.',
    'I/O Count and Card Estimate From the Index', s.svg())


# ================= 5. Control valve trim =================
slug = 'control-valve-trim-types'
A, A2, L = '#be123c', '#881337', '#fff1f2'

s = S(540, 'Control valve trim parts cross section with stem, plug, cage, seat ring and guide bushing')
s.head('Control Valve Trim Parts Cross Section', A2)
rect(s, 20, 300, 80, 60, L, GREY, 3); rect(s, 380, 300, 80, 60, L, GREY, 3)
rect(s, 90, 200, 300, 240, L, GREY, 3, 60)
rect(s, 185, 140, 110, 62, '#e5e7eb', GREY, 2.5, 4)
s.ln(240, 70, 240, 252, A2, 8)
lab(s, 252, 82, 'To actuator', A2, 'start', 17, 'bold')
rect(s, 226, 150, 8, 44, A, A, 1); rect(s, 246, 150, 8, 44, A, A, 1)
for x in (192, 272):
    rect(s, x, 225, 16, 115, '#9ca3af', GREY, 2)
    rect(s, x, 278, 16, 30, '#ffffff', GREY, 2)
rect(s, 210, 250, 60, 55, A2, A2, 2, 4)
poly(s, [(210, 305), (270, 305), (255, 325), (225, 325)], A2, A2, 2)
rect(s, 185, 340, 40, 16, '#6b7280', GREY, 2); rect(s, 255, 340, 40, 16, '#6b7280', GREY, 2)
s.ar(25, 330, 95, 330, A, 3); s.ar(388, 330, 455, 330, A, 3)
lab(s, 55, 392, 'Flow in', A2, 'middle', 17, 'bold'); lab(s, 432, 392, 'Flow out', A2, 'middle', 17, 'bold')
for n, (x, y) in enumerate([(275, 112), (240, 278), (166, 250), (165, 348), (312, 172)], 1):
    num(s, x, y, n, '#f59e0b' if n == 2 else A, 13)
items = ['Stem: actuator force', 'Plug: varies flow area', 'Cage: guides, shapes flow', 'Seat ring: seals at shutoff', 'Guide bushing: alignment']
for i, t in enumerate(items):
    y = 110 + i * 55
    num(s, 495, y, i + 1, '#f59e0b' if i == 1 else A, 13); lab(s, 517, y + 6, t, '#1a2b4a', 'start')
s.box(480, 400, 300, 110, ['Seat leakage class', 'metal seats: IV or V', 'soft seats: Class VI'], L, A2)
fig(slug, 'control-valve-trim-parts-diagram',
    'Control valve trim parts diagram with stem, plug, cage, seat ring and guide bushing',
    f'{CB} of cage guided control valve trim: the stem moves the plug inside the cage windows, the seat ring seals at shutoff and bushings keep alignment.',
    'Main Parts of Valve Trim', s.svg())

s = S(590, 'Control valve trim selection flowchart with cavitation and noise check')
s.head('Control Valve Trim Selection Flowchart', A2)
s.box(40, 55, 360, 70, ['1 Define the service', 'fluid, flow, pressures,', 'temperature, solids'], L, A2, size=17)
s.ar(220, 125, 220, 143, A2)
s.box(40, 145, 360, 70, ['2 Pick characteristic', 'linear, equal percentage', 'or quick opening'], L, A2, size=17)
s.ar(220, 215, 220, 233, A2)
s.dia(220, 290, 300, 110, ['3 Cavitation, flashing', 'or noise risk?'], '#fff7e6', A2, 17)
s.ar(370, 290, 468, 290, RED)
lab(s, 419, 280, 'Yes', RED, 'middle', 17, 'bold')
s.box(470, 235, 300, 110, ['Special cage trim', 'anti cavitation: liquid', 'low noise: gas, steam', 'needs clean fluid'], '#fef2f2', RED, size=17)
s.pl([(620, 345), (620, 428), (402, 428)], RED)
s.ar(220, 345, 220, 388, A2)
lab(s, 208, 372, 'No', A2, 'end', 17, 'bold')
s.box(40, 390, 360, 76, ['4 Guiding and balance', 'cage or top guided,', 'balanced or unbalanced'], L, A2, size=17)
s.ar(220, 466, 220, 488, A2)
s.box(40, 490, 360, 76, ['5 Select materials', 'base metal, hard facing,', 'seat type for shutoff'], L, A2, size=17)
s.box(470, 480, 300, 86, ['Dirty service', 'contoured plug or a', 'strainer upstream'], '#ffffff', GREY, size=17)
fig(slug, 'control-valve-trim-selection-flowchart',
    'Control valve trim selection flowchart from service data to cavitation check, guiding and materials',
    f'{CB} of the five steps to select control valve trim, with anti cavitation or low noise cage trim chosen when the pressure drop check fails.',
    '5 Steps to Select the Right Trim', s.svg())

s = S(500, 'Control valve trim flow characteristic curves, linear and equal percentage with R equal to 50')
s.head('Control Valve Trim Flow Characteristic Curves', A2)
X0, Y0, W, H = 90, 420, 360, 330
s.ln(X0, Y0, X0 + W + 10, Y0, GREY, 2); s.ln(X0, Y0, X0, Y0 - H - 10, GREY, 2)
for v in (0, 50, 100):
    lab(s, X0 + W * v / 100, Y0 + 24, str(v), GREY)
    lab(s, X0 - 10, Y0 - H * v / 100 + 6, str(v), GREY, 'end')
lab(s, X0 + W / 2, 478, 'Valve travel, percent', GREY, 'middle', 17, 'bold')
lab(s, X0, 74, 'Flow, percent of rated Cv', GREY, 'start', 17, 'bold')
s.pl([(X0, Y0), (X0 + W, Y0 - H)], A, 3.5, False)
pts = [(X0 + W * k / 40, Y0 - H * 50 ** (k / 40 - 1)) for k in range(41)]
s.pl([(round(a, 1), round(b, 1)) for a, b in pts], '#1d4ed8', 3.5, False)
s.ln(270, Y0, 270, 255, GREY, 2, '6 5')
dot(s, 270, 255, A, 6); dot(s, 270, 373.3, '#1d4ed8', 6)
lab(s, 258, 245, '50 %', A, 'end', 18, 'bold')
lab(s, 258, 350, '14.1 %', '#1d4ed8', 'end', 18, 'bold')
lab(s, 370, 140, 'Linear', A, 'end', 18, 'bold')
lab(s, 330, 400, 'Equal percentage', '#1d4ed8', 'start', 18, 'bold')
s.box(500, 80, 280, 150, ['Linear', 'f = x', 'at 50 % travel', 'f = 0.5, 50 % of Cv'], L, A)
s.box(500, 250, 280, 170, ['Equal percentage', 'f = R^(x minus 1), R = 50', '50^(minus 0.5)', '= 1 ÷ 7.07 = 0.141', '14.1 % of Cv'], '#eff6ff', '#1d4ed8')
fig(slug, 'control-valve-trim-flow-characteristic-chart',
    'Control valve trim characteristic chart, linear vs equal percentage flow at half travel',
    f'{CB} plotting linear and equal percentage trim characteristics: at 50 percent travel with R of 50, flow is 50 and 14.1 percent of rated Cv.',
    'How Trim Shapes the Flow Characteristic', s.svg())


# ================= 6. Radar level antenna =================
slug = 'radar-level-antenna-types'
A, A2, L = '#0e7490', '#164e63', '#ecfeff'

s = S(580, 'Radar level antenna types: horn, rod, parabolic, lens, drop and planar array antennas')
s.head('Radar Level Antenna Types: Horn, Rod, Parabolic, Lens', A2)
cells = [('Horn or cone', 'most liquids,', 'closed vessels'), ('Rod', 'corrosive media,', 'small nozzles'),
         ('Parabolic', 'tall silos,', 'long range'), ('Lens', '80 GHz, flush,', 'hygienic duty'),
         ('Drop or process seal', 'condensing,', 'sticky service'), ('Planar array', 'still pipes in', 'tank farms')]
for i, (nm, l1, l2) in enumerate(cells):
    x = 20 + 260 * (i % 3); y = 60 + 260 * (i // 3); cx = x + 120
    rect(s, x, y, 240, 240, L, A, 2, 12)
    rect(s, cx - 25, y + 14, 50, 30, '#ffffff', A2, 2, 4)
    s.ln(cx - 50, y + 50, cx + 50, y + 50, A2, 5)
    s.ln(cx, y + 44, cx, y + 50, A2, 3)
    if i == 0:
        poly(s, [(cx - 12, y + 52), (cx + 12, y + 52), (cx + 40, y + 132), (cx - 40, y + 132)], '#ffffff', A2)
    elif i == 1:
        rect(s, cx - 8, y + 52, 16, 88, '#ffffff', A2, 2.5, 8)
    elif i == 2:
        s.ln(cx, y + 52, cx, y + 110, A2, 3)
        path(s, f'M {cx-75} {y+135} Q {cx} {y+60} {cx+75} {y+135}', 'none', A2, 4)
    elif i == 3:
        path(s, f'M {cx-40} {y+52} A 40 26 0 0 0 {cx+40} {y+52} Z', '#ffffff', A2)
    elif i == 4:
        path(s, f'M {cx-30} {y+52} L {cx+30} {y+52} Q {cx+30} {y+112} {cx} {y+128} Q {cx-30} {y+112} {cx-30} {y+52} Z', '#ffffff', A2)
    else:
        s.ln(cx - 55, y + 52, cx - 55, y + 140, GREY, 3); s.ln(cx + 55, y + 52, cx + 55, y + 140, GREY, 3)
        rect(s, cx - 45, y + 60, 90, 14, '#ffffff', A2, 2)
        for k in range(5): rect(s, cx - 38 + k * 16, y + 63, 8, 8, A, A, 1)
    lab(s, cx, y + 170, nm, A2, 'middle', 18, 'bold')
    lab(s, cx, y + 196, l1, '#1a2b4a'); lab(s, cx, y + 219, l2, '#1a2b4a')
fig(slug, 'radar-level-antenna-types-diagram',
    'Radar level antenna types diagram: horn, rod, parabolic, lens, drop and planar array',
    f'{CB} of six radar level antenna types, each with the service it suits, from horn antennas in closed vessels to planar arrays in still pipes.',
    '6 Essential Radar Antenna Types', s.svg())

s = S(600, 'Radar antenna selection flowchart by tank condition')
s.head('Radar Level Antenna Selection Flowchart', A2)
decision_chain(s, 'Check material limits', [
    ('Corrosive acid?', ['Rod or PTFE drop antenna', 'all PTFE wetted parts']),
    ('Condensing vapour?', ['Drop or flush lens antenna', 'condensate runs off, no cavity']),
    ('Dusty tall silo?', ['Parabolic antenna with purge', 'narrow 26 GHz beam, dust cleaning']),
    ('Still pipe?', ['Horn or planar array', 'matched to the pipe diameter'])],
    'Else: 80 GHz lens antenna', A, A2, L)
fig(slug, 'radar-level-antenna-selection-flowchart',
    'Radar level antenna selection flowchart for corrosive, condensing, dusty silo and still pipe service',
    f'{CB} for choosing a radar antenna: rod or drop for acids, drop or flush lens for condensate, parabolic for silos, horn or array in still pipes.',
    'Radar Antenna Selection Checklist', s.svg())

s = S(560, 'Radar level antenna beam angle and footprint at 80 GHz and 26 GHz for an 80 mm horn at 10 m')
s.head('Radar Level Antenna Beam Angle and Footprint', A2)
rect(s, 70, 420, 400, 40, L, A, 0)
s.ln(70, 420, 470, 420, A, 3)
for cx, half, f, th, w, c in ((160, 17, '80 GHz', '3.28°', '0.57 m', GREEN), (370, 53, '26 GHz', '10.09°', '1.77 m', RED)):
    s.raw(f'<polygon points="{cx-6},95 {cx+6},95 {cx+half},420 {cx-half},420" fill="{c}" fill-opacity="0.22" stroke="{c}" stroke-width="2"/>')
    poly(s, [(cx - 6, 95), (cx + 6, 95), (cx + 14, 78), (cx - 14, 78)], '#ffffff', A2, 2)
    lab(s, cx, 68, f, c, 'middle', 18, 'bold')
    lab(s, cx + half // 2 + 12, 260, th, c, 'start', 18, 'bold')
    s.ln(cx - half, 432, cx - half, 452, c, 2); s.ln(cx + half, 432, cx + half, 452, c, 2)
    s.ln(cx - half, 442, cx + half, 442, c, 2)
    lab(s, cx, 482, 'W = ' + w, c, 'middle', 18, 'bold')
s.ln(55, 95, 55, 420, GREY, 2, '5 4')
lab(s, 62, 230, 'L =', GREY, 'start', 17, 'bold'); lab(s, 62, 252, '10 m', GREY, 'start', 17, 'bold')
s.box(490, 60, 290, 200, ['Formulas', 'λ (mm) = 299.79 ÷ f (GHz)', 'θ ≈ 70 × λ ÷ D', 'W = 2 × L × tan(θ ÷ 2)'], L, A2, size=17)
s.box(490, 280, 290, 200, ['80 GHz, D = 80 mm', 'λ = 3.747 mm', 'θ = 70 × 3.747 ÷ 80 = 3.28°', 'W = 0.57 m at 10 m', '26 GHz: 10.09°, 1.77 m'], '#ffffff', A2, size=17)
s.box(40, 500, 740, 46, ['Narrow beam keeps energy off walls, ladders and heating coils'], '#ffffff', A2, size=17, bold_first=False)
fig(slug, 'radar-level-antenna-beam-angle-footprint-infographic',
    'Radar antenna beam angle and footprint at 10 m, 80 GHz vs 26 GHz',
    f'{CB} of the beam angle formula for an 80 mm horn at 10 m: 80 GHz gives 3.28 degrees and a 0.57 m spot, 26 GHz gives 1.77 m.',
    'Beam Angle and Footprint Formula', s.svg())


# ================= 7. ADC working principle =================
slug = 'adc-working-principle-explained'
A, A2, L = '#6d28d9', '#4c1d95', '#f5f3ff'

s = S(530, 'SAR ADC block diagram with sample and hold, comparator, SAR logic and DAC')
s.head('ADC Working Principle: SAR ADC Block Diagram', A2)
lab(s, 42, 138, 'Vin', A2, 'start', 18, 'bold')
s.ar(36, 150, 78, 150, A2)
s.box(80, 115, 150, 70, ['Sample', 'and hold'], L, A2)
s.pl([(230, 150), (265, 150), (265, 130), (300, 130)], A2, 2.5, False)
poly(s, [(300, 110), (300, 190), (370, 150)], '#ffffff', A2)
lab(s, 340, 215, 'Comparator', A2, 'middle', 17, 'bold')
s.ar(370, 150, 438, 150, A2)
s.box(440, 110, 170, 80, ['SAR logic', 'register'], L, A2)
s.ar(525, 68, 525, 108, A2)
lab(s, 537, 82, 'Clock', A2, 'start', 17, 'bold')
s.ar(610, 150, 692, 150, A2)
lab(s, 700, 145, 'N bit', A2, 'start', 18, 'bold'); lab(s, 700, 168, 'code', A2, 'start', 18, 'bold')
s.pl([(525, 190), (525, 335), (422, 335)], A, 2.5)
s.box(260, 300, 160, 70, ['DAC', 'N bit'], L, A2)
s.pl([(340, 300), (340, 250), (285, 250), (285, 170), (300, 170)], A, 2.5, False)
lab(s, 340, 425, 'Vref', A2, 'middle', 18, 'bold')
s.ar(340, 405, 340, 373, A2)
s.box(560, 230, 220, 90, ['Binary search', 'tests each bit', 'MSB first'], '#ffffff', A, size=17)
s.box(40, 445, 740, 70, ['8 bit SAR ADC: 8 comparison cycles per sample', 'one bit per clock, fixed conversion time'], L, A2)
fig(slug, 'adc-working-principle-sar-adc-block-diagram',
    'SAR ADC block diagram with sample and hold, comparator, SAR logic and DAC feedback',
    f'{CB} of a successive approximation ADC: the comparator checks the held input against the DAC output one bit per clock, from the MSB down.',
    'SAR ADC Architecture', s.svg())

s = S(560, 'ADC working principle flowchart from analog signal to binary code with Nyquist check')
s.head('ADC Working Principle Flowchart: Signal to Code', A2)
s.box(40, 55, 340, 70, ['1 Analog signal', 'continuous voltage at input'], L, A2)
s.ar(210, 125, 210, 148, A2)
s.box(40, 150, 340, 70, ['Anti aliasing filter', 'removes high frequencies'], '#ffffff', A2)
s.ar(210, 220, 210, 233, A2)
s.dia(210, 290, 300, 110, ['fs above', '2 × fmax?'], '#fff7e6', A2)
s.ar(360, 290, 468, 290, RED)
lab(s, 414, 280, 'No', RED, 'middle', 17, 'bold')
s.box(470, 245, 310, 90, ['Aliasing', 'high frequencies fold back,', 'cannot be undone'], '#fef2f2', RED, size=17)
s.ar(210, 345, 210, 373, GREEN)
lab(s, 222, 364, 'Yes', GREEN, 'start', 17, 'bold')
s.box(40, 375, 340, 70, ['2 Sampling', 'snapshots at clock rate'], L, A2)
s.ar(210, 445, 210, 468, A2)
s.box(40, 470, 340, 70, ['3 Quantization', 'nearest of 2^N levels'], L, A2)
s.ar(380, 505, 468, 505, A2)
s.box(470, 470, 310, 70, ['4 Binary code', 'stored or transmitted'], L, A2)
s.box(470, 375, 310, 70, ['12 bit example', '2^12 = 4096 levels'], '#ffffff', GREY, size=17)
fig(slug, 'adc-working-principle-flowchart',
    'ADC working principle flowchart: analog signal, Nyquist check, sampling, quantization and binary code',
    f'{CB} of the ADC conversion sequence with the Nyquist check: sampling below twice the highest frequency causes aliasing that cannot be undone.',
    'How the ADC Converts a Signal', s.svg())

s = S(530, 'ADC SNR and ENOB formulas with worked example and ideal SNR table by resolution')
s.head('ADC SNR and ENOB Formulas With Worked Example', A2)
s.box(30, 55, 360, 120, ['Ideal SNR', 'SNR = 6.02N + 1.76 dB', '12 bit: 6.02 × 12 + 1.76', '= 73.98 dB'], L, A2, size=17)
s.box(410, 55, 360, 120, ['Effective bits', 'ENOB = (SINAD minus 1.76) ÷ 6.02', 'SINAD 68 dB: 66.24 ÷ 6.02', '= 11.0 effective bits'], '#fffbeb', '#b45309', size=17)
table(s, 30, 195, [(170, 'Bits N'), (260, 'Levels 2^N'), (310, 'Ideal SNR')],
      [['3', '8', '19.82 dB'], ['8', '256', '49.92 dB'], ['12', '4096', '73.98 dB'], ['16', '65536', '98.08 dB'], ['24', '16777216', '146.24 dB']], A, A2, L, 46)
lab(s, 400, 502, 'Each extra bit adds about 6.02 dB of ideal SNR', A2, 'middle', 18, 'bold')
fig(slug, 'adc-working-principle-snr-enob-infographic',
    'ADC working principle SNR and ENOB formulas, 12 bit ideal 73.98 dB and 11.0 effective bits',
    f'{CB} of ADC SNR and ENOB: a 12 bit converter has an ideal SNR of 73.98 dB, and a measured SINAD of 68 dB gives 11.0 effective bits.',
    'SNR and ENOB Formulas', s.svg())


# ================= 8. Stepper motor =================
slug = 'stepper-motor-working-principle-and-3-main-types'
A, A2, L = '#15803d', '#14532d', '#f0fdf4'

s = S(560, 'Stepper motor working principle diagram with stator poles, coils, magnetized rotor and full step sequence')
s.head('Stepper Motor Working Principle Diagram', A2)
cx, cy = 220, 310
circ(s, cx, cy, 160, '#e5e7eb', GREY, 2.5); circ(s, cx, cy, 135, '#ffffff', GREY, 2)
rect(s, 200, 175, 40, 60, '#d1d5db', GREY, 2); rect(s, 200, 385, 40, 60, '#d1d5db', GREY, 2)
rect(s, 85, 290, 60, 40, '#d1d5db', GREY, 2); rect(s, 295, 290, 60, 40, '#d1d5db', GREY, 2)
rect(s, 192, 190, 56, 30, A, A2, 2, 3); rect(s, 192, 400, 56, 30, A, A2, 2, 3)
rect(s, 100, 282, 30, 56, '#9ca3af', GREY, 2, 3); rect(s, 310, 282, 30, 56, '#9ca3af', GREY, 2, 3)
path(s, f'M {cx-60} {cy} A 60 60 0 0 1 {cx+60} {cy} Z', RED, A2, 2)
path(s, f'M {cx-60} {cy} A 60 60 0 0 0 {cx+60} {cy} Z', '#2563eb', A2, 2)
lab(s, cx, cy - 22, 'N', '#ffffff', 'middle', 22, 'bold'); lab(s, cx, cy + 38, 'S', '#ffffff', 'middle', 22, 'bold')
lab(s, 266, 214, 'A', A2, 'middle', 20, 'bold'); lab(s, 266, 424, 'A', A2, 'middle', 20, 'bold')
lab(s, 115, 272, 'B', GREY, 'middle', 20, 'bold'); lab(s, 325, 272, 'B', GREY, 'middle', 20, 'bold')
rect(s, 40, 500, 22, 22, A, A2, 2, 3); lab(s, 70, 518, 'Energized phase A', A2, 'start', 17)
rect(s, 250, 500, 22, 22, '#9ca3af', GREY, 2, 3); lab(s, 280, 518, 'Phase B off', GREY, 'start', 17)
lab(s, 610, 120, 'Driver pulse sequence', A2, 'middle', 18, 'bold')
table(s, 440, 140, [(110, 'Pulse'), (230, 'Coil energized')],
      [['1', 'A forward'], ['2', 'B forward'], ['3', 'A reverse'], ['4', 'B reverse']], A, A2, L, 44)
s.box(440, 380, 340, 110, ['1.8 degree hybrid motor', '360 ÷ 1.8 = 200', 'pulses per revolution'], '#ffffff', A2)
fig(slug, 'stepper-motor-working-principle-diagram',
    'Stepper motor working principle diagram with energized stator coils pulling the magnetized rotor one step',
    f'{CB} of a stepper motor: energizing phase A pulls the rotor into line, and each driver pulse in the sequence advances it one step angle.',
    'Stepper Motor Working Principle', s.svg())

s = S(580, 'Stepper motor selection flowchart with torque, speed curve, driver match and missed step decision')
s.head('Stepper Motor Selection Flowchart', A2)
s.box(40, 55, 380, 80, ['1 Holding torque', 'load, friction and gravity', 'the shaft resists at rest'], L, A2, size=17)
s.ar(230, 135, 230, 153, A2)
s.box(40, 155, 380, 80, ['2 Torque speed curve', 'torque drops sharply', 'as step rate rises'], L, A2, size=17)
s.ar(230, 235, 230, 253, A2)
s.box(40, 255, 380, 80, ['3 Driver match', 'current rating and', 'step mode capability'], L, A2, size=17)
s.ar(230, 335, 230, 343, A2)
s.dia(230, 400, 300, 110, ['Missed steps', 'acceptable?'], '#fff7e6', A2)
s.ar(380, 400, 498, 400, RED)
lab(s, 439, 390, 'No', RED, 'middle', 17, 'bold')
s.box(500, 355, 280, 90, ['Closed loop', 'stepper with encoder,', 'or a servo'], '#fef2f2', RED, size=17)
s.ar(230, 455, 230, 488, GREEN)
lab(s, 242, 478, 'Yes', GREEN, 'start', 17, 'bold')
s.box(40, 490, 380, 70, ['Open loop stepper', 'counts pulses, no encoder'], '#f0fdf4', GREEN, size=17)
s.box(500, 55, 280, 150, ['Frame size', 'NEMA 17: about', '1.7 inch square face', 'NEMA 23: larger,', 'more torque'], '#ffffff', A2, size=17)
fig(slug, 'stepper-motor-selection-flowchart',
    'Stepper motor selection flowchart: holding torque, torque speed curve, driver match and missed steps',
    f'{CB} of choosing a stepper motor: size torque at rest and at speed, match the driver, then pick closed loop or servo if missed steps are unacceptable.',
    'Choosing the Right Stepper', s.svg())

s = S(520, 'Stepper motor step modes: full step, half step and microstepping angles for a 1.8 degree motor')
s.head('Stepper Motor Step Modes and Resolution', A2)
table(s, 30, 60, [(250, 'Step mode, 1.8° motor'), (240, 'Step angle'), (250, 'Steps per revolution')],
      [['Full step', '1.8°', '200'], ['Half step', '0.9°', '400'], ['1/8 microstep', '0.225°', '1600'],
       ['1/16 microstep', '0.1125°', '3200'], ['1/32 microstep', '0.05625°', '6400']], A, A2, L, 46)
s.box(30, 360, 360, 140, ['Full and half step', 'full: one winding pair on', 'half: alternates one and', 'two windings'], L, A2, size=17)
s.box(410, 360, 360, 140, ['Microstepping', 'smoother and quieter,', 'real accuracy still set', 'by the full step angle'], '#fffbeb', '#b45309', size=17)
fig(slug, 'stepper-motor-step-modes-infographic',
    'Stepper motor step modes chart, full step, half step and microstep steps per revolution',
    f'{CB} of step modes for a 1.8 degree hybrid motor: half step doubles resolution, while microstepping mainly smooths motion rather than adding real accuracy.',
    'Step Modes: Full Step, Half Step, and Microstepping', s.svg())


# ================= 9. Saddle seal =================
slug = 'saddle-seal-in-instrumentation'
A, A2, L = '#b45309', '#78350f', '#fffbeb'
SL = '#a16207'

s = S(540, 'Saddle seal construction diagram welded on a pipe with flush diaphragm, fill fluid and pressure gauge')
s.head('Saddle Seal Construction Diagram on a Pipe', A2)
rect(s, 40, 348, 420, 122, '#e0f2fe', '#e0f2fe', 0)
rect(s, 40, 330, 160, 18, '#9ca3af', GREY, 2); rect(s, 300, 330, 160, 18, '#9ca3af', GREY, 2)
rect(s, 40, 470, 420, 18, '#9ca3af', GREY, 2)
poly(s, [(180, 330), (320, 330), (300, 250), (200, 250)], L, A2)
poly(s, [(168, 330), (180, 330), (180, 318)], A2, A2, 1); poly(s, [(320, 318), (320, 330), (332, 330)], A2, A2, 1)
rect(s, 215, 280, 70, 61, '#fcd34d', A2, 1.5)
zz_h(s, 200, 300, 344, A2, 8, 3)
rect(s, 240, 195, 20, 55, '#e5e7eb', GREY, 2)
circ(s, 250, 150, 45, '#ffffff', A2, 3)
s.raw('<path d="M 220 165 A 32 32 0 1 1 280 165" fill="none" stroke="#78350f" stroke-width="2"/>')
s.ln(250, 150, 270, 128, RED, 3); dot(s, 250, 150, A2, 5)
s.ar(60, 445, 170, 445, '#0369a1', 3); s.ar(330, 445, 440, 445, '#0369a1', 3)
lab(s, 250, 410, 'Process flow, sludge or slurry', '#0369a1', 'middle', 17, 'bold')
for n, (x, y) in enumerate([(310, 150), (250, 309), (165, 285), (250, 377), (352, 304)], 1):
    num(s, x, y, n, A, 13)
items = ['Pressure instrument', 'Fill fluid transmits P', 'Saddle body, pipe curve', 'Flush diaphragm', 'Weld to the pipe']
for i, t in enumerate(items):
    y = 110 + i * 52
    num(s, 495, y, i + 1, A, 13); lab(s, 517, y + 6, t, '#1a2b4a', 'start')
s.box(480, 390, 300, 100, ['Pipe size', 'typically above', '3 inches'], L, A2)
fig(slug, 'saddle-seal-construction-diagram',
    'Saddle seal construction diagram welded on a pipe with flush diaphragm, fill fluid and pressure gauge',
    f'{CB} of a saddle seal: the shaped body is welded over a pipe opening so the diaphragm sits almost flush with the flowing process media.',
    'What is a Saddle Seal?', s.svg())

s = S(560, 'Saddle seal selection flowchart for dirty fluid, pipe size and welding')
s.head('Saddle Seal Selection Flowchart', A2)
s.box(60, 50, 300, 42, ['Pressure tap needed'], L, A2, size=18)
s.ar(210, 92, 210, 108, A2)
qs = [('Dirty fluid', 'or clogging?', ['Clean fluid', 'threaded or flanged', 'connection may suit']),
      ('Pipe above', '3 inches?', ['Small pipe', 'saddle seal is not', 'suitable']),
      ('Welder and', 'access?', ['No welding', 'installation needs', 'welding expertise'])]
for i, (q1, q2, ans) in enumerate(qs):
    y = 160 + 125 * i
    s.dia(210, y, 300, 100, [q1, q2], '#fff7e6', A2)
    s.ar(360, y, 468, y, RED)
    lab(s, 414, y - 10, 'No', RED, 'middle', 17, 'bold')
    s.box(470, y - 40, 310, 80, ans, '#fef2f2', RED, size=17)
    s.ar(210, y + 50, 210, y + 73 if i < 2 else y + 73, GREEN)
    lab(s, 222, y + 68, 'Yes', GREEN, 'start', 17, 'bold')
s.box(40, 485, 340, 56, ['Use a saddle seal', 'welded inline, flush diaphragm'], '#f0fdf4', GREEN, size=17)
fig(slug, 'saddle-seal-selection-flowchart',
    'Saddle seal selection flowchart: dirty fluid, pipe above 3 inches and welding before choosing it',
    f'{CB} of when to choose a saddle seal: dirty or clogging media, pipe larger than 3 inches and welding expertise available for the installation.',
    'When Should You Choose a Saddle Seal?', s.svg())

s = S(540, 'Saddle seal vs threaded and flanged connection: cavity clogging compared with flush diaphragm')
s.head('Saddle Seal vs Threaded and Flanged Connection', A2)
for px, title, c, f in ((20, 'Threaded or flanged tap', RED, '#fef2f2'), (410, 'Saddle seal', GREEN, '#f0fdf4')):
    rect(s, px, 55, 370, 470, f, c, 2, 12)
    lab(s, px + 185, 86, title, c, 'middle', 20, 'bold')
    rect(s, px + 20, 274, 330, 70, '#e0f2fe', '#e0f2fe', 0)
    rect(s, px + 20, 344, 330, 14, '#9ca3af', GREY, 2)
    rect(s, px + 20, 260, 145, 14, '#9ca3af', GREY, 2); rect(s, px + 205, 260, 145, 14, '#9ca3af', GREY, 2)
    s.ar(px + 40, 318, px + 130, 318, '#0369a1', 3); s.ar(px + 240, 318, px + 330, 318, '#0369a1', 3)
# left: branch tap with cavity
s.ln(185, 168, 185, 260, GREY, 3); s.ln(225, 168, 225, 260, GREY, 3)
rect(s, 187, 205, 36, 69, SL, SL, 1)
circ(s, 205, 140, 28, '#ffffff', A2, 2.5); s.ln(205, 140, 218, 126, RED, 2.5)
lab(s, 240, 222, 'Cavity', SL, 'start', 17, 'bold'); lab(s, 240, 244, 'clogs', SL, 'start', 17, 'bold')
# right: saddle
poly(s, [(560, 274), (670, 274), (650, 200), (580, 200)], L, A2)
rect(s, 595, 215, 40, 56, '#fcd34d', A2, 1.5)
zz_h(s, 575, 655, 274, A2, 8, 2)
rect(s, 605, 168, 20, 32, '#e5e7eb', GREY, 2)
circ(s, 615, 140, 28, '#ffffff', A2, 2.5); s.ln(615, 140, 628, 126, RED, 2.5)
lab(s, 205, 388, 'Media trapped in the tap', RED, 'middle', 17, 'bold')
lab(s, 595, 388, 'Flush diaphragm, no dead zone', GREEN, 'middle', 17, 'bold')
for i, (lt, rt) in enumerate((('Cavities trap media', 'No cavities or dead zones'), ('Manual flushing needed', 'Less cleaning and upkeep'),
                               ('Clogging, inaccurate readings', 'Only saddle in alloy'))):
    y = 430 + i * 32
    dot(s, 48, y - 6, RED, 5); lab(s, 62, y, lt, '#1a2b4a', 'start')
    dot(s, 438, y - 6, GREEN, 5); lab(s, 452, y, rt, '#1a2b4a', 'start')
fig(slug, 'saddle-seal-vs-threaded-flanged-connection-infographic',
    'Saddle seal vs threaded and flanged connection, clogged tap cavity compared with flush diaphragm',
    f'{CB} comparing a threaded or flanged tap, whose cavity traps media and clogs, with a saddle seal whose flush diaphragm leaves no dead zone.',
    'Saddle Seal vs Threaded and Flanged Connections', s.svg())

main()
