# Build n26/home.js (prototype homepage markup → builder templates) + copy assets.
import json, re, os, shutil, sys
W = os.path.dirname(os.path.abspath(__file__))   # dom.json (capture.js) + n26.css (css.cjs) live here
PROTO = '/Users/thitisan.se/NGG 2026/ngg-web-prototype/out/'
DEST = os.path.join(W, '..') + '/'
d = json.load(open(os.path.join(W, 'dom.json'), encoding='utf-8'))
assets = set()

def strip_comments(h): return re.sub(r'<!--.*?-->', '', h)
def fix_static(h):
    def f(m):
        p = m.group(2); assets.add(p[2:]); return m.group(1) + 'n26/' + p[2:]
    return re.sub(r'(src=")(\./img/[^"]+)', f, h)
def kill_links(h):  # links are inert in the builder
    return re.sub(r'\shref="[^"]*"', '', h)

def slotify(h, plan):
    """plan: list per <img> in document order → slot index or None (static). Returns html, refs{slot:{d,m}}"""
    refs = {}; i = [0]
    def f(m):
        tag = m.group(0); k = i[0]; i[0] += 1
        slot = plan[k] if k < len(plan) else None
        if slot is None: return tag
        cls = re.search(r'class="([^"]*)"', tag); sty = re.search(r'style="([^"]*)"', tag)
        src = re.search(r'src="([^"]*)"', tag).group(1); srcm = re.search(r'data-src-m="([^"]*)"', tag)
        for p in [src] + ([srcm.group(1)] if srcm else []): assets.add(p[2:])
        refs.setdefault(slot, {'d': 'n26/' + src[2:], 'm': 'n26/' + (srcm.group(1) if srcm else src)[2:]})
        return f'<img data-slot="{slot}" class="{cls.group(1) if cls else ""}"' + (f' style="{sty.group(1)}"' if sty else '') + ' alt="">'
    out = re.sub(r'<img\b[^>]*>', f, h)
    return out, refs

def texts(h, pairs, key):
    for k, val, br in pairs:
        needle = val.replace('\n', '<br>') if br else val
        if needle not in h:
            print(f'  ! [{key}] text not found for {k!r}: {needle[:40]!r}'); continue
        h = h.replace(needle, f'@@{"TB" if br else "T"}:{k}@@', 1)
    return h

def prep(h): return kill_links(strip_comments(h))

S = d['sections']; out = {'sections': {}, 'refs': {}}
def put(key, html, plan, tx=()):
    html, refs = slotify(prep(html), plan)
    html = fix_static(texts(html, tx, key))
    out['sections'][key] = html
    out['refs'][key] = {**out['refs'].get(key, {}), **refs}

# hero — one template per slide (slide n shows slot n)
out['sections']['h26_hero'] = []
for n, sl in enumerate(d['heroSlides']):
    tx = [('title', 'ทุกช่วงเวลา\nที่เป็นของคุณ', False), ('sub', 'ความงดงามที่เติมเต็มทุกช่วงเวลาสำคัญของคุณ', False), ('cta', 'ดูคอลเลกชัน', False)] if n == 3 else []
    html, refs = slotify(prep(sl['html']), [0, 1, 2, 3])
    html = fix_static(texts(html, tx, f'hero{n}'))
    out['sections']['h26_hero'].append({'html': html, 'body': ' '.join(c for c in sl['body'].split() if c.startswith('hero-'))})
    out['refs']['h26_hero'] = refs
out['header'] = fix_static(prep(d['header']))
out['footer'] = fix_static(prep(d['footer']))

# intro: background image → slot 0
intro = prep(S[1]).replace('background-image:url(./img/photography-bg-01.jpg)', 'background-image:url(@@BG:0@@)')
assets.add('img/photography-bg-01.jpg')
out['sections']['h26_intro'] = texts(intro, [('title', 'ผู้นำอุตสาหกรรมเครื่องประดับไทย\nตั้งแต่ปี พ.ศ. 2487', True), ('cta', 'เรื่องราวของเรา', False)], 'intro')
out['refs']['h26_intro'] = {0: {'d': 'n26/img/photography-bg-01.jpg', 'm': 'n26/img/photography-bg-01.jpg'}}

put('h26_perfect', S[2], [0, None, 1, None, 2, None, 3, 4],
    [('head', 'เครื่องประดับที่สมบูรณ์แบบ\nสำหรับทุกบทของชีวิต', False), ('sub', 'คัดสรรเครื่องประดับที่ออกแบบมาเพื่อเป็นส่วนหนึ่งของทุกช่วงเวลาอันมีความหมายในชีวิตคุณ', False), ('name', 'Perfect Life', False)])
put('h26_trio', S[3], [0, 1, 2])
put('h26_rolex_wom', S[4], [0])
put('h26_featured', S[5], [None, 0, None, 1, None, 2, 3, None, 4, None, 5, None, 6, 7],
    [('head', 'เครื่องประดับแนะนำ', False), ('sub', 'เครื่องประดับชิ้นโดดเด่นที่คัดสรรมาเพื่อคุณ', False)])
put('h26_seasonal', S[6], [0], [('title', 'คอลเลกชัน\nประจำฤดูกาล', True), ('sub', 'ดีไซน์ใหม่ล่าสุดที่รังสรรค์ขึ้นสำหรับฤดูกาลนี้', False)])
out['sections']['h26_brands'] = []
for n, bh in enumerate(d['brandSlides']):
    html, refs = slotify(prep(bh), [None] * 8 + [n])
    html = fix_static(texts(html, [('head', 'โลกแห่งแบรนด์ในเครือ NGG', False), ('sub', 'ค้นพบแบรนด์เครื่องประดับในเครือที่มีเอกลักษณ์เฉพาะตัว', False)], f'brands{n}'))
    out['sections']['h26_brands'].append(html)
    out['refs'].setdefault('h26_brands', {}).update(refs)
put('h26_rolex_oyster', S[8], [0])
put('h26_articles', S[9], [0, 1, 2], [('head', 'บทความ', False), ('sub', 'เรื่องราว เคล็ดลับ และแรงบันดาลใจจากโลกของเครื่องประดับ', False)])
put('h26_discover', S[10], [0], [('head', 'รู้จัก NGG Jewellery', False), ('sub', 'กว่า 80 ปีแห่งความเชี่ยวชาญในงานเครื่องประดับไทย', False)])
put('h26_member', S[11], [], [('title', 'สมัครสมาชิก', False), ('sub', 'รับสิทธิพิเศษและข้อเสนอเฉพาะสำหรับสมาชิก NGG', False)])
put('h26_heritage', S[12], [])

# copy assets
for a in sorted(assets):
    src = os.path.join(PROTO, a); dst = os.path.join(DEST, a)
    if not os.path.exists(src): print('  ! missing asset', a); continue
    os.makedirs(os.path.dirname(dst), exist_ok=True); shutil.copy2(src, dst)
shutil.copy2(os.path.join(W, 'n26.css'), os.path.join(DEST, 'n26.css'))
js = '/* Generated from ~/NGG 2026/ngg-web-prototype/out/index.html — do not edit by hand (see NGG-LAYOUT-BUILDER.md). */\nwindow.N26 = ' + json.dumps(out, ensure_ascii=False) + ';\n'
open(os.path.join(DEST, 'home.js'), 'w', encoding='utf-8').write(js)
print('assets', len(assets), 'home.js', len(js))
