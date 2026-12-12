#!/usr/bin/env python3
"""Builds the LABO 1557 site (index.html, draven.html, showmaker.html), English only.

The product text is the English <main> of src/draven.src.html and src/showmaker.src.html;
this script puts it into the site frame. Run: python3 build.py
"""
import re, pathlib, html
ROOT = pathlib.Path(__file__).parent
PRODUCTS = {
    'draven': {'name': 'DRAVEN', 'repo': 'draven-releases'},
    'showmaker': {'name': 'SHOWMAKER', 'repo': 'showmaker-releases'},
}

def read(key):
    return (ROOT / 'src' / f'{key}.src.html').read_text(encoding='utf-8')

def main_en(key):
    m = re.search(r'<div data-lang="en"[^>]*>.*?<main>(.*?)</main>', read(key), re.S)
    assert m, key
    s = re.sub(r'(<aside class="infobox".*?)<table.*?</table>', r'\1', m.group(1), count=1, flags=re.S)   # picture only, no fact table
    s = s.replace(", Dong-Gyun You's personal project", ', a personal project').replace('#/en', '')   # the site does not name the developer
    assert not re.search(r'Dong-Gyun', s), key
    return s

def version(key):
    m = re.search(PRODUCTS[key]['name'] + r'-(\d+\.\d+\.\d+)-macOS\.pkg', read(key))
    assert m, key
    return m.group(1)

VERS = {k: version(k) for k in PRODUCTS}
MAINS = {k: main_en(k) for k in PRODUCTS}

def dl(k, f):
    p = PRODUCTS[k]
    return f'https://github.com/dlrjtt1/{p["repo"]}/releases/download/v{VERS[k]}/{p["name"]}-{VERS[k]}-{f}'

def frame(page, title, desc, body, toc=''):
    on = lambda p: ' class="on"' if p == page else ''
    downloads = ''.join(f'<a href="{dl(k, f)}">{p["name"]} for {o}</a>' for k, p in PRODUCTS.items() for f, o in (('Windows-Setup.exe', 'Windows'), ('macOS.pkg', 'macOS')))
    return f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="icon" href="assets/icon-{'showmaker' if page == 'showmaker' else 'draven'}.png">
<link rel="stylesheet" href="site.css">
</head>
<body class="p-{page}" id="top">
<div class="shell">
 <div class="top">
  <a class="tm" href="./">LABO<span>&bull;</span>1557</a>
  <form class="go" onsubmit="location.href=this.p.value;return false">&raquo;
   <select name="p" aria-label="Select page"><option value="./">Select plug-in</option><option value="draven.html">DRAVEN</option><option value="showmaker.html">SHOWMAKER</option></select>
   <button type="submit">GO!</button></form>
 </div>
 <div class="cols">
  <div class="left">
   <div class="lp">
    <a class="mark" href="./"><img src="assets/labo1557.svg" alt="LABO 1557" width="108" height="108"></a>
    <h4>Home</h4><a{on('home')} href="./">Welcome</a>
    <h4>Plug-ins</h4><a{on('draven')} href="draven.html">DRAVEN</a><a{on('showmaker')} href="showmaker.html">SHOWMAKER</a>
   </div>
   <div class="lo">
    {toc}<h4>Downloads</h4>{downloads}
    <h4>Release notes</h4><a href="https://github.com/dlrjtt1/draven-releases/releases">DRAVEN</a><a href="https://github.com/dlrjtt1/showmaker-releases/releases">SHOWMAKER</a>
   </div>
  </div>
  <div class="right">
   <div class="band"><a class="banner" href="./"><b>LABO 1557</b><i>Free audio plug-ins that help with mixing</i></a></div>
   <div class="main">
{body}
    <p class="totop"><a href="#top">Back to top of page</a></p>
   </div>
  </div>
 </div>
 <div class="foot">All plug-ins are distributed free of charge and provided "as is", without warranty of any kind.<br>Pictures: Beethoven by J. K. Stieler (1820) and The Scream by E. Munch (1893), public domain, via Wikimedia Commons.<br>&copy; LABO 1557. VST is a trademark of Steinberg Media Technologies GmbH.</div>
</div>
</body></html>
'''

def product_page(key):
    p, m = PRODUCTS[key], MAINS[key]
    toc = '<h4>On this page</h4>' + ''.join(f'<a href="#{i}">{t}</a>' for i, t in re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', m))
    (ROOT / f'{key}.html').write_text(frame(key, f'{p["name"]} - LABO 1557', f'{p["name"]} by LABO 1557: a free audio plug-in (VST3 / AU / Standalone).', f'<div class="doc">{m}</div>', toc), encoding='utf-8')

def home():
    d, s = VERS['draven'], VERS['showmaker']
    for k, i in (('draven', 'en-install'), ('showmaker', 'en-learn'), ('draven', 'en-terms')):   # anchors the Resources links point at
        assert f'id="{i}"' in MAINS[k], i
    body = f'''<div class="orbs">
 <span class="orbw"><span class="orb"><img src="assets/person.png" alt="" width="84" height="84"></span><span class="cap">i make<br>these plug-ins</span><i class="meter"></i></span>
 <a class="orbw" href="draven.html"><span class="orb o2"><img src="assets/beethoven.jpg" alt="Portrait of Beethoven" width="84" height="84"></span><span class="cap">if only i had known<br>LABO 1557...</span><i class="meter"></i></a>
 <a class="orbw" href="showmaker.html"><span class="orb"><img style="object-position:55% 68%" src="assets/scream.jpg" alt="The Scream" width="84" height="84"></span><span class="cap">nobody told me about<br>LABO 1557!</span><i class="meter"></i></a>
</div>
<div class="two">
 <div class="colL">
  <h2>Features</h2>
  <a class="feat" href="draven.html"><img src="assets/draven-{d}.png" alt="DRAVEN {d}"><span class="ft"><i>Check your mix against</i><b>4 REFERENCE<br>TRACKS</b><i>in one window</i> <span class="btn">more</span></span></a>
  <div class="newsbar">news</div>
  <ul class="news">
   <li>DRAVEN {d} is out with a new interface: black header, yellow menu strip and red bars. Download it <a href="draven.html#en-download">here</a>! <small>(12/12/2026)</small></li>
   <li>SHOWMAKER {s} is out too, with four tabs at the bottom: Align, Space, Width and More. Get it <a href="showmaker.html#en-download">here</a>! <small>(12/12/2026)</small></li>
   <li>Both standalone apps now have their own icon. <small>(12/12/2026)</small></li>
  </ul>
 </div>
 <div class="colR">
  <div class="promo"><b>Everything here is free.</b> No registration, no licence key and no trial limit. <a href="draven.html#en-terms">Terms of use</a></div>
  <h2 class="spot">spotlight</h2>
  <p class="sub">reverb for spot microphones</p>
  <a class="spotimg" href="showmaker.html"><img src="assets/showmaker-{s}.png" alt="SHOWMAKER {s}"></a>
  <p class="spotname"><a href="showmaker.html">SHOWMAKER {s}</a></p>
  <h3 class="res" data-g="resources">Resources</h3>
  <p class="r"><b>Installing</b><br><a href="draven.html#en-install">Installation and first launch</a></p>
  <p class="r"><b>SHOWMAKER LEARN</b><br><a href="showmaker.html#en-learn">What LEARN reads from the recording</a></p>
  <p class="r"><b>Windows and macOS</b><br><a href="draven.html#en-download">System requirements</a></p>
 </div>
</div>'''
    (ROOT / 'index.html').write_text(frame('home', 'LABO 1557 - free audio plug-ins', 'LABO 1557: free audio plug-ins (DRAVEN, SHOWMAKER).', body), encoding='utf-8')

for k in PRODUCTS: product_page(k)
home()
for f in ('index.html', 'draven.html', 'showmaker.html'):   # self-check
    s = (ROOT / f).read_text(encoding='utf-8')
    assert 'releases/download/v' in s and 'Dong-Gyun' not in s, f
print('built', VERS)
