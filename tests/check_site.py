"""Validate static publication without network access or third-party packages."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path
        self.ids = set()
        self.urls = []
        self.headings = 0
        self.description = None
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if "id" in data:
            assert data["id"] not in self.ids, (self.path, data)
            self.ids.add(data["id"])
        if tag == "h1":
            self.headings += 1
        if tag == "img":
            assert "alt" in data, (self.path, data)
        if tag == "meta" and data.get("name") == "description":
            self.description = data.get("content")
        for attr in ("src", "href"):
            if attr in data:
                self.urls.append(data[attr])


dist = ROOT / "dist"
pages = {p.name: Page(p) for p in dist.glob("*.html")}
assert set(pages) == {p.name for p in (ROOT / "pages").glob("*.html")}
assert len({p.description for p in pages.values()}) == len(pages)
assert "contact" in pages["about.html"].ids
assert {"outreach", "centre"} <= pages["our-work.html"].ids
for name, page in pages.items():
    assert page.description and page.headings == 1, name
    assert "<!-- include:" not in page.path.read_text(), name
    assert page.path.read_bytes() == (ROOT / name).read_bytes(), name
    for url in page.urls:
        parts = urlsplit(url)
        if parts.scheme in ("https", "mailto", "tel"):
            continue
        target = parts.path or name
        assert (dist / target).is_file() and (ROOT / target).is_file(), (name, url)
        if parts.fragment:
            assert parts.fragment in pages[target].ids, (name, url)
for resource in ("foundation-profile.txt", "temwep-update.txt"):
    assert (dist / resource).read_bytes() == (ROOT / resource).read_bytes()
assert "about.html#mission-and-objectives" in pages["index.html"].urls
assert "temwep-update.txt" in pages["impact.html"].urls
print(f"Verified {len(pages)} pages and all local links, assets, headings and metadata.")
