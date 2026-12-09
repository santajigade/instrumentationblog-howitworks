import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'
NAVY = '#1a2b4a'

def dot(s, x, y, c=NAVY, r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def rect(s, x, y, w, h, fill='#ffffff', stroke=NAVY, sw=2.5, rx=0, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def circ(s, x, y, r, fill='#ffffff', stroke=NAVY, sw=2.5, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def poly(s, pts, fill, stroke=NAVY, sw=2.5):
    s.raw(f'<polygon points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def path(s, d, stroke=NAVY, sw=2.5, fill='none', dash=None, arrow=False):
    dd = f' stroke-dasharray="{dash}"' if dash else ''
    m = ' marker-end="url(#ah)"' if arrow else ''
    s.raw(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{dd}{m}/>')
def card(s, x, y, w, h, big, lines, c, fill='#ffffff', bsize=26):
    rect(s, x, y, w, h, fill, c, 2.5, 10)
    s.t(x + w / 2, y + 38, big, bsize, c, 'bold')
    for i, ln in enumerate(lines): s.t(x + w / 2, y + 68 + i * 23, ln, 17, NAVY)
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
def zz(s, x1, y1, x2, y2, c, n=6, a=9, lead=0.3):
    dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L; nx, ny = -uy, ux
    p0 = (x1 + dx * lead, y1 + dy * lead); p1 = (x2 - dx * lead, y2 - dy * lead)
    seg = L * (1 - 2 * lead) / n
    pts = [(x1, y1), p0]
    for i in range(n):
        d = seg * (i + 0.5); sg = a if i % 2 == 0 else -a
        pts.append((round(p0[0] + ux * d + nx * sg, 1), round(p0[1] + uy * d + ny * sg, 1)))
    pts += [p1, (x2, y2)]
    s.pl(pts, c, 2.5, False)
def yes(s, x, y, a='start'): s.t(x, y, 'Yes', 17, GREEN, 'bold', a)
def no(s, x, y, a='start'): s.t(x, y, 'No', 17, RED, 'bold', a)
def lab(s, x, y, t, c=NAVY, anchor='middle', size=17, w='normal'): s.t(x, y, t, size, c, w, anchor)
def coil_h(s, x, y, n, r, up=True, c=NAVY, sw=2.5):
    path(s, f'M {x} {y} ' + ' '.join(f'a {r} {r} 0 0 {1 if up else 0} {2 * r} 0' for _ in range(n)), c, sw)
def coil_v(s, x, y, n, r, right=True, c=NAVY, sw=2.5):
    path(s, f'M {x} {y} ' + ' '.join(f'a {r} {r} 0 0 {1 if right else 0} 0 {2 * r}' for _ in range(n)), c, sw)
def gnd(s, x, y, c=NAVY):
    s.ln(x - 16, y, x + 16, y, c, 2.5); s.ln(x - 10, y + 7, x + 10, y + 7, c, 2.5); s.ln(x - 4, y + 14, x + 4, y + 14, c, 2.5)
def chain(s, x, w, items, fill, stroke, h=56, size=17):
    """items: list of (y, lines); draws boxes and down arrows between consecutive ones"""
    for i, (y, ln) in enumerate(items):
        s.box(x, y, w, h, ln, fill, stroke, size=size)
        if i + 1 < len(items): s.ar(x + w / 2, y + h, x + w / 2, items[i + 1][0] - 2, stroke)

# ================= 1. Common mode choke =================
slug = 'common-mode-choke-working-principle'
A, A2, L = '#0e7490', '#164e63', '#ecfeff'

s = S(520, 'Common mode choke working principle: differential mode flux cancels, common mode flux adds in the core')
s.head('Common Mode Choke: Differential vs Common Mode Flux', A2)
def cmc_panel(ox, cm):
    lab(s, ox + 185, 84, 'Common mode noise' if cm else 'Differential mode signal', A2, 'middle', 20, 'bold')
    rect(s, ox + 10, 150, 70, 160, L, A2, 2.5, 6); lab(s, ox + 45, 236, 'Source', A2, 'middle', 17, 'bold')
    rect(s, ox + 290, 150, 70, 160, L, A2, 2.5, 6); lab(s, ox + 325, 236, 'Load', A2, 'middle', 17, 'bold')
    for y, up in ((170, False), (290, True)):
        s.ln(ox + 80, y, ox + 100, y, NAVY, 2.5)
        coil_h(s, ox + 100, y, 4, 17, up, A2)
        s.ln(ox + 236, y, ox + 290, y, NAVY, 2.5)
    rect(s, ox + 98, 214, 140, 32, '#d1d5db', GREY, 1.5, 3)
    dot(s, ox + 96, 160, A2, 4); dot(s, ox + 96, 280, A2, 4)
    s.ar(ox + 244, 158, ox + 284, 158, RED)
    if cm:
        s.ar(ox + 244, 302, ox + 284, 302, RED)
        s.ar(ox + 112, 230, ox + 160, 230, RED, 3); s.ar(ox + 176, 230, ox + 224, 230, RED, 3)
        s.pl([(ox + 325, 310), (ox + 325, 362), (ox + 45, 362), (ox + 45, 312)], GREY, 2.5, True, '7 5')
        lab(s, ox + 185, 345, 'Same direction on both wires', NAVY)
        lab(s, ox + 185, 388, 'Returns through ground', GREY)
    else:
        s.ar(ox + 284, 302, ox + 244, 302, RED)
        s.ar(ox + 112, 230, ox + 160, 230, RED, 3); s.ar(ox + 224, 230, ox + 176, 230, RED, 3)
        lab(s, ox + 185, 345, 'Out on one wire, back on other', NAVY)
    if cm:
        s.box(ox + 10, 405, 350, 80, ['Fields add in the core', 'High impedance, noise blocked'], '#fef2f2', RED, size=17)
    else:
        s.box(ox + 10, 405, 350, 80, ['Fields cancel in the core', 'Low impedance, signal passes'], '#f0fdf4', GREEN, size=17)
cmc_panel(20, False); cmc_panel(410, True)
s.ln(400, 70, 400, 490, '#cbd5e1', 2)
fig(slug, 'common-mode-choke-working-principle-flux-diagram',
    'Common mode choke working principle diagram showing flux cancelling for signal and adding for noise',
    'Diagram by Instrumentation Blog of a common mode choke: differential signal current makes opposing fields that cancel, while common mode noise makes fields that add and are blocked.',
    'Differential Mode Signal vs Common Mode Noise', s.svg())

s = S(600, 'Common mode choke selection flowchart from noise frequency to saturation check and insertion loss verification')
s.head('Common Mode Choke Selection Flowchart', A2)
X, W = 90, 400
chain(s, X, W, [(60, ['Find the dominant noise', 'frequency to suppress']),
                (130, ['Pick a choke whose self resonant', 'frequency is near that noise']),
                (200, ['Check both common mode and', 'differential mode impedance']),
                (270, ['Size current rating with margin,', 'DC bias reduces inductance'])], L, A2, 52)
s.ar(290, 322, 290, 338, A2)
s.dia(290, 390, 360, 100, ['Bmax from leakage', 'inductance below limit?'], '#fff7e6', A2, 17)
s.ar(470, 390, 528, 390, A2); no(s, 482, 380)
s.box(530, 358, 250, 64, ['Raise N or core area', 'Ae, then recheck'], '#fef2f2', RED, size=17)
s.pl([(655, 358), (655, 296), (492, 296)], RED, 2.5)
s.ar(290, 440, 290, 456, A2); yes(s, 300, 454)
chain(s, X, W, [(458, ['Place choke close to the noise', 'source or the connector']),
                (528, ['Verify with real impedance or', 'insertion loss curves'])], '#ecfccb', GREEN, 52)
lab(s, 655, 470, 'Ferrite limit about', GREY); lab(s, 655, 494, '3000 to 4000 Gauss', GREY, 'middle', 17, 'bold')
fig(slug, 'common-mode-choke-selection-flowchart',
    'Common mode choke selection flowchart with resonant frequency, impedance, current and saturation checks',
    'Diagram by Instrumentation Blog of common mode choke selection: match self resonant frequency, check both impedances, size current with margin and confirm leakage flux stays below saturation.',
    "Do's and Don'ts of Common Mode Choke Selection", s.svg())

s = S(560, 'Common mode choke vs differential mode choke vs ferrite bead comparison chart with saturation formula and insertion loss curve')
s.head('Common Mode Choke vs Ferrite Bead Comparison', A2)
table(s, 20, 58, [(190, 'Part'), (190, 'Windings'), (180, 'Blocks'), (200, 'Passes')],
      [('CM choke', 'Two, opposing', 'Common mode noise', 'Differential signal'),
       ('DM choke', 'One per line', 'Differential noise', 'Common mode current'),
       ('Ferrite bead', 'Single pass through', 'HF broadband noise', 'DC, low frequency')], A, A2, L, 48)
lab(s, 400, 272, 'CM = common mode, DM = differential mode, HF = high frequency', GREY)
rect(s, 20, 292, 370, 250, '#ffffff', A2, 2.5, 10)
lab(s, 205, 326, 'Core saturation check', A2, 'middle', 19, 'bold')
for i, t in enumerate(['Bmax = (2 × π × L × I × 10^8)', '÷ (4.44 × N × Ae)', 'L = leakage inductance, H', 'Ae = core section, cm²', 'Ferrite limit about 3000 to', '4000 Gauss (300 to 400 mT)']):
    lab(s, 205, 360 + i * 28, t, NAVY if i < 4 else RED, 'middle', 17, 'bold' if i < 2 else 'normal')
rect(s, 410, 292, 370, 250, '#ffffff', A2, 2.5, 10)
lab(s, 595, 326, 'Insertion loss vs frequency', A2, 'middle', 19, 'bold')
s.ln(440, 450, 760, 450, GREY, 2); s.ln(440, 450, 440, 345, GREY, 2)
path(s, 'M 445 440 C 520 430 560 380 600 360 C 640 380 690 425 755 440', A, 3.5)
s.ln(600, 360, 600, 450, A2, 2, '5 4'); lab(s, 590, 424, 'SRF', A2, 'end', 17, 'bold')
lab(s, 600, 474, 'Frequency', GREY)
lab(s, 595, 502, 'Below about 2 MHz: rises with impedance', NAVY)
lab(s, 595, 526, 'Above: winding capacitance rolls off', NAVY)
fig(slug, 'common-mode-choke-vs-differential-mode-choke-vs-ferrite-bead-chart',
    'Common mode choke vs ferrite bead and differential mode choke comparison chart with saturation formula',
    'Diagram by Instrumentation Blog comparing a common mode choke, a differential mode choke and a ferrite bead, with the Bmax saturation check and insertion loss peak at self resonance.',
    'Common Mode Choke vs Differential Mode Choke vs Ferrite Bead', s.svg())

# ================= 2. Motor thermistor protection =================
slug = 'motor-thermistor-protection-ptc-relay'
A, A2, L = '#c2410c', '#7c2d12', '#fff7ed'

def ptc(s, x, y, c):
    rect(s, x - 14, y - 26, 28, 52, '#ffffff', c, 2.5, 3)
    s.ln(x - 22, y + 30, x + 22, y - 30, c, 2); s.ln(x - 22, y + 30, x - 32, y + 30, c, 2)

s = S(560, 'Motor thermistor protection wiring diagram with three PTC sensors in series, thermistor relay and contactor coil interlock')
s.head('Motor Thermistor Protection Wiring Diagram', A2)
rect(s, 30, 70, 210, 360, L, A, 2, 10, '7 5')
lab(s, 135, 96, 'Motor windings', A2, 'middle', 18, 'bold')
for i, (y, ph) in enumerate(((160, 'U'), (260, 'V'), (360, 'W'))):
    ptc(s, 110, y, A2); lab(s, 150, y + 6, f'PTC {ph}', A2, 'start', 17, 'bold')
s.ln(110, 186, 110, 234, NAVY, 2.5); s.ln(110, 286, 110, 334, NAVY, 2.5)
s.pl([(110, 134), (110, 118), (300, 118), (300, 170), (330, 170)], NAVY, 2.5, False)
s.pl([(110, 386), (110, 410), (300, 410), (300, 330), (330, 330)], NAVY, 2.5, False)
lab(s, 255, 108, 'Twisted pair', GREY, 'middle', 17)
rect(s, 330, 130, 190, 240, '#ffffff', A2, 2.5, 10)
lab(s, 425, 162, 'Thermistor', A2, 'middle', 18, 'bold'); lab(s, 425, 186, 'relay', A2, 'middle', 18, 'bold')
lab(s, 350, 176, 'T1', NAVY, 'start', 17, 'bold'); lab(s, 350, 336, 'T2', NAVY, 'start', 17, 'bold')
lab(s, 425, 230, 'Trip 3300 Ω', RED); lab(s, 425, 256, 'Reset 1650 Ω', GREEN); lab(s, 425, 282, 'Short 15 Ω', GREY)
x = 650
lab(s, x, 80, 'Control supply', A2, 'middle', 17, 'bold')
s.ln(x, 90, x, 150, NAVY, 2.5)
s.ln(x, 150, x - 18, 186, NAVY, 2.5); s.ln(x, 190, x, 240, NAVY, 2.5); dot(s, x, 150, NAVY, 4); dot(s, x, 190, NAVY, 4)
lab(s, x + 18, 176, 'Relay contact', NAVY, 'start')
s.ln(520, 170, 636, 170, A, 2, '6 5')
rect(s, x - 30, 240, 60, 60, L, A2, 2.5, 4); lab(s, x, 277, 'K', A2, 'middle', 20, 'bold')
lab(s, x + 40, 266, 'Contactor', NAVY, 'start'); lab(s, x + 40, 288, 'coil', NAVY, 'start')
s.ln(x, 300, x, 360, NAVY, 2.5); lab(s, x, 382, 'Neutral', A2, 'middle', 17, 'bold')
s.ar(425, 370, 425, 418, A2); lab(s, 425, 440, 'Reset button and', NAVY); lab(s, 425, 462, 'trip signal to PLC', NAVY)
s.box(30, 482, 750, 60, ['Keep the sensor cable apart from motor power cores', 'use shielded twisted pair cable near drives'], '#ffffff', A, size=17)
fig(slug, 'motor-thermistor-protection-wiring-diagram',
    'Motor thermistor protection wiring diagram with PTC sensors in series to relay and contactor coil',
    'Diagram by Instrumentation Blog of motor thermistor protection wiring: three winding PTC sensors in series on relay terminals T1 and T2, with the relay contact in the contactor coil circuit.',
    'Wiring Motor Thermistor Protection', s.svg())

s = S(600, 'Flowchart of 6 checks for testing motor thermistor protection from cold loop resistance to trip signal')
s.head('Testing Motor Thermistor Protection: 6 Checks', A2)
X, W = 90, 380
s.box(X, 60, W, 56, ['1. Measure cold loop resistance', 'with a low voltage multimeter'], L, A2)
s.ar(280, 116, 280, 132, A2)
s.dia(280, 182, 360, 96, ['2. Below 1.5 kΩ and', 'above short level?'], '#fff7e6', A2, 17)
s.ar(460, 182, 518, 182, A2); no(s, 470, 172)
s.box(520, 146, 260, 72, ['Open sensor, broken', 'lead or short: repair'], '#fef2f2', RED, size=17)
s.ar(280, 230, 280, 248, A2); yes(s, 290, 246)
chain(s, X, W, [(250, ['3. Check insulation to earth', 'at low voltage only']),
                (320, ['4. Simulate a trip with a', 'resistor of about 4 kΩ']),
                (390, ['5. Short the loop, confirm short', 'circuit detection operates']),
                (460, ['6. Verify the reset and trip', 'signal to PLC or DCS'])], L, A2, 52)
s.ar(280, 512, 280, 530, A2)
s.box(X, 532, W, 52, ['Record the cold loop value', 'at commissioning'], '#ecfccb', GREEN)
s.box(520, 300, 260, 90, ['Never megger', 'the PTC sensor pair,', 'high voltage kills it'], '#fef2f2', RED, size=17)
fig(slug, 'motor-thermistor-protection-testing-flowchart',
    'Motor thermistor protection testing flowchart with loop resistance, simulated trip and short circuit checks',
    'Diagram by Instrumentation Blog of six field checks for a PTC thermistor relay: cold loop below 1.5 kilohm, low voltage insulation, 4 kilohm trip test, short test and reset.',
    '6 Vital Checks for Testing Motor Thermistor Protection', s.svg())

s = S(580, 'PTC thermistor resistance curve around the nominal response temperature with DIN 44082 points and relay trip and reset levels')
s.head('PTC Sensor Curve and Thermistor Relay Trip Values', A2)
x0, x1, y0, y1 = 110, 500, 400, 70
lx = lambda t: x0 + (t + 30) / 55 * (x1 - x0)
ly = lambda v: y0 - (math.log10(v) - 2) / (math.log10(20000) - 2) * (y0 - y1)
s.ln(x0, y0, x1, y0, GREY, 2); s.ln(x0, y0, x0, y1, GREY, 2)
for v, t in ((100, '100 Ω'), (1000, '1 kΩ'), (10000, '10 kΩ')):
    s.ln(x0 - 6, ly(v), x0, ly(v), GREY, 2); lab(s, x0 - 10, ly(v) + 6, t, GREY, 'end')
for t, tx in ((-20, 'TNF minus 20'), (0, 'TNF'), (20, 'TNF plus 20')):
    s.ln(lx(t), y0, lx(t), y0 + 6, GREY, 2); lab(s, lx(t), y0 + 26, tx, GREY)
for v, t, c in ((3300, 'Trip 3300', RED), (1650, 'Reset 1650', GREEN)):
    s.ln(x0, ly(v), x1, ly(v), c, 2, '7 5')
lab(s, x0 + 8, ly(3300) - 8, 'Trip 3300 Ω', RED, 'start', 17, 'bold')
lab(s, lx(14), ly(1650) + 22, 'Reset 1650 Ω', GREEN, 'middle', 17, 'bold')
curve = [(-30, 300), (-20, 330), (-10, 400), (-5, 560), (-2, 900), (0, 1500), (2, 2600), (5, 5500), (10, 11000), (15, 16000), (20, 18500)]
pts = ' '.join(f'{lx(t):.1f},{ly(v):.1f}' for t, v in curve)
s.raw(f'<polyline points="{pts}" fill="none" stroke="{A}" stroke-width="3.5"/>')
for t, v in ((-20, 750), (-5, 1650), (5, 3990), (15, 12000)):
    circ(s, lx(t), ly(v), 6, A2, A2, 2)
lab(s, 305, 452, 'About 10 K takes a triple set', NAVY); lab(s, 305, 474, 'from below 1650 Ω to above 3990 Ω', NAVY)
table(s, 530, 80, [(115, 'vs TNF'), (135, 'Triple set')],
      [('minus 20 K', '750 max'), ('minus 5 K', '1650 max'), ('plus 5 K', '3990 min'), ('plus 15 K', '12000 min')], A, A2, L, 46)
lab(s, 655, 342, 'DIN 44082 points', A2, 'middle', 17, 'bold'); lab(s, 655, 366, 'shown as dots', GREY)
for i, (big, l1) in enumerate((('2.7 to 3.7 kΩ', 'ABB trip band'), ('1.7 to 2.3 kΩ', 'ABB reset band'), ('1.5 kΩ', 'max cold loop'))):
    xx = 20 + i * 255
    rect(s, xx, 496, 240, 72, L, A, 2.5, 10)
    lab(s, xx + 120, 526, big, A2, 'middle', 20, 'bold'); lab(s, xx + 120, 552, l1, NAVY)
fig(slug, 'motor-thermistor-protection-ptc-resistance-curve-chart',
    'PTC thermistor resistance curve chart with DIN 44082 points and relay trip and reset resistance',
    'Diagram by Instrumentation Blog of a PTC triple sensor curve around TNF with DIN 44082 limits and a thermistor relay tripping near 3300 ohm and resetting near 1650 ohm.',
    'How PTC Sensors Behave Around the Trip Point', s.svg())

# ================= 3. Valve stroking time =================
slug = 'control-valve-stroking-time'
A, A2, L = '#1d4ed8', '#1e3a8a', '#eff6ff'

s = S(560, 'Pneumatic air path of an ESD valve with regulator, solenoid valve, tubing and spring return actuator, with series Cv calculation')
s.head('Valve Stroking Time: Air Path and Series Cv', A2)
bx = [(20, 120, ['Air', 'supply']), (165, 140, ['Filter', 'regulator']), (330, 140, ['Solenoid', 'Cv 1.5']),
      (495, 130, ['Tubing', 'Cv 4.0']), (650, 130, ['Spring', 'return', 'actuator'])]
for i, (x, w, t) in enumerate(bx):
    hl = i in (2,)
    s.box(x, 70, w, 96, t, '#fef2f2' if hl else L, RED if hl else A2, size=17)
    if i + 1 < len(bx): s.ar(x + w, 118, bx[i + 1][0] - 2, 118, A2)
lab(s, 400, 190, 'Bottleneck', RED, 'middle', 17, 'bold')
s.ln(715, 166, 715, 232, NAVY, 4)
poly(s, [(675, 232), (675, 272), (715, 252)], '#ffffff', A2); poly(s, [(755, 232), (755, 272), (715, 252)], '#ffffff', A2)
s.ln(620, 252, 675, 252, GREY, 5); s.ln(755, 252, 790, 252, GREY, 5)
lab(s, 715, 298, 'Valve', A2, 'middle', 17, 'bold')
s.box(400, 222, 190, 72, ['Quick exhaust', 'valve option'], '#ffffff', A, size=17)
s.raw(f'<rect x="400" y="222" width="190" height="72" rx="10" fill="none" stroke="{A}" stroke-width="2" stroke-dasharray="6 4"/>')
s.pl([(590, 240), (640, 240), (640, 168)], A, 2, False, '6 4')
s.ar(495, 294, 495, 318, A); lab(s, 505, 316, 'Vents at the port', A, 'start')
rect(s, 20, 340, 760, 200, '#ffffff', A2, 2.5, 10)
lab(s, 400, 376, 'Series Cv: 1 ÷ Cv total² = 1 ÷ Cv1² + 1 ÷ Cv2²', A2, 'middle', 20, 'bold')
lab(s, 400, 414, '1 ÷ 1.5² = 0.444 and 1 ÷ 4.0² = 0.0625', NAVY, 'middle', 18)
lab(s, 400, 446, 'Sum = 0.507, so Cv total = 1 ÷ √0.507', NAVY, 'middle', 18)
lab(s, 400, 484, 'Cv total = 1.40, close to the solenoid alone', A, 'middle', 20, 'bold')
lab(s, 400, 518, 'Bigger tubing changes Cv total very little when the solenoid is the limit', GREY)
fig(slug, 'valve-stroking-time-solenoid-tubing-air-path-diagram',
    'Valve stroking time air path diagram with regulator, solenoid Cv 1.5, tubing Cv 4.0 and actuator',
    'Diagram by Instrumentation Blog of an ESD valve air path where a Cv 1.5 solenoid and Cv 4.0 tubing in series give a total Cv of 1.40, with a quick exhaust option.',
    'Solenoid Valves, Tubing and Series Cv', s.svg())

s = S(600, 'Flowchart for measuring valve stroking time on site and acting on a slow result')
s.head('How to Measure Valve Stroking Time on Site', A2)
X, W = 70, 380
chain(s, X, W, [(60, ['1. Isolate and permit', 'bypass or take out of service']),
                (130, ['2. Connect timing', 'log command and limit switch']),
                (200, ['3. Trip the valve', 'remove solenoid power']),
                (270, ['4. Read the times', 'dead time, travel and total']),
                (340, ['5. Repeat and record', 'opening and closing separately'])], L, A2, 52)
s.ar(260, 392, 260, 410, A2)
s.dia(260, 460, 340, 96, ['Time within the', 'allowed limit?'], '#fff7e6', A2, 17)
s.ar(430, 460, 488, 460, A2); no(s, 440, 450)
s.box(490, 410, 290, 100, ['Raise a failure, fix:', 'quick exhaust, booster,', 'bigger solenoid Cv'], '#fef2f2', RED, size=17)
s.ar(260, 508, 260, 526, A2); yes(s, 270, 524)
s.box(X, 528, W, 56, ['Record and trend against', 'the last three tests'], '#ecfccb', GREEN)
s.box(490, 130, 290, 150, ['Stopwatch only for a', 'quick check; use logged', 'timestamps or SOE for', 'safety valves'], '#ffffff', A, size=17)
fig(slug, 'valve-stroking-time-measurement-flowchart',
    'Valve stroking time measurement flowchart for ESD and control valves with pass or fail decision',
    'Diagram by Instrumentation Blog of a site stroke test: permit, log command and limit switch, trip the valve, read dead and travel time, then compare with the allowed limit.',
    'How to Measure Valve Stroking Time on Site', s.svg())

s = S(580, 'Valve stroking time calculation card: free air from actuator volume and stroke time with and without a quick exhaust valve')
s.head('Valve Stroking Time Formula and Worked Example', A2)
rect(s, 20, 58, 370, 210, L, A2, 2.5, 10)
lab(s, 205, 92, 'Formulas', A2, 'middle', 19, 'bold')
for i, t in enumerate(['Vfree = V × ΔP ÷ 1.013', 't = Vfree × 60 ÷ Q', 'V in litres, ΔP in bar', 'Q in NL/min, t in s']):
    lab(s, 205, 130 + i * 32, t, NAVY, 'middle', 18 if i < 2 else 17, 'bold' if i < 2 else 'normal')
rect(s, 410, 58, 370, 210, '#ffffff', A2, 2.5, 10)
lab(s, 595, 92, 'Worked example', A2, 'middle', 19, 'bold')
for i, t in enumerate(['V = 10 L, ΔP = 5.5 bar', 'Vfree = 10 × 5.5 ÷ 1.013', '= 54.3 NL', 't = 54.3 × 60 ÷ 600 = 5.43 s']):
    lab(s, 595, 130 + i * 32, t, NAVY, 'middle', 18, 'bold' if i in (2, 3) else 'normal')
x0, x1 = 250, 730
fx = lambda v: x0 + v / 6 * (x1 - x0)
lab(s, 400, 312, 'Closing time with a 3 s limit from the safety study', A2, 'middle', 19, 'bold')
for i, (n1, n2, v, c) in enumerate((('Solenoid path', 'Q 600 NL/min', 5.43, RED), ('Quick exhaust', 'Q 3000 NL/min', 1.09, GREEN))):
    y = 340 + i * 74
    lab(s, x0 - 12, y + 22, n1, NAVY, 'end', 17, 'bold'); lab(s, x0 - 12, y + 44, n2, GREY, 'end')
    rect(s, x0, y + 8, fx(v) - x0, 40, c, c, 1, 4)
    lab(s, fx(v) + 10, y + 35, f'{v:.2f} s', c, 'start', 18, 'bold')
s.ln(x0, 500, x1, 500, A2, 2)
for v in range(7):
    s.ln(fx(v), 500, fx(v), 508, A2, 2); lab(s, fx(v), 528, f'{v} s', A2)
s.ln(fx(3), 330, fx(3), 500, RED, 2.5, '7 5'); lab(s, fx(3) + 8, 335, 'Limit 3 s', RED, 'start', 17, 'bold')
lab(s, 400, 562, 'Quick exhaust: 54.3 × 60 ÷ 3000 = 1.09 s, meets the limit', GREEN, 'middle', 17, 'bold')
fig(slug, 'valve-stroking-time-calculation-infographic',
    'Valve stroking time calculation from actuator air volume, 5.43 s vs 1.09 s with quick exhaust',
    'Diagram by Instrumentation Blog of the stroke time estimate: a 10 litre actuator needs 54.3 NL of free air, giving 5.43 s at 600 NL/min and 1.09 s with a quick exhaust.',
    'Estimating Stroke Time From Air Volume', s.svg())

# ================= 4. Optocoupler =================
slug = 'optocoupler-working-principle'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'

s = S(560, 'Optocoupler internal structure with input LED, transparent isolation barrier and output phototransistor')
s.head('Optocoupler Working Principle: Inside the Package', A2)
lab(s, 390, 76, 'Transparent isolation barrier', A, 'middle', 17, 'bold')
rect(s, 200, 90, 400, 310, '#f8fafc', A2, 3, 12)
rect(s, 365, 92, 50, 306, '#e0e7ff', '#e0e7ff', 0, 0)
for y in (150, 330):
    rect(s, 180, y - 10, 20, 20, '#9ca3af', NAVY, 1.5); rect(s, 600, y - 10, 20, 20, '#9ca3af', NAVY, 1.5)
lab(s, 172, 156, 'Anode', NAVY, 'end', 17, 'bold'); lab(s, 172, 336, 'Cathode', NAVY, 'end', 17, 'bold')
lab(s, 628, 156, 'Collector', NAVY, 'start', 17, 'bold'); lab(s, 628, 336, 'Emitter', NAVY, 'start', 17, 'bold')
s.pl([(200, 150), (280, 150), (280, 212)], NAVY, 2.5, False)
poly(s, [(258, 212), (302, 212), (280, 246)], '#fde68a', NAVY)
s.ln(258, 246, 302, 246, NAVY, 2.5)
s.pl([(280, 246), (280, 330), (200, 330)], NAVY, 2.5, False)
for y in (205, 235, 265):
    s.ar(310, y, 455, y, '#f59e0b', 3)
circ(s, 505, 240, 42, '#ffffff', A2)
s.ln(488, 212, 488, 268, A2, 4)
s.ln(488, 228, 522, 206, A2, 2.5); s.ar(488, 252, 520, 272, A2, 2.5)
s.pl([(522, 206), (522, 150), (600, 150)], NAVY, 2.5, False)
s.pl([(522, 274), (522, 330), (600, 330)], NAVY, 2.5, False)
lab(s, 248, 236, 'LED', A2, 'end', 17, 'bold'); lab(s, 505, 372, 'Phototransistor', A2, 'middle', 17, 'bold')
lab(s, 390, 300, 'Light', '#b45309', 'middle', 17, 'bold')
lab(s, 90, 250, 'Input side', A, 'middle', 18, 'bold'); lab(s, 710, 250, 'Output side', A, 'middle', 18, 'bold')
for i, t in enumerate((['Stage 1: LED', 'current to light'], ['Stage 2: barrier', 'light, no electrons'], ['Stage 3: detector', 'light to current'])):
    s.box(20 + i * 257, 430, 245, 74, t, L, A2, size=17)
lab(s, 400, 534, 'Near infrared light, about 850 to 950 nm, carries the signal', GREY)
fig(slug, 'optocoupler-working-principle-internal-structure-diagram',
    'Optocoupler working principle diagram with LED, isolation barrier and phototransistor inside the package',
    'Diagram by Instrumentation Blog of an optocoupler: input LED current makes near infrared light that crosses a clear isolation barrier to a phototransistor, with no electrical path.',
    'How an Optocoupler Works: The Complete Operating Principle', s.svg())

s = S(580, 'Optocoupler CTR design calculation flowchart from required output current to LED input resistor value')
s.head('Optocoupler CTR Design Calculation Flowchart', A2)
X, W = 30, 450
chain(s, X, W, [(60, ['Required output current', 'IC = 10 mA to drive a relay coil']),
                (138, ['Use the minimum CTR', 'CTR = 150 percent, not typical']),
                (216, ['Required LED current', 'IF = 10 ÷ 1.5 = 6.67 mA']),
                (294, ['Add margin', 'select IF = 8 mA']),
                (372, ['Input resistor', 'R = (5 V minus 1.2 V) ÷ 0.008 A = 475 Ω'])], L, A2, 60)
s.ar(255, 432, 255, 448, A2)
s.box(X, 450, W, 60, ['Standard value', 'use a 470 Ω resistor'], '#ecfccb', GREEN)
rect(s, 510, 60, 270, 450, '#ffffff', A, 2.5, 10)
lab(s, 645, 96, 'CTR formula', A2, 'middle', 19, 'bold')
lab(s, 645, 132, 'CTR = IC ÷ IF × 100', A, 'middle', 19, 'bold')
for i, t in enumerate(['IC = collector current', 'IF = LED forward current', '', 'CTR falls with LED age,', 'temperature and high IF', '', 'Design to minimum CTR', 'with a margin of 2 times', 'for long life']):
    if t: lab(s, 645, 176 + i * 30, t, NAVY if i < 2 else (RED if i < 5 else GREEN))
lab(s, 400, 548, 'LED forward voltage VF about 1.2 V, supply 5 V', GREY)
fig(slug, 'optocoupler-working-principle-ctr-calculation-flowchart',
    'Optocoupler CTR calculation flowchart: 10 mA output, 8 mA LED current, 470 ohm resistor',
    'Diagram by Instrumentation Blog of an optocoupler drive design: 10 mA output with 150 percent minimum CTR needs 6.67 mA, chosen as 8 mA through a 470 ohm resistor.',
    'Current Transfer Ratio (CTR): The Most Important Optocoupler Parameter', s.svg())

s = S(560, 'Optocoupler types compared by CTR and speed: Darlington, phototransistor, high speed, logic gate and photodiode output')
s.head('Optocoupler Types: CTR vs Speed Trade Off', A2)
table(s, 20, 58, [(230, 'Output type'), (150, 'CTR'), (160, 'Speed'), (220, 'Best for')],
      [('Darlington', '500 to 7000%', 'below 10 kHz', 'Low LED drive, relays'),
       ('Phototransistor', '50 to 300%', 'to 100 kHz', 'PLC inputs, 4 to 20 mA'),
       ('High speed transistor', '10 to 100%', 'to 1 Mbps', 'RS 485, CAN isolation'),
       ('Logic gate, 6N137', 'digital', 'to 10 Mbps', 'SPI, UART, encoders'),
       ('Photodiode plus amp', '0.1 to 1%', '10 MHz plus', 'Precision analog')], A, A2, L, 46)
s.ln(60, 420, 740, 420, A2, 4)
s.raw(f'<line x1="400" y1="420" x2="60" y2="420" stroke="{A2}" stroke-width="4" marker-end="url(#ah)"/>')
s.ar(400, 420, 740, 420, A2, 4)
names = ['Darlington', 'Phototransistor', 'High speed', 'Logic gate', 'Photodiode']
for i, n in enumerate(names):
    x = 100 + i * 150
    circ(s, x, 420, 9, A, '#ffffff', 2.5)
    lab(s, x, 404 if i % 2 == 0 else 454, n, A2, 'middle', 17, 'bold')
lab(s, 160, 502, 'More gain, slower', RED, 'middle', 18, 'bold')
lab(s, 640, 502, 'Faster, less gain', GREEN, 'middle', 18, 'bold')
lab(s, 400, 540, 'Higher gain parts have larger junction capacitance, so they switch slower', GREY)
fig(slug, 'optocoupler-working-principle-types-ctr-speed-chart',
    'Optocoupler types comparison chart of CTR, bandwidth and typical use for each output type',
    'Diagram by Instrumentation Blog comparing optocoupler output types: Darlington gives the highest CTR but below 10 kHz, while photodiode types reach 10 MHz with 0.1 to 1 percent CTR.',
    'The Speed vs CTR Trade-Off in Optocoupler Design', s.svg())

# ================= 5. SEPIC converter =================
slug = 'sepic-converter-working-design'
A, A2, L = '#15803d', '#14532d', '#f0fdf4'

s = S(520, 'SEPIC converter circuit diagram with input inductor L1, MOSFET switch, coupling capacitor Cp, inductor L2, diode and output capacitor')
s.head('SEPIC Converter Circuit Diagram', A2)
Y, G = 150, 390
circ(s, 70, 270, 30, L, A2); lab(s, 70, 266, '+', A2, 'middle', 20, 'bold'); lab(s, 70, 290, 'Vin', A2, 'middle', 17, 'bold')
s.ln(70, Y, 70, 240, NAVY, 2.5); s.ln(70, 300, 70, G, NAVY, 2.5)
s.ln(70, Y, 110, Y, NAVY, 2.5); coil_h(s, 110, Y, 4, 15, True, A2); s.ln(230, Y, 270, Y, NAVY, 2.5)
lab(s, 170, Y - 40, 'L1', A2, 'middle', 18, 'bold')
dot(s, 270, Y)
s.ln(270, Y, 270, 240, NAVY, 2.5); rect(s, 245, 240, 50, 70, '#ffffff', A2, 2.5, 4); lab(s, 270, 281, 'Q', A2, 'middle', 19, 'bold')
s.ln(270, 310, 270, G, NAVY, 2.5); lab(s, 230, 281, 'Switch', NAVY, 'end')
s.ln(270, Y, 322, Y, NAVY, 2.5); s.ln(322, Y - 22, 322, Y + 22, A2, 3); s.ln(336, Y - 22, 336, Y + 22, A2, 3); s.ln(336, Y, 390, Y, NAVY, 2.5)
lab(s, 329, Y - 34, 'Cp', A2, 'middle', 18, 'bold')
dot(s, 390, Y)
s.ln(390, Y, 390, 200, NAVY, 2.5); coil_v(s, 390, 200, 4, 15, True, A2); s.ln(390, 320, 390, G, NAVY, 2.5)
lab(s, 425, 266, 'L2', A2, 'start', 18, 'bold')
s.ln(390, Y, 450, Y, NAVY, 2.5)
poly(s, [(450, Y - 18), (450, Y + 18), (482, Y)], '#ffffff', A2); s.ln(484, Y - 18, 484, Y + 18, A2, 3)
s.ln(484, Y, 580, Y, NAVY, 2.5); lab(s, 467, Y - 28, 'D', A2, 'middle', 18, 'bold')
dot(s, 580, Y)
s.ln(580, Y, 580, 262, NAVY, 2.5); s.ln(556, 262, 604, 262, A2, 3); s.ln(556, 276, 604, 276, A2, 3); s.ln(580, 276, 580, G, NAVY, 2.5)
lab(s, 614, 275, 'Cout', A2, 'start', 18, 'bold')
s.ln(580, Y, 710, Y, NAVY, 2.5); zz(s, 710, Y, 710, G, A2, 8, 10, 0.2)
lab(s, 728, 275, 'Load', A2, 'start', 18, 'bold'); lab(s, 660, Y - 12, 'Vout', A2, 'middle', 18, 'bold')
s.ln(70, G, 710, G, NAVY, 2.5); gnd(s, 400, G + 2)
s.box(20, 430, 370, 76, ['Cp charges to Vin and blocks', 'DC, so output disconnects'], L, A2, size=17)
s.box(410, 430, 370, 76, ['Output above, below or equal', 'to Vin, same polarity'], L, A2, size=17)
fig(slug, 'sepic-converter-circuit-diagram',
    'SEPIC converter circuit diagram with L1, switch Q, coupling capacitor Cp, L2, diode and Cout',
    'Diagram by Instrumentation Blog of a SEPIC converter: input inductor L1, low side switch, series coupling capacitor Cp, second inductor L2 to ground, output diode and capacitor.',
    'What Is a SEPIC Converter?', s.svg())

s = S(580, 'SEPIC converter design flowchart in five steps using the 9 V to 12 V worked example')
s.head('SEPIC Converter Design Steps Flowchart', A2)
X, W = 40, 460
chain(s, X, W, [(60, ['1. Fix the operating range', 'Vin 9 V, Vout 12 V, Iout 1 A, 500 kHz']),
                (134, ['2. Calculate the duty cycle', 'D = 12.5 ÷ 21.5 = 58.1 percent'])], L, A2, 58)
s.ar(270, 192, 270, 208, A2)
s.dia(270, 258, 400, 96, ['D at minimum Vin within', 'controller maximum duty?'], '#fff7e6', A2, 17)
s.ar(470, 258, 548, 258, A2); no(s, 482, 248)
s.box(550, 222, 230, 72, ['Choose another', 'controller IC'], '#fef2f2', RED, size=17)
s.ar(270, 306, 270, 322, A2); yes(s, 280, 320)
chain(s, X, W, [(324, ['3. Size the inductors', 'ripple 40 percent, L = 18.84 µH']),
                (398, ['4. Choose Cp and Cout', 'low ESR ceramic, Cp above Vin max']),
                (472, ['5. Select MOSFET and diode', 'rated above 21.5 V, peak 2.67 A'])], L, A2, 58)
s.box(550, 340, 230, 190, ['Coupled inductor', 'halves L:', '9.42 µH', 'per winding'], '#ffffff', A, size=17)
fig(slug, 'sepic-converter-design-steps-flowchart',
    'SEPIC converter design flowchart: range, duty cycle, inductors, capacitors, MOSFET and diode',
    'Diagram by Instrumentation Blog of SEPIC design steps for 9 V in and 12 V out: 58.1 percent duty, 18.84 microhenry inductors, low ESR Cp and parts rated above 21.5 V.',
    '5 Practical SEPIC Converter Design Steps', s.svg())

s = S(560, 'SEPIC converter formula card with duty cycle, input current, ripple, inductance and stress values for a 9 V to 12 V design')
s.head('SEPIC Converter Formulas: 9 V to 12 V Example', A2)
lab(s, 400, 72, 'Vin 9 V, Vout 12 V, Vf 0.5 V, Iout 1 A, fsw 500 kHz', GREY, 'middle', 18)
table(s, 20, 90, [(520, 'Formula'), (240, 'Result')],
      [('D = (Vout + Vf) ÷ (Vin + Vout + Vf)', '58.1 percent'),
       ('Iin = Iout × (Vout + Vf) ÷ Vin', '1.39 A'),
       ('Ripple ΔIL = 40 percent of Iin', '0.56 A'),
       ('L = Vin × D ÷ (ΔIL × fsw)', '18.84 µH each'),
       ('Coupled inductor: half of L', '9.42 µH'),
       ('Switch and diode: Vin + Vout + Vf', '21.5 V'),
       ('Peak switch: Iin + Iout + ΔIL ÷ 2', '2.67 A')], A, A2, L, 52)
lab(s, 400, 538, 'D = 0.5 gives Vout = Vin when Vf is ignored', A2, 'middle', 18, 'bold')
fig(slug, 'sepic-converter-duty-cycle-formula-infographic',
    'SEPIC converter duty cycle and inductor formula card with 58.1 percent duty and 18.84 µH',
    'Diagram by Instrumentation Blog of SEPIC converter formulas for the 9 V to 12 V, 1 A example: 58.1 percent duty, 1.39 A input, 18.84 microhenry and 2.67 A peak switch current.',
    'SEPIC Converter Duty Cycle and Formulas', s.svg())

# ================= 6. Electromagnetic relay =================
slug = 'electromagnetic-relay-working-coil-suppression'
A, A2, L = '#4338ca', '#312e81', '#eef2ff'

s = S(520, 'Electromagnetic relay construction diagram with coil, iron core, armature, return spring, contacts and yoke')
s.head('Electromagnetic Relay Parts Diagram', A2)
IRON = '#9ca3af'
rect(s, 70, 150, 22, 230, IRON, NAVY, 2)
rect(s, 70, 360, 170, 22, IRON, NAVY, 2)
rect(s, 170, 200, 44, 160, IRON, NAVY, 2)
rect(s, 135, 220, 114, 120, '#fdba74', '#9a3412', 2.5, 6)
for k in range(8): s.ln(135, 228 + k * 15, 249, 236 + k * 15, '#9a3412', 1.5)
rect(s, 92, 150, 320, 16, IRON, NAVY, 2)
circ(s, 92, 158, 7, '#ffffff', NAVY, 2)
dot(s, 412, 158, '#b45309', 8)
s.ln(410, 110, 470, 110, NAVY, 3); dot(s, 418, 120, '#b45309', 6); s.ln(418, 112, 418, 120, NAVY, 2)
s.ln(410, 206, 470, 206, NAVY, 3); dot(s, 418, 196, '#b45309', 6); s.ln(418, 196, 418, 204, NAVY, 2)
lab(s, 476, 116, 'NC', A2, 'start', 17, 'bold'); lab(s, 476, 212, 'NO', A2, 'start', 17, 'bold')
path(s, 'M 92 158 C 80 120 60 110 40 110', NAVY, 2); lab(s, 36, 104, 'COM', A2, 'start', 17, 'bold')
zz(s, 330, 150, 330, 78, GREEN, 6, 9, 0.15); s.ln(310, 78, 350, 78, NAVY, 3)
s.ln(150, 340, 150, 440, NAVY, 2); s.ln(234, 340, 234, 440, NAVY, 2)
lab(s, 192, 466, 'Coil terminals', NAVY)
for n, (x, y) in enumerate([(270, 290), (150, 192), (260, 136), (370, 100), (450, 158), (50, 300)], 1):
    num(s, x, y, n, A, 14)
items = ['Coil', 'Iron core', 'Armature', 'Return spring', 'Contacts COM, NO, NC', 'Frame and yoke']
for i, t in enumerate(items):
    y = 110 + i * 46
    num(s, 540, y, i + 1, A, 14); lab(s, 564, y + 6, t, NAVY, 'start')
s.box(525, 400, 255, 90, ['Coil and contacts', 'are electrically', 'isolated'], L, A2, size=17)
fig(slug, 'electromagnetic-relay-parts-diagram',
    'Electromagnetic relay parts diagram with coil, iron core, armature, spring and COM NO NC contacts',
    'Diagram by Instrumentation Blog of an electromagnetic relay with its six parts: coil, iron core, pivoted armature, return spring, COM, NO and NC contacts and the yoke.',
    '6 Essential Parts', s.svg())

s = S(600, 'Electromagnetic relay operation flowchart from coil energised to pickup, contact change, release, spike suppression and dropout')
s.head('How an Electromagnetic Relay Operates', A2)
X, W = 50, 420
chain(s, X, W, [(58, ['Coil energised', 'current builds magnetic flux']),
                (126, ['Pickup at about 75 percent', 'of rated voltage']),
                (194, ['Contacts change', 'NO closes and NC opens']),
                (262, ['Coil released', 'magnetic flux collapses'])], L, A2, 52)
s.ar(260, 314, 260, 330, A2)
s.dia(260, 378, 300, 92, ['Coil suppression', 'fitted?'], '#fff7e6', A2, 17)
s.ar(410, 378, 518, 378, A2); no(s, 422, 368)
s.box(520, 330, 260, 96, ['12 V coil spike of', '1000 to 1500 V can', 'break the transistor'], '#fef2f2', RED, size=17)
s.ar(260, 424, 260, 442, A2); yes(s, 270, 440)
chain(s, X, W, [(444, ['Spike clamped', 'by diode, zener or TVS']),
                (514, ['Dropout: spring returns', 'contacts at a lower voltage'])], '#ecfccb', GREEN, 52)
s.box(520, 126, 260, 120, ['Pickup and dropout', 'differ, giving', 'hysteresis that', 'stops chatter'], '#ffffff', A, size=17)
fig(slug, 'electromagnetic-relay-operation-flowchart',
    'Electromagnetic relay operation flowchart with pickup, contact change, release and coil spike suppression',
    'Diagram by Instrumentation Blog of relay operation: coil flux builds, pickup at about 75 percent voltage, contacts change, and on release a diode or TVS clamps the coil spike.',
    'How the Electromagnetic Relay Operates', s.svg())

s = S(560, 'Relay coil driver circuit with NPN transistor, base resistor and flyback diode with worked calculation for a 12 V 400 ohm coil')
s.head('Relay Coil Driver Circuit and Calculation', A2)
lab(s, 230, 78, '+12 V', A2, 'middle', 18, 'bold')
s.ln(230, 86, 230, 120, NAVY, 2.5); s.ln(230, 120, 310, 120, NAVY, 2.5)
s.ln(230, 120, 230, 160, NAVY, 2.5)
rect(s, 205, 160, 50, 100, '#fdba74', '#9a3412', 2.5, 4)
lab(s, 195, 200, 'Coil 12 V', NAVY, 'end', 17, 'bold'); lab(s, 195, 224, '400 Ω', NAVY, 'end')
s.ln(230, 260, 230, 290, NAVY, 2.5); s.ln(230, 290, 310, 290, NAVY, 2.5)
s.ln(310, 120, 310, 186, NAVY, 2.5); poly(s, [(292, 230), (328, 230), (310, 196)], '#ffffff', RED); s.ln(292, 194, 328, 194, RED, 3)
s.ln(310, 230, 310, 290, NAVY, 2.5)
lab(s, 330, 200, 'Flyback', RED, 'start', 17, 'bold'); lab(s, 330, 222, 'diode', RED, 'start', 17, 'bold')
s.ln(230, 290, 230, 362, NAVY, 2.5)
circ(s, 215, 395, 34, '#ffffff', A2)
s.ln(200, 375, 200, 415, A2, 4)
s.ln(200, 385, 230, 365, NAVY, 2.5); s.ar(200, 405, 228, 424, NAVY, 2.5)
s.ln(230, 426, 230, 470, NAVY, 2.5); gnd(s, 230, 470)
lab(s, 258, 444, 'NPN', A2, 'start', 17, 'bold')
rect(s, 20, 375, 60, 40, L, A2, 2, 4); lab(s, 50, 401, 'MCU', A2, 'middle', 17, 'bold')
s.ln(80, 395, 95, 395, NAVY, 2.5); zz(s, 95, 395, 185, 395, NAVY, 6, 9, 0.15); s.ln(185, 395, 200, 395, NAVY, 2.5)
lab(s, 140, 368, 'Rb 1.2 kΩ', A2, 'middle', 17, 'bold'); lab(s, 50, 440, '5 V logic', GREY)
rect(s, 410, 70, 370, 420, '#ffffff', A2, 2.5, 10)
lab(s, 595, 104, 'Worked example', A2, 'middle', 20, 'bold')
rows = [('Ic = V coil ÷ R coil', '12 ÷ 400 = 30 mA'), ('Coil power', '12 × 0.03 = 0.36 W'), ('Ib = Ic ÷ 10, forced gain', '= 3 mA'),
        ('Rb = (5 minus 0.7) ÷ Ib', '4.3 ÷ 0.003 = 1433 Ω'), ('Next lower standard', 'Rb = 1.2 kΩ')]
for i, (a, b) in enumerate(rows):
    y = 146 + i * 66
    lab(s, 595, y, a, NAVY, 'middle', 17); lab(s, 595, y + 26, b, A if i < 4 else GREEN, 'middle', 18, 'bold')
lab(s, 400, 530, 'A microcontroller pin alone cannot supply 30 mA safely', GREY)
fig(slug, 'electromagnetic-relay-coil-driver-circuit-infographic',
    'Electromagnetic relay coil driver circuit with NPN transistor, 1.2 kΩ base resistor and flyback diode',
    'Diagram by Instrumentation Blog of a relay driver: a 12 V, 400 ohm coil draws 30 mA, so 3 mA base current needs about 1433 ohm, built as 1.2 kilohm with a flyback diode.',
    'Driving the Coil From a Microcontroller', s.svg())

# ================= 7. Callendar Van Dusen =================
slug = 'callendar-van-dusen-equation-rtd'
A, A2, L = '#b45309', '#78350f', '#fffbeb'

s = S(480, 'Block diagram of how a temperature transmitter converts Pt100 resistance back to temperature with the Callendar Van Dusen equation')
s.head('Callendar Van Dusen: Resistance Back to Temperature', A2)
s.box(20, 66, 200, 84, ['Pt100 sensor', 'resistance R'], L, A2)
s.ar(220, 108, 278, 108, A2)
s.box(280, 66, 220, 84, ['Measurement', 'excitation and ADC'], L, A2)
s.ar(500, 108, 558, 108, A2)
s.box(560, 66, 220, 84, ['CVD inverse', 'R0, A, B, C'], '#fde68a', A2)
s.ar(620, 150, 440, 206, A2); s.ar(700, 150, 680, 206, A2)
s.box(320, 208, 230, 110, ['0 °C and above', 'direct quadratic', 'solution'], '#ffffff', A2, size=17)
s.box(570, 208, 210, 110, ['Below 0 °C', 'table, polynomial', 'or Newton steps'], '#ffffff', A2, size=17)
s.ar(435, 318, 500, 368, A2); s.ar(675, 318, 600, 368, A2)
s.box(320, 370, 460, 84, ['Temperature in °C', 'scaled to 4 to 20 mA and HART'], '#ecfccb', GREEN)
rect(s, 20, 208, 280, 246, '#ffffff', A, 2.5, 10)
lab(s, 160, 240, 'Above 0 °C', A2, 'middle', 19, 'bold')
for i, t in enumerate(['T = (minus A +', '√(A² minus 4B(1 minus', 'R/R0))) ÷ 2B', '', 'Agrees with tables to', 'a few millikelvin']):
    if t: lab(s, 160, 278 + i * 30, t, NAVY if i < 3 else GREY, 'middle', 17, 'bold' if i < 3 else 'normal')
fig(slug, 'callendar-van-dusen-resistance-to-temperature-diagram',
    'Callendar Van Dusen resistance to temperature conversion block diagram inside an RTD transmitter',
    'Diagram by Instrumentation Blog of a transmitter solving the Callendar Van Dusen equation in reverse: direct quadratic above 0 °C and a table or Newton steps below 0 °C.',
    'Converting Resistance Back to Temperature', s.svg())

s = S(560, 'Sensor transmitter matching flowchart in 5 steps using Callendar Van Dusen coefficients with accuracy improvement')
s.head('Callendar Van Dusen Sensor Matching Steps', A2)
X, W = 30, 440
chain(s, X, W, [(60, ['1. Calibrate the sensor', 'three or more points, bath or dry block']),
                (144, ['2. Fit the coefficients', 'calculate R0, A, B and C']),
                (228, ['3. Load the transmitter', 'HART, handheld or config tool']),
                (312, ['4. Verify the loop', 'simulate or immerse at one point']),
                (396, ['5. Record and tag', 'link sensor serial to transmitter tag'])], L, A2, 62)
rect(s, 500, 60, 280, 398, '#ffffff', A, 2.5, 10)
lab(s, 640, 94, 'Accuracy at 150 °C', A2, 'middle', 19, 'bold')
lab(s, 640, 130, 'Class AA sensor plus', NAVY); lab(s, 640, 154, 'high accuracy transmitter', NAVY)
lab(s, 640, 200, '±0.4 °C', RED, 'middle', 30, 'bold')
s.ar(640, 220, 640, 290, A2, 3)
lab(s, 650, 262, 'Matched', A2, 'start', 17, 'bold')
lab(s, 640, 336, '±0.18 °C', GREEN, 'middle', 30, 'bold')
lab(s, 640, 376, 'Constant tolerance', NAVY); lab(s, 640, 400, 'over calibrated range', NAVY)
s.box(30, 484, 750, 60, ['At least three calibration points are needed', 'to derive A, B and C'], L, A, size=17)
fig(slug, 'callendar-van-dusen-sensor-matching-flowchart',
    'Callendar Van Dusen sensor transmitter matching flowchart cutting error from 0.4 to 0.18 °C',
    'Diagram by Instrumentation Blog of sensor transmitter matching: calibrate at three or more points, fit A, B and C, load the transmitter and verify, cutting error to about 0.18 °C.',
    '5 Smart Steps for Sensor Transmitter Matching', s.svg())

s = S(600, 'Callendar Van Dusen equation card with IEC 60751 coefficients and Pt100 worked examples at 150 °C and minus 100 °C')
s.head('Callendar Van Dusen Equation and IEC 60751 Values', A2)
rect(s, 20, 56, 760, 100, L, A2, 2.5, 10)
lab(s, 400, 92, '0 to 850 °C: R(T) = R0 × (1 + A·T + B·T²)', A2, 'middle', 20, 'bold')
lab(s, 400, 130, 'minus 200 to 0 °C: add C·(T minus 100)·T³', A2, 'middle', 20, 'bold')
for i, (n, v) in enumerate((('A, per °C', '0.0039083'), ('B, per °C²', 'minus 0.0000005775'), ('C, per °C⁴', 'minus 0.000000000004183'))):
    x = 20 + i * 257
    rect(s, x, 172, 246, 82, '#ffffff', A, 2.5, 10)
    lab(s, x + 123, 202, n, A2, 'middle', 18, 'bold'); lab(s, x + 123, 234, v, NAVY, 'middle', 17)
for j, (ttl, ls, res) in enumerate((('Pt100 at 150 °C', ['A·T = 0.586245', 'B·T² = minus 0.012994', 'C term not used', '1 + terms = 1.573251'], 'R = 157.33 Ω'),
                                     ('Pt100 at minus 100 °C', ['A·T = minus 0.39083', 'B·T² = minus 0.005775', 'C term = minus 0.000837', '1 + terms = 0.602558'], 'R = 60.26 Ω'))):
    x = 20 + j * 390
    rect(s, x, 272, 370, 236, '#ffffff', A2, 2.5, 10)
    lab(s, x + 185, 306, ttl, A2, 'middle', 19, 'bold')
    for i, t in enumerate(ls): lab(s, x + 185, 342 + i * 32, t, NAVY, 'middle', 18)
    lab(s, x + 185, 486, res, A, 'middle', 22, 'bold')
lab(s, 400, 544, 'A straight line with alpha 0.00385 gives 61.50 Ω at minus 100 °C,', GREY)
lab(s, 400, 568, 'which looks like a 3 °C fault', GREY)
fig(slug, 'callendar-van-dusen-equation-iec-60751-infographic',
    'Callendar Van Dusen equation with IEC 60751 A, B, C coefficients and Pt100 worked examples',
    'Diagram by Instrumentation Blog of the Callendar Van Dusen equation with IEC 60751 coefficients, giving a Pt100 157.33 ohm at 150 °C and 60.26 ohm at minus 100 °C.',
    'The Callendar Van Dusen Formula and IEC 60751 Coefficients', s.svg())

# ================= 8. PLC subroutine =================
slug = 'plc-subroutine-jsr-jmp-instructions'
A, A2, L = '#0369a1', '#0c4a6e', '#f0f9ff'

def contact(s, x, y, c=NAVY):
    s.ln(x, y - 14, x, y + 14, c, 2.5); s.ln(x + 14, y - 14, x + 14, y + 14, c, 2.5)
s = S(540, 'PLC subroutine call diagram: MainRoutine JSR rungs calling a subroutine with SBR and RET and returning to the next rung')
s.head('PLC Subroutine Call: JSR, SBR and RET', A2)
lab(s, 195, 82, 'MainRoutine', A2, 'middle', 20, 'bold'); lab(s, 605, 82, 'R01_Pumps', A2, 'middle', 20, 'bold')
for x0, x1 in ((40, 350), (450, 760)):
    s.ln(x0, 100, x0, 400, A2, 4); s.ln(x1, 100, x1, 400, A2, 4)
mains = [(150, 'JSR R01_Pumps', False), (250, 'JSR R02_Valves', True), (350, 'JSR R10_Alarms', False)]
for y, t, cond in mains:
    s.ln(40, y, 350, y, NAVY, 2.5)
    if cond:
        rect(s, 80, y - 18, 44, 36, '#ffffff', '#ffffff', 0); contact(s, 95, y)
        lab(s, 102, y - 22, 'Recipe', GREY)
    rect(s, 185, y - 20, 150, 40, L, A2, 2.5, 4); lab(s, 260, y + 6, t, A2, 'middle', 17, 'bold')
subs = [(150, 'SBR inputs'), (250, 'Pump logic'), (350, 'RET values')]
for y, t in subs:
    s.ln(450, y, 760, y, NAVY, 2.5)
    rect(s, 530, y - 20, 150, 40, '#fef9c3' if t != 'Pump logic' else '#ffffff', A2, 2.5, 4); lab(s, 605, y + 6, t, A2, 'middle', 17, 'bold')
s.ar(352, 140, 446, 140, RED, 3); lab(s, 400, 128, 'Call', RED, 'middle', 17, 'bold')
s.pl([(448, 362), (400, 362), (400, 262), (354, 262)], GREEN, 3); lab(s, 400, 384, 'Return', GREEN, 'middle', 17, 'bold')
s.box(40, 430, 720, 90, ['JSR rung true: whole routine runs, then the next rung', 'JSR rung false: routine skipped, its outputs keep last state'], '#ffffff', A, size=17)
fig(slug, 'plc-subroutine-jsr-sbr-ret-diagram',
    'PLC subroutine diagram with JSR in MainRoutine calling SBR and RET in another routine',
    'Diagram by Instrumentation Blog of a PLC subroutine call: a JSR rung in the MainRoutine jumps to a routine that starts with SBR, runs its rungs and returns with RET.',
    'How JSR, SBR and RET Work Together', s.svg())

s = S(600, 'Flowchart of JMP and LBL execution inside one PLC routine with frozen outputs and watchdog fault on a backward jump loop')
s.head('JMP and LBL Flowchart in a PLC Routine', A2)
CX = 200
s.box(40, 58, 320, 56, ['Scan reaches the', 'rung holding JMP'], L, A2)
s.ar(CX, 114, CX, 132, A2)
s.dia(CX, 180, 260, 92, ['JMP rung', 'true?'], '#fff7e6', A2, 17)
s.ar(330, 180, 428, 180, A2); no(s, 342, 170)
s.box(430, 144, 340, 72, ['Rungs run normally', 'top to bottom'], '#ffffff', A2)
s.ar(CX, 226, CX, 244, A2); yes(s, CX + 10, 242)
s.box(40, 246, 320, 56, ['Jump to the rung with', 'the matching LBL'], L, A2)
s.ar(CX, 302, CX, 320, A2)
s.dia(CX, 366, 260, 92, ['Backward', 'jump?'], '#fff7e6', A2, 17)
s.ar(CX, 412, CX, 430, A2); no(s, CX + 10, 428)
s.box(40, 432, 320, 64, ['Rungs between skipped,', 'their outputs freeze'], '#ffffff', A2)
s.ar(CX, 496, CX, 518, A2)
s.box(40, 520, 320, 56, ['Scan continues', 'to the end'], '#ecfccb', GREEN)
s.ar(330, 366, 448, 366, A2); yes(s, 342, 356)
s.box(450, 334, 320, 64, ['Loop repeats within', 'the same scan'], L, A2)
s.ar(610, 398, 610, 412, A2)
s.dia(610, 452, 280, 80, ['Exit condition', 'true?'], '#fff7e6', A2, 17)
s.pl([(470, 452), (420, 452), (420, 548), (362, 548)], A2, 2.5); yes(s, 428, 474)
s.ar(610, 492, 610, 516, A2); no(s, 620, 510)
s.box(450, 518, 320, 64, ['Watchdog expires,', 'controller faults'], '#fef2f2', RED)
fig(slug, 'plc-subroutine-jmp-lbl-flowchart',
    'PLC subroutine JMP and LBL flowchart showing skipped rungs, frozen outputs and watchdog fault',
    'Diagram by Instrumentation Blog of JMP and LBL in one routine: a true JMP skips rungs to the label and freezes their outputs, while a backward loop that never exits trips the watchdog.',
    'JMP and LBL Inside One Routine', s.svg())

s = S(520, 'PLC scan time chart comparing all subroutines called every scan with conditional calls, 14 ms vs 8 ms')
s.head('PLC Subroutine Scan Time Saving Example', A2)
lab(s, 400, 74, 'Scan time = Main time + (Called routines × Time per routine)', A2, 'middle', 18, 'bold')
lab(s, 400, 102, 'Main routine 2 ms, 4 subroutines at 3 ms each', GREY)
x0, x1 = 240, 720
fx = lambda v: x0 + v / 16 * (x1 - x0)
for i, (n1, n2, k, tot) in enumerate((('All 4 called', 'every scan', 4, 14), ('Only 2 called', 'when needed', 2, 8))):
    y = 140 + i * 110
    lab(s, x0 - 14, y + 28, n1, NAVY, 'end', 18, 'bold'); lab(s, x0 - 14, y + 52, n2, GREY, 'end')
    rect(s, fx(0), y + 10, fx(2) - fx(0), 54, '#94a3b8', '#ffffff', 2, 0)
    lab(s, (fx(0) + fx(2)) / 2, y + 44, 'Main', '#ffffff', 'middle', 17, 'bold')
    for j in range(k):
        rect(s, fx(2 + 3 * j), y + 10, fx(3) - fx(0), 54, A if i == 0 else GREEN, '#ffffff', 2, 0)
        lab(s, fx(2 + 3 * j + 1.5), y + 44, '3 ms', '#ffffff', 'middle', 17, 'bold')
    lab(s, fx(tot) + 10, y + 44, f'{tot} ms', A2, 'start', 20, 'bold')
s.ln(x0, 370, x1, 370, A2, 2)
for v in range(0, 17, 2):
    s.ln(fx(v), 370, fx(v), 378, A2, 2); lab(s, fx(v), 398, str(v), A2)
lab(s, 480, 424, 'Scan time, ms', GREY)
s.box(40, 444, 720, 64, ['Saving = (14 minus 8) ÷ 14 × 100 = 42.9 percent', 'never make safety or critical logic conditional'], L, A, size=17)
fig(slug, 'plc-subroutine-scan-time-saving-chart',
    'PLC subroutine scan time chart: conditional calls cut 14 ms to 8 ms',
    'Diagram by Instrumentation Blog of the scan time example: a 2 ms main routine with four 3 ms subroutines takes 14 ms, and calling only two cuts it to 8 ms.',
    'Scan Time Formula With a Worked Example', s.svg())

# ================= 9. Load flow analysis =================
slug = 'load-flow-analysis-for-industrial-plants'
A, A2, L = '#be123c', '#881337', '#fff1f2'

s = S(515, 'Plant single line diagram for load flow analysis with slack bus, PQ load bus and PV generator bus and bus type table')
s.head('Load Flow Analysis: Bus Types on a Plant Network', A2)
circ(s, 160, 82, 22, L, A2); path(s, 'M 148 82 C 154 70 160 70 160 82 C 160 94 166 94 172 82', A2, 2.5)
lab(s, 196, 88, 'Utility grid', NAVY, 'start')
s.ln(160, 104, 160, 126, NAVY, 2.5)
s.ln(60, 126, 300, 126, A2, 7); lab(s, 310, 132, 'Bus 1, slack', A, 'start', 18, 'bold')
s.ln(160, 126, 160, 146, NAVY, 2.5); circ(s, 160, 162, 16, 'none', NAVY); circ(s, 160, 186, 16, 'none', NAVY)
lab(s, 186, 180, 'Transformer', NAVY, 'start')
s.ln(160, 202, 160, 224, NAVY, 2.5)
s.ln(60, 224, 420, 224, A2, 7); lab(s, 60, 214, 'Bus 2, PQ', A, 'start', 18, 'bold')
s.ln(120, 224, 120, 254, NAVY, 2.5); circ(s, 120, 274, 20, '#ffffff', A2); lab(s, 120, 280, 'M', A2, 'middle', 18, 'bold')
s.ar(260, 224, 260, 282, NAVY); lab(s, 274, 276, 'Load', NAVY, 'start')
s.ln(420, 224, 540, 224, NAVY, 2.5); lab(s, 480, 214, 'Cable', NAVY)
s.ln(540, 224, 760, 224, A2, 7); lab(s, 760, 254, 'Bus 3, PV', A, 'end', 18, 'bold')
circ(s, 620, 160, 22, L, A2); lab(s, 620, 166, 'G', A2, 'middle', 18, 'bold')
s.ln(620, 182, 620, 224, NAVY, 2.5); lab(s, 652, 166, 'Generator', NAVY, 'start')
s.ar(570, 224, 570, 282, NAVY); lab(s, 584, 276, 'Load', NAVY, 'start')
table(s, 20, 312, [(170, 'Bus type'), (290, 'What is fixed'), (300, 'What gets solved')],
      [('Slack', 'V magnitude and angle', 'P and Q from the source'),
       ('PV', 'P output and V magnitude', 'Angle and Q output'),
       ('PQ', 'P and Q load demand', 'V magnitude and angle')], A, A2, L, 46)
fig(slug, 'load-flow-analysis-bus-types-single-line-diagram',
    'Load flow analysis single line diagram with slack bus, PQ load bus and PV generator bus',
    'Diagram by Instrumentation Blog of a plant network for load flow analysis: utility grid on the slack bus, motor and load on a PQ bus and a generator on a PV bus.',
    'Bus Types Used in the Study', s.svg())

s = S(580, 'Load flow analysis iteration flowchart from flat start voltages to convergence check')
s.head('Load Flow Analysis Iteration Flowchart', A2)
X, W = 50, 400
chain(s, X, W, [(58, ['Build the model from the', 'single line diagram data']),
                (128, ['Classify every bus:', 'slack, PV or PQ']),
                (198, ['Assume flat voltages', 'at nominal']),
                (268, ['Calculate power at each bus', 'by Newton Raphson or Gauss Seidel'])], L, A2, 52)
s.ar(250, 320, 250, 336, A2)
s.dia(250, 386, 340, 96, ['All mismatches', 'below tolerance?'], '#fff7e6', A2, 17)
s.ar(420, 386, 518, 386, A2); no(s, 432, 376)
s.box(520, 354, 250, 64, ['Update bus voltages,', 'next iteration'], '#ffffff', A2)
s.pl([(645, 354), (645, 294), (452, 294)], A2, 2.5)
s.ar(250, 434, 250, 456, A2); yes(s, 260, 452)
s.box(X, 458, W, 64, ['Converged: voltages, flows,', 'losses and tap positions'], '#ecfccb', GREEN)
s.box(520, 446, 250, 96, ['Never converges?', 'check impossible', 'loading or data errors'], '#fef2f2', RED, size=17)
s.ar(645, 418, 645, 444, RED)
fig(slug, 'load-flow-analysis-iteration-flowchart',
    'Load flow analysis iteration flowchart with flat start, power mismatch check and convergence',
    'Diagram by Instrumentation Blog of how a power flow solver iterates: start from flat voltages, compute bus power, and update voltages until every mismatch is inside tolerance.',
    '3 Solution Methods for the Power Flow Study', s.svg())

s = S(560, 'What a load flow study calculates: bus voltage and angle, power flow, losses and tap positions with the 95 to 105 percent voltage band')
s.head('What a Load Flow Study Calculates', A2)
outs = (['Bus voltage', 'and angle'], ['MW and MVAr', 'branch flow'], ['System', 'losses'], ['Transformer', 'tap position'])
for i, t in enumerate(outs):
    s.box(20 + i * 192, 60, 180, 84, t, L, A2, size=18)
lab(s, 400, 186, 'Reading a bus voltage result', A2, 'middle', 20, 'bold')
x0, x1 = 80, 720
fx = lambda v: x0 + (v - 90) / 20 * (x1 - x0)
rect(s, fx(90), 210, fx(95) - fx(90), 40, '#fecaca', '#fecaca', 0)
rect(s, fx(95), 210, fx(105) - fx(95), 40, '#bbf7d0', '#bbf7d0', 0)
rect(s, fx(105), 210, fx(110) - fx(105), 40, '#fecaca', '#fecaca', 0)
lab(s, fx(101.6), 237, 'Typical band 95 to 105%', GREEN, 'middle', 17, 'bold')
for v in range(90, 111, 5):
    s.ln(fx(v), 250, fx(v), 260, A2, 2); lab(s, fx(v), 280, f'{v}%', A2)
s.ln(fx(97), 198, fx(97), 262, A, 4)
lab(s, fx(97), 306, '0.97 per unit result: inside the band, not trouble', A, 'middle', 17, 'bold')
checks = [('1', 'Bus voltage vs the maker tolerance band'), ('2', 'Branch loading as percent of rated ampacity'),
          ('3', 'Losses across scenarios: a jump flags an overload')]
for i, (n, t) in enumerate(checks):
    y = 350 + i * 60
    num(s, 50, y + 22, n, A, 16)
    rect(s, 80, y, 700, 46, '#ffffff', A2, 2, 8); lab(s, 96, y + 29, t, NAVY, 'start')
lab(s, 400, 544, 'Check every case from light night loading to the busiest shift', GREY)
fig(slug, 'load-flow-analysis-results-infographic',
    'Load flow analysis results infographic with bus voltage band, branch loading and losses checks',
    'Diagram by Instrumentation Blog of load flow results: bus voltage and angle, power flow, losses and tap position, with a 0.97 per unit result inside the 95 to 105 percent band.',
    'What a Load Flow Study Calculates', s.svg())

# ================= 10. Head mount temperature transmitter =================
slug = 'head-mount-temperature-transmitter'
A, A2, L = '#db2777', '#831843', '#fdf2f8'

s = S(560, 'Head mount temperature transmitter wiring diagram with 3 wire Pt100 in a DIN Form B head and shielded loop pair to the DCS')
s.head('Head Mount Temperature Transmitter Wiring', A2)
lab(s, 200, 82, 'DIN Form B connection head', A2, 'middle', 17, 'bold')
circ(s, 200, 240, 140, '#f1f5f9', GREY, 3)
circ(s, 200, 240, 88, L, A2, 2.5)
lab(s, 200, 186, 'Transmitter', A2, 'middle', 17, 'bold')
for i, y in enumerate((214, 244, 274)):
    circ(s, 148, y, 9, '#ffffff', NAVY, 2); lab(s, 128, y + 6, str(i + 1), NAVY, 'end', 17, 'bold')
for y, t in ((224, '+'), (264, '')):
    circ(s, 252, y, 9, '#ffffff', NAVY, 2)
lab(s, 236, 230, '+', NAVY, 'end', 18, 'bold')
s.ln(228, 264, 236, 264, NAVY, 2.5)
for i, y in enumerate((214, 244, 274)):
    xw = 168 + i * 16
    s.pl([(157, y), (xw, y), (xw, 400)], '#92400e', 2.5, False)
rect(s, 160, 380, 80, 150, '#e5e7eb', GREY, 2.5, 4)
rect(s, 180, 470, 40, 44, '#fde68a', '#92400e', 2, 3); lab(s, 254, 498, '3 wire Pt100', '#92400e', 'start', 17, 'bold')
lab(s, 254, 410, 'Thermowell', GREY, 'start')
s.ln(261, 224, 600, 224, NAVY, 2.5); s.ln(261, 264, 600, 264, NAVY, 2.5)
rect(s, 360, 208, 230, 72, 'none', A, 2, 8, '7 5')
lab(s, 475, 198, 'Shielded twisted pair', A2, 'middle', 17, 'bold')
rect(s, 600, 150, 180, 170, '#ffffff', A2, 2.5, 10)
lab(s, 690, 184, 'Control room', A2, 'middle', 17, 'bold')
lab(s, 690, 230, 'DCS AI', NAVY, 'middle', 17); lab(s, 690, 258, '24 V loop', NAVY, 'middle', 17); lab(s, 690, 282, 'supply', NAVY, 'middle', 17)
s.pl([(590, 280), (590, 360)], A, 2, False, '7 5'); gnd(s, 590, 360)
lab(s, 600, 412, 'Shield earthed at', A2, 'middle', 17, 'bold'); lab(s, 600, 434, 'one end only', A2, 'middle', 17, 'bold')
lab(s, 475, 316, '4 to 20 mA and HART', A, 'middle', 17, 'bold')
s.box(390, 470, 390, 70, ['Sensor wires end inside the head:', 'no compensating cable to the panel'], L, A2, size=17)
fig(slug, 'head-mount-temperature-transmitter-wiring-diagram',
    'Head mount temperature transmitter wiring diagram, 3 wire Pt100 and shielded loop pair',
    'Diagram by Instrumentation Blog of a head mount temperature transmitter in a DIN Form B head, with a 3 wire Pt100 input and a shielded loop pair earthed at the control room.',
    'Wiring RTD and Thermocouple Inputs', s.svg())

s = S(590, 'Flowchart of 7 steps to install a head mount temperature transmitter from datasheet check to loop check')
s.head('7 Steps to Install a Head Mount Transmitter', A2)
left = [(66, ['1. Check the datasheet', 'sensor, range, Ex, head size']),
        (166, ['2. Inspect the insert', 'measure RTD or thermocouple']),
        (266, ['3. Mount the module', 'both spring screws tight']),
        (366, ['4. Land sensor wires', 'follow the terminal label'])]
chain(s, 40, 330, left, L, A2, 70)
right = [(366, ['5. Land the loop pair', 'polarity, shield one end']),
         (266, ['6. Configure and range', 'sensor, wires, LRV, URV']),
         (166, ['7. Loop check', 'verify mA at the DCS'])]
for i, (y, t) in enumerate(right):
    s.box(430, y, 330, 70, t, L if i != 1 else '#fef3c7', A2)
    if i + 1 < len(right): s.ar(595, y, 595, right[i + 1][0] + 72, A2)
s.ar(370, 401, 428, 401, A2)
s.box(430, 66, 330, 70, ['Record as found values', 'and save the configuration'], '#ecfccb', GREEN)
s.ar(595, 166, 595, 138, GREEN)
s.box(40, 470, 720, 96, ['Step 6 is where most faults start:', 'a 3 wire RTD set as 2 wire, or type J set as type K,', 'gives a believable but wrong value'], '#fef2f2', RED, size=17)
fig(slug, 'head-mount-temperature-transmitter-installation-flowchart',
    'Temperature transmitter installation flowchart in 7 steps from datasheet check to loop check',
    'Diagram by Instrumentation Blog of seven installation steps for a head mounted temperature transmitter, from datasheet and insert checks to configuration, ranging and loop check.',
    '7 Smart Steps to Install a Head Mount Temperature Transmitter', s.svg())

s = S(560, 'Head mount temperature transmitter 4 to 20 mA output graph for a 0 to 200 °C range with worked examples at 85 °C and 15.2 mA')
s.head('Temperature Transmitter 4 to 20 mA Output Example', A2)
x0, x1, y0, y1 = 100, 470, 460, 90
fx = lambda t: x0 + t / 200 * (x1 - x0)
fy = lambda i: y0 - (i - 4) / 16 * (y0 - y1)
s.ln(x0, y0, x1, y0, GREY, 2); s.ln(x0, y0, x0, y1, GREY, 2)
for t in range(0, 201, 50):
    s.ln(fx(t), y0, fx(t), y0 + 6, GREY, 2); lab(s, fx(t), y0 + 26, str(t), GREY)
for i in (4, 8, 12, 16, 20):
    s.ln(x0 - 6, fy(i), x0, fy(i), GREY, 2); lab(s, x0 - 10, fy(i) + 6, str(i), GREY, 'end')
lab(s, 285, y0 + 54, 'Temperature, °C (LRV 0, URV 200)', GREY)
lab(s, 40, 70, 'mA', GREY, 'start', 17, 'bold')
s.ln(fx(0), fy(4), fx(200), fy(20), A, 4)
s.pl([(fx(85), y0), (fx(85), fy(10.8)), (x0, fy(10.8))], A2, 2, False, '6 4'); circ(s, fx(85), fy(10.8), 6, A2, A2, 2)
lab(s, fx(85) - 14, fy(10.8) - 14, '85 °C, 10.80 mA', A2, 'end', 17, 'bold')
s.pl([(x0, fy(15.2)), (fx(140), fy(15.2)), (fx(140), y0)], GREEN, 2, False, '6 4'); circ(s, fx(140), fy(15.2), 6, GREEN, GREEN, 2)
lab(s, fx(140) - 10, fy(15.2) - 12, '15.2 mA, 140 °C', GREEN, 'end', 17, 'bold')
rect(s, 500, 70, 280, 470, '#ffffff', A2, 2.5, 10)
lab(s, 640, 102, 'Output formula', A2, 'middle', 19, 'bold')
ls = [('I = 4 + 16 × (T minus LRV)', NAVY, 'bold'), ('÷ (URV minus LRV)', NAVY, 'bold'), ('', 0, 0),
      ('T = 85 °C:', A2, 'bold'), ('(85 minus 0) ÷ 200 = 0.425', NAVY, 'normal'), ('I = 4 + 16 × 0.425', NAVY, 'normal'),
      ('= 10.80 mA, 42.5 percent', A, 'bold'), ('', 0, 0), ('Read back 15.2 mA:', A2, 'bold'),
      ('T = (15.2 minus 4) ÷ 16 × 200', NAVY, 'normal'), ('= 140 °C', GREEN, 'bold')]
for i, (t, c, w) in enumerate(ls):
    if t: lab(s, 640, 140 + i * 36, t, c, 'middle', 17, w)
fig(slug, 'head-mount-temperature-transmitter-4-20-ma-output-chart',
    'Temperature transmitter 4 to 20 mA output chart for a 0 to 200 °C range',
    'Diagram by Instrumentation Blog of a 0 to 200 °C transmitter range: 85 °C gives 10.80 mA at 42.5 percent of span, and a 15.2 mA reading means 140 °C.',
    'Head Mount Temperature Transmitter Output Formula', s.svg())

main()
