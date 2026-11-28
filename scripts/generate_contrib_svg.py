#!/usr/bin/env python3
"""
Fetches live GitHub contribution data for PyRaghaw and renders a
matte Apple/Netflix-inspired contribution heatmap SVG (assets/contributions.svg).
"""

from __future__ import annotations

import datetime as dt
import re
import urllib.request
from pathlib import Path

USERNAME = "PyRaghaw"
OUT_PATH = Path(__file__).resolve().parent.parent / "assets" / "contributions.svg"

LEVEL_COLORS = {
    0: "#18181b",
    1: "#450a0a",
    2: "#991b1b",
    3: "#dc2626",
    4: "#e50914",
}


def fetch_contributions(username: str):
    url = f"https://github.com/users/{username}/contributions"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        html = r.read().decode("utf-8", errors="ignore")

    hdr = re.search(r"([\d,]+)\s+contributions?\s+in\s+the\s+last\s+year", html)
    total_str = hdr.group(1) if hdr else "0"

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
    start_date = dt.date.fromisoformat(cells[0][0])
    offset = (start_date.weekday() + 1) % 7
    grid_start = start_date - dt.timedelta(days=offset)

    weeks: dict[int, list[tuple[str, int, int]]] = {}
    active_days = 0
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
            fill = LEVEL_COLORS.get(lvl, LEVEL_COLORS[0])
            stroke = "#27272a" if lvl == 0 else fill
            stroke_op = "0.7" if lvl == 0 else "0.35"
            rects.append(
                f'<rect x="{x}" y="{y}" width="{cell_size}" height="{cell_size}" rx="3.5" '
                f'fill="{fill}" stroke="{stroke}" stroke-opacity="{stroke_op}" stroke-width="1">'
                f"<title>{date_str}: level {lvl}</title></rect>"
            )

    months_svg = [
        f'<text x="{pad_x + wk * step}" y="{pad_y - 12}" fill="#71717a" font-family="-apple-system, BlinkMacSystemFont, SF Pro Text, Segoe UI, sans-serif" font-size="11">{label}</text>'
        for wk, label in month_labels
    ]

    day_labels = [(1, "Mon"), (3, "Wed"), (5, "Fri")]
    days_svg = [
        f'<text x="20" y="{pad_y + row * step + 11}" fill="#52525b" font-family="-apple-system, BlinkMacSystemFont, SF Pro Text, Segoe UI, sans-serif" font-size="10.5">{lbl}</text>'
        for row, lbl in day_labels
    ]

    legend_items = []
    lx0 = width - 196
    for idx in range(5):
        lx = lx0 + idx * 20
        legend_items.append(
            f'<rect x="{lx}" y="240" width="12" height="12" rx="3" fill="{LEVEL_COLORS[idx]}" stroke="#27272a" stroke-width="1"/>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="GitHub Contributions for {USERNAME}">
  <defs>
    <linearGradient id="cbg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#131316"/>
      <stop offset="100%" stop-color="#0b0b0e"/>
    </linearGradient>
  </defs>
  <rect width="{width}" height="{height}" rx="20" fill="url(#cbg)"/>
  <rect x="0.75" y="0.75" width="{width - 1.5}" height="{height - 1.5}" rx="19.25" fill="none" stroke="#27272a" stroke-width="1.2"/>

  <circle cx="34" cy="36" r="4" fill="#e50914"/>
  <text x="48" y="40" fill="#f5f5f7" font-family="-apple-system, BlinkMacSystemFont, SF Pro Text, Segoe UI, sans-serif" font-size="15" font-weight="600">Contribution Activity</text>

  <text x="{width - 34}" y="40" text-anchor="end" fill="#a1a1aa" font-family="-apple-system, BlinkMacSystemFont, SF Pro Text, Segoe UI, sans-serif" font-size="13.5" font-weight="500">{total_str} contributions in the last year · {active_days} active days</text>
  <line x1="28" y1="56" x2="{width - 28}" y2="56" stroke="#222226"/>

  {''.join(months_svg)}
  {''.join(days_svg)}
  {''.join(rects)}

  <text x="58" y="250" fill="#71717a" font-family="-apple-system, BlinkMacSystemFont, SF Pro Text, Segoe UI, sans-serif" font-size="11.5">Updated automatically from github.com/{USERNAME}</text>
  <text x="{lx0 - 34}" y="250" fill="#71717a" font-family="-apple-system, BlinkMacSystemFont, SF Pro Text, Segoe UI, sans-serif" font-size="11">Less</text>
  {''.join(legend_items)}
  <text x="{lx0 + 106}" y="250" fill="#71717a" font-family="-apple-system, BlinkMacSystemFont, SF Pro Text, Segoe UI, sans-serif" font-size="11">More</text>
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
