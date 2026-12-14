# Generates the README SVGs (light + dark). Run from repo root: python assets/gen.py
import base64, textwrap
T = {
  'light': dict(bg='#FFFFFF', ink='#0B0D12', mut='#5B6270', rule='#E6E9F0', panel='#EEF2FF', panel2='#E0E7FF', acc='#1F4FFF', teal='#1F5F6B', card='#FFFFFF'),
  'dark':  dict(bg='#0B0D12', ink='#F4F6FB', mut='#9AA3B2', rule='#222838', panel='#E9EDFB', panel2='#D9E0FA', acc='#6E8BFF', teal='#5FB3C2', card='#121622'),
}
F = "font-family:'Google Sans Flex','Google Sans','Inter','Segoe UI',-apple-system,BlinkMacSystemFont,'Helvetica Neue',Arial,sans-serif"
S = "font-family:'Instrument Serif',Georgia,'Times New Roman',serif;font-style:italic"
RM = "@media (prefers-reduced-motion:reduce){*{animation:none!important;opacity:1!important;transform:none!important}}"
UP = "@keyframes up{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:none}}"
b64 = lambda p: base64.b64encode(open(p, 'rb').read()).decode()
CH, CHS = b64('assets/character.jpg'), b64('assets/character-sm.jpg')
BLUE = '#8A9FFD'  # same blue as the profile picture

def hero(t):
    chips = ''
    for i, (x, s) in enumerate([(72,'SLMs'),(140,'LoRA fine-tuning'),(290,'LLM agents'),(404,'RAG'),(462,'Voice AI'),(550,'Next.js')]):
        chips += f'<text x="{x}" y="446" font-size="17" font-weight="{700 if i==0 else 500}" fill="{t["ink"] if i==0 else t["mut"]}">{s}</text>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1200" height="520" viewBox="0 0 1200 520">
<defs><clipPath id="p"><rect x="760" y="24" width="416" height="472" rx="28"/></clipPath>
<style>
.f{{{F}}} .s{{{S}}}
.up{{opacity:0;animation:up .9s cubic-bezier(.2,.8,.2,1) forwards}} {UP}
.ch{{animation:float 5s ease-in-out infinite}} @keyframes float{{50%{{transform:translateY(-8px)}}}}
.dot{{animation:blink 2s ease-in-out infinite}} @keyframes blink{{50%{{opacity:.3}}}}
.cur{{animation:blink 1s steps(1) infinite}}
{RM}
</style></defs>
<rect width="1200" height="520" rx="28" fill="{t['bg']}"/>
<rect x=".5" y=".5" width="1199" height="519" rx="28" fill="none" stroke="{t['rule']}"/>
<g clip-path="url(#p)"><rect x="760" y="24" width="416" height="472" fill="{BLUE}"/>
<g class="ch"><image x="728" y="20" width="480" height="480" href="data:image/jpeg;base64,{CH}"/></g>
</g>
<g class="f">
<g class="up" style="animation-delay:.05s"><circle class="dot" cx="78" cy="74" r="5" fill="{t['acc']}"/>
<text x="94" y="80" font-size="15" font-weight="700" letter-spacing="1.4" fill="{t['acc']}">AI ENGINEER  ·  PRODUCT DESIGNER  ·  INDIA</text></g>
<text class="up" style="animation-delay:.18s" x="66" y="200" font-size="112" font-weight="800" letter-spacing="-5" fill="{t['ink']}">Mriganka</text>
<text class="up" style="animation-delay:.28s" x="66" y="300" font-size="112" font-weight="800" letter-spacing="-5" fill="{t['ink']}">Dey<tspan class="cur" fill="{t['acc']}">_</tspan></text>
<g class="up" style="animation-delay:.42s"><text x="72" y="364" font-size="28" font-weight="400" letter-spacing="-.3" fill="{t['ink']}">I build AI agents and design the <tspan class="s" font-size="34" fill="{t['acc']}">products</tspan></text>
<text x="72" y="400" font-size="28" font-weight="400" letter-spacing="-.3" fill="{t['ink']}">people use them through.</text></g>
<g class="up" style="animation-delay:.58s"><line x1="72" y1="412" x2="680" y2="412" stroke="{t['rule']}" stroke-opacity="0"/>{chips}</g>
</g></svg>'''

def pillars(t):
    items = [('01', 'Models', 'Small language models, LoRA and QLoRA fine-tunes, distillation and quantization for fast, private inference.'),
             ('02', 'Agents', 'Multi agent systems, tool use, RAG and evals that hold up in production, not just a demo.'),
             ('03', 'Interfaces', 'Copilots, agent consoles and dashboards that make complex AI feel calm and obvious.'),
             ('04', 'Shipping', 'Next.js, TypeScript and Python on Azure. One loop from Paper frame to deployed product.')]
    o = f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="300" viewBox="0 0 1200 300"><style>.f{{{F}}} .s{{{S}}} .c{{opacity:0;animation:up .8s cubic-bezier(.2,.8,.2,1) forwards}} {UP} {RM}</style><g class="f">'
    o += f'<line x1="0" y1="1" x2="1200" y2="1" stroke="{t["ink"]}" stroke-width="2"/>'
    for i, (n, h, d) in enumerate(items):
        x = i * 308
        o += f'<g class="c" style="animation-delay:{.12*i}s">'
        if i: o += f'<line x1="{x-20}" y1="40" x2="{x-20}" y2="270" stroke="{t["rule"]}"/>'
        o += f'<text x="{x}" y="54" font-size="15" font-weight="700" letter-spacing="1.2" fill="{t["acc"]}">{n}</text>'
        o += f'<text x="{x}" y="120" font-size="40" font-weight="800" letter-spacing="-1.6" fill="{t["ink"]}">{h}</text>'
        for j, l in enumerate(textwrap.wrap(d, 28)):
            o += f'<text x="{x}" y="{164+j*26}" font-size="17" fill="{t["mut"]}">{l}</text>'
        o += '</g>'
    return o + '</g></svg>'

def process(t):
    steps = ['Brief', 'Research', 'Agent design', 'Interface', 'Build', 'Ship + measure']
    o = f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="120" viewBox="0 0 1200 120"><style>.f{{{F}}} .run{{stroke-dasharray:4 8;animation:d 1.2s linear infinite}} @keyframes d{{to{{stroke-dashoffset:-24}}}} .on{{opacity:.25;animation:on 6s ease-in-out infinite}} @keyframes on{{0%,100%{{opacity:.25}}6%,16%{{opacity:1}}}} {RM}</style><g class="f">'
    o += f'<line class="run" x1="40" y1="40" x2="1160" y2="40" stroke="{t["acc"]}" stroke-width="2"/>'
    for i, s in enumerate(steps):
        x = 40 + i * 224
        o += f'<circle cx="{x}" cy="40" r="14" fill="{t["bg"]}" stroke="{t["ink"]}" stroke-width="2"/><circle class="on" style="animation-delay:{i}s" cx="{x}" cy="40" r="7" fill="{t["acc"]}"/>'
        anchor = 'start' if i == 0 else ('end' if i == len(steps)-1 else 'middle')
        o += f'<text x="{x if i else x-14}" y="92" text-anchor="{anchor}" font-size="18" font-weight="600" fill="{t["ink"]}">{s}</text>'
    return o + '</g></svg>'

def footer(t):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1200" height="260" viewBox="0 0 1200 260"><defs><clipPath id="c"><rect width="1200" height="260" rx="28"/></clipPath></defs><style>.f{{{F}}} .s{{{S}}} .w{{transform-origin:170px 260px;animation:wave 3s ease-in-out infinite}} @keyframes wave{{0%,70%,100%{{transform:rotate(0)}}80%{{transform:rotate(-4deg)}}90%{{transform:rotate(3deg)}}}} {RM}</style>
<g clip-path="url(#c)"><rect width="1200" height="260" fill="{BLUE}"/>
<g class="w"><image x="28" y="8" width="284" height="284" href="data:image/jpeg;base64,{CHS}"/></g></g>
<g class="f"><text x="336" y="116" font-size="40" font-weight="800" letter-spacing="-1.8" fill="#0B0D12">Building something with AI?</text>
<text x="336" y="168" font-size="40" font-weight="400" letter-spacing="-1" fill="#0B0D12">Let&apos;s make it feel <tspan class="s" font-size="48" fill="#14248A">inevitable.</tspan></text>
<rect x="912" y="100" width="232" height="60" rx="30" fill="#0B0D12"/><text x="1028" y="137" text-anchor="middle" font-size="18" font-weight="700" fill="#fff">Say hi on LinkedIn  ↗</text></g></svg>'''

for n, fn in [('hero', hero), ('pillars', pillars), ('process', process), ('footer', footer)]:
    for m, t in T.items():
        open(f'assets/{n}-{m}.svg', 'w', encoding='utf-8').write(fn(t))
