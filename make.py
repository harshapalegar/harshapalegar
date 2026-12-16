#!/usr/bin/env python3
"""Builds the animated SVGs for the GitHub profile README (pixel style of PixelZen).

SVGs shown through <img> on GitHub can't load fonts or scripts, so the pixel font (VT323, OFL, subset) is embedded as
base64 and every animation is SMIL or CSS keyframes.
"""
import base64
import pathlib

HERE = pathlib.Path(__file__).parent
FONT = base64.b64encode((HERE / "assets/vt323.woff2").read_bytes()).decode()
ADV = 0.4  # VT323 advance width, in em

SKY, LILAC, PINK, AMBER, MINT = "#5CCCF9", "#A99BF0", "#FF8FC8", "#D97757", "#46E0A0"
BG0, BG1 = "#06080e", "#0e1322"

STYLE = f"""
@font-face {{ font-family: 'VT'; src: url(data:font/woff2;base64,{FONT}) format('woff2'); }}
text {{ font-family: 'VT', ui-monospace, Menlo, monospace; }}
@keyframes twinkle {{ 0%,100% {{ opacity: .15 }} 50% {{ opacity: .9 }} }}
@keyframes blink {{ 0%,49% {{ opacity: 1 }} 50%,100% {{ opacity: 0 }} }}
@keyframes band {{ from {{ transform: translateX(0) }} to {{ transform: translateX(-96px) }} }}
@keyframes bar {{ 0%,100% {{ transform: scaleY(.25) }} 50% {{ transform: scaleY(1) }} }}
.star {{ animation: twinkle 3.2s ease-in-out infinite; }}
.caret {{ animation: blink 1s steps(1) infinite; }}
.band {{ animation: band 4s linear infinite; }}
.bar {{ transform-box: fill-box; transform-origin: center; animation: bar .9s ease-in-out infinite; }}
"""


def zen(x, y, s=1.0, float_=True, look=True):
    """Zen, the cloud with eyes: soft gradient body, pink belly, blinking eyes that look around."""
    blink = (
        '<animateTransform attributeName="transform" type="scale" additive="sum" dur="4.6s" repeatCount="indefinite"'
        ' keyTimes="0;0.9;0.93;0.96;1" values="1 1;1 1;1 0.08;1 1;1 1"/>'
    )
    peek = (
        '<animateTransform attributeName="transform" type="translate" dur="7s" repeatCount="indefinite"'
        ' keyTimes="0;0.2;0.3;0.55;0.65;1" values="0 0;0 0;5 -1;5 -1;-4 1;0 0"/>'
        if look
        else ""
    )
    bob = (
        '<animateTransform attributeName="transform" type="translate" additive="sum" dur="3.6s" repeatCount="indefinite"'
        ' keyTimes="0;0.5;1" values="0 0;0 -7;0 0" calcMode="spline" keySplines=".45 0 .55 1;.45 0 .55 1"/>'
        if float_
        else ""
    )

    def eye(cx):
        return (
            f'<g transform="translate({cx} 0)"><g>{blink}'
            '<ellipse rx="15" ry="18" fill="#fff"/>'
            f'<g>{peek}<ellipse cx="2" cy="2" rx="8" ry="10" fill="#0b0f1a"/>'
            '<ellipse cx="5" cy="-3" rx="2.6" ry="3.2" fill="#fff" opacity=".9"/></g></g></g>'
        )

    return f"""
<g transform="translate({x} {y}) scale({s})"><g>{bob}
  <ellipse cx="0" cy="92" rx="70" ry="9" fill="#000" opacity=".35"/>
  <g filter="url(#soft)">
    <circle cx="-48" cy="22" r="44" fill="url(#zenBody)"/>
    <circle cx="6" cy="-6" r="60" fill="url(#zenBody)"/>
    <circle cx="56" cy="24" r="42" fill="url(#zenBody)"/>
    <rect x="-86" y="20" width="176" height="66" rx="33" fill="url(#zenBody)"/>
    <rect x="-86" y="20" width="176" height="66" rx="33" fill="url(#zenBelly)"/>
  </g>
  <ellipse cx="-14" cy="-30" rx="30" ry="14" fill="#fff" opacity=".22"/>
  <g transform="translate(0 30)">{eye(-24)}{eye(26)}</g>
</g></g>"""


DEFS = f"""
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{BG0}"/><stop offset="1" stop-color="{BG1}"/></linearGradient>
  <radialGradient id="zenBody" cx=".35" cy=".25" r=".9"><stop offset="0" stop-color="#c9f0ff"/><stop offset=".45" stop-color="{SKY}"/><stop offset="1" stop-color="#6f8cf5"/></radialGradient>
  <linearGradient id="zenBelly" x1="0" y1="0" x2="0" y2="1"><stop offset=".2" stop-color="{PINK}" stop-opacity="0"/><stop offset="1" stop-color="{PINK}" stop-opacity=".85"/></linearGradient>
  <linearGradient id="name" x1="0" y1="0" x2="1" y2="0" gradientUnits="objectBoundingBox">
    <stop offset="0" stop-color="{SKY}"><animate attributeName="stop-color" dur="8s" repeatCount="indefinite" values="{SKY};{LILAC};{PINK};{SKY}"/></stop>
    <stop offset=".5" stop-color="{LILAC}"><animate attributeName="stop-color" dur="8s" repeatCount="indefinite" values="{LILAC};{PINK};{SKY};{LILAC}"/></stop>
    <stop offset="1" stop-color="{PINK}"><animate attributeName="stop-color" dur="8s" repeatCount="indefinite" values="{PINK};{SKY};{LILAC};{PINK}"/></stop>
  </linearGradient>
  <filter id="soft" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation=".6"/></filter>
  <filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"/></filter>
  <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#ffffff" stroke-opacity=".035"/></pattern>
</defs>"""


def stars(w, h, n, seed=7):
    import random

    r = random.Random(seed)
    out = []
    for i in range(n):
        x, y = r.randrange(10, w - 10) // 4 * 4, r.randrange(10, h - 10) // 4 * 4
        c = r.choice([SKY, LILAC, PINK, "#ffffff"])
        out.append(
            f'<rect class="star" x="{x}" y="{y}" width="4" height="4" fill="{c}" style="animation-delay:-{r.random() * 3.2:.2f}s"/>'
        )
    return "".join(out)


def band(y, w):
    cols = [SKY, LILAC, PINK, AMBER, MINT, "#2a3350"]
    cells = "".join(
        f'<rect x="{i * 16}" y="0" width="16" height="8" fill="{cols[i % 6]}"/>' for i in range(w // 16 + 12)
    )
    return f'<g transform="translate(0 {y})"><g class="band">{cells}</g></g>'


def typed(x, y, lines, size, color, period):
    """Lines typed out one after another with a block caret, each held, then wiped; loops every `period` seconds."""
    n = len(lines)
    slot = period / n
    out = []
    for i, line in enumerate(lines):
        w = len(line) * size * ADV
        t0, t1, t2, t3 = i * slot, i * slot + slot * 0.45, i * slot + slot * 0.92, (i + 1) * slot
        kt = [0, t0, t1, t2, t3, period]
        kt = ";".join(f"{v / period:.4f}" for v in kt)
        widths = f"0;0;{w:.0f};{w:.0f};0;0"
        vis = f"0;1;1;1;0;0"
        cid = f"clip{i}{y}"
        out.append(
            f'<clipPath id="{cid}"><rect x="{x}" y="{y - size}" height="{size * 1.4}" width="0">'
            f'<animate attributeName="width" dur="{period}s" repeatCount="indefinite" keyTimes="{kt}" values="{widths}" calcMode="linear"/></rect></clipPath>'
            f'<g opacity="0"><animate attributeName="opacity" dur="{period}s" repeatCount="indefinite" keyTimes="{kt}" values="{vis}" calcMode="discrete"/>'
            f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" clip-path="url(#{cid})">{line}</text>'
            f'<rect class="caret" y="{y - size * 0.72}" width="{size * 0.4:.0f}" height="{size * 0.8:.0f}" fill="{color}">'
            f'<animate attributeName="x" dur="{period}s" repeatCount="indefinite" keyTimes="{kt}" values="{x};{x};{x + w:.0f};{x + w:.0f};{x};{x}"/></rect></g>'
        )
    return "".join(out)


def notch(cx, period=10):
    """The MacBook notch opening into Zen's strip, then closing again."""
    closed, opened = 200, 600
    kt = "0;0.1;0.16;0.84;0.9;1"
    ws = f"{closed};{closed};{opened};{opened};{closed};{closed}"
    xs = f"{cx - closed / 2};{cx - closed / 2};{cx - opened / 2};{cx - opened / 2};{cx - closed / 2};{cx - closed / 2}"
    fade = (
        f'<animate attributeName="opacity" dur="{period}s" repeatCount="indefinite" keyTimes="0;0.15;0.2;0.8;0.85;1" values="0;0;1;1;0;0"/>'
    )
    bars = "".join(
        f'<rect class="bar" x="{cx + 210 + i * 9}" y="10" width="5" height="22" rx="2" fill="{c}" style="animation-delay:-{i * 0.17:.2f}s"/>'
        for i, c in enumerate([SKY, LILAC, PINK, LILAC, SKY])
    )
    return f"""
<g>
  <rect y="-30" height="72" rx="22" fill="#000" stroke="#ffffff" stroke-opacity=".06">
    <animate attributeName="width" dur="{period}s" repeatCount="indefinite" keyTimes="{kt}" values="{ws}" calcMode="spline" keySplines="0 0 1 1;.3 0 .2 1;0 0 1 1;.3 0 .2 1;0 0 1 1"/>
    <animate attributeName="x" dur="{period}s" repeatCount="indefinite" keyTimes="{kt}" values="{xs}" calcMode="spline" keySplines="0 0 1 1;.3 0 .2 1;0 0 1 1;.3 0 .2 1;0 0 1 1"/>
  </rect>
  <g opacity="0">{fade}
    {zen(cx - 262, 14, 0.14, float_=False, look=False)}
    <circle cx="{cx - 236}" cy="21" r="3" fill="{MINT}"><animate attributeName="opacity" dur="1.4s" repeatCount="indefinite" values="1;.3;1"/></circle>
    <text x="{cx - 222}" y="28" font-size="22" fill="#e8ecff">Hold Option. Zen does the rest.</text>
    {bars}
  </g>
</g>"""


def banner():
    w, h = 1200, 380
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Harsha Palegar, building PixelZen">
<style>{STYLE}</style>{DEFS}
<clipPath id="card"><rect width="{w}" height="{h}" rx="22"/></clipPath>
<g clip-path="url(#card)">
  <rect width="{w}" height="{h}" fill="url(#bg)"/>
  <rect width="{w}" height="{h}" fill="url(#grid)"/>
  <circle cx="1000" cy="230" r="150" fill="{SKY}" opacity=".16" filter="url(#glow)"/>
  <circle cx="1060" cy="300" r="110" fill="{PINK}" opacity=".12" filter="url(#glow)"/>
  {stars(w, h - 20, 46)}
  {notch(w / 2)}
  <text x="72" y="150" font-size="26" fill="#7f8bb0" letter-spacing="2">HI, I'M</text>
  <text x="68" y="232" font-size="104" fill="url(#name)">Harsha Palegar</text>
  {typed(74, 292, ["> building PixelZen, a voice assistant in your Mac's notch", "> Swift · TypeScript · on-device speech · Cloudflare", "> free and open source, AGPL-3.0. come build with me"], 30, "#cfd6ee", 15)}
  {zen(1010, 205, 1.05)}
  {band(h - 8, w)}
</g>
<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="22" fill="none" stroke="#ffffff" stroke-opacity=".08"/>
</svg>"""


def pointer_arrow():
    # Zen's pixel pointer (12×18 grid, the same shape the app draws), cell 2.2 pt, tip at 0,0.
    rows = [
        "O...........", "OO..........", "OWO.........", "OWWO........", "OWWWO.......", "OWWWWO......",
        "OWWWWWO.....", "OWWWWWWO....", "OWWWWWWWO...", "OWWWWWWWWO..", "OWWWWWWWWWO.", "OWWWWWWOOOOO",
        "OWWWOWWO....", "OWWOOWWO....", "OWO..OWWO...", "OO...OWWO...", "O.....OWWO..", "......OOO...",
    ]
    c = 2.2
    cells = []
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch != ".":
                cells.append(
                    f'<rect x="{x * c:.1f}" y="{y * c:.1f}" width="{c + .2:.1f}" height="{c + .2:.1f}" fill="{"#11152a" if ch == "O" else "#ffffff"}"/>'
                )
    return "".join(cells)


def demo():
    """Zen's own pointer gliding to a toolbar button, pressing it, and the notch strip saying what it does."""
    w, h, P = 1200, 340, 9
    win_x, win_y, win_w, win_h = 250, 70, 700, 240
    btns = [("B", "Bold"), ("I", "Italic"), ("U", "Underline")]
    bx = [win_x + 40 + i * 58 for i in range(3)]
    by = win_y + 52
    # Path: start → B (press at 0.30) → I (press at 0.62) → rest
    pts = [(win_x + 520, win_y + 190), (bx[0] + 22, by + 20), (bx[0] + 22, by + 20), (bx[1] + 22, by + 20), (bx[1] + 22, by + 20), (win_x + 520, win_y + 190)]
    kt = "0;0.2;0.38;0.52;0.75;1"
    vals = ";".join(f"{x} {y}" for x, y in pts)
    spl = ";".join([".4 0 .2 1"] * 5)

    def pressed(i, t_on):
        return (
            f'<rect x="{bx[i]}" y="{by}" width="44" height="40" rx="9" fill="{SKY}" opacity="0">'
            f'<animate attributeName="opacity" dur="{P}s" repeatCount="indefinite" keyTimes="0;{t_on};{t_on + .02};0.95;1" values="0;0;.9;.9;0" calcMode="linear"/></rect>'
        )

    def ripple(i, t_on):
        cx, cy = bx[i] + 22, by + 20
        return (
            f'<circle cx="{cx}" cy="{cy}" r="4" fill="none" stroke="{AMBER}" stroke-width="3" opacity="0">'
            f'<animate attributeName="r" dur="{P}s" repeatCount="indefinite" keyTimes="0;{t_on};{t_on + .07};1" values="4;4;34;34"/>'
            f'<animate attributeName="opacity" dur="{P}s" repeatCount="indefinite" keyTimes="0;{t_on};{t_on + .01};{t_on + .07};1" values="0;0;1;0;0"/></circle>'
            f'<rect x="{bx[i] - 5}" y="{by - 5}" width="54" height="50" rx="12" fill="none" stroke="{AMBER}" stroke-width="2.5" stroke-dasharray="6 5" opacity="0">'
            f'<animate attributeName="opacity" dur="{P}s" repeatCount="indefinite" keyTimes="0;{t_on - .1:.2f};{t_on - .08:.2f};{t_on};{t_on + .03:.2f};1" values="0;0;1;1;0;0"/></rect>'
        )

    def strip(text, t0, t1):
        return (
            f'<g opacity="0"><animate attributeName="opacity" dur="{P}s" repeatCount="indefinite" keyTimes="0;{t0};{t0 + .02:.2f};{t1};{t1 + .02:.2f};1" values="0;0;1;1;0;0"/>'
            f'<text x="{w / 2 + 40}" y="32" font-size="22" fill="#e8ecff" text-anchor="end">{text}</text></g>'
        )

    lines = "".join(
        f'<rect x="{win_x + 40}" y="{win_y + 120 + i * 24}" width="{[520, 470, 560, 300][i]}" height="10" rx="5" fill="#ffffff" opacity=".08"/>'
        for i in range(4)
    )
    tb = "".join(
        f'<rect x="{bx[i]}" y="{by}" width="44" height="40" rx="9" fill="#ffffff" opacity=".06"/>' for i in range(3)
    )
    labels = "".join(
        f'<text x="{bx[i] + 22}" y="{by + 29}" font-size="28" fill="#e8ecff" text-anchor="middle">{b}</text>'
        for i, (b, _) in enumerate(btns)
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Zen's own pointer gliding to the Bold button and pressing it">
<style>{STYLE}</style>{DEFS}
<clipPath id="card"><rect width="{w}" height="{h}" rx="22"/></clipPath>
<g clip-path="url(#card)">
  <rect width="{w}" height="{h}" fill="url(#bg)"/>
  <rect width="{w}" height="{h}" fill="url(#grid)"/>
  <rect x="0" y="0" width="{w}" height="{h}" fill="none" stroke="{SKY}" stroke-width="6" opacity=".0">
    <animate attributeName="opacity" dur="{P}s" repeatCount="indefinite" keyTimes="0;0.08;0.14;0.8;0.88;1" values="0;0;.35;.35;0;0"/></rect>
  <rect x="{w / 2 - 230}" y="-30" width="460" height="74" rx="22" fill="#000"/>
  {zen(w / 2 - 200, 15, 0.14, float_=False, look=False)}
  {strip("Pressing Bold", .12, .45)}{strip("Pressing Italic", .47, .78)}{strip("Done", .8, .93)}
  <rect x="{w / 2 + 160}" y="13" width="24" height="24" rx="12" fill="#ffffff" opacity=".14"/><rect x="{w / 2 + 166}" y="19" width="12" height="12" rx="2" fill="#fff"/>
  <rect x="{win_x}" y="{win_y}" width="{win_w}" height="{win_h}" rx="16" fill="#151b2e" stroke="#ffffff" stroke-opacity=".1"/>
  <circle cx="{win_x + 22}" cy="{win_y + 22}" r="6" fill="#ff5f57"/><circle cx="{win_x + 42}" cy="{win_y + 22}" r="6" fill="#febc2e"/><circle cx="{win_x + 62}" cy="{win_y + 22}" r="6" fill="#28c840"/>
  <text x="{win_x + win_w / 2}" y="{win_y + 28}" font-size="20" fill="#7f8bb0" text-anchor="middle">notes.txt</text>
  {tb}{pressed(0, .30)}{pressed(1, .64)}{labels}{ripple(0, .30)}{ripple(1, .64)}
  {lines}
  <text x="{win_x + 40}" y="{win_y + 222}" font-size="22" fill="#7f8bb0">"make it bold and italic"</text>
  <g>
    <animateTransform attributeName="transform" type="translate" dur="{P}s" repeatCount="indefinite" keyTimes="{kt}" values="{vals}" calcMode="spline" keySplines="{spl}"/>
    <g transform="translate(26 30)">{zen(0, 0, 0.17, float_=True, look=False)}</g>
    {pointer_arrow()}
  </g>
  <text x="70" y="{h - 40}" font-size="24" fill="#cfd6ee">Zen's own pointer.</text>
  <text x="70" y="{h - 14}" font-size="20" fill="#7f8bb0">New in PixelZen 1.5</text>
  <text x="{w - 70}" y="{h - 40}" font-size="24" fill="#cfd6ee" text-anchor="end">Move your mouse,</text>
  <text x="{w - 70}" y="{h - 14}" font-size="20" fill="#7f8bb0" text-anchor="end">and it hands you control.</text>
</g>
<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="22" fill="none" stroke="#ffffff" stroke-opacity=".08"/>
</svg>"""


def footer():
    w, h = 1200, 60
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="">
<style>{STYLE}</style>{DEFS}
<clipPath id="card"><rect width="{w}" height="{h}" rx="12"/></clipPath>
<g clip-path="url(#card)">
  <rect width="{w}" height="{h}" fill="url(#bg)"/>
  {stars(w, h, 18, seed=3)}
  <text x="{w / 2}" y="38" font-size="24" fill="#7f8bb0" text-anchor="middle">thanks for stopping by. say hi to Zen at pixelzen.app</text>
  {band(h - 8, w)}
</g></svg>"""


for name, svg in [("banner.svg", banner()), ("pointer-demo.svg", demo()), ("footer.svg", footer())]:
    (HERE / "assets" / name).write_text(svg)
    print(name, len(svg) // 1024, "KB")
