#!/usr/bin/env python3
"""Generates Apple/Netflix-inspired matte dark Bento cards in assets/cards/."""

from html import escape
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent.parent / "assets" / "cards"

CARDS = [
    {
        "file": "sentinel.svg",
        "dot": "#e50914",
        "tag": "MACOS SECURITY",
        "title": "Sentinel",
        "line1": "Locks all displays when you leave your desk,",
        "line2": "pauses media, and resumes the moment you return.",
        "stack": "Swift · Apple Vision · Python · Ollama",
    },
    {
        "file": "mailmind.svg",
        "dot": "#f5f5f7",
        "tag": "LOCAL AI",
        "title": "MailMind",
        "line1": "Privacy-first email assistant for triaging,",
        "line2": "prioritizing, and drafting replies locally.",
        "stack": "Python · Local NLP · OAuth",
    },
    {
        "file": "gestureos.svg",
        "dot": "#f5f5f7",
        "tag": "COMPUTER VISION",
        "title": "GestureOS",
        "line1": "Real-time hand tracking that turns webcam",
        "line2": "gestures into an effortless air cursor.",
        "stack": "Python · OpenCV · MediaPipe",
    },
    {
        "file": "scholarconnect.svg",
        "dot": "#f5f5f7",
        "tag": "SEARCH & OCR",
        "title": "ScholarConnect",
        "line1": "Reads academic marksheets via OCR to match",
        "line2": "students with scholarships and study plans.",
        "stack": "Flask · Tesseract · OpenCV",
    },
    {
        "file": "ragsystem.svg",
        "dot": "#f5f5f7",
        "tag": "RETRIEVAL",
        "title": "RAG System",
        "line1": "Hybrid dense and sparse retrieval with",
        "line2": "re-ranking built for messy technical docs.",
        "stack": "TypeScript · Vector Search · BM25",
    },
    {
        "file": "dischargebuddy.svg",
        "dot": "#e50914",
        "tag": "HEALTHCARE",
        "title": "Discharge Buddy",
        "line1": "Post-discharge companion for patients with",
        "line2": "prescription parsing and medication tracking.",
        "stack": "TypeScript · Voice · OCR",
    },
]


def render_card(c: dict) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="560" height="204" viewBox="0 0 560 204" role="img" aria-label="{escape(c['title'])}">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#141417"/>
      <stop offset="100%" stop-color="#0d0d10"/>
    </linearGradient>
    <radialGradient id="sheen" cx="15%" cy="0%" r="75%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="#141417" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <rect width="560" height="204" rx="18" fill="url(#bg)"/>
  <rect width="560" height="204" rx="18" fill="url(#sheen)"/>
  <rect x="0.75" y="0.75" width="558.5" height="202.5" rx="17.25" fill="none" stroke="#27272a" stroke-width="1.2"/>

  <circle cx="34" cy="34" r="3.5" fill="{c['dot']}"/>
  <text x="46" y="38" fill="#86868b" font-family="-apple-system, BlinkMacSystemFont, SF Pro Text, Segoe UI, sans-serif" font-size="11.5" font-weight="600" letter-spacing="1.2">{escape(c['tag'])}</text>
  <text x="526" y="39" text-anchor="end" fill="#71717a" font-family="-apple-system, BlinkMacSystemFont, SF Pro Text, sans-serif" font-size="16">↗</text>

  <text x="32" y="78" fill="#f5f5f7" font-family="-apple-system, BlinkMacSystemFont, SF Pro Display, Segoe UI, sans-serif" font-size="26" font-weight="700" letter-spacing="-0.6">{escape(c['title'])}</text>
  <text x="32" y="110" fill="#a1a1aa" font-family="-apple-system, BlinkMacSystemFont, SF Pro Text, Segoe UI, sans-serif" font-size="14.5">{escape(c['line1'])}</text>
  <text x="32" y="132" fill="#a1a1aa" font-family="-apple-system, BlinkMacSystemFont, SF Pro Text, Segoe UI, sans-serif" font-size="14.5">{escape(c['line2'])}</text>

  <line x1="32" y1="158" x2="528" y2="158" stroke="#222226"/>
  <text x="32" y="180" fill="#71717a" font-family="-apple-system, BlinkMacSystemFont, SF Pro Text, Segoe UI, sans-serif" font-size="12.5" font-weight="500">{escape(c['stack'])}</text>
</svg>
"""


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for c in CARDS:
        (OUT_DIR / c["file"]).write_text(render_card(c))
    print(f"Generated {len(CARDS)} matte studio cards in {OUT_DIR}")


if __name__ == "__main__":
    main()
