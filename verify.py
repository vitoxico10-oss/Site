#!/usr/bin/env python3
"""Static assertions for every generated language/page; no external requests."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

from bs4 import BeautifulSoup
import tinycss2

ROOT = Path(__file__).resolve().parent
OUTPUT = (ROOT / (sys.argv[1] if len(sys.argv) > 1 else "public")).resolve()
manifest = json.loads((ROOT / "build-manifest.json").read_text())
errors = []
html_files = sorted(OUTPUT.rglob("*.html"))
parsed = {p: BeautifulSoup(p.read_text(), "html.parser") for p in html_files}
ids_by_file = {p: {e["id"] for e in soup.select("[id]")} for p, soup in parsed.items()}
canonical_urls = set()
translation_groups = {}

for path, soup in parsed.items():
    name = path.relative_to(OUTPUT).as_posix()
    source = path.read_text()
    if len(soup.find_all("h1")) != 1: errors.append(f"{name}: H1 count")
    if not soup.title or not soup.title.get_text(strip=True): errors.append(f"{name}: missing title")
    ids = [e["id"] for e in soup.select("[id]")]
    if any(count > 1 for count in Counter(ids).values()): errors.append(f"{name}: duplicate IDs")
    runtime = soup.find(id="site-data")
    if runtime:
        data = json.loads(runtime.string)
        key, language = data["page"], data["language"]
        if soup.html["lang"] != data["locale"]: errors.append(f"{name}: lang mismatch")
        meta = soup.find("meta", attrs={"name": "description"})
        if not meta or not meta.get("content"): errors.append(f"{name}: description missing")
        if not soup.select('.language-nav a[hreflang]') or len(soup.select('.language-nav a[hreflang]')) != 5: errors.append(f"{name}: language links missing")
        if key != "404":
            translation_groups.setdefault(key, {})[language] = (path, soup)
        robots = soup.find("meta", attrs={"name": "robots"})["content"]
        should_index = manifest["mode"] == "production" and key != "404"
        if should_index == ("noindex" in robots): errors.append(f"{name}: wrong indexation mode")
        canonical = soup.select_one('link[rel="canonical"]')
        if manifest["base_url"]:
            if not canonical: errors.append(f"{name}: canonical missing")
            else:
                if canonical["href"] in canonical_urls and name not in ("404.html", "index.html", "pt/index.html"): errors.append(f"{name}: duplicate canonical")
                if key != "404": canonical_urls.add(canonical["href"])
            alternates = soup.select('link[rel="alternate"][hreflang]')
            if key != "404" and len(alternates) != 6: errors.append(f"{name}: hreflang count")
            for script in soup.select('script[type="application/ld+json"]'):
                schema = json.loads(script.string)
                for node in schema.get("@graph", []):
                    if node["@type"] in ("Review", "AggregateRating", "Product"): errors.append(f"{name}: unsupported structured claims")
        elif canonical:
            errors.append(f"{name}: unexpected canonical in origin-free preview")
        if key == "certificates" and len(soup.select('[data-document]')) != 10: errors.append(f"{name}: certificate count")
        if key == "contact":
            form = soup.find(id="briefing-form")
            if not form or form.get("action") or form.get("data-netlify"): errors.append(f"{name}: form unexpectedly submits")
            if not form.select_one('button[type="submit"][disabled]'): errors.append(f"{name}: unsafe no-JS submit")
        for script in soup.select('script[type="application/json"]'):
            json.loads(script.string)
    for el in soup.select("[src], [href]"):
        attr = "src" if el.has_attr("src") else "href"
        value = el.get(attr, "")
        if not value: continue
        url = urlsplit(value)
        if url.scheme or url.netloc: continue
        target = ((OUTPUT / unquote(url.path).lstrip("/")) if url.path.startswith("/") else (path.parent / unquote(url.path))).resolve() if url.path else path
        if target.is_dir(): target /= "index.html"
        if OUTPUT.resolve() not in target.parents and target != OUTPUT.resolve(): errors.append(f"{name}: path escapes build {value}")
        if not target.exists(): errors.append(f"{name}: broken resource {value}")
        if url.fragment and target.suffix == ".html" and target in ids_by_file and unquote(url.fragment) not in ids_by_file[target]:
            errors.append(f"{name}: missing fragment {value}")
    for el in soup.select("[aria-controls], [aria-labelledby], [aria-describedby]"):
        for attr in ("aria-controls", "aria-labelledby", "aria-describedby"):
            for target in el.get(attr, "").split():
                if target not in ids_by_file[path]: errors.append(f"{name}: missing ARIA target {target}")
    for label in soup.select('label[for]'):
        if label["for"] not in ids_by_file[path]: errors.append(f"{name}: label target missing")
    for image in soup.select("img"):
        if not image.has_attr("alt"): errors.append(f"{name}: alt missing")
    for anchor in soup.select('a[target="_blank"]'):
        if not {"noopener", "noreferrer"}.issubset(set(anchor.get("rel", []))): errors.append(f"{name}: external rel missing")
    if 'viewbox=' in source or '</br>' in source: errors.append(f"{name}: malformed SVG/line break")
    if re.search(r'on(?:click|load|submit)\s*=', source): errors.append(f"{name}: inline event handler violates CSP")
    if 'localhost:' in source or '127.0.0.1:' in source: errors.append(f"{name}: local URL leaks into build")

for page, translations in translation_groups.items():
    if len(translations) != 5: errors.append(f"{page}: translation missing")
    titles = [soup.title.get_text() for _, soup in translations.values()]
    if len(set(titles)) != 5: errors.append(f"{page}: untranslated title")
    if manifest["base_url"]:
        expected = {lang: soup.select_one('link[rel="canonical"]')["href"] for lang, (_, soup) in translations.items()}
        for lang, (_, soup) in translations.items():
            links = {e["hreflang"]: e["href"] for e in soup.select('link[rel="alternate"][hreflang]')}
            for other, url in expected.items():
                if links.get(other) != url: errors.append(f"{page}/{lang}: nonreciprocal hreflang {other}")
            if links.get("x-default") != expected["pt"]: errors.append(f"{page}/{lang}: incorrect x-default")

rules = tinycss2.parse_stylesheet((OUTPUT / "site.css").read_text(), skip_comments=True, skip_whitespace=True)
def css_errors(nodes):
    for node in nodes:
        if node.type == "error": errors.append(f"CSS: {node.message}")
        for attr in ("content", "prelude", "arguments"):
            value = getattr(node, attr, None)
            if isinstance(value, list): css_errors(value)
css_errors(rules)
actual_files = {path.relative_to(OUTPUT).as_posix() for path in OUTPUT.rglob("*") if path.is_file() and path.name != ".arsopi-generated"}
expected_files = set(manifest["files"])
for missing in sorted(expected_files - actual_files):
    errors.append("Missing manifest file " + missing)
for unexpected in sorted(actual_files - expected_files):
    errors.append("Unexpected public file " + unexpected)
for path in OUTPUT.rglob("*"):
    if path.is_file() and path.name != ".arsopi-generated":
        name = path.relative_to(OUTPUT).as_posix()
        if name not in manifest["files"]: errors.append(f"Unexpected public file {name}")
        elif hashlib.sha256(path.read_bytes()).hexdigest() != manifest["sha256"][name]: errors.append(f"Manifest hash mismatch {name}")
        if path.suffix.lower() in (".zip", ".py", ".jsonl", ".env") or "research/" in name or "previews/" in name: errors.append(f"Private/work file in public build {name}")
for document in json.loads((ROOT / "assets/certificados/origens.json").read_text())["documents"]:
    path = OUTPUT / "assets/certificados" / document["file"]
    if hashlib.sha256(path.read_bytes()).hexdigest() != document["sha256"]: errors.append("Original modified: " + document["file"])
xml = ET.parse(OUTPUT / "sitemap.xml")
locations = [el.text for el in xml.findall(".//{http://www.sitemaps.org/schemas/sitemap/0.9}loc")]
if manifest["base_url"]:
    expected = {url for url in canonical_urls if '/404/' not in url}
    if set(locations) != expected: errors.append("Sitemap/canonical URL mismatch")
else:
    if locations: errors.append("Origin-free preview sitemap has placeholder URLs")
if "Disallow: /\n" in (OUTPUT / "robots.txt").read_text(): errors.append("robots prevents reading noindex")
print(json.dumps({"html_files": len(html_files), "localized_page_groups": len(translation_groups), "public_files": len(manifest["files"]), "sitemap_urls": len(locations), "mode": manifest["mode"], "errors": errors}, ensure_ascii=False, indent=2))
raise SystemExit(bool(errors))
