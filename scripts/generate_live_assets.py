#!/usr/bin/env python3
"""
Fetches live GitHub data for PyRaghaw and generates dark + light studio SVGs:
  - assets/contributions-{dark,light}.svg
  - assets/stats-{dark,light}.svg
  - assets/now-building-{dark,light}.svg
  - assets/releases-{dark,light}.svg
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
    headers = {"User-Agent": "PyRaghaw-Profile-Generator/2.0", "Accept": accept}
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

    # Current streak allowing today (last cell) to be 0 if day just started
    current = 0
    idx = len(cells) - 1
    if idx >= 0 and cells[idx][1] == 0:
        idx -= 1
    while idx >= 0 and cells[idx][1] > 0:
        current += 1
        idx -= 1
    return active_days, current, longest


def fetch_repos_and_commits(username: str) -> Tuple[Dict[str, Any], List[Dict[str, Any]]]:
    user = _api_json(f"https://api.github.com/users/{username}")
    repos = _api_json(f"https://api.github.com/users/{username}/repos?per_page=100&sort=pushed")
    own_repos = [r for r in repos if not r.get("fork") and r.get("name") != username]

    # Enrich top 4 recently pushed repos with latest commit message
    enriched = []
    for r in own_repos[:4]:
        msg = (r.get("description") or "").strip()
        try:
            commits = _api_json(f"https://api.github.com/repos/{username}/{r['name']}/commits?per_page=1")
            if commits and isinstance(commits, list):
                cmsg = commits[0].get("commit", {}).get("message", "").splitlines()[0].strip()
                if cmsg:
                    msg = cmsg
        except Exception:
            pass
        pushed = (r.get("pushed_at") or "")[:10]
        enriched.append(
            {
                "name": r["name"],
                "lang": r.get("language") or "Code",
                "desc": (r.get("description") or "").strip(),
                "commit": msg or "Active development",
                "pushed": pushed,
                "url": r.get("html_url", f"https://github.com/{username}/{r['name']}"),
            }
        )
    return user, own_repos, enriched


def compute_languages(repos: List[Dict[str, Any]]) -> List[Tuple[str, float]]:
    counts: Dict[str, int] = {}
    for r in repos:
        lang = r.get("language")
        if lang:
            counts[lang] = counts.get(lang, 0) + max(1, int(r.get("size", 1)))
    total = sum(counts.values()) or 1
    top = sorted(counts.items(), key=lambda kv: kv[1], reverse=True)[:5]
    return [(lang, round((val / total) * 100, 1)) for lang, val in top]


def render_contributions(total_str: str, active_days: int, cells: List[Tuple[str, int]], t: dict) -> str:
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
    pad_y = 86
    cell_size = 15
    gap = 5
    step = cell_size + gap
    width = max(1200, pad_x * 2 + num_weeks * step)
    height = 274

    rects = []
    for wk in range(num_weeks):
        for date_str, row, lvl in weeks.get(wk, []):
            x = pad_x + wk * step
            y = pad_y + row * step
            fill = t["levels"].get(lvl, t["levels"][0])
            stroke = t["border"] if lvl == 0 else fill
            stroke_op = "0.7" if lvl == 0 else "0.35"
            rects.append(
                f'<rect x="{x}" y="{y}" width="{cell_size}" height="{cell_size}" rx="3.5" '
                f'fill="{fill}" stroke="{stroke}" stroke-opacity="{stroke_op}" stroke-width="1">'
                f"<title>{date_str}: level {lvl}</title></rect>"
            )

    months_svg = [
        f'<text x="{pad_x + wk * step}" y="{pad_y - 12}" fill="{t["text_muted"]}" font-family="{FONT_TEXT}" font-size="11">{label}</text>'
        for wk, label in month_labels
    ]
    days_svg = [
        f'<text x="20" y="{pad_y + row * step + 11}" fill="{t["text_muted"]}" font-family="{FONT_TEXT}" font-size="10.5">{lbl}</text>'
        for row, lbl in [(1, "Mon"), (3, "Wed"), (5, "Fri")]
    ]
    lx0 = width - 196
    legend = "".join(
        f'<rect x="{lx0 + i * 20}" y="240" width="12" height="12" rx="3" fill="{t["levels"][i]}" stroke="{t["border"]}" stroke-width="1"/>'
        for i in range(5)
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="Contribution Activity">
  <defs>
    <linearGradient id="cbg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['card_a']}"/>
      <stop offset="100%" stop-color="{t['card_b']}"/>
    </linearGradient>
  </defs>
  <rect width="{width}" height="{height}" rx="20" fill="url(#cbg)"/>
  <rect x="0.75" y="0.75" width="{width - 1.5}" height="{height - 1.5}" rx="19.25" fill="none" stroke="{t['border']}" stroke-width="1.2"/>
  <circle cx="34" cy="36" r="4" fill="{t['accent']}"/>
  <text x="48" y="40" fill="{t['text_primary']}" font-family="{FONT_TEXT}" font-size="15" font-weight="600">Contribution Activity</text>
  <text x="{width - 34}" y="40" text-anchor="end" fill="{t['text_secondary']}" font-family="{FONT_TEXT}" font-size="13.5" font-weight="500">{esc(total_str)} contributions in the last year · {active_days} active days</text>
  <line x1="28" y1="56" x2="{width - 28}" y2="56" stroke="{t['divider']}"/>
  {''.join(months_svg)}
  {''.join(days_svg)}
  {''.join(rects)}
  <text x="58" y="250" fill="{t['text_muted']}" font-family="{FONT_TEXT}" font-size="11.5">Synced automatically from github.com/{USERNAME}</text>
  <text x="{lx0 - 34}" y="250" fill="{t['text_muted']}" font-family="{FONT_TEXT}" font-size="11">Less</text>
  {legend}
  <text x="{lx0 + 106}" y="250" fill="{t['text_muted']}" font-family="{FONT_TEXT}" font-size="11">More</text>
</svg>
"""


def render_stats(
    total_str: str,
    active_days: int,
    curr_streak: int,
    long_streak: int,
    public_repos: int,
    langs: List[Tuple[str, float]],
    t: dict,
) -> str:
    metrics = [
        ("CONTRIBUTIONS (12M)", total_str, f"{active_days} active days"),
        ("CURRENT STREAK", f"{curr_streak}d", "Consecutive active days"),
        ("LONGEST STREAK", f"{long_streak}d", "Past 12 months"),
        ("PUBLIC REPOS", str(public_repos), "Open-source & builds"),
    ]
    cols = []
    for idx, (lbl, val, sub) in enumerate(metrics):
        x = 44 + idx * 288
        cols.append(
            f'<g transform="translate({x}, 36)">'
            f'<text x="0" y="14" fill="{t["text_muted"]}" font-family="{FONT_TEXT}" font-size="11" font-weight="600" letter-spacing="1.2">{esc(lbl)}</text>'
            f'<text x="0" y="54" fill="{t["text_primary"]}" font-family="{FONT_DISPLAY}" font-size="34" font-weight="700" letter-spacing="-1">{esc(val)}</text>'
            f'<text x="0" y="76" fill="{t["text_secondary"]}" font-family="{FONT_TEXT}" font-size="12.5">{esc(sub)}</text>'
            f"</g>"
        )
    divs = "".join(f'<line x1="{dx}" y1="36" x2="{dx}" y2="118" stroke="{t["divider"]}"/>' for dx in (304, 592, 880))

    # Language segmented bar
    bar_w = 1112.0
    segs = []
    legend = []
    bx = 44.0
    lx = 44
    palette = t["lang_palette"]
    for i, (lang, pct) in enumerate(langs):
        col = palette[i % len(palette)]
        seg_w = max(8.0, bar_w * (pct / 100.0))
        segs.append(f'<rect x="{bx:.1f}" y="162" width="{seg_w:.1f}" height="8" rx="4" fill="{col}"/>')
        bx += seg_w + 2.0
        legend.append(
            f'<circle cx="{lx + 5}" cy="192" r="4" fill="{col}"/>'
            f'<text x="{lx + 15}" y="196" fill="{t["text_secondary"]}" font-family="{FONT_TEXT}" font-size="12.5" font-weight="500">{esc(lang)} {pct}%</text>'
        )
        lx += max(125, len(lang) * 9 + 64)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="224" viewBox="0 0 1200 224" role="img" aria-label="GitHub Engineering Metrics">
  <defs>
    <linearGradient id="stBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['card_a']}"/>
      <stop offset="100%" stop-color="{t['card_b']}"/>
    </linearGradient>
  </defs>
  <rect width="1200" height="224" rx="20" fill="url(#stBg)"/>
  <rect x="0.75" y="0.75" width="1198.5" height="222.5" rx="19.25" fill="none" stroke="{t['border']}" stroke-width="1.2"/>
  {''.join(cols)}
  {divs}
  <line x1="44" y1="140" x2="1156" y2="140" stroke="{t['divider']}"/>
  <rect x="44" y="162" width="1112" height="8" rx="4" fill="{t['bar_track']}"/>
  {''.join(segs)}
  {''.join(legend)}
</svg>
"""


def _clip(s: str, n: int) -> str:
    s = " ".join(s.split())
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def render_now_building(latest: Dict[str, Any], t: dict) -> str:
    desc = _clip(latest.get("desc") or latest.get("commit") or "Active repository build", 92)
    commit_line = _clip(latest.get("commit") or "", 84)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="176" viewBox="0 0 1200 176" role="img" aria-label="Featured Release — Now Building">
  <defs>
    <linearGradient id="nbBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['card_a']}"/>
      <stop offset="100%" stop-color="{t['card_b']}"/>
    </linearGradient>
    <radialGradient id="nbGlow" cx="92%" cy="20%" r="48%">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="0.14"/>
      <stop offset="100%" stop-color="{t['card_a']}" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect width="1200" height="176" rx="20" fill="url(#nbBg)"/>
  <rect width="1200" height="176" rx="20" fill="url(#nbGlow)"/>
  <rect x="0.75" y="0.75" width="1198.5" height="174.5" rx="19.25" fill="none" stroke="{t['border']}" stroke-width="1.2"/>

  <circle cx="42" cy="40" r="4" fill="{t['accent']}"/>
  <text x="56" y="44" fill="{t['accent']}" font-family="{FONT_TEXT}" font-size="11.5" font-weight="700" letter-spacing="1.4">NOW BUILDING · FEATURED RELEASE</text>
  <text x="1156" y="44" text-anchor="end" fill="{t['text_muted']}" font-family="{FONT_TEXT}" font-size="12.5">{esc(latest['lang'])} · Updated {esc(latest['pushed'])}</text>

  <text x="40" y="92" fill="{t['text_primary']}" font-family="{FONT_DISPLAY}" font-size="34" font-weight="700" letter-spacing="-0.8">{esc(latest['name'])}</text>
  <text x="40" y="122" fill="{t['text_secondary']}" font-family="{FONT_TEXT}" font-size="15.5">{esc(desc)}</text>
  <text x="40" y="148" fill="{t['text_muted']}" font-family="{FONT_TEXT}" font-size="13">Latest commit: {esc(commit_line)}</text>
  <text x="1156" y="148" text-anchor="end" fill="{t['text_secondary']}" font-family="{FONT_TEXT}" font-size="13" font-weight="600">Inspect repository ↗</text>
</svg>
"""


def render_releases(releases: List[Dict[str, Any]], t: dict) -> str:
    rows = []
    for idx, r in enumerate(releases[:4]):
        y = 74 + idx * 54
        commit_txt = _clip(r.get("commit") or r.get("desc") or "Updated codebase", 68)
        rows.append(
            f'<g transform="translate(40, {y})">'
            f'<circle cx="6" cy="14" r="3" fill="{t["accent"] if idx == 0 else t["text_muted"]}"/>'
            f'<text x="22" y="18" fill="{t["text_primary"]}" font-family="{FONT_TEXT}" font-size="14.5" font-weight="600">{esc(r["name"])}</text>'
            f'<text x="280" y="18" fill="{t["text_secondary"]}" font-family="{FONT_TEXT}" font-size="14">{esc(commit_txt)}</text>'
            f'<text x="1020" y="18" text-anchor="end" fill="{t["text_muted"]}" font-family="{FONT_TEXT}" font-size="12.5">{esc(r["lang"])}</text>'
            f'<text x="1120" y="18" text-anchor="end" fill="{t["text_muted"]}" font-family="{FONT_TEXT}" font-size="12.5">{esc(r["pushed"])}</text>'
            f"</g>"
        )
        if idx < min(3, len(releases) - 1):
            rows.append(f'<line x1="40" y1="{y + 36}" x2="1160" y2="{y + 36}" stroke="{t["divider"]}"/>')

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="292" viewBox="0 0 1200 292" role="img" aria-label="Recent Releases">
  <defs>
    <linearGradient id="rlBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['card_a']}"/>
      <stop offset="100%" stop-color="{t['card_b']}"/>
    </linearGradient>
  </defs>
  <rect width="1200" height="292" rx="20" fill="url(#rlBg)"/>
  <rect x="0.75" y="0.75" width="1198.5" height="290.5" rx="19.25" fill="none" stroke="{t['border']}" stroke-width="1.2"/>
  <text x="40" y="42" fill="{t['text_muted']}" font-family="{FONT_TEXT}" font-size="12" font-weight="600" letter-spacing="1.2">RECENT RELEASES &amp; PUSHES</text>
  <text x="1160" y="42" text-anchor="end" fill="{t['text_muted']}" font-family="{FONT_TEXT}" font-size="12">Live from GitHub</text>
  <line x1="40" y1="56" x2="1160" y2="56" stroke="{t['divider']}"/>
  {''.join(rows)}
</svg>
"""


def main():
    ASSETS.mkdir(parents=True, exist_ok=True)
    _, total_str, cells = fetch_contributions(USERNAME)
    active_days, curr_streak, long_streak = compute_streaks(cells)
    user, own_repos, enriched = fetch_repos_and_commits(USERNAME)
    langs = compute_languages(own_repos)
    public_repos = int(user.get("public_repos", len(own_repos)))
    latest = enriched[0] if enriched else {
        "name": "auto-lock",
        "lang": "Swift",
        "desc": "macOS biometric presence lock and media pause/resume.",
        "commit": "Shipped Menu Bar app and live dashboard",
        "pushed": dt.date.today().isoformat(),
        "url": f"https://github.com/{USERNAME}",
    }

    for mode, t in THEMES.items():
        (ASSETS / f"contributions-{mode}.svg").write_text(
            render_contributions(total_str, active_days, cells, t)
        )
        (ASSETS / f"stats-{mode}.svg").write_text(
            render_stats(total_str, active_days, curr_streak, long_streak, public_repos, langs, t)
        )
        (ASSETS / f"now-building-{mode}.svg").write_text(render_now_building(latest, t))
        (ASSETS / f"releases-{mode}.svg").write_text(render_releases(enriched, t))

    print(
        f"Generated live dark+light SVGs ({total_str} contributions, "
        f"streak {curr_streak}d / best {long_streak}d, latest={latest['name']})"
    )


if __name__ == "__main__":
    main()
