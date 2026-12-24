"""Makes the pictures for the profile page. Run from the repo folder: python3 .design/build.py"""
import math, random, re, pathlib
A = pathlib.Path('assets'); random.seed(5)
SANS = '-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif'
MONO = 'ui-monospace,SFMono-Regular,Menlo,Consolas,monospace'
STILL = '@media (prefers-reduced-motion:reduce){*{animation:none!important}.first{opacity:1!important}}'
DEFS = '''<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0a0e1a"/><stop offset="1" stop-color="#111a33"/></linearGradient>
<linearGradient id="ac" x1="0" x2="1"><stop offset="0" stop-color="#22d3ee"/><stop offset=".5" stop-color="#818cf8"/><stop offset="1" stop-color="#c084fc"/></linearGradient>
<linearGradient id="bd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#22d3ee" stop-opacity=".55"/><stop offset=".5" stop-color="#334155" stop-opacity=".5"/><stop offset="1" stop-color="#c084fc" stop-opacity=".55"/></linearGradient>
<radialGradient id="g1"><stop offset="0" stop-color="#6366f1" stop-opacity=".42"/><stop offset="1" stop-color="#6366f1" stop-opacity="0"/></radialGradient>
<radialGradient id="g2"><stop offset="0" stop-color="#06b6d4" stop-opacity=".28"/><stop offset="1" stop-color="#06b6d4" stop-opacity="0"/></radialGradient>
<pattern id="dots" width="28" height="28" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.3" fill="#94a3b8" fill-opacity=".16"/></pattern>'''
def svg(name, w, h, title, body, css='', r=24):
    (A/name).write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t"><title id="t">{title}</title>
<defs>{DEFS}<clipPath id="cl"><rect width="{w}" height="{h}" rx="{r}"/></clipPath></defs>
<style>text{{font-family:{SANS}}}.m{{font-family:{MONO}}}{css}{STILL}</style>
<g clip-path="url(#cl)"><rect width="{w}" height="{h}" fill="url(#bg)"/>{body}</g>
<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="{r-1}" fill="none" stroke="url(#bd)" stroke-width="3"/></svg>''')

# ---------- banner ----------
layers = [3, 5, 5, 3]; pts = [[(760+i*122, 200+(j-(n-1)/2)*62) for j in range(n)] for i, n in enumerate(layers)]
edges = [(a, b) for l, m in zip(pts, pts[1:]) for a in l for b in m]
net = ''.join(f'<path d="M{a[0]} {a[1]:.0f}L{b[0]} {b[1]:.0f}" stroke="#64748b" stroke-opacity=".28" stroke-width="1.5"/>' for a, b in edges)
net += ''.join(f'<path class="p" pathLength="100" d="M{a[0]} {a[1]:.0f}L{b[0]} {b[1]:.0f}" style="animation-delay:-{random.random()*5:.1f}s"/>' for a, b in random.sample(edges, 20))
cols = ['#22d3ee', '#60a5fa', '#818cf8', '#c084fc']
net += ''.join(f'<circle cx="{x}" cy="{y:.0f}" r="20" fill="{c}" class="h" style="animation-delay:-{random.random()*4:.1f}s"/><circle cx="{x}" cy="{y:.0f}" r="9" fill="#0a0e1a" stroke="{c}" stroke-width="4"/>' for l, c in zip(pts, cols) for x, y in l)
lines = ['Full stack web apps', 'React, TypeScript, Node.js', 'Cloud systems on AWS', 'Building with AI']
n = len(lines); q = 100/n
rot = ''.join(f'<text x="64" y="262" class="r{" first" if i == 0 else ""}" fill="#e2e8f0" style="animation-delay:{i*3}s">{t}</text>' for i, t in enumerate(lines))
svg('header.svg', 1200, 400, 'Piyush Dawda, Senior Software Engineer', f'''<rect width="1200" height="400" fill="url(#dots)"/>
<circle class="f" cx="960" cy="190" r="330" fill="url(#g1)"/><circle class="f f2" cx="180" cy="400" r="300" fill="url(#g2)"/>{net}
<text x="64" y="92" class="m" font-size="25" letter-spacing="1" fill="#67e8f9">Senior Software Engineer</text>
<text x="59" y="188" font-size="96" font-weight="800" letter-spacing="-3" fill="#f8fafc">Piyush Dawda</text>
<rect x="64" y="212" width="96" height="6" rx="3" fill="url(#ac)"/>{rot}
<text x="64" y="342" font-size="27" fill="#94a3b8">Pattern Technologies  ·  Pune, India</text>''',
f'''.p{{fill:none;stroke:url(#ac);stroke:#a5b4fc;stroke-width:3;stroke-linecap:round;stroke-dasharray:14 186;stroke-dashoffset:14;animation:pu 5s linear infinite}}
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
def card(name, title, sub, body): svg(name, 640, 270, title, f'<rect width="640" height="270" fill="url(#dots)"/><circle cx="600" cy="10" r="220" fill="url(#g1)"/><text x="38" y="66" font-size="36" font-weight="700" fill="#f8fafc">{title}</text><text x="38" y="104" font-size="25" fill="#94a3b8">{sub}</text>{body}', r=22)
card('card-frontend.svg', 'Front end', 'What people see and use', icons('frontend', 38, 140))
card('card-backend.svg', 'Back end and data', 'What runs behind the screen', icons('backend', 38, 140))
card('card-cloud.svg', 'Cloud and delivery', 'How it gets online, safely', icons('cloud', 38, 140))
def chip(x, w, t): return f'<rect x="{x}" y="150" width="{w}" height="70" rx="18" fill="#1e293b" stroke="url(#ac)" stroke-width="2"/><text x="{x+w/2}" y="194" text-anchor="middle" font-size="27" font-weight="600" fill="#e2e8f0">{t}</text>'
card('card-ai.svg', 'AI and Python', 'Tools I use, and what I am learning', icons('learning', 38, 140)+chip(152, 206, 'Claude Code')+chip(374, 130, 'Cursor'))

# ---------- how I work ----------
steps = ['Plan', 'Build', 'Test', 'Review', 'Ship']; X = [110+i*245 for i in range(5)]
g = ['M-13-9H13M-13 0H13M-13 9H4', 'M-9-10-19 0-9 10M9-10 19 0 9 10', 'M-13 0-4 10 14-10', 'M8 8 17 17M10-2A12 12 0 1 1-14-2 12 12 0 1 1 10-2', 'M0 14V-14M-11-3 0-14 11-3']
b = f'<rect width="1200" height="270" fill="url(#dots)"/><circle cx="600" cy="270" r="420" fill="url(#g1)"/><path d="M{X[0]} 100H{X[-1]}" stroke="#334155" stroke-width="5"/><path class="run" pathLength="100" d="M{X[0]} 100H{X[-1]}"/>'
for i, (s, x) in enumerate(zip(steps, X)):
    b += f'<g transform="translate({x} 100)"><circle class="st" r="50" fill="#818cf8" style="animation-delay:{i*1.1:.1f}s"/><circle r="39" fill="#0f172a" stroke="url(#ac)" stroke-width="4"/><path d="{g[i]}" fill="none" stroke="#e2e8f0" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/><text y="86" text-anchor="middle" font-size="34" font-weight="700" fill="#f8fafc">{s}</text></g>'
b += '<text x="600" y="240" text-anchor="middle" font-size="29" fill="#a5b4fc">AI speeds up the work. I check it and make the decisions.</text>'
svg('workflow.svg', 1200, 270, 'How I work: plan, build, test, review, ship', b, '''.run{fill:none;stroke:#67e8f9;stroke-width:6;stroke-linecap:round;stroke-dasharray:10 190;stroke-dashoffset:10;animation:rn 6s linear infinite}
.st{opacity:.12;animation:sg 6s ease-out infinite}@keyframes rn{80%,100%{stroke-dashoffset:-100}}@keyframes sg{0%{opacity:.65}22%,100%{opacity:.12}}''')
