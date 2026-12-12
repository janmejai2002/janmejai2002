"""Build the SVG banner and cards used by the profile README.

Every SVG embeds a subset of Inter and JetBrains Mono (both SIL OFL 1.1) as
base64 WOFF2, so the art looks the same on every machine even though GitHub
serves it as a plain <img>. Each asset comes in a dark and a light version and
the README picks one with <picture> + prefers-color-scheme.

Usage:
    pip install fonttools brotli
    python scripts/build_assets.py            # fonts from the default paths
    INTER_DIR=... JBMONO_DIR=... python scripts/build_assets.py

Edit the copy in CARDS / HERO below and re-run. Output goes to assets/.
"""

from __future__ import annotations

import base64
import io
import os
from html import escape
from pathlib import Path

from fontTools.subset import Options, Subsetter
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"

INTER_DIR = Path(os.environ.get("INTER_DIR", "/usr/share/fonts/opentype/inter"))
JB_DIR = Path(os.environ.get("JBMONO_DIR", "/usr/share/fonts/truetype/jetbrains-mono"))

FONTS = {
    # css family -> (file, weight)
    "display": (INTER_DIR / "InterDisplay-Bold.otf", 700),
    "sans": (INTER_DIR / "Inter-Regular.otf", 400),
    "sansmed": (INTER_DIR / "Inter-SemiBold.otf", 600),
    "mono": (JB_DIR / "JetBrainsMono-Regular.ttf", 400),
    "monob": (JB_DIR / "JetBrainsMono-Bold.ttf", 700),
}

THEMES = {
    "dark": dict(
        bg="#0d1117", panel="#161b22", panel2="#0b0f14", border="#30363d",
        text="#e6edf3", muted="#8b949e", faint="#484f58",
        gold="#e3b341", goldsoft="#e3b34122", green="#3fb950", red="#f85149",
        blue="#79c0ff", dot1="#f85149", dot2="#e3b341", dot3="#3fb950",
    ),
    "light": dict(
        bg="#ffffff", panel="#f6f8fa", panel2="#f6f8fa", border="#d0d7de",
        text="#1f2328", muted="#59636e", faint="#afb8c1",
        gold="#9a6700", goldsoft="#d4a72c22", green="#1a7f37", red="#cf222e",
        blue="#0969da", dot1="#ff5f57", dot2="#febc2e", dot3="#28c840",
    ),
}

_font_cache: dict[str, TTFont] = {}


def font(key: str) -> TTFont:
    if key not in _font_cache:
        _font_cache[key] = TTFont(str(FONTS[key][0]))
    return _font_cache[key]


def width(text: str, key: str, size: float) -> float:
    f = font(key)
    cmap = f.getBestCmap()
    hmtx = f["hmtx"]
    upm = f["head"].unitsPerEm
    total = 0
    for ch in text:
        g = cmap.get(ord(ch))
        total += hmtx[g][0] if g else upm * 0.6
    return total * size / upm


def wrap(text: str, key: str, size: float, max_w: float) -> list[str]:
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if width(trial, key, size) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


class Svg:
    """Collects elements and the glyphs each font needs."""

    def __init__(self, w: int, h: int, title: str):
        self.w, self.h, self.title = w, h, title
        self.parts: list[str] = []
        self.defs: list[str] = []
        self.used: dict[str, set[str]] = {k: set() for k in FONTS}

    def text(self, x, y, s, key, size, fill, extra="", spacing=0.0):
        self.used[key].update(s)
        ls = f' letter-spacing="{spacing}"' if spacing else ""
        self.parts.append(
            f'<text x="{x:.1f}" y="{y:.1f}" font-family="{key}" font-size="{size}" '
            f'fill="{fill}"{ls} {extra}>{escape(s)}</text>'
        )

    def raw(self, s):
        self.parts.append(s)

    def fontface(self) -> str:
        css = []
        for key, chars in self.used.items():
            if not chars:
                continue
            path, weight = FONTS[key]
            opts = Options()
            opts.flavor = "woff2"
            opts.layout_features = ["kern"]  # no code ligatures: show == as typed
            opts.name_IDs = []
            opts.notdef_outline = True
            f = TTFont(str(path))
            sub = Subsetter(opts)
            sub.populate(text="".join(sorted(chars | {" "})))
            sub.subset(f)
            buf = io.BytesIO()
            f.flavor = "woff2"
            f.save(buf)
            b64 = base64.b64encode(buf.getvalue()).decode()
            css.append(
                f"@font-face{{font-family:{key};font-weight:{weight};"
                f"src:url(data:font/woff2;base64,{b64}) format('woff2')}}"
            )
        return "".join(css)

    def render(self) -> str:
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
            f'viewBox="0 0 {self.w} {self.h}" role="img" xml:space="preserve" aria-label="{escape(self.title)}">'
            f"<title>{escape(self.title)}</title>"
            f"<style>text{{white-space:pre}}{self.fontface()}</style>"
            f"<defs>{''.join(self.defs)}</defs>"
            + "".join(self.parts)
            + "</svg>"
        )


# --------------------------------------------------------------------------
# Hero banner: headline on the left, a terminal that types itself on the right
# --------------------------------------------------------------------------

HERO_TERMINAL = [
    # (kind, text, colour key)   kind: cmd = typed, out = appears
    ("cmd", "whoami", None),
    ("out", "janmejai: ML that has to work outside a notebook", "text"),
    ("cmd", "cordis verify-git --base-ref HEAD~1", None),
    ("out", "✗ test_refund.py   @pytest.mark.skip added by agent", "red"),
    ("out", "✗ test_auth.py     assert x == 120  →  assert True", "red"),
    ("out", "2 weakened tests. merge blocked.", "gold"),
    ("cmd", "ls ~/writing", None),
    ("out", "teardowns/  cost-economics/  agents-mcp/  autopsies/", "blue"),
    ("cmd", "open janmejai.in", None),
]


def hero(theme: str) -> str:
    c = THEMES[theme]
    W, H = 1280, 440
    s = Svg(W, H, "Janmejai Singh Minhas. Applied AI, written while it is still wrong.")

    s.defs.append(
        f'<pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">'
        f'<path d="M32 0H0V32" fill="none" stroke="{c["border"]}" stroke-width="0.6" opacity="0.45"/></pattern>'
        f'<linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="{c["bg"]}" stop-opacity="0"/>'
        f'<stop offset="0.55" stop-color="{c["bg"]}" stop-opacity="0.85"/><stop offset="1" stop-color="{c["bg"]}"/></linearGradient>'
    )
    s.raw(f'<rect width="{W}" height="{H}" rx="18" fill="{c["bg"]}"/>')
    s.raw(f'<rect width="{W}" height="{H}" rx="18" fill="url(#grid)"/>')
    s.raw(f'<rect width="{W}" height="{H}" rx="18" fill="url(#fade)" transform="rotate(180 {W/2} {H/2})" opacity="0.6"/>')
    s.raw(f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="18" fill="none" stroke="{c["border"]}"/>')

    # ---- left column
    x0 = 64
    s.text(x0, 92, "JANMEJAI SINGH MINHAS", "monob", 15, c["gold"], spacing=3)
    for i, line in enumerate(["Applied AI,", "written while it", "is still wrong."]):
        s.text(x0, 160 + i * 62, line, "display", 56, c["text"], spacing=-1.2)

    # kintsugi seam: a gold crack that draws itself under the headline
    crack = "M64 318 L170 315 L194 322 L262 317 L298 311 L356 320 L398 316 L470 321 L512 316 L606 319"
    s.raw(
        f'<path d="{crack}" fill="none" stroke="{c["gold"]}" stroke-width="2.4" stroke-linecap="round" '
        f'stroke-linejoin="round" stroke-dasharray="620" stroke-dashoffset="620">'
        f'<animate attributeName="stroke-dashoffset" from="620" to="0" begin="0.3s" dur="1.6s" fill="freeze" '
        f'calcMode="spline" keySplines="0.3 0 0.2 1" keyTimes="0;1"/></path>'
    )
    s.raw(
        f'<path d="{crack}" fill="none" stroke="{c["gold"]}" stroke-width="9" stroke-linecap="round" '
        f'opacity="0" stroke-linejoin="round"><animate attributeName="opacity" values="0;0.18;0.08" '
        f'begin="1.4s" dur="1.2s" fill="freeze"/></path>'
    )

    sub = "Teardowns of how companies build and pay for AI, with the numbers."
    assert width(sub, "sans", 18) < 600, width(sub, "sans", 18)
    s.text(x0, 362, sub, "sans", 18, c["muted"])
    s.text(x0, 396, "ex-Amex credit risk · medical imaging research · Gray Swan red-teamer · MBA, XLRI",
           "mono", 13, c["muted"])

    # ---- terminal
    tx, ty, tw, th = 676, 60, 548, 312
    s.raw(f'<rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="12" fill="{c["panel2"]}" stroke="{c["border"]}"/>')
    s.raw(f'<path d="M{tx} {ty+36}H{tx+tw}" stroke="{c["border"]}"/>')
    for i, col in enumerate(("dot1", "dot2", "dot3")):
        s.raw(f'<circle cx="{tx+22+i*20}" cy="{ty+18}" r="6" fill="{c[col]}"/>')
    s.text(tx + tw / 2, ty + 23, "~/janmejai — zsh", "mono", 12, c["muted"], 'text-anchor="middle"')

    fs, cw, lh = 13.5, 13.5 * 0.6, 27
    lx, ly = tx + 22, ty + 68
    t = 0.6  # seconds
    char_dt, after_cmd, out_dt = 0.045, 0.35, 0.14
    row = 0
    for idx, (kind, txt, col) in enumerate(HERO_TERMINAL):
        y = ly + row * lh
        last = idx == len(HERO_TERMINAL) - 1
        if kind == "cmd":
            s.used["monob"].add("$")
            s.raw(f'<text x="{lx:.1f}" y="{y:.1f}" font-family="monob" font-size="{fs}" fill="{c["green"]}" '
                  f'opacity="0">$<set attributeName="opacity" to="1" begin="{max(t - 0.25, 0):.2f}s"/></text>')
            x = lx + 2 * cw
            s.used["mono"].update(txt)
            n = len(txt)
            cid = f"clip{idx}"
            # discrete reveal, one character per step
            vals = ";".join(f"{k*cw:.2f}" for k in range(n + 1))
            kts = ";".join(f"{k/n:.4f}" for k in range(n + 1))
            dur = n * char_dt
            s.defs.append(
                f'<clipPath id="{cid}"><rect x="{x:.1f}" y="{y-fs:.1f}" width="0" height="{fs*1.6:.1f}">'
                f'<animate attributeName="width" values="{vals}" keyTimes="{kts}" calcMode="discrete" '
                f'begin="{t:.2f}s" dur="{dur:.2f}s" fill="freeze"/></rect></clipPath>'
            )
            s.raw(
                f'<text x="{x:.1f}" y="{y:.1f}" font-family="mono" font-size="{fs}" fill="{c["text"]}" '
                f'clip-path="url(#{cid})">{escape(txt)}</text>'
            )
            # cursor rides along while typing, then hides (or blinks forever on the last line)
            xs = ";".join(f"{x + k*cw:.2f}" for k in range(n + 1))
            end = t + dur
            cursor = (
                f'<rect x="{x:.1f}" y="{y-fs+1:.1f}" width="{cw:.1f}" height="{fs*1.25:.1f}" fill="{c["gold"]}" opacity="0">'
                f'<set attributeName="opacity" to="0.9" begin="{t:.2f}s"/>'
                f'<animate attributeName="x" values="{xs}" keyTimes="{kts}" calcMode="discrete" begin="{t:.2f}s" '
                f'dur="{dur:.2f}s" fill="freeze"/>'
            )
            if last:
                cursor += (
                    f'<animate attributeName="opacity" values="0.9;0;0.9" keyTimes="0;0.5;1" calcMode="discrete" '
                    f'begin="{end:.2f}s" dur="1.05s" repeatCount="indefinite"/>'
                )
            else:
                cursor += f'<set attributeName="opacity" to="0" begin="{end + after_cmd:.2f}s"/>'
            s.raw(cursor + "</rect>")
            t = end + after_cmd
        else:
            s.used["mono"].update(txt)
            s.raw(
                f'<text x="{lx:.1f}" y="{y:.1f}" font-family="mono" font-size="{fs}" fill="{c[col]}" opacity="0">'
                f'{escape(txt)}<set attributeName="opacity" to="1" begin="{t:.2f}s"/></text>'
            )
            t += out_dt
            nxt = HERO_TERMINAL[idx + 1][0] if idx + 1 < len(HERO_TERMINAL) else None
            if nxt == "cmd":
                t += 0.45
        row += 1
    return s.render()


# --------------------------------------------------------------------------
# Featured card: Cordis
# --------------------------------------------------------------------------


def cordis(theme: str) -> str:
    c = THEMES[theme]
    W, H = 1280, 330
    s = Svg(W, H, "Cordis: catches AI coding agents quietly weakening your tests.")
    s.raw(f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="16" fill="{c["panel"]}" stroke="{c["border"]}"/>')
    s.defs.append(f'<clipPath id="card"><rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="16"/></clipPath>')
    s.raw(f'<rect x="0" y="0" width="6" height="{H}" fill="{c["gold"]}" clip-path="url(#card)"/>')

    x0 = 56
    s.text(x0, 66, "FEATURED · CORDIS", "monob", 13, c["gold"], spacing=2.5)
    for i, line in enumerate(wrap("Your agent made the tests pass. Cordis checks how.", "display", 34, 560)):
        s.text(x0, 108 + i * 42, line, "display", 34, c["text"], spacing=-0.6)
    body = ("Catches skipped tests, hollowed-out assertions and mocks on the function under test, "
            "before they merge. Runs locally.")
    for i, line in enumerate(wrap(body, "sans", 16.5, 580)):
        s.text(x0, 196 + i * 25, line, "sans", 16.5, c["muted"])
    s.text(x0, 256, "$ pip install cordis-verify", "mono", 14, c["text"])

    # benchmark bar
    by = 294
    s.text(x0, by, "tamper benchmark", "mono", 12, c["muted"])
    bars = [("cordis", 5, c["green"]), ("pytest + coverage", 0, c["red"])]
    bx = x0 + 140
    for i, (name, score, col) in enumerate(bars):
        xx = bx + i * 210
        for k in range(5):
            fill = col if k < score else "none"
            s.raw(f'<rect x="{xx + k*14}" y="{by-11}" width="10" height="12" rx="2" fill="{fill}" stroke="{col}"/>')
        s.text(xx + 78, by, f"{name} {score}/5", "mono", 12, c["text"])

    # diff panel
    px, py, pw, ph = 680, 40, 560, 250
    s.raw(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="10" fill="{c["bg"]}" stroke="{c["border"]}"/>')
    s.text(px + 20, py + 30, "tests/test_refund.py", "mono", 12.5, c["muted"])
    s.raw(f'<path d="M{px} {py+46}H{px+pw}" stroke="{c["border"]}"/>')
    rows = [
        ("", "def test_refund_amount():", "text", None),
        ("", "    refund = issue_refund(order)", "text", None),
        ("-", "    assert refund.amount == 120.00", "red", c["red"] + "1f"),
        ("+", "    assert refund is not None", "green", c["green"] + "1f"),
    ]
    for i, (sign, code, col, bgc) in enumerate(rows):
        yy = py + 76 + i * 28
        if bgc:
            s.raw(f'<rect x="{px+1}" y="{yy-18}" width="{pw-2}" height="26" fill="{bgc}"/>')
        s.text(px + 18, yy, sign or " ", "mono", 13.5, c[col])
        s.text(px + 38, yy, code, "mono", 13.5, c[col] if sign else c["text"])
    fy = py + 76 + 4 * 28 + 18
    s.raw(f'<rect x="{px+18}" y="{fy-20}" width="{pw-36}" height="34" rx="6" fill="{c["goldsoft"]}" stroke="{c["gold"]}"/>')
    s.text(px + 32, fy + 2, "⚑ cordis: assertion weakened. blocked.", "monob", 13.5, c["gold"])
    return s.render()


# --------------------------------------------------------------------------
# Grid cards
# --------------------------------------------------------------------------

CARDS = [
    dict(
        slug="3harness", glyph="⟨3⟩", name="3harness",
        line="Claude, Codex and Gemini as one coding team on a laptop: parallel workers, tests, cross-agent review.",
        tags=["agents", "orchestration", "local-first"],
    ),
    dict(
        slug="blog", glyph="¶", name="janmejai.in",
        line="A publication that runs itself: finds topics, drafts, makes its own art, checks facts, ships for zero server cost.",
        tags=["Astro", "pipelines", "200+ pieces"],
    ),
    dict(
        slug="caching", glyph="$/tok", name="Prompt caching calculator",
        line="Does prompt caching actually save you money? Plug in your workload and get the break-even call count.",
        tags=["LLM cost", "tool"],
    ),
    dict(
        slug="tracker", glyph="✓✗", name="AI claims tracker",
        line="Public claims about AI deployments, checked against the evidence. Every one gets a verdict and a primary source.",
        tags=["fact-checks", "receipts"],
    ),
]


def card(theme: str, d: dict) -> str:
    c = THEMES[theme]
    W, H = 620, 250
    s = Svg(W, H, f'{d["name"]}: {d["line"]}')
    s.raw(f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="14" fill="{c["panel"]}" stroke="{c["border"]}"/>')
    s.text(36, 66, d["glyph"], "monob", 24, c["gold"])
    gw = width(d["glyph"], "monob", 24)
    s.text(36 + gw + 16, 64, d["name"], "display", 24, c["text"], spacing=-0.3)
    s.text(W - 36, 62, "↗", "sansmed", 20, c["muted"], 'text-anchor="end"')
    for i, line in enumerate(wrap(d["line"], "sans", 19, W - 72)):
        s.text(36, 110 + i * 29, line, "sans", 19, c["muted"])
    x = 36
    for tag in d["tags"]:
        tw = width(tag, "mono", 14) + 24
        s.raw(f'<rect x="{x}" y="{H-58}" width="{tw:.1f}" height="30" rx="15" fill="none" stroke="{c["border"]}"/>')
        s.text(x + 12, H - 38, tag, "mono", 14, c["muted"])
        x += tw + 8
    return s.render()


def main():
    OUT.mkdir(exist_ok=True)
    for theme in THEMES:
        (OUT / f"hero-{theme}.svg").write_text(hero(theme), encoding="utf-8")
        (OUT / f"cordis-{theme}.svg").write_text(cordis(theme), encoding="utf-8")
        for d in CARDS:
            (OUT / f'card-{d["slug"]}-{theme}.svg').write_text(card(theme, d), encoding="utf-8")
    for p in sorted(OUT.glob("*.svg")):
        print(f"{p.name:32s} {p.stat().st_size/1024:6.1f} KB")


if __name__ == "__main__":
    main()
