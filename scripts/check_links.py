#!/usr/bin/env python3
"""Check every link in the built site.

  python scripts/check_links.py            internal links must resolve (fails the build otherwise)
  python scripts/check_links.py --external also fetch every external link/citation once (reports failures; exit 1)
"""
from __future__ import annotations

import concurrent.futures as cf
import html.parser
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "_site"
BASE = "/security-research/"
UA = "security-research-portfolio-linkcheck/1"


class Links(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.links: list[str] = []
        self.ids: set[str] = set()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.add(a["id"])
        for k in ("href", "src"):
            if a.get(k) and not (tag == "link" and a.get("rel") == "canonical"):
                self.links.append(a[k])


def parse(p: Path) -> Links:
    x = Links()
    x.feed(p.read_text())
    return x


def resolve(page: Path, href: str) -> tuple[Path, str]:
    url = urllib.parse.urlparse(href)
    if url.path.startswith(BASE):
        target = SITE / url.path[len(BASE):]
    elif url.path.startswith("/"):
        target = SITE / url.path.lstrip("/")
    elif url.path:
        target = (page.parent / url.path).resolve()
    else:
        target = page
    if target.is_dir() or url.path.endswith("/"):
        target = target / "index.html"
    return target, url.fragment


def check_external(url: str) -> tuple[str, str | None]:
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA}, method="GET")
            with urllib.request.urlopen(req, timeout=90) as r:
                r.read(256)
                return url, None
        except urllib.error.HTTPError as e:
            if e.code in (429, 502, 503, 504) and attempt < 2:
                time.sleep(5 * (attempt + 1))
                continue
            return url, f"HTTP {e.code}"
        except Exception as e:
            if attempt < 2:
                time.sleep(3)
                continue
            return url, repr(e)[:120]
    return url, "unreachable"


def main() -> int:
    pages = sorted(SITE.rglob("*.html"))
    parsed = {p: parse(p) for p in pages}
    errors, external = [], set()
    for p, x in parsed.items():
        if p.name == "404.html":
            continue
        for href in x.links:
            if href.startswith(("http://", "https://")):
                external.add(href.split("#")[0])
                continue
            if href.startswith(("mailto:", "data:")):
                continue
            target, frag = resolve(p, href)
            if not target.exists():
                errors.append(f"{p.relative_to(SITE)}: broken internal link {href}")
            elif frag and target.suffix == ".html" and frag not in parsed.get(target, parse(target)).ids:
                errors.append(f"{p.relative_to(SITE)}: missing anchor #{frag} in {href}")
    print(f"{len(pages)} pages, {sum(len(x.links) for x in parsed.values())} links, {len(external)} unique external")
    if "--external" in sys.argv:
        # The Task API allows 120 reads/minute per address: query it serially and slowly; everything else in parallel.
        api = sorted(u for u in external if u.startswith("https://shrincs.review/api/"))
        rest = sorted(external - set(api))
        with cf.ThreadPoolExecutor(max_workers=6) as ex:
            results = list(ex.map(check_external, rest))
        for u in api:
            results.append(check_external(u))
            time.sleep(1.0)
        for url, err in results:
            if err:
                errors.append(f"external {url}: {err}")
    for e in errors:
        print("ERROR", e)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
