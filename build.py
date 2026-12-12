"""Build the static pages of the Ndemaleckah Foundation USA site.

Run: python3 build.py (from this folder)
Edit page bodies in pages/*.html; shared header and footer markup lives here.
"""
from pathlib import Path
import re
import shutil

ROOT = Path(__file__).parent
DIST = ROOT / "dist"
NAV = [
    ("index.html", "Home"),
    ("our-work.html", "Our work"),

    ("temwep.html", "TeMWEP"),
    ("impact.html", "Impact"),
    ("about.html", "About"),
    ("partners.html", "Partnerships"),
]
PAGES = {
    "partners.html": ("Corporate partnerships | Ndemaleckah Foundation", "Explore training sponsorships, equipment support and a proposed training center in northern Ghana. Review registration details and contact the Foundation."),
    "index.html": ("Ndemaleckah Foundation USA", "Practical skills and opportunity for girls, young women and children in northern Ghana, supported from the United States."),
    "our-work.html": ("Our work | Ndemaleckah Foundation USA", "Vocational learning, community outreach, a proposed training center and community tourism in northern Ghana."),
    "temwep.html": ("TeMWEP | Ndemaleckah Foundation USA", "TeMWEP is the Foundation's vocational initiative for young women, including teenage mothers and young wives."),
    "impact.html": ("Progress and accountability | Ndemaleckah Foundation USA", "What has been provided, what the targets are, and what is still a plan."),
    "donate.html": ("Support our work | Ndemaleckah Foundation USA", "Ways to support the Foundation from the United States, for individuals, companies and foundations."),
    "about.html": ("About | Ndemaleckah Foundation USA", "Vision, values, leadership and contact details of the Ndemaleckah Foundation."),
}

ARROW = """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>"""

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
<meta property="og:type" content="website">
<link rel="icon" href="img/logo.png" type="image/png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;600;700;800&amp;family=Source+Sans+3:wght@400;500;600;700&amp;display=swap">
<link rel="stylesheet" href="css/site.css">
<script>document.documentElement.classList.add('js');</script>
</head>
<body class="{body_class}">
<a class="skip-link" href="#main-content">Skip to main content</a>
<div class="topbar"><div class="wrap"><span>Bolgatanga, Ghana &middot; US supporters</span><a href="mailto:info@ndemaleckahfoundation.com">info@ndemaleckahfoundation.com</a></div></div>
<header class="site-head">
  <div class="wrap">
    <a class="logo" href="index.html" aria-label="Ndemaleckah Foundation USA, home"><img src="img/logo.png" alt="Ndemaleckah Foundation" width="461" height="179"><span>USA<br>supporters</span></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav" aria-label="Open navigation">
      <svg class="menu-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
      <svg class="close-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>
      <span>Menu</span>
    </button>
    <nav class="nav" id="nav" aria-label="Main navigation">
{nav}
      <a class="btn btn-red" href="donate.html"{donate_current}>Support us</a>
    </nav>
  </div>
</header>
<main id="main-content">
"""

FOOT = """</main>
<section class="cta" aria-labelledby="cta-title">
  <div class="wrap">
    <div>
      <div class="kicker">Work with us</div>
      <h2 id="cta-title">Help equip the next sewing class.</h2>
      <p>Talk with us about materials, equipment maintenance or instruction in Bolgatanga.</p>
    </div>
    <div class="actions" style="margin-top:0"><a class="btn btn-red" href="partners.html">Explore partnerships {arrow}</a><a class="btn btn-line" href="about.html#contact">Get in touch</a></div>
  </div>
</section>
<footer class="foot">
  <div class="wrap">
    <div class="cols">
      <div>
        <div class="brand">Ndemaleckah Foundation<small>USA supporters</small></div>
        <p>Practical skills and community opportunity for women, girls and children in northern Ghana.</p>
      </div>
      <div><h3>Explore</h3><ul><li><a href="our-work.html">Our work</a></li><li><a href="temwep.html">TeMWEP</a></li><li><a href="impact.html">Progress and accountability</a></li></ul></div>
      <div><h3>Get involved</h3><ul><li><a href="donate.html">Support our work</a></li><li><a href="partners.html">Companies and foundations</a></li><li><a href="our-work.html#centre">The proposed center</a></li></ul></div>
      <div><h3>Contact</h3><ul><li>Bolgatanga, Ghana</li><li><a href="tel:+233546006604">+233 546 006 604</a></li><li><a href="mailto:info@ndemaleckahfoundation.com">Email the Foundation</a></li></ul></div>
    </div>
    <div class="legal">
      <span>Ghana registration CG078231122 &middot; NPO license NPOS/UE11/LNO1507/24</span>
      <span>Gifts to the Foundation’s US 501(c)(3) entity are tax-deductible to the extent permitted by law.</span>
    </div>
  </div>
</footer>
<script src="js/site.js"></script>
</body>
</html>
"""


def build():
    for page, (title, desc) in PAGES.items():
        current = ' aria-current="page"'
        nav = "\n".join(
            f'      <a href="{href}"{current if href == page else ""}>{label}</a>'
            for href, label in NAV
        )
        donate_current = ' aria-current="page"' if page == "donate.html" else ""
        body_class = "home" if page == "index.html" else f"page-{page.removesuffix('.html')}"
        body = (ROOT / "pages" / page).read_text(encoding="utf-8")
        html = HEAD.format(title=title, desc=desc, nav=nav, donate_current=donate_current, body_class=body_class) + body + (FOOT if page not in ("partners.html", "donate.html") else FOOT[FOOT.index("<footer"):]).format(arrow=ARROW)
        (ROOT / page).write_text(html, encoding="utf-8")
        print("built", page)

    asset_files = [path for directory in ("css", "img", "js") for path in (ROOT / directory).rglob("*")]
    sources = [ROOT / page for page in PAGES] + asset_files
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
    print(f"built {DIST.relative_to(ROOT)}/ with {len(PAGES)} pages and {len(used_images)} images")


if __name__ == "__main__":
    build()
