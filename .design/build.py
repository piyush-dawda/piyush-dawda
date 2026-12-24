"""Makes the pictures for the profile page. Run from the repo folder: python3 .design/build.py"""
import math, random, re, pathlib
A = pathlib.Path('assets'); random.seed(5)
SANS = '-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif'
MONO = 'ui-monospace,SFMono-Regular,Menlo,Consolas,monospace'
THEMES = {
 'dark':  dict(bg1='#0a0e1a', bg2='#111a33', ink='#f8fafc', soft='#e2e8f0', mute='#94a3b8', line='#64748b', node='#0a0e1a', cy='#67e8f9', vi='#a5b4fc', glow='.42', chip='#1e293b', rail='#334155', panel='#0f172a'),
 'light': dict(bg1='#ffffff', bg2='#eef2ff', ink='#0f172a', soft='#1e293b', mute='#475569', line='#94a3b8', node='#ffffff', cy='#0e7490', vi='#4338ca', glow='.20', chip='#ffffff', rail='#cbd5e1', panel='#ffffff')}
STILL = '@media (prefers-reduced-motion:reduce){*{animation:none!important}.first{opacity:1!important}}'
DEFS = '''<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="@bg1"/><stop offset="1" stop-color="@bg2"/></linearGradient>
<linearGradient id="ac" x1="0" x2="1"><stop offset="0" stop-color="#22d3ee"/><stop offset=".5" stop-color="#818cf8"/><stop offset="1" stop-color="#c084fc"/></linearGradient>
<linearGradient id="bd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#22d3ee" stop-opacity=".55"/><stop offset=".5" stop-color="#334155" stop-opacity=".5"/><stop offset="1" stop-color="#c084fc" stop-opacity=".55"/></linearGradient>
<radialGradient id="g1"><stop offset="0" stop-color="#6366f1" stop-opacity="@glow"/><stop offset="1" stop-color="#6366f1" stop-opacity="0"/></radialGradient>
<radialGradient id="g2"><stop offset="0" stop-color="#06b6d4" stop-opacity=".28"/><stop offset="1" stop-color="#06b6d4" stop-opacity="0"/></radialGradient>
<pattern id="dots" width="28" height="28" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.3" fill="#94a3b8" fill-opacity=".16"/></pattern>'''
def svg(name, w, h, title, body, css='', r=24, frame=True):
    """Writes name-dark.svg and name-light.svg. Colours written as @name come from THEMES."""
    out = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t"><title id="t">{title}</title>
<defs>{DEFS}<clipPath id="cl"><rect width="{w}" height="{h}" rx="{r}"/></clipPath></defs>
<style>text{{font-family:{SANS}}}.m{{font-family:{MONO}}}{css}{STILL}</style>
<g clip-path="url(#cl)"><rect width="{w}" height="{h}" fill="url(#bg)"/>{body}</g>'''
    if frame: out += f'<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="{r-1}" fill="none" stroke="url(#bd)" stroke-width="3"/>'
    for theme, pal in THEMES.items():
        (A/f'{name}-{theme}.svg').write_text(re.sub(r'@(bg1|bg2|ink|soft|mute|line|node|cy|vi|glow|chip|rail|panel|s1|s2|s3|h1|h2|road|dash|sun|say)\b', lambda m: {**pal, **ROAD[theme]}[m[1]], out) + '</svg>')
ROAD = {'dark': dict(s1='#0a0e1a', s2='#4c3f91', s3='#f0a27a', h1='#3b3170', h2='#1e1b44', road='#0f172a', dash='#a5b4fc', sun='#fde68a', say='#ffffff'),
        'light': dict(s1='#dbeafe', s2='#e0e7ff', s3='#fed7aa', h1='#a5b4fc', h2='#818cf8', road='#475569', dash='#f8fafc', sun='#fbbf24', say='#1e1b4b')}

# ---------- banner ----------
layers = [3, 5, 5, 3]; pts = [[(760+i*122, 200+(j-(n-1)/2)*62) for j in range(n)] for i, n in enumerate(layers)]
edges = [(a, b) for l, m in zip(pts, pts[1:]) for a in l for b in m]
net = ''.join(f'<path d="M{a[0]} {a[1]:.0f}L{b[0]} {b[1]:.0f}" stroke="@line" stroke-opacity=".28" stroke-width="1.5"/>' for a, b in edges)
net += ''.join(f'<path class="p" pathLength="100" d="M{a[0]} {a[1]:.0f}L{b[0]} {b[1]:.0f}" style="animation-delay:-{random.random()*5:.1f}s"/>' for a, b in random.sample(edges, 20))
cols = ['#22d3ee', '#60a5fa', '#818cf8', '#c084fc']
net += ''.join(f'<circle cx="{x}" cy="{y:.0f}" r="20" fill="{c}" class="h" style="animation-delay:-{random.random()*4:.1f}s"/><circle cx="{x}" cy="{y:.0f}" r="9" fill="@node" stroke="{c}" stroke-width="4"/>' for l, c in zip(pts, cols) for x, y in l)
lines = ['Full stack web apps', 'React, TypeScript, Node.js', 'Cloud systems on AWS', 'Building with AI']
n = len(lines); q = 100/n
rot = ''.join(f'<text x="64" y="262" class="r{" first" if i == 0 else ""}" fill="@soft" style="animation-delay:{i*3}s">{t}</text>' for i, t in enumerate(lines))
svg('header', 1200, 400, 'Piyush Dawda, Senior Software Engineer', f'''<rect width="1200" height="400" fill="url(#dots)"/>
<circle class="f" cx="960" cy="190" r="330" fill="url(#g1)"/><circle class="f f2" cx="180" cy="400" r="300" fill="url(#g2)"/>{net}
<text x="64" y="92" class="m" font-size="25" letter-spacing="1" fill="@cy">Senior Software Engineer</text>
<text x="59" y="188" font-size="96" font-weight="800" letter-spacing="-3" fill="@ink">Piyush Dawda</text>
<rect x="64" y="212" width="96" height="6" rx="3" fill="url(#ac)"/>{rot}
<text x="64" y="342" font-size="27" fill="@mute">Pattern Technologies  ·  Pune, India</text>''',
f'''.p{{fill:none;stroke:url(#ac);stroke:@vi;stroke-width:3;stroke-linecap:round;stroke-dasharray:14 186;stroke-dashoffset:14;animation:pu 5s linear infinite}}
.h{{opacity:.16;animation:gl 4s ease-in-out infinite}}.r{{font-size:40px;font-weight:600;opacity:0;animation:ro {n*3}s infinite}}
.f{{animation:fl 12s ease-in-out infinite alternate}}.f2{{animation-direction:alternate-reverse}}
@keyframes pu{{45%,100%{{stroke-dashoffset:-100}}}}@keyframes gl{{50%{{opacity:.42}}}}@keyframes fl{{to{{transform:translate(-50px,24px)}}}}
@keyframes ro{{0%{{opacity:0}}3%,{q-3:.0f}%{{opacity:1}}{q:.0f}%,100%{{opacity:0}}}}''')

# ---------- skill cards ----------
def icons(key, x, y, size=92):
    s = pathlib.Path(f'.design/icons/{key}.svg').read_text(); s = s[s.index('<svg'):]
    s = re.sub(r'\bid="([^"]+)"', rf'id="{key}-\1"', s); s = re.sub(r'url\(#([^)]+)\)', rf'url(#{key}-\1)', s); s = re.sub(r'href="#([^"]+)"', rf'href="#{key}-\1"', s)
    vb = re.search(r'viewBox="([^"]+)"', s)[1]; w, h = map(float, vb.split()[2:])
    return f'<svg x="{x}" y="{y}" width="{w/h*size:.0f}" height="{size}" viewBox="{vb}">' + s[s.index('>')+1:]
def card(name, title, sub, body): svg(name, 640, 270, title, f'<rect width="640" height="270" fill="url(#dots)"/><circle cx="600" cy="10" r="220" fill="url(#g1)"/><text x="38" y="66" font-size="36" font-weight="700" fill="@ink">{title}</text><text x="38" y="104" font-size="25" fill="@mute">{sub}</text>{body}', r=22)
card('card-frontend', 'Front end', 'What people see and use', icons('frontend', 38, 140))
card('card-backend', 'Back end and data', 'What runs behind the screen', icons('backend', 38, 140))
card('card-cloud', 'Cloud and delivery', 'How it gets online, safely', icons('cloud', 38, 140))
def chip(x, w, t): return f'<rect x="{x}" y="150" width="{w}" height="70" rx="18" fill="@chip" stroke="url(#ac)" stroke-width="2"/><text x="{x+w/2}" y="194" text-anchor="middle" font-size="27" font-weight="600" fill="@soft">{t}</text>'
card('card-ai', 'AI and Python', 'Tools I use, and what I am learning', icons('learning', 38, 140)+chip(152, 206, 'Claude Code')+chip(374, 130, 'Cursor'))

# ---------- centrepiece: ask me ----------
chat = [('q', 'What do you build?'), ('a', 'Full stack web apps for e-commerce.'),
        ('q', 'How do you use AI?'), ('a', 'To plan, build, test and review faster.'), ('a', 'I check the work and make the decisions.'),
        ('q', 'What are you learning?'), ('a', 'Python, and building with AI.')]
T = 18; y = 84; b = '<rect width="1200" height="524" fill="url(#dots)"/><circle cx="1010" cy="250" r="360" fill="url(#g1)"/><rect width="1200" height="62" fill="@rail" fill-opacity=".35"/>'
b += ''.join(f'<circle cx="{40+i*30}" cy="31" r="8" fill="{c}"/>' for i, c in enumerate(['#f87171', '#fbbf24', '#34d399'])) + '<text x="600" y="40" text-anchor="middle" class="m" font-size="24" fill="@mute">ask-piyush</text>'
css = ''
for i, (kind, t) in enumerate(chat):
    y += 58 if kind == 'q' and i else 48; a = 2 + i*7; css += f'@keyframes l{i}{{0%,{a}%{{opacity:0}}{a+2}%,95%{{opacity:1}}98%,100%{{opacity:0}}}}.l{i}{{animation:l{i} {T}s infinite}}'
    b += f'<g class="l{i}">' + (f'<text x="48" y="{y}" class="m" font-size="29" font-weight="700" fill="@cy">&gt;</text><text x="82" y="{y}" class="m" font-size="29" fill="@cy">{t}</text>' if kind == 'q' else f'<text x="82" y="{y}" font-size="32" font-weight="600" fill="@ink">{t}</text>') + '</g>'
b += f'<rect class="ca" x="82" y="{y+20}" width="17" height="30" rx="3" fill="@vi"/>'
steps = ['Plan', 'Build', 'Test', 'Review', 'Ship']; Y = [126+i*77 for i in range(5)]
b += f'<rect x="850" y="84" width="314" height="408" rx="22" fill="@panel" fill-opacity=".6" stroke="@rail" stroke-width="2"/><path d="M908 {Y[0]+10}V{Y[-1]+10}" stroke="@rail" stroke-width="5"/><path class="run" pathLength="100" d="M908 {Y[0]+10}V{Y[-1]+10}"/>'
for i, (s, yy) in enumerate(zip(steps, Y)):
    b += f'<g transform="translate(908 {yy+10})"><circle class="st" r="33" fill="#818cf8" style="animation-delay:{i*1.1:.1f}s"/><circle r="24" fill="@node" stroke="url(#ac)" stroke-width="4"/><path d="M-9 0-3 7 10-7" fill="none" stroke="@ink" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><text x="54" y="12" font-size="34" font-weight="700" fill="@ink">{s}</text></g>'
css += '.ca{animation:bl 1.1s steps(2,jump-none) infinite}@keyframes bl{to{opacity:0}}.run{fill:none;stroke:@cy;stroke-width:6;stroke-linecap:round;stroke-dasharray:10 190;stroke-dashoffset:10;animation:rn 6s linear infinite}.st{opacity:.14;animation:sg 6s ease-out infinite}@keyframes rn{80%,100%{stroke-dashoffset:-100}}@keyframes sg{0%{opacity:.7}22%,100%{opacity:.14}}'
svg('ask', 1200, 524, 'Questions and answers about Piyush, and the steps: plan, build, test, review, ship', b, css)

# ---------- road trip ----------
def hill(base, amps, c): return f'<path fill="{c}" d="M0 260 ' + ' '.join(f'L{x} {base-sum(a*math.sin(x/w+p) for a, w, p in amps):.1f}' for x in range(0, 1201, 12)) + ' L1200 260Z"/>'
wheel = lambda x: f'<g transform="translate({x} 213)"><g class="wh"><circle r="13" fill="#111827"/><path d="M-7 0H7M0-7V7" stroke="#d1d5db" stroke-width="3"/></g></g>'
svg('road-trip', 1200, 260, "A small car on a road trip. The best places are the ones you didn't plan to find.", '<defs><linearGradient id="k" x2="0" y2="1"><stop offset="0" stop-color="@s1"/><stop offset=".55" stop-color="@s2"/><stop offset="1" stop-color="@s3"/></linearGradient></defs><rect width="1200" height="260" fill="url(#k)"/><circle cx="980" cy="120" r="46" fill="@sun"/>'
    + hill(160, [(20, 120, .6), (9, 47, 2)], '@h1') + hill(182, [(13, 90, 2.4), (6, 38, .3)], '@h2')
    + '<text x="600" y="62" text-anchor="middle" font-size="35" font-weight="700" fill="@say">The best places are the ones</text><text x="600" y="106" text-anchor="middle" font-size="35" font-weight="700" fill="@say">you didn\'t plan to find</text><rect y="200" width="1200" height="60" fill="@road"/><path class="d" d="M0 232H1280" stroke="@dash" stroke-width="5" stroke-dasharray="44 36"/>'
    + '<g class="car"><path d="M8 212V190Q8 182 18 181L36 178 54 158Q58 154 66 154H100Q107 154 112 159L130 179 148 183Q156 185 156 194V212Z" fill="#22d3ee"/><path d="M50 178 62 164H80V178ZM87 178V164H101L114 178Z" fill="#e0f2fe"/><rect x="58" y="144" width="46" height="10" rx="3" fill="#92400e"/><circle cx="153" cy="195" r="4" fill="#fde68a"/>' + wheel(42) + wheel(124) + '</g>',
    '.car{animation:go 16s linear infinite}.wh{animation:sp 1s linear infinite}.d{animation:ds 1.2s linear infinite}@keyframes go{from{transform:translate(-180px,0)}to{transform:translate(1240px,0)}}@keyframes sp{to{transform:rotate(360deg)}}@keyframes ds{to{stroke-dashoffset:-80}}', frame=False)
