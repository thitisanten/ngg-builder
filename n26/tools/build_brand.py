# Build n26/brand.js (prototype brand page /collection.html → builder templates) + copy assets.
# Input: brand.json captured from http://localhost:8080/collection.html at 1440 wide (see NGG-LAYOUT-BUILDER.md).
import json, re, os, shutil
W = os.path.dirname(os.path.abspath(__file__))
PROTO = '/Users/thitisan.se/NGG 2026/ngg-web-prototype/out/'
DEST = os.path.join(W, '..') + '/'
d = json.load(open(os.path.join(W, 'brand.json'), encoding='utf-8'))
assets = set()

def prep(h):
    h = re.sub(r'<!--.*?-->', '', h)
    return re.sub(r'\shref="[^"]*"', '', h)            # links are inert in the builder
def fix_static(h):
    def f(m): assets.add(m.group(2)[2:]); return m.group(1) + 'n26/' + m.group(2)[2:]
    return re.sub(r'(src=")(\./img/[^"]+)', f, h)
def slotify(h, plan, refs):
    i = [0]
    def f(m):
        tag = m.group(0); k = i[0]; i[0] += 1
        slot = plan[k] if k < len(plan) else None
        if slot is None: return tag
        cls = re.search(r'class="([^"]*)"', tag)
        src = re.search(r'src="([^"]*)"', tag).group(1); assets.add(src[2:])
        refs[slot] = {'d': 'n26/' + src[2:], 'm': 'n26/' + src[2:]}
        return f'<img data-slot="{slot}" class="{cls.group(1) if cls else ""}" alt="">'
    return re.sub(r'<img\b[^>]*>', f, h)
def texts(h, pairs, key):
    for k, val in pairs:
        if val not in h: print(f'  ! [{key}] text not found for {k!r}'); continue
        h = h.replace(val, f'@@T:{k}@@', 1)
    return h

story = d['storyClass'].replace('container ', '')
def piece(html):  # one block of the story column; story padding-top == its row gap, so spacing matches
    return f'<section class="container {story}" style="padding-bottom:0">{html}</section>'

out = {'sections': {}, 'refs': {}}
def put(key, html, plan=(), tx=(), wrap=piece):
    refs = {}
    h = slotify(prep(html), list(plan), refs)
    out['sections'][key] = fix_static(wrap(texts(h, tx, key)))
    if refs: out['refs'][key] = refs

S = d['story']
crumb = texts(prep(d['crumb']), [('name', '>Zoullink<')], 'crumb').replace('@@T:name@@', '>@@T:name@@<')
out['sections']['b26_header'] = fix_static(prep(d['header'])) + '<main class="page-top">' + crumb + '</main>'
put('b26_hero', d['hero'], [0], wrap=lambda h: h)
put('b26_intro', S[0], [], [('name', 'Zoullink'), ('body', re.search(r'<p class="body-l">([^<]*)</p>', S[0]).group(1))])
put('b26_wide', S[1], [0], [('cap', re.search(r'<figcaption[^>]*>([^<]*)<', S[1]).group(1))])
put('b26_para', S[2], [], [('body', re.search(r'>([^<]+)</p>', S[2]).group(1))])
caps = lambda h: [(f'cap{n + 1}', c) for n, c in enumerate(re.findall(r'<figcaption[^>]*>([^<]*)<', h))]
put('b26_two', S[3], [0, 1], caps(S[3]))
put('b26_three', S[4], [0, 1, 2], caps(S[4]))
split_tx = lambda h: [('head', re.search(r'<h2[^>]*>([^<]*)<', h).group(1)), ('sub', re.search(r'<p[^>]*>([^<]*)<', h).group(1))]
put('b26_split', S[5], [0], split_tx(S[5]))
put('b26_split_rev', S[6], [0], split_tx(S[6]))
# product grid: catalogue packshots stay as the live-site images (not part of the shoot)
out['sections']['b26_products'] = f'<div class="{story}" style="display:block;padding-bottom:0"></div>' + fix_static(prep(d['products']))

for a in sorted(assets):
    src = os.path.join(PROTO, a); dst = os.path.join(DEST, a)
    if not os.path.exists(src): print('  ! missing asset', a); continue
    os.makedirs(os.path.dirname(dst), exist_ok=True); shutil.copy2(src, dst)
js = '/* Generated from ~/NGG 2026/ngg-web-prototype/out/collection.html — do not edit by hand (see NGG-LAYOUT-BUILDER.md). */\nwindow.N26B = ' + json.dumps(out, ensure_ascii=False) + ';\n'
open(os.path.join(DEST, 'brand.js'), 'w', encoding='utf-8').write(js)
print('assets', len(assets), 'brand.js', len(js), 'sections', list(out['sections']))
