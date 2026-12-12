#!/usr/bin/env python3
"""Render assets/languages-{light,dark}.svg for the profile README.

Reads public data only, through the `gh` CLI (GH_TOKEN in CI, the local login
otherwise).
"""

import datetime as dt
import json
import os
import subprocess
from html import escape
from pathlib import Path

OWNER = "flyoverhead"
ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

LANG_TOP = 8
LANG_STALE_DAYS = 365
# Same blend as github-readme-stats size_weight/count_weight: bytes alone would
# let one large repo's eval fixtures hide every other language.
SIZE_WEIGHT = 0.5
COUNT_WEIGHT = 0.5
HIDDEN_LANGS = {"Dockerfile", "Makefile", "jq", "CSS", "JavaScript"}

COLORS = {
    "Python": "#3572A5", "Shell": "#89e051", "Jinja": "#a52a22", "HCL": "#844FBA",
    "Go": "#00ADD8", "Go Template": "#00ADD8", "TypeScript": "#3178c6",
    "Astro": "#ff5a03", "JavaScript": "#f1e05a", "CSS": "#663399",
    "Dockerfile": "#384d54", "Makefile": "#427819",
}
THEMES = {
    "light": {"text": "#1f2328", "muted": "#59636e", "track": "#eff2f5"},
    "dark": {"text": "#f0f6fc", "muted": "#9198a1", "track": "#262c36"},
}


GH_ENV = {k: v for k, v in os.environ.items() if k not in {"GH_FORCE_TTY", "CLICOLOR_FORCE"}}
GH_ENV["NO_COLOR"] = "1"


def gh(path):
    out = subprocess.run(
        ["gh", "api", "--paginate", "--slurp", path],
        check=True, capture_output=True, text=True, env=GH_ENV,
    ).stdout
    pages = json.loads(out)
    if pages and isinstance(pages[0], list):
        return [item for page in pages for item in page]
    return pages[0] if pages else {}


def public_repos():
    repos = gh(f"users/{OWNER}/repos?type=owner&per_page=100")
    return [r for r in repos if not (r["fork"] or r["private"] or r["archived"])]


def language_shares(repos):
    cutoff = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=LANG_STALE_DAYS)
    size, count = {}, {}
    for repo in repos:
        if repo["name"] == OWNER:
            continue
        if dt.datetime.fromisoformat(repo["pushed_at"].replace("Z", "+00:00")) < cutoff:
            continue
        for lang, nbytes in gh(f"repos/{OWNER}/{repo['name']}/languages").items():
            if lang in HIDDEN_LANGS:
                continue
            size[lang] = size.get(lang, 0) + nbytes
            count[lang] = count.get(lang, 0) + 1
    score = {l: size[l] ** SIZE_WEIGHT * count[l] ** COUNT_WEIGHT for l in size}
    top = sorted(score.items(), key=lambda kv: kv[1], reverse=True)[:LANG_TOP]
    total = sum(v for _, v in top)
    return [(lang, value / total * 100, count[lang]) for lang, value in top]


def languages_svg(shares, theme):
    c = THEMES[theme]
    width, bar_y, bar_h = 480, 44, 10
    rows = (len(shares) + 1) // 2
    height = bar_y + bar_h + 22 + rows * 24 + 8
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="Most used languages">',
        "<style>text{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',"
        "Helvetica,Arial,sans-serif}</style>",
        f'<text x="0" y="22" font-size="16" font-weight="600" fill="{c["text"]}">'
        "Most used languages</text>",
        f'<clipPath id="r"><rect x="0" y="{bar_y}" width="{width}" height="{bar_h}" rx="5"/></clipPath>',
        f'<rect x="0" y="{bar_y}" width="{width}" height="{bar_h}" rx="5" fill="{c["track"]}"/>',
        '<g clip-path="url(#r)">',
    ]
    x = 0.0
    for lang, pct, _ in shares:
        w = width * pct / 100
        parts.append(
            f'<rect x="{x:.2f}" y="{bar_y}" width="{w + 0.5:.2f}" height="{bar_h}" '
            f'fill="{COLORS.get(lang, "#8b949e")}"/>'
        )
        x += w
    parts.append("</g>")
    for i, (lang, pct, repos) in enumerate(shares):
        col, row = i % 2, i // 2
        lx, ly = col * width / 2, bar_y + bar_h + 28 + row * 24
        parts += [
            f'<circle cx="{lx + 5}" cy="{ly - 4}" r="5" fill="{COLORS.get(lang, "#8b949e")}"/>',
            f'<text x="{lx + 16}" y="{ly}" font-size="13" fill="{c["text"]}">{escape(lang)}'
            f'<tspan fill="{c["muted"]}"> {pct:.1f}% · {repos} repo{"s" if repos > 1 else ""}'
            "</tspan></text>",
        ]
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def main():
    repos = public_repos()
    ASSETS.mkdir(exist_ok=True)
    shares = language_shares(repos)
    for theme in THEMES:
        (ASSETS / f"languages-{theme}.svg").write_text(languages_svg(shares, theme))


if __name__ == "__main__":
    main()
