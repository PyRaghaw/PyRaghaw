#!/usr/bin/env python3
"""
Fetches live GitHub data for PyRaghaw and renders:
  - assets/contributions-{dark,light}.svg  (unified heatmap + stats + languages)
  - assets/now-building-{dark,light}.svg   (Netflix-style Featured Release card)
"""

from __future__ import annotations

import datetime as dt
import json
import os
import re
import urllib.request
from pathlib import Path
from typing import Any, Dict, List, Tuple

from theme import FONT_DISPLAY, FONT_TEXT, THEMES, esc

USERNAME = "PyRaghaw"
ASSETS = Path(__file__).resolve().parent.parent / "assets"


def _http_get(url: str, accept: str = "application/json") -> str:
    headers = {"User-Agent": "PyRaghaw-Profile-Generator/5.0", "Accept": accept}
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if token and "api.github.com" in url:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=15) as r:
        return r.read().decode("utf-8", errors="ignore")


def _api_json(url: str) -> Any:
    return json.loads(_http_get(url, accept="application/vnd.github+json"))


def fetch_contributions(username: str) -> Tuple[int, str, List[Tuple[str, int]]]:
    html = _http_get(f"https://github.com/users/{username}/contributions", accept="text/html")
    hdr = re.search(r"([\d,]+)\s+contributions?\s+in\s+the\s+last\s+year", html)
    total_str = hdr.group(1) if hdr else "0"
    total_int = int(total_str.replace(",", "")) if total_str else 0

    cells: List[Tuple[str, int]] = []
    for m in re.finditer(r"<td[^>]*ContributionCalendar-day[^>]*>", html):
        tag = m.group(0)
        dm = re.search(r'data-date="(\d{4}-\d{2}-\d{2})"', tag)
        lm = re.search(r'data-level="(\d)"', tag)
        if dm and lm:
            cells.append((dm.group(1), int(lm.group(1))))
    cells.sort(key=lambda x: x[0])
    return total_int, total_str, cells


def compute_streaks(cells: List[Tuple[str, int]]) -> Tuple[int, int, int]:
    active_days = sum(1 for _, lvl in cells if lvl > 0)
    longest = 0
    run = 0
    for _, lvl in cells:
        if lvl > 0:
            run += 1
            longest = max(longest, run)
        else:
            run = 0

    current = 0
    idx = len(cells) - 1
    if idx >= 0 and cells[idx][1] == 0:
        idx -= 1
    while idx >= 0 and cells[idx][1] > 0:
        current += 1
        idx -= 1
    return active_days, current, longest


def fetch_repos_and_latest(username: str) -> Tuple[Dict[str, Any], List[Dict[str, Any]], Dict[str, Any]]:
    user = _api_json(f"https://api.github.com/users/{username}")
    repos = _api_json(f"https://api.github.com/users/{username}/repos?per_page=100&sort=pushed")
    own_repos = [r for r in repos if not r.get("fork") and r.get("name") != username]

    latest = {
        "name": "auto-lock",
        "lang": "Swift",
        "desc": "Biometric presence auto-lock, media pause/resume, and local vision alerts for macOS.",
        "commit": "Shipped Menu Bar app and live dashboard",
        "pushed": dt.date.today().isoformat(),
    }
    if own_repos:
        top = own_repos[0]
        msg = (top.get("description") or "").strip()
        try:
            commits = _api_json(f"https://api.github.com/repos/{username}/{top['name']}/commits?per_page=1")
            if commits and isinstance(commits, list):
                cmsg = commits[0].get("commit", {}).get("message", "").splitlines()[0].strip()
                if cmsg:
                    msg = cmsg
        except Exception:
            pass
        latest = {
            "name": top["name"],
            "lang": top.get("language") or "Code",
            "desc": (top.get("description") or "").strip() or "Active repository build",
            "commit": msg or "Active development",
            "pushed": (top.get("pushed_at") or "")[:10],
        }
    return user, own_repos, latest


def compute_languages(repos: List[Dict[str, Any]]) -> List[Tuple[str, float]]:
    counts: Dict[str, int] = {}
    for r in repos:
        lang = r.get("language")
        if lang:
            counts[lang] = counts.get(lang, 0) + max(1, int(r.get("size", 1)))
    total = sum(counts.values()) or 1
    top = sorted(counts.items(), key=lambda kv: kv[1], reverse=True)[:5]
    return [(lang, round((val / total) * 100, 1)) for lang, val in top]


def render_contributions_unified(
    total_str: str,
    active_days: int,
    curr_streak: int,
    long_streak: int,
    public_repos: int,
    cells: List[Tuple[str, int]],
    langs: List[Tuple[str, float]],
    t: dict,
) -> str:
    start_date = dt.date.fromisoformat(cells[0][0])
    offset = (start_date.weekday() + 1) % 7
    grid_start = start_date - dt.timedelta(days=offset)

    weeks: Dict[int, List[Tuple[str, int, int]]] = {}
    month_labels: List[Tuple[int, str]] = []
    seen_months: set[Tuple[int, int]] = set()

    for date_str, lvl in cells:
        d = dt.date.fromisoformat(date_str)
        diff = (d - grid_start).days
        wk = diff // 7
        row = diff % 7
        weeks.setdefault(wk, []).append((date_str, row, lvl))
        if (d.year, d.month) not in seen_months and d.day <= 7:
            seen_months.add((d.year, d.month))
            month_labels.append((wk, d.strftime("%b")))

    num_weeks = max(weeks.keys()) + 1 if weeks else 53
    pad_x = 58
    pad_y = 148
    cell_size = 15
    gap = 5
    step = cell_size + gap
    width = max(1200, pad_x * 2 + num_weeks * step)
    height = 376

    # Top KPI strip
    metrics = [
        ("CONTRIBUTIONS", total_str, f"{active_days} active days"),
        ("CURRENT STREAK", f"{curr_streak} days", "Ongoing"),
        ("BEST STREAK", f"{long_streak} days", "12-month peak"),
        ("REPOSITORIES", str(public_repos), "Public builds"),
    ]
    kpi_svg = []
    for idx, (lbl, val, sub) in enumerate(metrics):
        x = 48 + idx * 286
        kpi_svg.append(
            f'<g transform="translate({x}, 32)">'
            f'<text x="0" y="12" fill="{t["text_muted"]}" font-family="{FONT_TEXT}" font-size="11" font-weight="600" letter-spacing="1.2">{esc(lbl)}</text>'
            f'<text x="0" y="48" fill="{t["text_primary"]}" font-family="{FONT_DISPLAY}" font-size="30" font-weight="700" letter-spacing="-0.8">{esc(val)}</text>'
            f'<text x="0" y="68" fill="{t["text_secondary"]}" font-family="{FONT_TEXT}" font-size="12">{esc(sub)}</text>'
            f"</g>"
        )
    kpi_divs = "".join(f'<line x1="{dx}" y1="34" x2="{dx}" y2="98" stroke="{t["divider"]}"/>' for dx in (306, 592, 878))

    rects = []
    for wk in range(num_weeks):
        for date_str, row, lvl in weeks.get(wk, []):
            x = pad_x + wk * step
            y = pad_y + row * step
            fill = t["levels"].get(lvl, t["levels"][0])
            rects.append(
                f'<rect x="{x}" y="{y}" width="{cell_size}" height="{cell_size}" rx="3.5" fill="{fill}">'
                f"<title>{date_str}: level {lvl}</title></rect>"
            )

    months_svg = [
        f'<text x="{pad_x + wk * step}" y="{pad_y - 12}" fill="{t["text_muted"]}" font-family="{FONT_TEXT}" font-size="11">{label}</text>'
        for wk, label in month_labels
    ]
    days_svg = [
        f'<text x="22" y="{pad_y + row * step + 11}" fill="{t["text_muted"]}" font-family="{FONT_TEXT}" font-size="10.5">{lbl}</text>'
        for row, lbl in [(1, "Mon"), (3, "Wed"), (5, "Fri")]
    ]

    # Language strip at bottom
    bar_w = 520.0
    segs = []
    lang_leg = []
    bx = 48.0
    lx = 48
    palette = t["lang_palette"]
    for i, (lang, pct) in enumerate(langs):
        col = palette[i % len(palette)]
        seg_w = max(8.0, bar_w * (pct / 100.0))
        segs.append(f'<rect x="{bx:.1f}" y="316" width="{seg_w:.1f}" height="6" rx="3" fill="{col}"/>')
        bx += seg_w + 2.0
        lang_leg.append(
            f'<circle cx="{lx + 5}" cy="344" r="4" fill="{col}"/>'
            f'<text x="{lx + 14}" y="348" fill="{t["text_secondary"]}" font-family="{FONT_TEXT}" font-size="12">{esc(lang)} {pct}%</text>'
        )
        lx += max(110, len(lang) * 8 + 58)

    lx0 = width - 196
    legend = "".join(
        f'<rect x="{lx0 + i * 20}" y="338" width="12" height="12" rx="3" fill="{t["levels"][i]}"/>'
        for i in range(5)
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="Contribution Telemetry">
  <defs>
    <linearGradient id="cbg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['surface']}"/>
      <stop offset="100%" stop-color="{t['bg']}"/>
    </linearGradient>
  </defs>
  <rect width="{width}" height="{height}" rx="22" fill="url(#cbg)"/>
  <rect x="0.75" y="0.75" width="{width - 1.5}" height="{height - 1.5}" rx="21.25" fill="none" stroke="{t['border']}" stroke-width="1"/>
  {''.join(kpi_svg)}
  {kpi_divs}
  <line x1="48" y1="114" x2="{width - 48}" y2="114" stroke="{t['divider']}"/>
  {''.join(months_svg)}
  {''.join(days_svg)}
  {''.join(rects)}
  <line x1="48" y1="298" x2="{width - 48}" y2="298" stroke="{t['divider']}"/>
  <rect x="48" y="316" width="520" height="6" rx="3" fill="{t['bar_track']}"/>
  {''.join(segs)}
  {''.join(lang_leg)}
  <text x="{lx0 - 34}" y="348" fill="{t['text_muted']}" font-family="{FONT_TEXT}" font-size="11">Less</text>
  {legend}
  <text x="{lx0 + 106}" y="348" fill="{t['text_muted']}" font-family="{FONT_TEXT}" font-size="11">More</text>
</svg>
"""


def _clip(s: str, n: int) -> str:
    s = " ".join(s.split())
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def render_now_building(latest: Dict[str, Any], t: dict) -> str:
    desc = _clip(latest.get("desc") or latest.get("commit") or "Active build", 86)
    commit_line = _clip(latest.get("commit") or "", 78)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="200" viewBox="0 0 1200 200" role="img" aria-label="Featured Release">
  <defs>
    <linearGradient id="nbBg" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['bg']}"/>
      <stop offset="65%" stop-color="{t['surface']}"/>
      <stop offset="100%" stop-color="{t['surface_elevated']}"/>
    </linearGradient>
    <radialGradient id="spot" cx="92%" cy="50%" r="48%">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="0.20"/>
      <stop offset="100%" stop-color="{t['bg']}" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect width="1200" height="200" rx="22" fill="url(#nbBg)"/>
  <rect width="1200" height="200" rx="22" fill="url(#spot)"/>
  <rect x="0.75" y="0.75" width="1198.5" height="198.5" rx="21.25" fill="none" stroke="{t['border']}" stroke-width="1"/>

  <rect x="44" y="38" width="4" height="16" rx="2" fill="{t['accent']}"/>
  <text x="58" y="51" fill="{t['accent']}" font-family="{FONT_TEXT}" font-size="12" font-weight="700" letter-spacing="1.8">FEATURED RELEASE</text>
  <text x="1152" y="51" text-anchor="end" fill="{t['text_muted']}" font-family="{FONT_TEXT}" font-size="13">{esc(latest['lang'])} · {esc(latest['pushed'])}</text>

  <text x="44" y="106" fill="{t['text_primary']}" font-family="{FONT_DISPLAY}" font-size="42" font-weight="700" letter-spacing="-1.2">{esc(latest['name'])}</text>
  <text x="44" y="138" fill="{t['text_secondary']}" font-family="{FONT_TEXT}" font-size="16">{esc(desc)}</text>
  <text x="44" y="166" fill="{t['text_muted']}" font-family="{FONT_TEXT}" font-size="13.5">Latest update: {esc(commit_line)}</text>
  <text x="1152" y="166" text-anchor="end" fill="{t['text_primary']}" font-family="{FONT_TEXT}" font-size="14" font-weight="600">Explore ›</text>
</svg>
"""


def main():
    ASSETS.mkdir(parents=True, exist_ok=True)
    _, total_str, cells = fetch_contributions(USERNAME)
    active_days, curr_streak, long_streak = compute_streaks(cells)
    user, own_repos, latest = fetch_repos_and_latest(USERNAME)
    langs = compute_languages(own_repos)
    public_repos = int(user.get("public_repos", len(own_repos)))

    for mode, t in THEMES.items():
        (ASSETS / f"contributions-{mode}.svg").write_text(
            render_contributions_unified(
                total_str, active_days, curr_streak, long_streak, public_repos, cells, langs, t
            )
        )
        (ASSETS / f"now-building-{mode}.svg").write_text(render_now_building(latest, t))

    print(f"Generated unified Apple x Netflix live SVGs ({total_str} contributions, latest={latest['name']})")


if __name__ == "__main__":
    main()
