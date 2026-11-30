// Scope the NGG 2026 prototype CSS for embedding in the builder:
//  - every selector under .n26site (html/:root/body map onto .n26site itself)
//  - @media width queries → @container n26 (frames are containers, so each viewport behaves like its own window)
//  - vw → cqw, position:fixed → absolute, drop @font-face (fonts load separately)
const postcss = require('/Users/thitisan.se/NGG/node_modules/postcss');
const fs = require('fs');
const dir = '/Users/thitisan.se/NGG 2026/ngg-web-prototype/out/next/static/css/';
const files = ['83a38ceaed71bd99.css', 'cf273220d6f67c55.css', '5074eba224ac9cc9.css', '5fca6158e165662a.css'];  // base, ui, home, collection
const S = '.n26site';
function scopeSel(sel) {
  sel = sel.trim();
  if (/^(html|:root)(\S*)\s+body(\S*)/.test(sel)) return sel.replace(/^(html|:root)(\S*)\s+body(\S*)/, (m, a, b, c) => S + b + c);
  if (/^:lang\(en\)\s+body/.test(sel)) return sel.replace(/^:lang\(en\)\s+body/, S + '[lang=en]');
  if (/^body:lang\(en\)/.test(sel)) return sel.replace(/^body:lang\(en\)/, S + '[lang=en]');
  if (/^(html|:root|body)(?![\w-])/.test(sel)) return sel.replace(/^(html|:root|body)/, S);
  if (/^(\*|:after|:before|::after|::before)$/.test(sel)) return S + ' ' + sel;
  return S + ' ' + sel;
}
const root = postcss.root();
for (const f of files) {
  const r = postcss.parse(fs.readFileSync(dir + f, 'utf8'));
  r.walkAtRules('font-face', a => a.remove());
  r.walkAtRules('media', a => {
    const p = a.params;
    if (/(min|max)-width/.test(p)) {
      const q = p.replace(/\(hover:\s*hover\)\s*and\s*/, '');
      a.name = 'container'; a.params = 'n26 ' + q;
    }
  });
  r.walkRules(rule => {
    if (rule.parent && rule.parent.type === 'atrule' && /keyframes/.test(rule.parent.name)) return;
    rule.selectors = rule.selectors.map(scopeSel);
  });
  r.walkDecls(d => {
    if (/\dvw\b/.test(d.value)) d.value = d.value.replace(/(\d*\.?\d+)vw\b/g, '$1cqw');
    if (d.prop === 'position' && d.value === 'fixed') d.value = 'absolute';
  });
  root.append(r.nodes);
}
const out = root.toString();
fs.writeFileSync(process.argv[2], out);
console.log('bytes', out.length, 'container', (out.match(/@container/g) || []).length, 'media left', (out.match(/@media/g) || []).length, 'url(', (out.match(/url\(/g) || []).length);
