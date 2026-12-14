#!/usr/bin/env python3
"""Render index.html (English) and tr/index.html (Turkish) from content.py.

Run from anywhere:  python3 tools/build.py
Standard library only. Edit content.py, run this, commit the output.
"""
from __future__ import annotations

import datetime
import html
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
import content as C  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://mamidevs.github.io/"
NE = '<svg class="ne" viewBox="0 0 10 10" aria-hidden="true"><path d="M1.5 8.5 8.5 1.5M3 1.5h5.5V7"/></svg>'
MARK = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M5 4l6 6-6 6M12 16h4"/></svg>'
FAVICON = (
    "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E"
    "%3Crect width='32' height='32' rx='9' fill='%230a0b0c'/%3E"
    "%3Cpath d='M9 9l7 7-7 7M18 23h6' fill='none' stroke='%23a9c58a' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E"
)
AXIS_START = (2021, 1)
AXIS_END = (2027, 1)


def e(text: str) -> str:
    return html.escape(text, quote=True)


_HYPHEN = re.compile(r"[\w.']+(?:-[\w.']+)+")


def keep(markup: str) -> str:
    """Stop the browser from breaking a hyphenated term across lines."""
    return _HYPHEN.sub(lambda m: f'<span class="nb">{m.group(0)}</span>', markup)


def x(text: str) -> str:
    """Escape prose and protect its hyphenated terms."""
    return keep(e(text))


def rich(text: str) -> str:
    """Like x, but <b> marks in the content survive as emphasis."""
    return keep(e(text).replace("&lt;b&gt;", "<b>").replace("&lt;/b&gt;", "</b>"))


def parts(text: str) -> list[str]:
    return [p.strip() for p in text.split("·")]


def dotted(text: str) -> str:
    """A dot-separated list: each term stays whole and keeps its separator."""
    items = parts(text)
    return " ".join(
        f'<span class="nb">{e(p)}{"&nbsp;·" if i < len(items) - 1 else ""}</span>'
        for i, p in enumerate(items)
    )


def diagram(spec: dict, lang: str) -> str:
    """A chain of pins in the hero route's line language: wide for desktop, tall for phones."""
    label = spec["label"][lang]
    nodes = [n[lang] for n in spec["nodes"]]
    edges = [x_[lang] for x_ in spec["edges"]]
    arc = spec["arc"]
    arc_text = arc[2][lang] if arc else ""

    def pin(cx: float, cy: float) -> str:
        return f'<circle class="d-halo" cx="{cx:.0f}" cy="{cy:.0f}" r="9"/><circle class="d-pin" cx="{cx:.0f}" cy="{cy:.0f}" r="3"/>'

    # wide: left to right
    width, y = 680, 44
    step = (width - 100) / (len(nodes) - 1)
    xs = [50 + i * step for i in range(len(nodes))]
    wide = [f'<path class="d-line" pathLength="1" d="M{xs[0]:.0f} {y}H{xs[-1]:.0f}"/>']
    for i, text in enumerate(edges):
        if text:
            wide.append(f'<text class="d-edge" x="{(xs[i] + xs[i + 1]) / 2:.0f}" y="{y - 14}">{e(text)}</text>')
    if arc:
        a, b = arc[0], arc[1]
        mid = (xs[a] + xs[b]) / 2
        wide.append(f'<path class="d-arc" d="M{xs[b]:.0f} {y + 9}Q{mid:.0f} {y + 62} {xs[a]:.0f} {y + 9}"/>')
        wide.append(f'<text class="d-edge" x="{mid:.0f}" y="{y + 66}">{e(arc_text)}</text>')
    for xpos, name in zip(xs, nodes):
        wide.append(pin(xpos, y) + f'<text class="d-node" x="{xpos:.0f}" y="{y + 30}">{e(name)}</text>')
    wide_h = 122 if arc else 92

    # tall: top to bottom, labels to the right of the line
    gap, x0, top = 58, 44, 16
    ys = [top + i * gap for i in range(len(nodes))]
    tall = [f'<path class="d-line" pathLength="1" d="M{x0} {ys[0]}V{ys[-1]}"/>']
    for i, text in enumerate(edges):
        if text:
            tall.append(f'<text class="d-edge l" x="{x0 + 24}" y="{(ys[i] + ys[i + 1]) / 2 + 4:.0f}">{e(text)}</text>')
    if arc:
        a, b = arc[0], arc[1]
        mid = (ys[a] + ys[b]) / 2
        tall.append(f'<path class="d-arc" d="M{x0 - 9} {ys[b]}Q{x0 - 40} {mid:.0f} {x0 - 9} {ys[a]}"/>')
        dy = 20 if edges[a] else 4
        tall.append(f'<text class="d-edge l" x="{x0 + 24}" y="{mid + dy:.0f}">{e(arc_text)}</text>')
    for ypos, name in zip(ys, nodes):
        tall.append(pin(x0, ypos) + f'<text class="d-node l" x="{x0 + 24}" y="{ypos + 5}">{e(name)}</text>')
    tall_h = ys[-1] + 18

    return (
        f'<figure class="dia"><svg class="wide" viewBox="0 0 {width} {wide_h}" role="img" aria-label="{e(label)}">{"".join(wide)}</svg>'
        f'<svg class="tall" viewBox="0 0 300 {tall_h}" aria-hidden="true">{"".join(tall)}</svg>'
        f"<figcaption>{e(label)}</figcaption></figure>"
    )


def months(ym: tuple[int, int]) -> int:
    return (ym[0] - AXIS_START[0]) * 12 + (ym[1] - AXIS_START[1])


def page(lang: str, today: datetime.date) -> str:
    t = lambda d: d[lang]  # noqa: E731
    base = "" if lang == "en" else "../"
    en_href = "./" if lang == "en" else "../"
    tr_href = "tr/" if lang == "en" else "./"
    url = SITE if lang == "en" else SITE + "tr/"
    ext = 'target="_blank" rel="noopener" aria-describedby="ext"'

    def cur(code: str) -> str:
        return ' aria-current="page"' if code == lang else ""

    nav = "".join(f'<li><a href="#{i}">{e(t(l))}</a></li>' for i, l in C.NAV)

    # ── hero route: four systems on one path, the protocol beside it ──
    pts = [(70, 450), (220, 330), (390, 215), (540, 70)]
    nodes = []
    for n, ((px, py), (anchor, label, name)) in enumerate(zip(pts, C.HERO["nodes"])):
        # labels hang below-right of the pin, clear of the line; the last sits left so it stays in frame
        tx, ty, end = (px - 28, py - 4, ' text-anchor="end"') if n == len(pts) - 1 else (px + 26, py + 22, "")
        nodes.append(
            f'<a href="#{e(anchor)}" class="node"><circle class="halo" cx="{px}" cy="{py}" r="17"/>'
            f'<circle class="pin" cx="{px}" cy="{py}" r="5"/>'
            f'<text x="{tx}" y="{ty}" class="n1"{end}>{e(t(label))}</text>'
            f'<text x="{tx}" y="{ty + 19}" class="n2"{end}>{e(name)}</text></a>'
        )
    side_label, side_name = C.HERO["side"]
    side = (
        '<path class="side" d="M26 395C80 350 120 300 176 275S290 215 346 160 460 60 496 15"/>'
        f'<a href="#{e(side_name)}" class="node off"><circle class="halo" cx="176" cy="275" r="17"/>'
        '<circle class="pin" cx="176" cy="275" r="5"/>'
        f'<text x="148" y="262" class="n1" text-anchor="end">{e(t(side_label))}</text>'
        f'<text x="148" y="281" class="n2" text-anchor="end">{e(side_name)}</text></a>'
    )
    route = (
        f'<figure class="route" data-r style="--i:4"><svg viewBox="0 0 600 520" role="img" aria-label="{e(t(C.HERO["route"]))}">'
        f'{side}'
        '<path id="rp" class="line" pathLength="1" d="M20 500C40 480 50 465 70 450S160 350 220 330 320 270 390 215 500 130 540 70 570 30 590 5"/>'
        '<circle class="pulse" r="4"><animateMotion dur="7s" repeatCount="indefinite" keyPoints="0;1" keyTimes="0;1" calcMode="linear"><mpath href="#rp"/></animateMotion></circle>'
        f'{"".join(nodes)}</svg><figcaption>{e(t(C.HERO["route"]))}</figcaption></figure>'
    )

    # ── systems ──
    layers = []
    for g in C.SYSTEMS["groups"]:
        cards = []
        for it in g["items"]:
            facts = "".join(f"<dt>{e(k)}</dt><dd>{x(t(v))}</dd>" for k, v in it["facts"])
            if it["url"]:
                shown = it["url"].replace("https://", "")
                src = f'<p class="src"><a href="{e(it["url"])}" {ext}>{e(shown)}{NE}</a></p>'
                avail = t(C.SYSTEMS["public"])
            else:
                src = f'<p class="src">{e(t(C.SYSTEMS["private_note"]))}</p>'
                avail = t(C.SYSTEMS["private"])
            st = it["status"]
            dia = diagram(C.DIAGRAMS[it["name"]], lang) if it["name"] in C.DIAGRAMS else ""
            lead = it["name"] == "readback"  # the flagship keeps a full row and starts open
            opened = " open" if lead else ""
            cards.append(
                f'<details class="glass card{" lead" if lead else ""}" id="{e(it["name"])}" data-r{opened}><summary>'
                f'<span class="card-top"><span class="st {st}"><i></i>{e(t(C.STATUS[st]))}</span>'
                f'<span class="av">{e(avail)}</span></span>'
                f'<span class="name">{e(it["name"])}</span>'
                f'<span class="desc">{rich(t(it["desc"]))}</span>'
                f'<span class="card-foot"><span class="stack">{dotted(it["stack"])}</span>'
                f'<span class="tog"><span class="vh">{e(t(C.UI["more"]))}</span></span></span></summary>'
                f'<div class="more"><div class="more-in">{dia}<dl class="facts">{facts}</dl>{src}</div></div></details>'
            )
        layers.append(
            f'<section class="layer"><div class="layer-h" data-r="row"><h3>{e(t(g["label"]))}</h3>'
            f'<p>{e(t(g["note"]))}</p></div><div class="cards">{"".join(cards)}</div></section>'
        )

    # ── work ──
    work = "".join(
        f'<li data-r="row"><div><h3>{e(t(w["title"]))}</h3><p class="stack">{dotted(w["stack"])}</p></div>'
        f'<p class="body">{rich(t(w["body"]))}</p></li>'
        for w in C.WORK["items"]
    )

    # ── experience: a real time axis ──
    span = months(AXIS_END)
    now = min(months((today.year, today.month)) + today.day / 31, span)
    lanes = []
    for j in reversed(C.EXPERIENCE):  # oldest first, top lane
        a = months(j["start"])
        b = now if j["end"] is None else months(j["end"]) + 1
        left, width = 100 * a / span, 100 * (b - a) / span
        side = "r" if left > 50 else "l"
        live = " live" if j["end"] is None else ""
        lanes.append(
            f'<li class="lane {side}{live}" style="--l:{left:.2f}%;--w:{width:.2f}%">'
            f'<span class="lane-t"><b>{e(j["org"])}</b> <span class="nb">{e(t(j["from"]))} – {e(t(j["to"]))}</span></span>'
            f'<span class="seg"></span></li>'
        )
    years = "".join(
        f'<li style="--l:{100 * months((y, 1)) / span:.2f}%">{y}</li>' for y in range(AXIS_START[0], AXIS_END[0])
    )
    jobs = "".join(
        f'<li data-r="row"><div><h3>{e(j["org"])}</h3><p class="when"><span class="nb">{e(t(j["from"]))} – {e(t(j["to"]))}</span></p></div>'
        f'<div><p class="job">{dotted(t(j["role"]))}</p><p class="body">{x(t(j["what"]))}</p></div></li>'
        for j in C.EXPERIENCE
    )

    skills = "".join(
        f'<div data-r="chips"><dt>{e(t(k))}</dt><dd>{"".join(f"<span class=chip style=--c:{n}>{e(p)}</span>" for n, p in enumerate(parts(v)))}</dd></div>'
        for k, v in C.SKILLS
    )

    def band(key: str, lede: str = "") -> str:
        p = f"<p>{lede}</p>" if lede else ""
        return f'<header class="band-h" data-r="head"><h2><span>{e(t(C.SECTIONS[key]))}</span></h2>{p}</header>'

    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t(C.META["title"]))}</title>
<meta name="description" content="{e(t(C.META["description"]))}">
<meta name="theme-color" content="#0a0b0c">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{SITE}">
<link rel="alternate" hreflang="tr" href="{SITE}tr/">
<link rel="alternate" hreflang="x-default" href="{SITE}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(t(C.META["title"]))}">
<meta property="og:description" content="{e(t(C.META["description"]))}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}img/terrain-og.jpg">
<link rel="icon" href="{FAVICON}">
<link rel="preload" href="{base}fonts/urbanist-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{base}css/site.css">
<script>document.documentElement.classList.add("js")</script>
</head>
<body>
<a class="skip" href="#systems">{e(t(C.UI["skip"]))}</a>
<span id="ext" class="vh">{e(t(C.UI["ext"]))}</span>

<div class="scene" aria-hidden="true">
  <picture>
    <source media="(max-width: 760px) and (orientation: portrait)" srcset="{base}img/terrain-portrait.webp 1170w, {base}img/terrain-portrait-1872.webp 1872w" sizes="135vw" width="1872" height="3328">
    <img src="{base}img/terrain-1664.webp" srcset="{base}img/terrain-1664.webp 1664w, {base}img/terrain-2560.webp 2560w, {base}img/terrain-3840.webp 3840w, {base}img/terrain-5120.webp 5120w, {base}img/terrain-6656.webp 6656w" sizes="135vw" alt="" width="6656" height="3744" fetchpriority="high" decoding="async">
  </picture>
  <div class="veil"></div>
  <canvas class="flow"></canvas>
</div>

<header class="dock">
  <nav class="glass bar" aria-label="{e(t(C.UI["nav"]))}">
    <a class="mark" href="#top" aria-label="{e(t(C.UI["home"]))}">{MARK}<span>mamidevs</span></a>
    <ul>{nav}</ul>
    <div class="lang" role="group" aria-label="{e(t(C.UI["lang"]))}"><a href="{en_href}" lang="en" hreflang="en"{cur("en")}>en</a><a href="{tr_href}" lang="tr" hreflang="tr"{cur("tr")}>tr</a></div>
  </nav>
</header>

<main id="top">

  <section class="hero">
    <div class="hero-in">
      <div class="hero-copy">
        <h1><span class="ln" style="--i:0">Muhammed</span> <span class="ln" style="--i:1">Korkmaz</span></h1>
        <p class="role" data-r style="--i:2">{dotted(t(C.HERO["role"]))}</p>
        <p class="bio" data-r style="--i:3">{keep(t(C.HERO["bio"]))}</p>
        <div class="actions" data-r style="--i:4">
          <a class="btn solid" href="mailto:{C.EMAIL}">{C.EMAIL}</a>
          <a class="btn glass" href="{C.GITHUB}" {ext}>GitHub{NE}</a>
          <a class="btn glass" href="{C.LINKEDIN}" {ext}>LinkedIn{NE}</a>
        </div>
        <ul class="tags" data-r style="--i:5">
          <li class="chip"><i class="dot"></i>{e(t(C.HERO["open"]))}</li>
          <li class="chip">{e(t(C.HERO["location"]))}</li>
        </ul>
      </div>
      {route}
    </div>
  </section>

  <section class="band" id="systems">
    {band("systems", x(t(C.SYSTEMS["summary"])))}
    <div class="layers">{"".join(layers)}</div>
  </section>

  <section class="band" id="work">
    {band("work", x(t(C.WORK["intro"])))}
    <ol class="glass sheet">{work}</ol>
  </section>

  <section class="band" id="experience">
    {band("experience")}
    <div class="glass exp">
      <div class="timeline" data-r="panel" role="img" aria-label="{e(t(C.TIMELINE["label"]))}">
        <ol class="years">{years}</ol>
        <div class="tl">
          <ol class="lanes">{"".join(lanes)}</ol>
          <span class="now" style="--l:{100 * now / span:.2f}%"><i>{e(t(C.TIMELINE["today"]))}</i></span>
        </div>
      </div>
      <ul class="jobs">{jobs}</ul>
    </div>
  </section>

  <section class="band" id="skills">
    {band("skills")}
    <dl class="glass skills">{skills}</dl>
  </section>

  <section class="band last" id="contact">
    <div class="glass closing" data-r="panel">
      <h2>{e(t(C.CONTACT["echo"]))}</h2>
      <p>{e(t(C.CONTACT["note"]))}</p>
      <a class="mail" href="mailto:{C.EMAIL}">{C.EMAIL.replace("@", "<wbr>@")}</a>
      <p class="foot"><span>Muhammed Korkmaz · {e(t(C.HERO["location"]))}</span><span><a href="{C.GITHUB}" {ext}>GitHub{NE}</a><a href="{C.LINKEDIN}" {ext}>LinkedIn{NE}</a></span></p>
    </div>
  </section>

</main>
<script src="{base}js/site.js" defer onerror="document.documentElement.classList.remove('js')"></script>
</body>
</html>
"""


def main() -> None:
    today = datetime.date.today()
    (ROOT / "index.html").write_text(page("en", today), encoding="utf-8")
    (ROOT / "tr").mkdir(exist_ok=True)
    (ROOT / "tr" / "index.html").write_text(page("tr", today), encoding="utf-8")
    print("wrote index.html and tr/index.html")


if __name__ == "__main__":
    main()
