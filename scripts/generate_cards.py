#!/usr/bin/env python3
"""Generates cohesive dark-glass Bento project cards in assets/cards/."""

from html import escape
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent.parent / "assets" / "cards"

CARDS = [
    {
        "file": "sentinel.svg",
        "accent": "#22d3ee",
        "tag": "MACOS SECURITY · SWIFT + PYTHON",
        "title": "Sentinel (auto-lock)",
        "line1": "Biometric presence auto-lock across all displays,",
        "line2": "media auto-pause, Menu Bar OS & Ollama dossiers.",
        "chips": ["Swift", "Apple Vision", "Ollama", "OpenCV"],
    },
    {
        "file": "mailmind.svg",
        "accent": "#38bdf8",
        "tag": "LOCAL NLP · PRIVACY-FIRST",
        "title": "MailMind",
        "line1": "Privacy-first email triage assistant with smart",
        "line2": "categorization, priority scoring & quick replies.",
        "chips": ["Python", "Local NLP", "OAuth", "HTML/JS"],
    },
    {
        "file": "gestureos.svg",
        "accent": "#818cf8",
        "tag": "COMPUTER VISION · INTERACTION",
        "title": "GestureOS & Hologram",
        "line1": "Real-time hand landmark air-cursor control and",
        "line2": "3D holographic interface driven by webcam.",
        "chips": ["Python", "OpenCV", "MediaPipe", "CV"],
    },
    {
        "file": "scholarconnect.svg",
        "accent": "#34d399",
        "tag": "OCR + SEMANTIC MATCHING",
        "title": "ScholarConnect",
        "line1": "AI scholarship discovery and marksheet OCR",
        "line2": "engine generating local exam study roadmaps.",
        "chips": ["Flask", "Tesseract", "OpenCV", "OCR"],
    },
    {
        "file": "ragsystem.svg",
        "accent": "#a78bfa",
        "tag": "HYBRID RETRIEVAL · LLMS",
        "title": "RAG System",
        "line1": "Dense + sparse hybrid retrieval pipeline with",
        "line2": "re-ranking engineered for dense technical docs.",
        "chips": ["TypeScript", "Vector Search", "BM25", "RAG"],
    },
    {
        "file": "dischargebuddy.svg",
        "accent": "#f472b6",
        "tag": "HEALTHCARE AI · COMPANION",
        "title": "Discharge Buddy (VANI)",
        "line1": "Post-discharge patient assistant combining",
        "line2": "prescription parsing, recovery & med tracking.",
        "chips": ["TypeScript", "Voice AI", "OCR", "Full-Stack"],
    },
]


def render_card(c: dict) -> str:
    accent = c["accent"]
    chips_svg = []
    cx = 28
    for chip in c["chips"]:
        w = max(56, len(chip) * 8 + 20)
        chips_svg.append(
            f'<rect x="{cx}" y="148" width="{w}" height="24" rx="6" fill="#0b1526" stroke="#1e293b"/>'
            f'<text x="{cx + w/2}" y="164" text-anchor="middle" fill="#cbd5e1" '
            f'font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11">{escape(chip)}</text>'
        )
        cx += w + 8

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="560" height="196" viewBox="0 0 560 196" role="img" aria-label="{escape(c['title'])}">
  <defs>
    <linearGradient id="cbg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#050b16"/>
      <stop offset="100%" stop-color="#0a1426"/>
    </linearGradient>
    <radialGradient id="glow" cx="90%" cy="15%" r="55%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#050b16" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect width="560" height="196" rx="16" fill="url(#cbg)" stroke="#1e3a5f" stroke-width="1.3"/>
  <rect width="560" height="196" rx="16" fill="url(#glow)"/>
  <rect x="28" y="1" width="120" height="2.5" rx="1.25" fill="{accent}"/>

  <text x="28" y="34" fill="{accent}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" font-weight="700" letter-spacing="1.4">{escape(c['tag'])}</text>
  <text x="532" y="36" text-anchor="end" fill="{accent}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="16" font-weight="700">↗</text>

  <text x="28" y="70" fill="#f8fafc" font-family="-apple-system, BlinkMacSystemFont, Segoe UI, sans-serif" font-size="24" font-weight="700">{escape(c['title'])}</text>
  <text x="28" y="102" fill="#94a3b8" font-family="-apple-system, BlinkMacSystemFont, Segoe UI, sans-serif" font-size="14">{escape(c['line1'])}</text>
  <text x="28" y="124" fill="#94a3b8" font-family="-apple-system, BlinkMacSystemFont, Segoe UI, sans-serif" font-size="14">{escape(c['line2'])}</text>

  {''.join(chips_svg)}
</svg>
"""


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for c in CARDS:
        (OUT_DIR / c["file"]).write_text(render_card(c))
    print(f"Generated {len(CARDS)} bento cards in {OUT_DIR}")


if __name__ == "__main__":
    main()
