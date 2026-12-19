#!/usr/bin/env python3
"""Builds the LABO 1557 site (index.html, draven.html, showmaker.html), English only.

The product text is the English <main> of src/draven.src.html and src/showmaker.src.html;
this script puts it into the site frame. Run: python3 build.py
"""
import re, pathlib, html
ROOT = pathlib.Path(__file__).parent
PRODUCTS = {
    'draven': {'name': 'DRAVEN', 'repo': 'draven-releases', 'video': 'uGux4I0rpCo'},
    'showmaker': {'name': 'SHOWMAKER', 'repo': 'showmaker-releases', 'video': 'eOJryJ6Wd8Y'},
    'doran': {'name': 'DORAN', 'repo': 'doran-releases', 'video': 'NjB_Ec-66LE'},
    'bdd': {'name': 'BDD', 'repo': 'bdd-releases', 'video': 'ICf5ElpzKYY'},
}

def read(key):
    return (ROOT / 'src' / f'{key}.src.html').read_text(encoding='utf-8')

def main_en(key):
    m = re.search(r'<div data-lang="en"[^>]*>.*?<main>(.*?)</main>', read(key), re.S)
    assert m, key
    s = re.sub(r'(<aside class="infobox".*?)<table.*?</table>', r'\1', m.group(1), count=1, flags=re.S)   # picture only, no fact table
    s = s.replace(", Dong-Gyun You's personal project", ', a personal project').replace('#/en', '')   # the site does not name the developer
    assert not re.search(r'Dong-Gyun', s), key
    p = PRODUCTS[key]; at = '<h2 id="en-install">'; assert s.count(at) == 1, key
    s = s.replace(at, f'<h2 id="en-video">Video</h2>\n    <iframe class="video" src="https://www.youtube-nocookie.com/embed/{p["video"]}" title="{p["name"]} video guide" loading="lazy" allow="encrypted-media; picture-in-picture; fullscreen" referrerpolicy="strict-origin-when-cross-origin"></iframe>\n    <p>A two-minute walk through {p["name"]}. <a class="ext" href="https://www.youtube.com/watch?v={p["video"]}">Watch on YouTube</a></p>\n\n    ' + at)
    return s

def fname(key): return PRODUCTS[key].get('file', PRODUCTS[key]['name'])

def version(key):
    m = re.search(fname(key) + r'-(\d+\.\d+\.\d+)-macOS\.pkg', read(key))
    assert m, key
    return m.group(1)

AP = 'https://dlrjtt1.github.io/AuralPaths/'
AP_DOI = 'https://doi.org/10.5281/zenodo.24053629'
VERS = {k: version(k) for k in PRODUCTS}
MAINS = {k: main_en(k) for k in PRODUCTS}

def frame(page, title, desc, body, toc=''):
    on = lambda p: ' class="on"' if p == page else ''
    return f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="icon" href="assets/icon-{page if page in PRODUCTS else 'labo1557'}.png">
<link rel="stylesheet" href="site.css">
</head>
<body class="p-{page}" id="top">
<div class="shell">
 <div class="top">
  <a class="tm" href="./">LABO<span>&bull;</span>1557</a>
  <form class="go" onsubmit="location.href=this.p.value;return false">&raquo;
   <select name="p" aria-label="Select page"><option value="./">Select plug-in</option><option value="draven.html">DRAVEN</option><option value="showmaker.html">SHOWMAKER</option><option value="doran.html">DORAN</option><option value="bdd.html">BDD</option><option value="auralpaths.html">AuralPaths</option><option value="about.html">About LABO 1557</option></select>
   <button type="submit">GO!</button></form>
 </div>
 <div class="cols">
  <div class="left">
   <div class="lp">
    <a class="mark" href="./"><img src="assets/labo1557.svg" alt="LABO 1557" width="108" height="108"></a>
    <h4>Home</h4><a{on('home')} href="./">Welcome</a><a{on('about')} href="about.html">About LABO 1557</a>
    <h4>Plug-ins</h4><a{on('draven')} href="draven.html">DRAVEN</a><a{on('showmaker')} href="showmaker.html">SHOWMAKER</a><a{on('doran')} href="doran.html">DORAN</a><a{on('bdd')} href="bdd.html">BDD</a>
    <h4>Web tools</h4><a{on('auralpaths')} href="auralpaths.html">AuralPaths</a>
   </div>
   <div class="lo">
    {toc}<h4>Release notes</h4><a href="https://github.com/dlrjtt1/draven-releases/releases">DRAVEN</a><a href="https://github.com/dlrjtt1/showmaker-releases/releases">SHOWMAKER</a><a href="https://github.com/dlrjtt1/doran-releases/releases">DORAN</a><a href="https://github.com/dlrjtt1/bdd-releases/releases">BDD</a>
   </div>
  </div>
  <div class="right">
   <div class="band"><a class="banner" href="./"><b>LABO 1557</b><i>Why do you finish so fast, LABO 1557?</i></a></div>
   <div class="main">
{body}
    <p class="totop"><a href="#top">Back to top of page</a></p>
   </div>
  </div>
 </div>
 <div class="foot">All plug-ins are distributed free of charge and provided "as is", without warranty of any kind.<br>Problems or questions: <a href="mailto:donggyun0920@gmail.com">donggyun0920@gmail.com</a><br>Pictures: Beethoven by J. K. Stieler (1820) and The Scream by E. Munch (1893), public domain, via Wikimedia Commons.<br>&copy; LABO 1557. VST is a trademark of Steinberg Media Technologies GmbH.</div>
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
 <span class="orbw"><span class="orb o2"><img src="assets/beethoven.jpg" alt="Portrait of Beethoven" width="84" height="84"></span><span class="cap">if only i had known<br>LABO 1557...</span><i class="meter"></i></span>
 <span class="orbw"><span class="orb"><img style="object-position:55% 68%" src="assets/scream.jpg" alt="The Scream" width="84" height="84"></span><span class="cap">nobody told me about<br>LABO 1557!</span><i class="meter"></i></span>
</div>
<div class="two">
 <div class="colL">
  <h2>Features</h2>
  <a class="feat" href="bdd.html"><img src="assets/bdd-0.2.1.png" alt="BDD {VERS['bdd']}"><span class="ft"><i>New: a distortion you</i><b>BUILD FROM<br>NOISES</b><i>25 noises, two drives, LFOs</i> <span class="btn">more</span></span></a>
  <div class="newsbar">news</div>
  <ul class="news">
   <li>There is now a short video for every plug-in. Watch them on <a href="https://www.youtube.com/@labo1557">YouTube</a> or on each plug-in's page! <small>(12/19/2026)</small></li>
   <li>New: BDD (Big Distortion Daddy) {VERS['bdd']}, a distortion you build from noises. Drag an LFO onto a slider and it moves by itself. Get it <a href="bdd.html#en-download">here</a>! <small>(12/18/2026)</small></li>
   <li>DORAN {VERS['doran']}, a compressor that sets itself. Press LEARN, play, done. Get it <a href="doran.html#en-download">here</a>! <small>(12/13/2026)</small></li>
   <li>DRAVEN {d} is out with a new interface: black header, yellow menu strip and red bars. Download it <a href="draven.html#en-download">here</a>! <small>(12/12/2026)</small></li>
   <li>SHOWMAKER {s} is out too, with four tabs at the bottom: Align, Space, Width and More. Get it <a href="showmaker.html#en-download">here</a>! <small>(12/12/2026)</small></li>
   <li>Both standalone apps now have their own icon. <small>(12/12/2026)</small></li>
   <li>AuralPaths 0.9.0, the room-acoustics simulator that runs in your web browser, is out. Read about it <a href="auralpaths.html">here</a>! <small>(11/20/2026)</small></li>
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
  <p class="r"><b>AuralPaths</b><br><a href="auralpaths.html">Room acoustics in your browser</a></p>
  <p class="r"><b>About LABO 1557</b><br><a href="about.html">Who makes these tools, and why</a></p>
  <p class="r"><b>Windows and macOS</b><br><a href="draven.html#en-download">System requirements</a></p>
 </div>
</div>'''
    (ROOT / 'index.html').write_text(frame('home', 'LABO 1557 - free audio plug-ins', 'LABO 1557: free audio plug-ins (DRAVEN, SHOWMAKER, DORAN, BDD).', body), encoding='utf-8')

def about():
    body = f"""<div class="doc">
<h2 id="what">What LABO 1557 is</h2>
<p>LABO 1557 is a personal project, not a business. League of Legends fans may know the number. In May 2019, at an international tournament, a game with a Draven on the winning side was over in about sixteen minutes. Everyone remembers the clock saying 15:57 (it was really 16:01).</p>
<p>That is the speed LABO 1557 wants for mixing: anyone, faster than anyone. It is also where <a href="draven.html">DRAVEN</a> got its name.</p>
<p>Everything here is free. There are no sales, no donations and no advertising, no registration, no licence keys and no trial limits.</p>
<h2 id="who">Who makes it</h2>
<p>LABO 1557 is one person. I am a student in Music and Sound Creation at Tokyo University of the Arts.</p>
<p>It started in live sound reinforcement in Korea, where listeners told us that the singer seemed to come from the loudspeakers instead of the stage. That question became my research: the precedence effect and its buildup, delayed sound reinforcement, localization and concert-hall acoustics. My first listening study, on the time and level differences between direct and reinforced sound, received an excellent-presentation award from the Acoustical Society of Korea.</p>
<p>The tools here come out of that work and out of my own mixing: <a href="draven.html">DRAVEN</a>, <a href="showmaker.html">SHOWMAKER</a>, <a href="doran.html">DORAN</a> and <a href="bdd.html">BDD</a> for the studio, <a href="auralpaths.html">AuralPaths</a> for the hall.</p>
<h2 id="how">How the tools are made</h2>
<p>Each page says what the tool measures or does and what has not been tested. None of them replaces listening: always check by ear.</p>
<h2 id="dl">Where the files are</h2>
<p>Installers are on GitHub Releases: <a href="https://github.com/dlrjtt1/draven-releases/releases">DRAVEN</a>, <a href="https://github.com/dlrjtt1/showmaker-releases/releases">SHOWMAKER</a>, <a href="https://github.com/dlrjtt1/doran-releases/releases">DORAN</a>, <a href="https://github.com/dlrjtt1/bdd-releases/releases">BDD</a>. AuralPaths needs no installation; its source is on <a href="https://github.com/dlrjtt1/AuralPaths">GitHub</a>.</p>
<h2 id="contact">Contact</h2>
<p>Found a problem in a plug-in or a tool, or have a question? Write to <a href="mailto:donggyun0920@gmail.com">donggyun0920@gmail.com</a>. Please say which tool and version, your system (Windows or macOS and its version) and your DAW. LABO 1557 is one person, so a reply may take a while.</p>
</div>"""
    toc = '<h4>On this page</h4>' + ''.join(f'<a href="#{i}">{t}</a>' for i, t in re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body))
    (ROOT / 'about.html').write_text(frame('about', 'About LABO 1557', 'About LABO 1557: a personal project that makes free audio plug-ins and tools.', body, toc), encoding='utf-8')

def auralpaths():
    shot = (ROOT / 'assets' / 'auralpaths.png').exists()
    img = '<div class="ib-img"><a href="' + AP + '"><img src="assets/auralpaths.png" alt="AuralPaths in a web browser"></a></div><div class="ib-cap">AuralPaths 0.9.0 in a web browser.</div>' if shot else ''
    box = f'<aside class="infobox"><div class="ib-title">AuralPaths<small>Binaural room simulator for direct and PA paths</small></div>{img}</aside>' if shot else ''   # shortcut: no picture yet, add assets/auralpaths.png to show one
    body = f"""<div class="doc">
<p class="hatnote">AuralPaths is a web tool made in <a href="./">LABO 1557</a>, a personal project. It is free and open source (MIT licence).</p>
{box}
<p><b>AuralPaths</b> is a room-acoustics simulator that runs in your web browser. It is a research and teaching tool for the precedence effect in sound reinforcement: draw a hall from its plan and section, place a stage source and a pair of PA loudspeakers, and hear and measure how the arrival-time gap (ITDG) and the level ratio between the direct and the PA path change from seat to seat.</p>
<p>It is not a general PA design tool, and it does not claim to reproduce a real hall.</p>
<p class="btns"><a class="btn" href="{AP}">Open AuralPaths &raquo;</a></p>
<h2 id="open">Opening it</h2>
<p>Nothing to install: open <a href="{AP}">AuralPaths</a> in a desktop web browser. Everything runs in the browser, and the drawings and audio files you load stay on your computer.</p>
<h2 id="does">What it does</h2>
<ul>
<li><b>Hall:</b> a shoebox, a 2.5D hall traced over your own plan and section drawings (PDF or image, scaled from a known dimension), or a 3D model (OBJ from SketchUp or Blender) with a material for each surface.</li>
<li><b>Acoustics:</b> image sources for the early part, ray tracing for the diffuse part and first-order edge diffraction, rendered binaurally with a dummy-head HRIR set (or your own, SOFA).</li>
<li><b>Output:</b> echogram, arrivals by direction, C80 / D50 / Ts / EDT / T30 / IACC, seat maps of effective ITDG and estimated level ratio, and A/B listening with your own dry recordings.</li>
<li><b>Export:</b> binaural room impulse responses (SOFA) and WAV files, for listening tests and further analysis.</li>
</ul>
<h2 id="limits">Things to note</h2>
<ul>
<li>Room-acoustic simulations differ noticeably from measurements<sup class="ref"><a href="#ref1">[1]</a></sup>. Calibrate the absorption with a measured T30 and check against measurements before drawing conclusions about a real room.</li>
<li>Drawn halls are 2.5D: the cross-section is the same across the width. A drawn hall with balconies keeps reverberation and clarity roughly but not its individual early reflections, so check ITDG results for such halls against a measurement.</li>
<li>The HRIRs are from a dummy head, not your own ears, and the nearest measured direction is used.</li>
<li>The checks against measured halls, and what they do and do not support, are listed in the <a href="https://github.com/dlrjtt1/AuralPaths#accuracy-and-limits--read-before-using-the-results">project README</a>.</li>
</ul>
<h2 id="cite">Citing and licence</h2>
<p>To cite AuralPaths, use the version you worked with. All versions (always the latest): <a href="{AP_DOI}">doi:10.5281/zenodo.24053629</a>. Version 0.9.0: <a href="https://doi.org/10.5281/zenodo.24386517">doi:10.5281/zenodo.24386517</a>.</p>
<p>Code: MIT licence. Third-party data keep their own licences (see NOTICE.md in the <a href="https://github.com/dlrjtt1/AuralPaths">repository</a>).</p>
<h2 id="refs">References</h2>
<ol class="refs"><li id="ref1">Brinkmann, F., et al. (2019). A round robin on room acoustical simulation and auralization. <i>JASA</i> 145(4), 2746–2760. <a href="https://doi.org/10.1121/1.5096178">doi:10.1121/1.5096178</a></li></ol>
</div>"""
    toc = '<h4>On this page</h4>' + ''.join(f'<a href="#{i}">{t}</a>' for i, t in re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body))
    (ROOT / 'auralpaths.html').write_text(frame('auralpaths', 'AuralPaths - LABO 1557', 'AuralPaths by LABO 1557: a free room-acoustics simulator in the web browser for research and teaching on sound reinforcement.', body, toc), encoding='utf-8')

for k in PRODUCTS: product_page(k)
home()
about()
auralpaths()
for f in ('index.html', 'draven.html', 'showmaker.html', 'doran.html', 'bdd.html', 'about.html', 'auralpaths.html'):   # self-check
    s = (ROOT / f).read_text(encoding='utf-8')
    assert 'Dong-Gyun' not in s and 'auralpaths.html' in s, f
    assert (f[:-5] in PRODUCTS) == ('releases/download/v' in s) == ('youtube-nocookie.com/embed/' in s), f   # downloads and video: on the plug-in pages only
BASE = 'https://dlrjtt1.github.io/labo1557/'
(ROOT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{BASE}{f}</loc></url>\n' for f in ('', 'draven.html', 'showmaker.html', 'doran.html', 'bdd.html', 'auralpaths.html', 'about.html')) + '</urlset>\n', encoding='utf-8')
print('built', VERS)
