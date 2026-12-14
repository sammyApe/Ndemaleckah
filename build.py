"""Build the static pages of the Ndemaleckah Foundation site.

Run: python3 build.py (from this folder)
Edit page bodies in pages/*.html; shared header and footer markup lives here.
"""
from pathlib import Path
from html import escape
import hashlib
import re
import shutil

ROOT = Path(__file__).parent
DIST = ROOT / "dist"
DOWNLOADS = ("foundation-profile.txt", "temwep-update.txt")
NAV = [('index.html', 'Home'), ('about.html', 'About us'), ('our-work.html', 'Our work'), ('projects.html', 'Projects'), ('impact.html', 'Impact &amp; resources'), ('partners.html', 'Partner with us'), ('contact.html', 'Contact')]
PAGES = {
    "index.html": ("Ndemaleckah Foundation", "Meet the women-led Ndemaleckah Foundation and explore education, livelihoods, health and community initiatives in northern Ghana."),
    "about.html": ("About us | Ndemaleckah Foundation", "Meet founder Ayariga Gloria Ndepoka and the leadership team. Learn about our mission, values and roots in Bolgatanga."),
    "our-work.html": ("Our work | Ndemaleckah Foundation", "Explore six priorities in northern Ghana, from vocational skills and health to leadership, local tourism and climate action."),
    "projects.html": ("Projects | Ndemaleckah Foundation", "Follow TeMWEP, community outreach in Talensi District, tourism initiatives and the proposed Pusu Namogo training centre."),
    "impact.html": ("Impact &amp; resources | Ndemaleckah Foundation", "Review the sewing machine delivery, programme targets, Ghana registration details and the Foundation profile."),
    "partners.html": ("Partner with us | Ndemaleckah Foundation", "Discuss joint implementation, technical training, research, funding and market access with Ndemaleckah Foundation."),
    "contact.html": ("Contact | Ndemaleckah Foundation", "Contact the Foundation in Bolgatanga about programmes, donations, partnerships, records and concerns."),
    "donate.html": ("Support our work | Ndemaleckah Foundation", "Ask about supporting education, health and livelihoods in northern Ghana with funding, materials or time."),
    "temwep.html": ("TeMWEP | Ndemaleckah Foundation", "See how the Teenage Mothers and Wives Empowerment Programme connects garment making with financial literacy and mentoring."),
    "centre.html": ("Proposed training centre | Ndemaleckah Foundation", "Explore the proposal for a permanent vocational training centre with childcare in Pusu Namogo, Talensi District."),
}

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#123D32">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:site_name" content="Ndemaleckah Foundation">
<meta name="twitter:card" content="summary">
<meta property="og:type" content="website">
<link rel="icon" href="img/logo.png" type="image/png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;600;700;800&amp;family=Source+Sans+3:wght@400;500;600;700&amp;display=swap">
<link rel="stylesheet" href="css/site.css?v={version}">
<script>document.documentElement.classList.add('js');</script>
</head>
<body class="{body_class}">
<a class="skip-link" href="#main-content">Skip to main content</a>
<div class="topbar"><div class="wrap"><span>Bolgatanga, Ghana &middot; Upper East Region</span><a href="mailto:ayarigagloria25@gmail.com">ayarigagloria25@gmail.com</a></div></div>
<header class="site-head">
  <div class="wrap">
    <a class="logo" href="index.html" aria-label="Ndemaleckah Foundation, home"><img src="img/logo.png" alt="Ndemaleckah Foundation" width="461" height="179"></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav" aria-label="Open navigation">
      <svg class="menu-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
      <svg class="close-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>
      <span>Menu</span>
    </button>
    <nav class="nav" id="nav" aria-label="Main navigation">
{nav}
      <a class="btn btn-red" href="donate.html"{donate_current}>Support our work</a>
    </nav>
  </div>
</header>
<main id="main-content">
"""

FOOT = """</main>
<footer class="foot">
  <div class="wrap">
    <div class="cols">
      <div>
        <div class="brand">Ndemaleckah Foundation</div>
        <p>Practical skills and community opportunity for women, girls and children in northern Ghana.</p>
      </div>
      <div><h3>Explore</h3><ul><li><a href="our-work.html">Our work</a></li><li><a href="temwep.html">TeMWEP</a></li><li><a href="impact.html">Impact &amp; resources</a></li></ul></div>
      <div><h3>Get involved</h3><ul><li><a href="donate.html">Support our work</a></li><li><a href="partners.html">Partner with us</a></li><li><a href="centre.html">Proposed training centre</a></li></ul></div>
      <div><h3>Contact</h3><ul><li>Bolgatanga, Ghana</li><li><a href="https://wa.me/233546006604">WhatsApp +233 546 006 604</a></li><li><a href="mailto:ayarigagloria25@gmail.com">Email the Foundation</a></li></ul></div>
    </div>
    <div class="legal">
      <span>Ghana registration CG078231122 &middot; NPO license NPOS/UE11/LNO1507/24</span>
      <span><a href="contact.html#concerns">Safeguarding &amp; complaints</a> · <a href="contact.html#privacy">Privacy</a> · <a href="impact.html">Resources</a></span>
    </div>
  </div>
</footer>
<script src="js/site.js"></script>
</body>
</html>
"""


def render_body(page):
    body = (ROOT / "pages" / page).read_text(encoding="utf-8")

    def include(match):
        name = match.group(1)
        return (ROOT / "components" / f"{name}.html").read_text(encoding="utf-8").strip()

    return re.sub(r"<!-- include: ([a-z-]+) -->", include, body)


def build():
    version = hashlib.sha256((ROOT / "css/site.css").read_bytes()).hexdigest()[:10]
    for page, (title, desc) in PAGES.items():
        current = ' aria-current="page"'
        nav = "\n".join(
            f'      <a href="{href}"{current if href == page else ""}>{label}</a>'
            for href, label in NAV
        )
        donate_current = ' aria-current="page"' if page == "donate.html" else ""
        body_class = "home" if page == "index.html" else f"page-{page.removesuffix('.html')}"
        header = HEAD.format(
            version=version, title=title, desc=escape(desc), nav=nav,
            donate_current=donate_current, body_class=body_class,
        )
        html = header + render_body(page) + FOOT
        (ROOT / page).write_text(html, encoding="utf-8")
        print("built", page)

    asset_files = [path for directory in ("css", "img", "js") for path in (ROOT / directory).rglob("*")]
    sources = asset_files + [ROOT / name for name in (*PAGES, *DOWNLOADS)]
    symlinks = [path for path in sources if path.is_symlink()]
    if symlinks:
        raise RuntimeError(f"Refusing to publish symlinked assets: {symlinks}")

    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    for page in PAGES:
        shutil.copy2(ROOT / page, DIST / page)
    for directory in ("css", "js"):
        shutil.copytree(ROOT / directory, DIST / directory)

    referenced_text = "\n".join((ROOT / page).read_text(encoding="utf-8") for page in PAGES)
    referenced_text += (ROOT / "css" / "site.css").read_text(encoding="utf-8")
    used_images = set(re.findall(r"img/[A-Za-z0-9._-]+", referenced_text))
    (DIST / "img").mkdir()
    for image in sorted(used_images):
        shutil.copy2(ROOT / image, DIST / image)
    for name in DOWNLOADS:
        shutil.copy2(ROOT / name, DIST)
    print(f"built {DIST.relative_to(ROOT)}/ with {len(PAGES)} pages and {len(used_images)} images")


if __name__ == "__main__":
    build()
