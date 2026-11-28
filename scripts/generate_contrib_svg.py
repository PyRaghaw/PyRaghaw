#!/usr/bin/env python3
"""
Fetches live GitHub contribution data for PyRaghaw and renders a
cinematic dark-obsidian contribution heatmap SVG (assets/contributions.svg).
"""

from __future__ import annotations

import datetime as dt
import re
import urllib.request
from pathlib import Path

USERNAME = "PyRaghaw"
OUT_PATH = Path(__file__).resolve().parent.parent / "assets" / "contributions.svg"

LEVEL_COLORS = {
    0: "#0f172a",
    1: "#0c4a6e",
    2: "#0284c7",
    3: "#22d3ee",
    4: "#67e8f9",
}


def fetch_contributions(username: str):
    url = f"https://github.com/users/{username}/contributions"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        html = r.read().decode("utf-8", errors="ignore")

    hdr = re.search(r"([\d,]+)\s+contributions?\s+in\s+the\s+last\s+year", html)
    total_str = hdr.group(1) if hdr else "0"

    # Match both orderings of data-date and data-level
    cells = []
    for m in re.finditer(r"<td[^>]*ContributionCalendar-day[^>]*>", html):
        tag = m.group(0)
        dm = re.search(r'data-date="(\d{4}-\d{2}-\d{2})"', tag)
        lm = re.search(r'data-level="(\d)"', tag)
        if dm and lm:
            cells.append((dm.group(1), int(lm.group(1))))

    cells.sort(key=lambda x: x[0])
    return total_str, cells


def render_svg(total_str: str, cells: list[tuple[str, int]]) -> str:
    # Build columns by week (Sunday=0 .. Saturday=6)
    start_date = dt.date.fromisoformat(cells[0][0])
    # Align grid start to Sunday of start_date's week
    offset = (start_date.weekday() + 1) % 7
    grid_start = start_date - dt.timedelta(days=offset)

    weeks: dict[int, list[tuple[str, int, int]]] = {}
    active_days = 0
    peak_days = 0
    month_labels: list[tuple[int, str]] = []
    seen_months: set[tuple[int, int]] = set()

    for date_str, lvl in cells:
        d = dt.date.fromisoformat(date_str)
        diff = (d - grid_start).days
        wk = diff // 7
        row = diff % 7
        weeks.setdefault(wk, []).append((date_str, row, lvl))
        if lvl > 0:
            active_days += 1
        if lvl >= 3:
            peak_days += 1
        if (d.year, d.month) not in seen_months and d.day <= 7:
            seen_months.add((d.year, d.month))
            month_labels.append((wk, d.strftime("%b").upper()))

    num_weeks = max(weeks.keys()) + 1 if weeks else 53
    pad_x = 54
    pad_y = 88
    cell_size = 15
    gap = 5
    step = cell_size + gap
    width = max(1200, pad_x * 2 + num_weeks * step)
    height = 280

    rects = []
    for wk in range(num_weeks):
        for date_str, row, lvl in weeks.get(wk, []):
            x = pad_x + wk * step
            y = pad_y + row * step
            fill = LEVEL_COLORS.get(lvl, LEVEL_COLORS[0])
            stroke = "#1e293b" if lvl == 0 else fill
            stroke_op = "0.7" if lvl == 0 else "0.45"
            extra = ""
            if lvl == 4:
                extra = '<animate attributeName="opacity" values="0.82;1;0.82" dur="2.6s" repeatCount="indefinite"/>'
            rects.append(
                f'<rect x="{x}" y="{y}" width="{cell_size}" height="{cell_size}" rx="3.5" '
                f'fill="{fill}" stroke="{stroke}" stroke-opacity="{stroke_op}" stroke-width="1">'
                f"<title>{date_str}: level {lvl}</title>{extra}</rect>"
            )

    months_svg = []
    for wk, label in month_labels:
        x = pad_x + wk * step
        months_svg.append(
            f'<text x="{x}" y="{pad_y - 12}" fill="#64748b" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5">{label}</text>'
        )

    day_labels = [(1, "MON"), (3, "WED"), (5, "FRI")]
    days_svg = [
        f'<text x="20" y="{pad_y + row * step + 11}" fill="#475569" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="9.5">{lbl}</text>'
        for row, lbl in day_labels
    ]

    legend_items = []
    lx0 = width - 210
    for idx in range(5):
        lx = lx0 + idx * 20
        legend_items.append(
            f'<rect x="{lx}" y="244" width="12" height="12" rx="3" fill="{LEVEL_COLORS[idx]}" stroke="#1e293b" stroke-width="1"/>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="GitHub Contributions Graph for {USERNAME}">
  <defs>
    <linearGradient id="cbg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#050a14"/>
      <stop offset="100%" stop-color="#091325"/>
    </linearGradient>
    <linearGradient id="pulse" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#22d3ee" stop-opacity="0"/>
      <stop offset="50%" stop-color="#38bdf8" stop-opacity="0.9"/>
      <stop offset="100%" stop-color="#818cf8" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <rect width="{width}" height="{height}" rx="20" fill="url(#cbg)" stroke="#1e3a5f" stroke-width="1.4"/>

  <!-- Header -->
  <circle cx="34" cy="36" r="5" fill="#22d3ee">
    <animate attributeName="opacity" values="1;0.35;1" dur="2.2s" repeatCount="indefinite"/>
  </circle>
  <text x="50" y="40" fill="#f1f5f9" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="13" font-weight="700" letter-spacing="1.6">CONTRIBUTION TELEMETRY · @{USERNAME.upper()}</text>

  <text x="{width - 34}" y="40" text-anchor="end" fill="#38bdf8" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="13" font-weight="700">{total_str} CONTRIBUTIONS (12M) · {active_days} ACTIVE DAYS</text>
  <line x1="28" y1="56" x2="{width - 28}" y2="56" stroke="url(#pulse)" stroke-width="1"/>

  {''.join(months_svg)}
  {''.join(days_svg)}
  {''.join(rects)}

  <!-- Footer legend -->
  <text x="54" y="254" fill="#64748b" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5">HIGH-INTENSITY DAYS: {peak_days} · AUTO-SYNCED VIA GITHUB ACTIONS</text>
  <text x="{lx0 - 38}" y="254" fill="#64748b" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10">LESS</text>
  {''.join(legend_items)}
  <text x="{lx0 + 108}" y="254" fill="#64748b" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10">MORE</text>
</svg>
"""


def main():
    total_str, cells = fetch_contributions(USERNAME)
    svg = render_svg(total_str, cells)
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(svg)
    print(f"Generated {OUT_PATH} ({total_str} contributions, {len(cells)} days)")


if __name__ == "__main__":
    main()
