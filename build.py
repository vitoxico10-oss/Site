#!/usr/bin/env python3
"""Build a dependency-free, multilingual static site. No publishing or credentials."""
from __future__ import annotations

import argparse
from datetime import date
import hashlib
import html
import json
import os
from pathlib import Path
import re
import shutil
from urllib.parse import urlsplit
from xml.sax.saxutils import escape as xml_escape

ROOT = Path(__file__).resolve().parent
LANGUAGES = {"pt": "Português", "en": "English", "fr": "Français", "es": "Español", "ru": "Русский"}
ROUTES = {
    "home": "", "company": "empresa", "food": "alimentar", "dairy": "lacticinios",
    "cip": "limpeza-cip", "industrial": "industrial", "foundry": "fundicao",
    "engineering": "engenharia", "materials": "materiais", "quality": "qualidade",
    "certificates": "certificados", "aftercare": "pos-venda", "contact": "contactos",
    "documents": "documentacao", "transparency": "transparencia", "privacy": "privacidade",
    "sitemap": "mapa-do-site", "404": "404",
}
STATIC_ASSETS = [
    "arsopi-logo.png", "favicon.svg", "manrope-variable.ttf", "Manrope-OFL.txt",
    "engineering.webp", "food.webp", "industrial.webp", "foundry.webp", "metalwork.webp",
    "machining.webp", "casting.webp", "social.jpg", "documentos/materiais-fundicao-referencia.pdf",
]
ICONS = {
    "arrow-up-right": '<path d="M5 19 19 5M5 5h14v14"/>',
    "arrow-right": '<path d="M4 12h16m-6-6 6 6-6 6"/>',
    "arrow-down": '<path d="M12 4v16m-6-6 6 6 6-6"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "close": '<path d="m6 6 12 12M6 18 18 6"/>',
    "check": '<path d="m5 12 4 4L19 6"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><ellipse cx="12" cy="12" rx="4" ry="9"/><path d="M3 12h18M5 7h14M5 17h14"/>',
}


def esc(value):
    return html.escape(str(value), quote=True)


def lines(value):
    return esc(value).replace("\n", "<br>")


def icon(name="arrow-up-right"):
    return f'<svg class="icon" aria-hidden="true" viewBox="0 0 24 24">{ICONS[name]}</svg>'


def route(language, page):
    slug = ROUTES[page]
    return f'{language}/' + (f'{slug}/' if slug else '')


def relative(current, target):
    # The root 404 is rewritten at arbitrary URLs; its links must remain origin-absolute.
    if current == "/":
        return "/" + target
    return os.path.relpath(target, current).replace(os.sep, "/") + ("/" if target.endswith("/") else "")


def dump_script(data):
    return json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")


def normalize_https_origin(value):
    """Accept an HTTPS host only, never a nonstandard or malformed port."""
    try:
        parsed = urlsplit(value)
        port = parsed.port
    except (ValueError, TypeError):
        raise ValueError("Invalid HTTPS origin or port") from None
    if (parsed.scheme != "https" or not parsed.hostname or parsed.username or parsed.password
            or parsed.path not in ("", "/") or parsed.query or parsed.fragment
            or port not in (None, 443) or any(character.isspace() for character in value)):
        raise ValueError("Use an HTTPS origin without credentials, path, query or nonstandard port")
    host = parsed.hostname.lower()
    return "https://" + ("[" + host + "]" if ":" in host else host)


def date_text(value, language):
    if not value:
        return ""
    year, month, day = value.split("-")
    return f"{day}.{month}.{year}" if language == "ru" else f"{day}/{month}/{year}"


def structurally_equal(base, target, path="root"):
    if type(base) is not type(target):
        raise ValueError(f"Translation type mismatch: {path}")
    if isinstance(base, dict):
        if base.keys() != target.keys():
            raise ValueError(f"Translation keys mismatch: {path}")
        for key in base:
            structurally_equal(base[key], target[key], path + "." + key)
    elif isinstance(base, list):
        if len(base) != len(target):
            raise ValueError(f"Translation list length mismatch: {path}")
        for index, (a, b) in enumerate(zip(base, target)):
            structurally_equal(a, b, f"{path}[{index}]")


class Site:
    def __init__(self, content, sources, certificates, config):
        self.content, self.sources, self.certificates, self.config = content, sources, certificates, config
        self.base = config.get("base_url", "").rstrip("/")
        self.production = config.get("mode") == "production"
        self.language = "pt"
        self.page_key = "home"
        self.current_override = None
        self.source_titles = json.loads((ROOT / "content/source-titles.json").read_text())

    @property
    def data(self):
        return self.content[self.language]

    @property
    def ui(self):
        return self.data["ui"]

    @property
    def current(self):
        return self.current_override if self.current_override is not None else route(self.language, self.page_key)

    def href(self, page, language=None, fragment=""):
        return relative(self.current, route(language or self.language, page)) + ("#" + fragment if fragment else "")

    def asset(self, name):
        return relative(self.current, "assets/" + name)

    def url(self, page, language=None):
        return self.base + "/" + route(language or self.language, page)

    def page_title(self, page):
        if page == "sitemap": return self.ui["sitemap"]
        if page == "404": return self.ui["notFoundTitle"]
        return self.data["pages"][page]["title"]

    def link(self, page, label=None, css="text-link", fragment=""):
        return f'<a class="{esc(css)}" href="{esc(self.href(page, fragment=fragment))}">{esc(label or self.page_title(page))}{icon("arrow-right")}</a>'

    def source_title(self, source):
        return self.source_titles[source][list(LANGUAGES).index(self.language)]

    def external(self, source, label=None, css="text-link"):
        item = self.sources[source]
        text = label or self.ui["sourceLink"]
        return f'<a class="{esc(css)}" href="{esc(item["url"])}" target="_blank" rel="noopener noreferrer">{esc(text)}{icon()}<span class="sr-only"> ({esc(self.ui["newTab"])})</span></a>'

    def head(self, page):
        title = page.get("seoTitle", page["title"])
        description = page.get("description", "")
        robots = "index, follow, max-image-preview:large" if self.production and self.page_key != "404" else "noindex, follow"
        seo = ""
        if self.base:
            seo += f'<link rel="canonical" href="{esc(self.url(self.page_key))}">\n'
            if self.page_key != "404":
                for lang, content in self.content.items():
                    seo += f'<link rel="alternate" hreflang="{lang}" href="{esc(self.url(self.page_key, lang))}">\n'
                seo += f'<link rel="alternate" hreflang="x-default" href="{esc(self.url(self.page_key, "pt"))}">\n'
            seo += f'<meta property="og:url" content="{esc(self.url(self.page_key))}">\n'
            seo += f'<meta property="og:image" content="{esc(self.base + "/assets/social.jpg")}">\n'
        seo += f'<meta property="og:type" content="website"><meta property="og:site_name" content="ARSOPI"><meta property="og:locale" content="{esc(self.data["locale"].replace("-", "_"))}">\n'
        seo += f'<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(description)}">\n'
        seo += '<meta name="twitter:card" content="summary_large_image">\n'
        schema = []
        if self.base and self.page_key != "404":
            organization = {"@type": "Organization", "@id": self.base + "/#organization", "name": "ARSOPI", "legalName": "Arsopi — Indústrias Metalúrgicas Arlindo S. Pinho, Lda.", "url": self.base + "/", "logo": self.base + "/assets/arsopi-logo.png", "foundingDate": "1942", "email": "arsopi@arsopi.pt", "telephone": "+351256426100", "address": {"@type": "PostalAddress", "streetAddress": "Relva, Vila Chã", "postalCode": "3730-954", "addressLocality": "Vale de Cambra", "addressCountry": "PT"}}
            schema.append(organization)
            schema.append({"@type": "WebSite", "@id": self.base + "/#website", "name": "ARSOPI", "url": self.base + "/", "publisher": {"@id": organization["@id"]}, "inLanguage": list(LANGUAGES)})
            schema.append({"@type": "WebPage", "@id": self.url(self.page_key) + "#webpage", "name": title, "description": description, "url": self.url(self.page_key), "inLanguage": self.data["locale"], "isPartOf": {"@id": self.base + "/#website"}})
            breadcrumbs = [{"@type": "ListItem", "position": 1, "name": self.ui["home"], "item": self.url("home")}]
            if self.page_key != "home": breadcrumbs.append({"@type": "ListItem", "position": 2, "name": page["title"], "item": self.url(self.page_key)})
            schema.append({"@type": "BreadcrumbList", "itemListElement": breadcrumbs})
            seo += '<script type="application/ld+json">' + dump_script({"@context": "https://schema.org", "@graph": schema}) + '</script>\n'
        stylesheet = (ROOT / "styles.css").read_bytes() + (ROOT / "site.css").read_bytes()
        css = relative(self.current, "site.css") + "?v=" + hashlib.sha256(stylesheet).hexdigest()[:12]
        js = relative(self.current, "site.js") + "?v=" + hashlib.sha256((ROOT / "site.js").read_bytes()).hexdigest()[:12]
        preload = f'<link rel="preload" as="image" href="{esc(self.asset(page["image"]))}">' if self.page_key == "home" else ""
        return f'''<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(description)}">
<meta name="robots" content="{robots}"><meta name="theme-color" content="#112b3a">
{seo}<link rel="icon" href="{esc(self.asset("favicon.svg"))}" type="image/svg+xml">
<link rel="preload" href="{esc(self.asset("manrope-variable.ttf"))}" as="font" type="font/ttf" crossorigin>
{preload}<link rel="stylesheet" href="{esc(css)}"><script src="{esc(js)}" defer></script>
</head>'''

    def language_links(self):
        links = []
        for lang, name in LANGUAGES.items():
            current = ' aria-current="true"' if lang == self.language else ''
            links.append(f'<a href="{esc(self.href(self.page_key, lang))}" hreflang="{lang}" lang="{self.content[lang]["locale"]}"{current}>{name}</a>')
        return ''.join(links)

    def header(self):
        nav = []
        capacity_labels = {"pt": "Capacidade", "en": "Capabilities", "fr": "Capacité", "es": "Capacidad", "ru": "Возможности"}
        for key, label in [("company", "company"), ("food", "solutions"), ("engineering", "engineering"), ("quality", "quality")]:
            active = self.page_key == key or (key == "food" and self.page_key in ("dairy", "cip", "industrial", "foundry", "aftercare"))
            current = ' aria-current="page"' if active else ''
            if key == "food":
                choices = ''.join(f'<a href="{esc(self.href(item))}">{esc(self.data["pages"][item]["eyebrow"].capitalize())}</a>' for item in ("food", "industrial", "foundry", "aftercare"))
                nav.append(f'<details class="solutions-nav"><summary>{esc(self.ui[label])}<span aria-hidden="true">⌄</span></summary><div>{choices}</div></details>')
            else:
                text = capacity_labels[self.language] if key == "engineering" else self.ui[label]
                nav.append(f'<a href="{esc(self.href(key))}"{current}>{esc(text)}</a>')
        mobile_pages = ["home", "company", "food", "dairy", "industrial", "foundry", "engineering", "materials", "quality", "certificates", "aftercare", "contact"]
        mobile = ''.join(f'<a href="{esc(self.href(key))}"' + (' aria-current="page"' if key == self.page_key else '') + f'>{esc(self.ui["home"] if key == "home" else self.data["pages"][key]["eyebrow"].capitalize())}</a>' for key in mobile_pages)
        notice = f'<div class="launch-notice">{esc(self.ui["previewNotice"])}</div>' if not self.production else ''
        return f'''<a class="skip-link" href="#main">{esc(self.ui["skip"])}</a>{notice}
<header class="site-header" id="topo"><div class="header-inner container">
<a class="brand" href="{esc(self.href("home"))}" aria-label="ARSOPI · {esc(self.ui["home"])}"><img src="{esc(self.asset("arsopi-logo.png"))}" alt="ARSOPI" width="232" height="30"><span class="brand-caption">{esc(self.ui["brandCaption"])}</span></a>
<nav class="desktop-nav" aria-label="{esc(self.ui["navigation"])}">{''.join(nav)}</nav>
<div class="header-actions"><details class="language-nav"><summary aria-label="{esc(self.ui["language"])}: {esc(LANGUAGES[self.language])}">{esc(LANGUAGES[self.language])}<span aria-hidden="true">⌄</span></summary><nav aria-label="{esc(self.ui["language"])}">{self.language_links()}</nav></details>
<button class="menu-toggle" type="button" aria-controls="mobile-menu" aria-expanded="false" aria-label="{esc(self.ui["menuOpen"])}" hidden><span></span><span></span></button></div></div>
<nav class="mobile-menu" id="mobile-menu" aria-label="{esc(self.ui["mobileNavigation"])}">{mobile}</nav></header>'''

    def footer(self):
        groups = [
            ("footerExplore", ["food", "dairy", "cip", "industrial", "foundry", "aftercare"]),
            ("footerTechnical", ["engineering", "materials", "quality", "certificates", "documents"]),
            ("footerCompany", ["company", "transparency", "contact", "privacy", "sitemap"]),
        ]
        lists = ''
        for label, pages in groups:
            lists += f'<div class="footer-nav"><span>{esc(self.ui[label])}</span>'
            for key in pages:
                title = self.ui["sitemap"] if key == "sitemap" else self.data["pages"][key]["eyebrow"].capitalize()
                lists += f'<a href="{esc(self.href(key))}">{esc(title)}</a>'
            lists += '</div>'
        return f'''<footer class="site-footer"><div class="container"><div class="footer-top production-footer">
<a class="footer-brand" href="{esc(self.href("home"))}"><img src="{esc(self.asset("arsopi-logo.png"))}" alt="ARSOPI" width="232" height="30"><span>{lines(self.ui["footerTagline"])}</span></a>{lists}</div>
<div class="footer-bottom"><p>{esc(self.ui["copyright"])}</p><p>{esc(self.ui["formStatus"])}</p></div></div></footer>'''

    def hero(self, page):
        if self.page_key == "home":
            return f'''<section class="hero container" id="inicio" aria-labelledby="page-title"><div class="hero-copy">
<div class="eyebrow"><span class="tiny-cross" aria-hidden="true">+</span>{esc(self.ui["heroEyebrow"])}</div>
<h1 id="page-title"><span>{esc(self.ui["heroTitle1"])}</span><span>{esc(self.ui["heroTitle2"])}</span><span class="headline-accent">{esc(self.ui["heroTitle3"])}</span></h1>
<p class="hero-description">{esc(page["intro"])}</p><div class="hero-actions"><a class="button button-primary" href="#solucoes">{esc(self.ui["explore"])}{icon()}</a>{self.link("company", self.ui["company"])}</div>
<div class="hero-origin"><span class="origin-symbol" aria-hidden="true">{icon("globe")}</span><p>{esc(self.ui["heroOrigin"])}</p></div></div>
<div class="hero-visual"><span class="hero-visual-label">ARSOPI / ENGINEERING</span><figure class="hero-image-frame"><img class="hero-image" src="{esc(self.asset(page["image"]))}" alt="{esc(page["imageAlt"])}" width="400" height="626" fetchpriority="high"><figcaption><span class="photo-cross" aria-hidden="true">+</span><span>{lines(self.ui["heroCaption"])}</span>{icon()}</figcaption></figure><div class="hero-badge"><span class="badge-cross" aria-hidden="true">+</span><span>{lines(self.ui["heroBadge"])}</span></div></div></section>'''
        image = ''
        if page.get("image"):
            image = f'<figure class="page-hero-image"><img src="{esc(self.asset(page["image"]))}" alt="{esc(page["imageAlt"])}" width="680" height="440" fetchpriority="high"></figure>'
        return f'''<div class="container"><nav class="certificate-breadcrumb" aria-label="{esc(self.ui["breadcrumb"])}"><a href="{esc(self.href("home"))}">{esc(self.ui["home"])}</a><span aria-hidden="true">/</span><span aria-current="page">{esc(page["eyebrow"])}</span></nav></div>
<section class="page-hero container {'with-image' if image else ''}" aria-labelledby="page-title"><div><div class="section-marker"><span>+</span><span>{esc(page["eyebrow"])}</span></div><h1 id="page-title">{esc(page["title"])}</h1><p class="page-lead">{esc(page["intro"])}</p>
{self.link("contact", self.ui["prepare"], "button button-primary", "pedido-tecnico") if self.page_key not in ("contact", "privacy", "sitemap", "404", "certificates") else ''}</div>{image}</section>'''

    def block(self, block, number):
        kind = block["type"]
        block_id = block.get("id", f"section-{number}")
        heading = f'<h2 id="{esc(block_id)}-title">{esc(block["title"])}</h2>'
        intro = f'<p class="section-intro">{esc(block["intro"])}</p>' if block.get("intro") else ''
        note = f'<p class="technical-note">{esc(block["note"])}</p>' if block.get("note") else ''
        body = ''
        if kind == "intro":
            is_quality_cta = self.page_key == "home" and block.get("id") == "qualidade"
            target = "certificates" if is_quality_cta else block["page"]
            label = self.certificates["messages"][self.language]["qualityLink"] if is_quality_cta else block.get("linkLabel")
            css = "button button-certificate quality-certificate-cta" if is_quality_cta else "text-link"
            body = f'<div class="editorial-intro">{heading}<div><p>{esc(block["text"])}</p>{self.link(target, label, css)}</div></div>'
        elif kind in ("cards", "links", "contacts"):
            cards = []
            for item in block["items"]:
                image = f'<img class="info-card-image" src="{esc(self.asset(item["image"]))}" alt="{esc(item["alt"])}" loading="lazy" width="680" height="300">' if item.get("image") else ''
                action = ''
                if item.get("page"): action = self.link(item["page"], self.ui["readMore"])
                elif item.get("anchor"): action = f'<a class="text-link" href="#{esc(item["anchor"])}">{esc(self.ui["readMore"])}{icon("arrow-down")}</a>'
                elif item.get("source"): action = self.external(item["source"])
                if item.get("phone"):
                    phone = re.sub(r"[^+\d]", "", item["phone"])
                    action += f'<a class="contact-detail" href="tel:{esc(phone)}">{esc(item["phone"])}</a>'
                if item.get("email"):
                    action += f'<a class="contact-detail" href="mailto:{esc(item["email"])}">{esc(item["email"])}</a>'
                cards.append(f'<article class="info-card">{image}<div class="info-card-content"><h3>{esc(item["title"])}</h3><p>{lines(item["text"])}</p>{action}</div></article>')
            body = f'<div class="section-heading">{heading}{intro}</div><div class="info-grid count-{len(cards)}">{"".join(cards)}</div>'
        elif kind in ("list", "checklist"):
            css = "checklist" if kind == "checklist" else "technical-list"
            items = ''.join(f'<li>{esc(item)}</li>' for item in block["items"])
            body = f'<div class="editorial-intro">{heading}<div>{intro}<ul class="{css}">{items}</ul>{note}</div></div>'
            note = ''
        elif kind == "table":
            headers = ''.join(f'<th scope="col">{esc(value)}</th>' for value in block["headers"])
            rows = ''.join('<tr>' + ''.join(f'<th scope="row">{esc(value)}</th>' if i == 0 else f'<td>{esc(value)}</td>' for i, value in enumerate(row)) + '</tr>' for row in block["rows"])
            body = f'{heading}{intro}<div class="table-scroll" tabindex="0" role="region" aria-labelledby="{esc(block_id)}-title"><table><caption class="sr-only">{esc(block["title"])}</caption><thead><tr>{headers}</tr></thead><tbody>{rows}</tbody></table></div>'
        elif kind == "timeline":
            items = ''.join(f'<li><span class="timeline-dot" aria-hidden="true"></span><strong>{esc(item["title"])}</strong><p>{esc(item["text"])}</p></li>' for item in block["items"])
            body = f'{heading}<ol class="timeline technical-timeline">{items}</ol>'
        elif kind == "prose":
            paragraphs = ''.join(f'<p>{esc(value)}</p>' for value in block["paragraphs"])
            body = f'<div class="editorial-intro">{heading}<div class="prose">{paragraphs}</div></div>'
        elif kind == "notice":
            body = f'<aside class="reference-callout">{icon("plus")}<div>{heading}<p>{esc(block["text"])}</p></div></aside>'
        elif kind == "download":
            body = f'<div class="download-panel">{heading}<p>{esc(block["text"])}</p><p class="file-meta">{esc(block["meta"])}</p><div class="download-actions"><a class="button button-primary" href="{esc(self.asset("documentos/" + block["file"]))}" download>{esc(self.ui["pdfDownload"])}{icon("arrow-down")}</a>{self.external(block["source"], self.ui["pdfOriginal"])}</div>{note}</div>'
            note = ''
        elif kind == "briefing":
            body = self.briefing()
        else:
            raise ValueError(f"Unknown block type {kind}")
        dark = ' dark-block' if block.get("dark") else ''
        return f'<section class="content-section{dark}" id="{esc(block_id)}" aria-labelledby="{esc(block_id)}-title"><div class="container">{body}{note}</div></section>'

    def briefing(self):
        fields = ''
        for key, kind, required, autocomplete, limit in [("name", "text", True, "name", 100), ("email", "email", True, "email", 200), ("companyField", "text", False, "organization", 160)]:
            name = "company" if key == "companyField" else key
            req = ' required aria-describedby="' + name + '-error"' if required else ''
            marker = '<span aria-hidden="true">*</span>' if required else f'<span class="optional">({esc(self.ui["optional"])})</span>'
            fields += f'<div class="field"><label for="brief-{name}">{esc(self.ui[key])} {marker}</label><input id="brief-{name}" name="{name}" type="{kind}" autocomplete="{autocomplete}" maxlength="{limit}"{req}><span id="{name}-error" class="field-error"></span></div>'
        options = f'<option value="">{esc(self.ui["selectArea"])}</option>'
        for key in ("food", "industrial", "foundry", "aftercare"):
            options += f'<option value="{key}">{esc(self.data["pages"][key]["eyebrow"].capitalize())}</option>'
        options += f'<option value="other">{esc(self.ui["other"])}</option>'
        optional = ''
        for key in ("application", "capacity", "material", "conditions", "site", "scope", "timing"):
            optional += f'<div class="field"><label for="brief-{key}">{esc(self.ui[key])}</label><input id="brief-{key}" name="{key}" maxlength="300" type="text"></div>'
        return f'''<div class="briefing-layout"><div><span class="eyebrow">{esc(self.ui["demo"])}</span><h2 id="pedido-tecnico-title">{esc(self.ui["briefingTitle"])}</h2><p class="section-intro">{esc(self.ui["briefingIntro"])}</p><p class="brief-help" id="brief-help">{esc(self.ui["briefHelpOther"])}</p></div>
<form id="briefing-form" class="contact-form" novalidate><div class="form-fields">{fields}<div class="field"><label for="brief-area">{esc(self.ui["area"])} <span aria-hidden="true">*</span></label><select id="brief-area" name="area" required aria-describedby="area-error brief-help">{options}</select><span class="field-error" id="area-error"></span></div></div>
<div class="field"><label for="brief-message">{esc(self.ui["message"])} <span aria-hidden="true">*</span></label><textarea id="brief-message" name="message" rows="5" maxlength="4000" required aria-describedby="message-error"></textarea><span id="message-error" class="field-error"></span></div>
<details class="optional-fields"><summary>{esc(self.ui["projectFields"])}</summary><div class="form-fields">{optional}</div></details>
<button type="submit" class="button button-primary" disabled>{esc(self.ui["generate"])}{icon("arrow-right")}</button><p class="form-privacy">{esc(self.ui["briefingPrivacy"])}</p>
<div id="draft-result" class="form-result" hidden><p role="status" class="draft-status">{esc(self.ui["draftReady"])}</p><p>{esc(self.ui["draftExplain"])}</p><pre id="draft-text" tabindex="0"></pre><button type="button" class="button button-primary" id="copy-draft">{esc(self.ui["copy"])}</button><p id="copy-status" role="status"></p></div></form></div>'''

    def certificate_status(self, document):
        if not document.get("expires"): return "conditional", self.ui["certificateConditional"]
        # Always describes the saved copy, never the issuer's live registry.
        if document["expires"] < date.today().isoformat(): return "historical", self.ui["certificateHistorical"]
        return "unverified", self.ui["certificateUnverified"]

    def certificate_metadata(self, document):
        values = []
        for field, key in [("issued", "certificateIssued"), ("expires", "certificateExpires"), ("revised", "certificateRevised")]:
            if document.get(field): values.append((self.ui[key], f'<time datetime="{document[field]}">{date_text(document[field], self.language)}</time>'))
        if document.get("number"): values.append((self.ui["certificateNumber"], esc(document["number"])))
        return '<dl class="certificate-metadata">' + ''.join(f'<div><dt>{esc(label)}</dt><dd>{value}</dd></div>' for label, value in values) + '</dl>'

    def certificate_library(self):
        dictionary = self.certificates["messages"][self.language]
        cards = []
        for index, document in enumerate(self.certificates["documents"], 1):
            status, label = self.certificate_status(document)
            identifier, title = document["id"], document["title"]
            original = self.asset("certificados/" + document["file"])
            thumb = self.asset("certificados/" + document["file"].replace(".jpg", "-thumb.webp"))
            description = dictionary[document["descriptionKey"]]
            note = f'<p class="certificate-note">{esc(dictionary[document["noteKey"]])}</p>' if document.get("noteKey") else ''
            cards.append(f'''<article class="certificate-card" id="certificado-{identifier}" data-document="{identifier}" data-document-status="{status}"><div class="certificate-card-top"><span class="certificate-count">{index:02} / 10</span><span class="certificate-status" data-status-kind="{'historical' if status == 'historical' else 'unverified'}">{esc(label)}</span></div>
<a class="certificate-thumb" href="{esc(original)}" data-certificate-view="{identifier}" aria-label="{esc(self.ui['certificateOpen'] + ': ' + title)}"><img src="{esc(thumb)}" alt="{esc(title)}" loading="lazy" width="280" height="360"></a>
<div class="certificate-card-body"><h3>{esc(title)}</h3><p class="certificate-description">{esc(description)}</p>{self.certificate_metadata(document)}{note}<p class="certificate-file">JPG · {round(document['bytes']/1024)} KB · {document['width']} × {document['height']} px</p>
<div class="certificate-card-actions"><a href="{esc(original)}" class="certificate-view-link" data-certificate-view="{identifier}">{esc(self.ui['certificateOpen'])}{icon('plus')}</a><a href="{esc(original)}" download="{esc(document['file'])}" aria-label="{esc(self.ui['certificateDownload'] + ': ' + title)}">{esc(self.ui['certificateDownload'])}{icon('arrow-down')}</a></div>
<div class="certificate-card-links"><a href="{esc(original)}" target="_blank" rel="noopener noreferrer">{esc(self.ui['certificateOriginal'])}<span class="sr-only"> ({esc(self.ui['newTab'])})</span></a><a href="#certificado-{identifier}">{esc(self.ui['certificatePermalink'])}<span class="sr-only">: {esc(title)}</span></a></div></div></article>''')
        return f'''<section class="content-section certificate-documents" id="certificados" aria-labelledby="certificate-list-title"><div class="container"><aside class="reference-callout">{icon('plus')}<p>{esc(self.ui['certificateWarning'])}</p></aside>
<div class="section-heading"><h2 id="certificate-list-title">{esc(self.ui['certificateList'])}</h2><p>{esc(self.ui['certificateIntro'])}</p></div>
<form class="document-filters" id="document-filters" hidden role="search"><div class="field"><label for="document-search">{esc(self.ui['filterLabel'])}</label><input id="document-search" type="search" placeholder="{esc(self.ui['filterPlaceholder'])}" autocomplete="off"></div><div class="field"><label for="document-status">{esc(self.ui['filterStatus'])}</label><select id="document-status"><option value="all">{esc(self.ui['filterAll'])}</option><option value="historical">{esc(self.ui['filterHistorical'])}</option><option value="unverified">{esc(self.ui['filterUnverified'])}</option></select></div><button class="text-link" type="reset">{esc(self.ui['clearFilters'])}</button></form><p id="document-results" role="status"></p><p id="document-empty" hidden>{esc(self.ui['noResults'])}</p><div class="certificate-grid">{''.join(cards)}</div></div></section>'''

    def certificate_dialog(self):
        return f'''<dialog id="certificate-dialog" class="certificate-dialog" aria-labelledby="certificate-dialog-title" aria-describedby="certificate-hint"><div class="certificate-dialog-heading"><div><span class="eyebrow">{esc(self.ui['documents'])}</span><h2 id="certificate-dialog-title"></h2></div><button type="button" class="dialog-close" data-close-dialog aria-label="{esc(self.ui['certificateClose'])}">{icon('close')}</button></div><div class="certificate-dialog-information"><p id="certificate-description"></p><p id="certificate-status" class="certificate-status"></p><div id="certificate-meta"></div><p id="certificate-note"></p></div><div class="certificate-toolbar"><button type="button" id="certificate-zoom" aria-pressed="false">{esc(self.ui['certificateZoom'])}</button><a id="certificate-open" href="{esc(self.asset('certificados/apcer_2015.jpg'))}" target="_blank" rel="noopener noreferrer">{esc(self.ui['certificateOriginal'])}<span class="sr-only"> ({esc(self.ui['newTab'])})</span></a><a id="certificate-download" href="{esc(self.asset('certificados/apcer_2015.jpg'))}" download>{esc(self.ui['certificateDownload'])}</a></div><p id="certificate-hint" class="certificate-viewer-hint">{esc(self.ui['certificateHint'])}</p><div class="certificate-image-viewport" id="certificate-viewport"><img id="certificate-image" alt=""><p id="certificate-error" hidden>{esc(self.ui['certificateError'])}</p></div></dialog>'''

    def page(self, key, language):
        self.page_key, self.language = key, language
        if key in ("404", "sitemap"):
            page = {"title": self.ui["notFoundTitle"] if key == "404" else self.ui["sitemapTitle"], "intro": self.ui["notFoundIntro"] if key == "404" else self.ui["sitemapIntro"], "description": self.ui["notFoundIntro"] if key == "404" else self.ui["sitemapIntro"], "eyebrow": "404" if key == "404" else self.ui["sitemap"], "blocks": []}
        else:
            page = self.data["pages"][key]
        content = self.hero(page)
        if key == "certificates": content += self.certificate_library()
        for index, block in enumerate(page["blocks"], 1):
            if key == "company" and block["type"] == "timeline":
                block = {**block, "id": "historia"}
            content += self.block(block, index)
        if key in ("404", "sitemap"):
            entries = ''.join(f'<li><a href="{esc(self.href(item))}">{esc(self.page_title(item))}{icon("arrow-right")}</a></li>' for item in self.data["pages"])
            content += f'<section class="content-section"><div class="container"><ul class="site-map">{entries}</ul></div></section>'
        if page.get("faqs"):
            faqs = ''.join(f'<details><summary>{esc(item["question"])}</summary><p>{esc(item["answer"])}</p></details>' for item in page["faqs"])
            content += f'<section class="content-section"><div class="container faq-layout"><h2>{esc(self.ui["faq"])}</h2><div class="faq-list">{faqs}</div></div></section>'
        if page.get("related"):
            links = ''.join('<li>' + self.link(item) + '</li>' for item in page["related"])
            content += f'<section class="content-section related-section"><div class="container"><span class="eyebrow">{esc(self.ui["related"])}</span><ul class="related-links">{links}</ul></div></section>'
        if page.get("sources"):
            links = ''.join(f'<li>{self.external(source, self.source_title(source))}</li>' for source in page["sources"])
            content += f'<section class="source-section container"><details><summary>{esc(self.ui["sourceHeading"])}</summary><p>{esc(self.ui["sourceIntro"])}</p><p>{esc(self.ui["reviewed"])}</p><ul>{links}</ul></details></section>'
        runtime = {"language": language, "locale": self.data["locale"], "page": key, "ui": self.ui, "areas": {area: self.data["pages"][area]["eyebrow"].capitalize() for area in ("food", "industrial", "foundry", "aftercare")}, "languagePaths": {lang: self.href(key, lang) for lang in LANGUAGES}, "certificatePath": self.href("certificates"), "legacyPaths": {"contactos": self.href("contact", fragment="pedido-tecnico"), "historia": self.href("company", fragment="historia")}}
        if key == "certificates":
            runtime["certificates"] = []
            for document in self.certificates["documents"]:
                dictionary = self.certificates["messages"][language]
                status, label = self.certificate_status(document)
                runtime["certificates"].append({**document, "src": self.asset("certificados/" + document["file"]), "description": dictionary[document["descriptionKey"]], "note": dictionary.get(document.get("noteKey"), ""), "status": status, "statusLabel": label})
        dialog = self.certificate_dialog() if key == "certificates" else ''
        return f'''<!doctype html>
<html lang="{esc(self.data['locale'])}">{self.head(page)}<body class="technical-site" data-page="{key}">{self.header()}<main id="main">{content}</main>{self.footer()}{dialog}<script type="application/json" id="site-data">{dump_script(runtime)}</script></body></html>\n'''


def make_alias(target):
    # Netlify Pretty URLs can expose certificados.html at /certificados/.
    # Origin-absolute paths remain valid for either entry point.
    target = "/" + target.lstrip("/")
    return f'''<!doctype html><html lang="pt-PT"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,follow"><title>ARSOPI</title><link rel="canonical" href="{esc(target)}"><script src="/legacy.js" defer></script></head><body data-legacy-target="{esc(target)}"><main><h1>ARSOPI</h1><p><a href="{esc(target)}">Continuar · Continue · Continuer · Continuar · Продолжить</a></p></main></body></html>'''


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=("preview", "production"))
    parser.add_argument("--base-url")
    parser.add_argument("--output", default="public")
    args = parser.parse_args()
    config = json.loads((ROOT / "site.config.json").read_text())
    if args.mode: config["mode"] = args.mode
    if args.base_url is not None: config["base_url"] = args.base_url.rstrip("/")
    base = config.get("base_url", "")
    if base:
        try:
            base = normalize_https_origin(base)
        except ValueError as error:
            raise SystemExit(str(error)) from None
        config["base_url"] = base
        host = urlsplit(base).hostname
        if host in ("localhost", "127.0.0.1", "example.com", "example.org") or host.endswith(".invalid"):
            raise SystemExit("Use the actual authorized public origin, not a placeholder")
    if config["mode"] == "production" and not base:
        raise SystemExit("Production requires the final HTTPS base URL; preview remains noindex")
    output = (ROOT / args.output).resolve()
    if output == ROOT or ROOT not in output.parents or output.name not in ("public", "public-production", "build-preview"):
        raise SystemExit("Refusing to overwrite a non-build directory")
    content = {lang: json.loads((ROOT / "content" / f"{lang}.json").read_text()) for lang in LANGUAGES}
    for lang, translated in content.items():
        structurally_equal(content["pt"], translated)
        if set(translated["pages"]) != set(content["pt"]["pages"]): raise SystemExit("Page mismatch")
    sources = json.loads((ROOT / "content" / "sources.json").read_text())
    certificate_source = (ROOT / "certificates.js").read_text().split("window.arsopiCertificates = ", 1)[1].strip().removesuffix(";")
    certificates = json.loads(certificate_source)
    manifests = json.loads((ROOT / "assets/certificados/origens.json").read_text())["documents"]
    for item in manifests:
        file = ROOT / "assets/certificados" / item["file"]
        if hashlib.sha256(file.read_bytes()).hexdigest() != item["sha256"]:
            raise SystemExit("Original document hash mismatch: " + item["file"])
    if output.exists():
        marker = output / ".arsopi-generated"
        if not marker.is_file(): raise SystemExit("Build directory lacks its generated marker; inspect before deleting")
        shutil.rmtree(output)
    output.mkdir(parents=True)
    (output / ".arsopi-generated").write_text("Generated by build.py. Do not edit.\n")
    site = Site(content, sources, certificates, config)
    public_files = []
    def write(path, value):
        destination = output / path
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(value, encoding="utf-8")
        public_files.append(path)
    for language in LANGUAGES:
        for key in ROUTES:
            write(route(language, key) + "index.html", site.page(key, language))
    site.current_override = "/"
    write("404.html", site.page("404", "pt"))
    # The root is readable without JavaScript; canonical points to the PT version.
    write("index.html", site.page("home", "pt"))
    site.current_override = None
    write("certificados.html", make_alias("pt/certificados/"))
    write("legacy.js", (ROOT / "legacy.js").read_text())
    write("site.js", (ROOT / "site.js").read_text())
    write("site.css", (ROOT / "styles.css").read_text() + "\n" + (ROOT / "site.css").read_text())
    asset_names = list(STATIC_ASSETS)
    for doc in certificates["documents"]:
        asset_names.extend(["certificados/" + doc["file"], "certificados/" + doc["file"].replace(".jpg", "-thumb.webp")])
    for asset in asset_names:
        source = ROOT / "assets" / asset
        if not source.is_file(): raise SystemExit("Missing public asset: " + asset)
        destination = output / "assets" / asset
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, destination)
        public_files.append("assets/" + asset)
    robots = "User-agent: *\nDisallow:\n"
    sitemap = []
    if base:
        robots += f"Sitemap: {base}/sitemap.xml\n"
        for lang in LANGUAGES:
            for key in ROUTES:
                if key == "404": continue
                path = base + "/" + route(lang, key)
                alternatives = ''.join(f'<xhtml:link rel="alternate" hreflang="{other}" href="{xml_escape(base + "/" + route(other, key))}"/>' for other in LANGUAGES)
                alternatives += f'<xhtml:link rel="alternate" hreflang="x-default" href="{xml_escape(base + "/" + route("pt", key))}"/>'
                sitemap.append(f'<url><loc>{xml_escape(path)}</loc>{alternatives}</url>')
    write("robots.txt", robots)
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">' + ''.join(sitemap) + '</urlset>\n')
    indexing = '' if site.production else '  X-Robots-Tag: noindex, follow\n'
    write("_headers", "/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: DENY\n  Permissions-Policy: camera=(), microphone=(), geolocation=()\n  Content-Security-Policy: default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self'; font-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'self'; frame-ancestors 'none'; form-action 'none'\n" + indexing + "/404.html\n  X-Robots-Tag: noindex, follow\n/assets/certificados/*\n  X-Robots-Tag: noindex\n/assets/documentos/*\n  X-Robots-Tag: noindex\n")
    # Existing HTML aliases preserve query languages and fragments; forced rules only
    # apply to paths that do not need that client-side legacy migration.
    write("_redirects", "# Localized error pages retain a real 404 status.\n/pt/404/ /pt/404/index.html 404!\n/en/404/ /en/404/index.html 404!\n/fr/404/ /fr/404/index.html 404!\n/es/404/ /es/404/index.html 404!\n/ru/404/ /ru/404/index.html 404!\n/* /404.html 404\n")
    build_manifest = {"mode": config["mode"], "base_url": base, "languages": list(LANGUAGES), "pages": len(LANGUAGES) * len(ROUTES), "files": sorted(public_files), "sha256": {name: hashlib.sha256((output / name).read_bytes()).hexdigest() for name in public_files}}
    (ROOT / "build-manifest.json").write_text(json.dumps(build_manifest, ensure_ascii=False, indent=2) + "\n")
    print(f"Built {build_manifest['pages']} localized pages and {len(public_files)} public files in {output}")
    print(f"Mode: {config['mode']}; base URL: {base or '(not set; noindex preview only)'}")


if __name__ == "__main__":
    main()
