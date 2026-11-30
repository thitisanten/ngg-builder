// Paste into the browser console on the prototype homepage (http://localhost:8080/index.html?home=1, 1440 wide)
// while `python3 recv.py <this folder>` is running. Writes dom.json next to build.py.
(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const clean = el => { const c = el.cloneNode(true);
    c.querySelectorAll('picture').forEach(p => { const im = p.querySelector('img'), so = p.querySelector('source'), n = im.cloneNode(); if (so) n.setAttribute('data-src-m', so.getAttribute('srcset')); p.replaceWith(n); });
    c.querySelectorAll('script,noscript').forEach(x => x.remove()); return c.outerHTML; };
  const main = document.querySelector('main'), kids = () => [...main.children];
  const out = { header: clean(document.querySelector('header')), footer: clean(document.querySelector('footer')), sections: kids().map(clean), heroSlides: [], brandSlides: [] };
  const dots = kids()[0].querySelectorAll('[class*="heroDot__"]');
  for (let n = 0; n < dots.length; n++) { dots[n].click(); await sleep(700); out.heroSlides.push({ html: clean(kids()[0]), body: document.body.className, header: document.querySelector('header').className }); }
  dots[0].click(); await sleep(300);
  out.brandSlides.push(clean(kids()[7]));
  for (let n = 0; n < 2; n++) { kids()[7].querySelector('[class*="brandNext"]').click(); await sleep(500); out.brandSlides.push(clean(kids()[7])); }
  await fetch('http://127.0.0.1:8790/dom.json', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(out) });
  console.log('dom.json written');
})();
