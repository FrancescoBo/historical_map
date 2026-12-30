#!/usr/bin/env python3
"""schede.py - inserisce in index.html le mini descrizioni di dati/schede_italia.json e la spunta verde.
  python3 strumenti/schede.py index.html nuovo.html dati/schede_italia.json BLOCCO
Verde pieno (2) = territorio rivisto; verde contornato (3) = rivisto solo il confine con l'Italia.
Senza testo_verificato E confine_verificato la scheda entra SENZA spunta. Si puo' rilanciare piu' volte."""
import sys, json, re
src, dst, sf, bl = sys.argv[1:5]; h = open(src, encoding='utf-8').read(); J = json.load(open(sf, encoding='utf-8'))
def riga(nome):
    m = re.search(r'^const ' + nome + r' = (.*);[^\n;]*$', h, re.M); return m, json.JSONDecoder().raw_decode(m.group(1))[0]
def metti(nome, v):
    global h
    m, _ = riga(nome); a = m.start(1); n = json.JSONDecoder().raw_decode(h[a:])[1]
    h = h[:a] + json.dumps(v, ensure_ascii=False, separators=(',', ':')) + h[a+n:]
_, T = riga('STORY_T'); _, Y = riga('STORY_Y'); _, L = riga('LINEAGE'); W = json.loads(re.search(r'const WIKI_AY = (\{.*?\});\n', h).group(1)) if 'const WIKI_AY = ' in h else {}
sys.path.insert(0, __file__.rsplit('/', 1)[0]); from mappa import leggi
_, D = leggi(src); nomi = {y: {D['props'][i]['NAME'] for i in set(r) if i >= 0} for y, r in zip(D['years'], D['table'])}
L.update({k: v for k, v in J['lineage'].items() if k != v}); verdi = senza = 0
for s in J['schede']:
    if s['blocco'] != int(bl): continue
    ok = s['testo_verificato'] and s['confine_verificato']
    for y in s['anni']:
        if s['nome'] not in nomi[y]: print('ATTENZIONE: nome assente dalla mappa', y, s['nome']); continue
        Yy = Y.setdefault(str(y), {})
        if s['prima']: t = [s['periodo'], s['prima'], s['cambio']]
        elif s['nome'] in Yy: t = T[Yy[s['nome']]][:3]
        else: print('ATTENZIONE: manca il testo esistente', y, s['nome']); continue
        t = t + [s['spunta']] if ok else t
        if t not in T: T.append(t)
        Yy[s['nome']] = T.index(t); W.setdefault(str(y), {})[s['nome']] = s['wiki']; verdi += ok; senza += not ok
metti('STORY_T', T); metti('STORY_Y', Y); metti('LINEAGE', L)
w = 'const WIKI_AY = ' + json.dumps(W, ensure_ascii=False, separators=(',', ':')) + ';\n'
if 'const WIKI_AY = ' in h: h = re.sub(r'const WIKI_AY = \{.*?\};\n', lambda m: w, h, count=1)
else:
    a = 'const wikiTitle = (name, y) => {\n'; assert a in h
    h = h.replace(a, w + a + '  if (WIKI_AY[y] && has(WIKI_AY[y], name)) return WIKI_AY[y][name];\n', 1)
    a = """${st[3] ? ' <span class="ver" title="Checked against sources">✓</span>' : ""}"""; assert a in h
    h = h.replace(a, '${tick(st[3])}', 1)
    h = h.replace('async function showWiki(f) {', """const tick = v => !v ? "" : v === 2 ? ' <span class="ver verde" title="Borders and text revised with the new method">✓</span>' : v === 3 ? ' <span class="ver verde parz" title="Only the border with Italy revised with the new method">✓</span>' : ' <span class="ver" title="Checked against sources">✓</span>';\nasync function showWiki(f) {""", 1)
    h = h.replace('.story{', '.ver.verde{ background:#1e8e3e; } .ver.verde.parz{ background:#fff; color:#1e8e3e; box-shadow:inset 0 0 0 1.5px #1e8e3e; } .story{', 1)
open(dst, 'w', encoding='utf-8').write(h); print('schede-anno con spunta verde', verdi, '- senza spunta', senza)
