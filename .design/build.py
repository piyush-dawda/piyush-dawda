"""Makes the profile picture: assets/profile.svg
Run from the repo folder: python3 .design/build.py
Change the words in the part called WORDS, then run it again."""
import base64, math, pathlib, random, re

# ---------- WORDS ----------
NAME = 'Piyush Dawda'
ROLE = 'Senior Software Engineer'
CHIPS = ['Pattern Technologies', 'Pune, India']
TILES = [('Full stack', 'web apps'), ('AWS', 'cloud systems'), ('AI', 'in my daily work'), ('Python', 'learning now')]
CHAT = [('q', 'What do you build?'), ('a', 'Full stack web apps for e-commerce.'),
        ('q', 'How do you use AI?'), ('a', 'To plan, build, test and review faster.'), ('a', 'I check the work and decide.'),
        ('q', 'What are you learning?'), ('a', 'Python, and building with AI.')]
STEPS = ['Plan', 'Build', 'Test', 'Review', 'Ship']
SKILLS = [('Front end', 'frontend', []), ('Back end and data', 'backend', []), ('Cloud and delivery', 'cloud', []), ('AI and Python', 'learning', ['Claude Code', 'Cursor'])]
QUOTE = "The best places are the ones you didn't plan to find"

# ---------- COLOURS ----------
USE = 'light'   # 'light' is morning blue, 'dark' is evening purple
THEMES = {
 'dark': dict(sky=['#070b1d', '#1b1f52', '#5b3a86', '#d9775f', '#f7b27a'], sun='#ffe3a3', glow='#ffb072', m=['#5a4a8c', '#3f3673', '#2a2658', '#191a40', '#0e1129'], pine='#090c20', road='#141730', dash='#ffd59a',
   tint='#0b1030', ta='.50', edge='#ffffff', ea='.20', ink='#ffffff', soft='#e6e9ff', mute='#bcc3ea', q='#8fe9ff', ac='#b9a7ff', chip='#ffffff', ca='.13', star='1', node='#141938', rail='#ffffff'),
 'light': dict(sky=['#7cc0f5', '#a9d8fb', '#d8ecfb', '#fde7cf', '#fff3df'], sun='#fff6d6', glow='#ffe0a0', m=['#b5cbe6', '#8fb0d3', '#6c98b8', '#4d8590', '#2f6b63'], pine='#1f514b', road='#5b6475', dash='#ffffff',
   tint='#ffffff', ta='.62', edge='#ffffff', ea='.85', ink='#0f1b3d', soft='#1f2c55', mute='#44517a', q='#0b6a86', ac='#5b3fd1', chip='#1e2a5a', ca='.09', star='0', node='#ffffff', rail='#1e2a5a')}
PHOTO = base64.b64encode(pathlib.Path('.design/photo.jpg').read_bytes()).decode()
W, H = 840, 1120
SANS = '-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif'
MONO = 'ui-monospace,SFMono-Regular,Menlo,Consolas,monospace'

def ridge(base, amps, c, bottom=H):
    pts = ' '.join(f'L{x} {base-sum(a*math.sin(x/w+p) for a, w, p in amps):.1f}' for x in range(0, W+9, 8))
    return f'<path fill="{c}" d="M0 {bottom} {pts} L{W} {bottom}Z"/>'
def peaks(base, height, step, c, seed):
    r = random.Random(seed); x = -60; d = f'M-60 {H} L-60 {base}'
    while x < W+60:
        a = step*r.uniform(.7, 1.3); h = height*r.uniform(.45, 1)
        d += f' L{x+a*.42:.0f} {base-h:.0f} L{x+a*.56:.0f} {base-h*.72:.0f} L{x+a*.66:.0f} {base-h*.78:.0f} L{x+a:.0f} {base-h*.12:.0f}'; x += a
    return f'<path fill="{c}" d="{d} L{W+60} {H}Z"/>'
def pines(y, c, seed, n, lo, hi):
    r = random.Random(seed); d = ''
    for _ in range(n):
        x, h = r.uniform(-10, W+10), r.uniform(lo, hi); b = y+r.uniform(-4, 10)
        for k in range(4):
            t = b-h+h*k*.21; w = h*(.10+.075*k); d += f'M{x:.0f} {t:.0f}L{x-w:.0f} {t+h*.33:.0f}H{x+w:.0f}Z'
        d += f'M{x-1.5:.0f} {b-6:.0f}h3v12h-3Z'
    return f'<path fill="{c}" d="{d}"/>'
def scene(p):
    r = random.Random(4); s = p['sky']
    out = f'<rect width="{W}" height="{H}" fill="url(#sky)"/>'
    if p['star'] == '1': out += ''.join(f'<circle cx="{r.uniform(0, W):.0f}" cy="{r.uniform(0, 330):.0f}" r="{r.choice([.8, 1.1, 1.5])}" fill="#fff" opacity="{r.uniform(.35, .95):.2f}"/>' for _ in range(90))
    out += '<circle cx="738" cy="92" r="260" fill="url(#halo)"/><circle cx="738" cy="72" r="40" fill="'+p['sun']+'"/>'
    out += peaks(352, 125, 190, p['m'][0], 3)+peaks(480, 150, 230, p['m'][1], 8)+ridge(520, [(26, 90, .4), (10, 37, 2)], p['m'][2])+ridge(690, [(34, 130, 2), (12, 45, .5)], p['m'][3])+ridge(900, [(26, 110, .2), (9, 40, 1)], p['m'][4])
    return out + pines(1000, p['pine'], 6, 46, 40, 104)
def icons(key, x, y, size):
    s = pathlib.Path(f'.design/icons/{key}.svg').read_text(); s = s[s.index('<svg'):]
    s = re.sub(r'\bid="([^"]+)"', rf'id="{key}-\1"', s); s = re.sub(r'url\(#([^)]+)\)', rf'url(#{key}-\1)', s); s = re.sub(r'href="#([^"]+)"', rf'href="#{key}-\1"', s)
    vb = re.search(r'viewBox="([^"]+)"', s)[1]; w, h = map(float, vb.split()[2:])
    return f'<svg x="{x}" y="{y}" width="{w/h*size:.0f}" height="{size}" viewBox="{vb}">' + s[s.index('>')+1:]
def text(x, y, size, fill, t, weight=400, cls='', extra=''): return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}"{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} {extra}>{t}</text>'

def build(theme, p):
    cards, b, css = [], '', ''
    def card(x, y, w, h, r=24): cards.append((x, y, w, h, r))
    # who
    card(24, 74, 792, 176, 28)
    b += f'<g transform="translate(122 162)"><circle class="ring" r="75" fill="none" stroke="url(#acc)" stroke-width="4.5" stroke-dasharray="353 118" stroke-linecap="round"/><circle r="66" fill="#fff"/><image x="-66" y="-66" width="132" height="132" preserveAspectRatio="xMidYMin slice" clip-path="url(#face)" href="data:image/jpeg;base64,{PHOTO}"/></g>'
    b += text(222, 143, 58, p['ink'], NAME, 800, extra='letter-spacing="-1.8"')+text(225, 180, 26, p['soft'], ROLE, 500)
    x = 224
    for c in CHIPS:
        w = len(c)*9.6+32; b += f'<rect x="{x}" y="198" width="{w:.0f}" height="35" rx="17.5" fill="{p["chip"]}" fill-opacity="{p["ca"]}"/>'+text(f'{x+w/2:.0f}', 222, 18, p['ink'], c, 600, extra='text-anchor="middle"'); x += w+10
    # small AI network
    net = [[(638, 162+(k-(n-1)/2)*38) for k in range(n)] if c == 0 else [(638+c*50, 162+(k-(n-1)/2)*38) for k in range(n)] for c, n in enumerate((2, 4, 3, 1))]
    links = [(u, v) for A, B in zip(net, net[1:]) for u in A for v in B]
    b += ''.join(f'<path d="M{u[0]} {u[1]:.0f}L{v[0]} {v[1]:.0f}" stroke="{p["rail"]}" stroke-opacity=".26" stroke-width="1.4"/>' for u, v in links)
    b += ''.join(f'<path class="pu" pathLength="100" d="M{u[0]} {u[1]:.0f}L{v[0]} {v[1]:.0f}" style="animation-delay:{(k*7%10)*.4:.1f}s"/>' for k, (u, v) in enumerate(links) if k % 3 == 0)
    b += ''.join(f'<circle cx="{x}" cy="{y:.0f}" r="8" fill="{p["node"]}" stroke="{("#22d3ee", "#60a5fa", "#a78bfa", "#e879a6")[c]}" stroke-width="3.5"/>' for c, col in enumerate(net) for x, y in col)
    css += f'.pu{{fill:none;stroke:{p["q"]};stroke-width:2.6;stroke-linecap:round;stroke-dasharray:14 200;stroke-dashoffset:15;animation:pl 4s linear infinite}}@keyframes pl{{45%,100%{{stroke-dashoffset:-101}}}}'
    # tiles
    for i, (big, small) in enumerate(TILES):
        x = 24+i*201; card(x, 270, 189, 104, 22); b += text(x+20, 316, 30, p['ink'], big, 800, extra='letter-spacing="-.5"')+text(x+20, 348, 19, p['mute'], small, 500)
    # chat
    card(24, 392, 536, 372); T = 18; y = 420
    b += f'<circle class="dot" cx="50" cy="425" r="6" fill="#4ade80"/>'+text(66, 432, 20, p['mute'], 'Ask me', 600); y = 438
    for i, (k, t) in enumerate(CHAT):
        y += (46 if i else 40) if k == 'q' else 34; a = 1+i*4
        css += f'@keyframes l{i}{{0%,{a}%{{opacity:0}}{a+2}%,95%{{opacity:1}}98%,100%{{opacity:0}}}}.l{i}{{animation:l{i} {T}s infinite}}'
        b += f'<g class="l{i}">'+(text(48, y, 21, p['q'], '&gt; '+t, 600, 'm') if k == 'q' else text(73, y, 23, p['ink'], t, 600))+'</g>'
    b += f'<rect class="ca" x="73" y="{y+14}" width="11" height="22" rx="2" fill="{p["ac"]}"/>'
    # steps
    card(578, 392, 238, 372); Y = [474+i*61 for i in range(5)]; b += text(604, 432, 20, p['mute'], 'How I work', 600)
    b += f'<path d="M625 {Y[0]}V{Y[-1]}" stroke="{p["rail"]}" stroke-opacity=".28" stroke-width="4"/><path class="run" pathLength="100" d="M625 {Y[0]}V{Y[-1]}"/>'
    for i, (s, yy) in enumerate(zip(STEPS, Y)):
        b += f'<g transform="translate(625 {yy})"><circle class="st" r="27" fill="{p["ac"]}" style="animation-delay:{i*1.1:.1f}s"/><circle r="19" fill="{p["node"]}" stroke="url(#acc)" stroke-width="3.5"/><path d="M-7 0-2 5.500 8-5.500" fill="none" stroke="{p["ink"]}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>'+text(40, 9, 26, p['ink'], s, 700)+'</g>'
    # skills
    for i, (t, key, extra) in enumerate(SKILLS):
        x, y = 24+(i % 2)*402, 782+(i//2)*128; card(x, y, 390, 116, 22); b += text(x+20, y+33, 21, p['ink'], t, 700)+icons(key, x+20, y+48, 52); cx = x+84
        for c in extra:
            w = len(c)*10.6+26; b += f'<rect x="{cx}" y="{y+54}" width="{w:.0f}" height="40" rx="12" fill="{p["chip"]}" fill-opacity="{p["ca"]}" stroke="url(#acc)" stroke-width="1.6"/>'+text(f'{cx+w/2:.0f}', y+81, 19, p['ink'], c, 600, extra='text-anchor="middle"'); cx += w+10
    clip = ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/>' for x, y, w, h, r in cards)
    glass = ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{p["tint"]}" fill-opacity="{p["ta"]}"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="url(#shine)"/><rect x="{x+.75}" y="{y+.75}" width="{w-1.5}" height="{h-1.5}" rx="{r-.75}" fill="none" stroke="{p["edge"]}" stroke-opacity="{p["ea"]}" stroke-width="1.5"/>' for x, y, w, h, r in cards)
    wheel = lambda x: f'<g transform="translate({x} 59)"><g class="wh"><circle r="10" fill="#10131f"/><path d="M-5 0H5M0-5V5" stroke="#cbd5e1" stroke-width="2.4"/></g></g>'
    car = '<g class="car"><g transform="translate(0 1031)"><path d="M6 58V41Q6 35 14 34L28 32 42 16Q45 13 51 13H78Q83 13 87 17L101 32 115 35Q121 37 121 44V58Z" fill="#22d3ee"/><path d="M39 32 48 21H62V32ZM67 32V21H78L88 32Z" fill="#e0f2fe"/><rect x="45" y="5" width="36" height="8" rx="2.500" fill="#92400e"/><path d="M121 44 230 34V62L121 50Z" fill="url(#beam)"/>'+wheel(32)+wheel(97)+'</g></g>'
    road = f'<rect y="1062" width="{W}" height="58" fill="{p["road"]}"/><path class="d" d="M0 1101H{W+80}" stroke="{p["dash"]}" stroke-width="3.500" stroke-dasharray="32 26"/>'
    stops = ''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in zip((0, .13, .24, .33, .42), p['sky']))
    css += '''.ca{animation:bl 1.1s infinite}@keyframes bl{0%,50%{opacity:1}51%,100%{opacity:0}}.dot{animation:pu 2s infinite}@keyframes pu{50%{opacity:.35}}
.run{fill:none;stroke:url(#acc);stroke:@q;stroke-width:5;stroke-linecap:round;stroke-dasharray:10 190;stroke-dashoffset:10;animation:rn 6s linear infinite}@keyframes rn{80%,100%{stroke-dashoffset:-100}}
.st{opacity:.12;animation:sg 6s ease-out infinite}@keyframes sg{0%{opacity:.75}22%,100%{opacity:.12}}.ring{animation:sp 14s linear infinite}.wh{animation:sp .9s linear infinite}@keyframes sp{to{transform:rotate(360deg)}}
.car{animation:go 17s linear infinite}@keyframes go{from{transform:translateX(-240px)}to{transform:translateX(880px)}}.d{animation:ds 1.3s linear infinite}@keyframes ds{to{stroke-dashoffset:-58}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}.car{transform:translateX(360px)}}'''.replace('@q', p['q'])
    beam = '.45' if theme == 'dark' else '0'
    pathlib.Path('assets/profile.svg').write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t"><title id="t">{NAME}, {ROLE}</title>
<defs><linearGradient id="sky" x2="0" y2="1">{stops}</linearGradient><radialGradient id="halo"><stop offset="0" stop-color="{p['glow']}" stop-opacity=".75"/><stop offset="1" stop-color="{p['glow']}" stop-opacity="0"/></radialGradient>
<linearGradient id="acc" x2="1" y2="1"><stop offset="0" stop-color="#22d3ee"/><stop offset=".55" stop-color="#818cf8"/><stop offset="1" stop-color="#e879a6"/></linearGradient>
<linearGradient id="shine" x2=".35" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".16"/><stop offset=".45" stop-color="#fff" stop-opacity="0"/></linearGradient><linearGradient id="beam"><stop offset="0" stop-color="#ffe9b0" stop-opacity="{beam}"/><stop offset="1" stop-color="#ffe9b0" stop-opacity="0"/></linearGradient>
<filter id="blur" x="0" y="0" width="1" height="1"><feGaussianBlur stdDeviation="16"/></filter><clipPath id="all"><rect width="{W}" height="{H}" rx="30"/></clipPath><clipPath id="face"><circle r="66"/></clipPath><clipPath id="cards">{clip}</clipPath><g id="scene">{scene(p)}</g></defs>
<style>text{{font-family:{SANS}}}.m{{font-family:{MONO}}}{css}</style>
<g clip-path="url(#all)"><use href="#scene" xlink:href="#scene"/>{road}<g clip-path="url(#cards)"><g filter="url(#blur)"><use href="#scene" xlink:href="#scene"/></g></g>{glass}{b}{car}
<text x="{W/2}" y="46" text-anchor="middle" font-size="22" font-weight="600" fill="{p['ink']}">{QUOTE}</text></g></svg>''')
build(USE, THEMES[USE])
