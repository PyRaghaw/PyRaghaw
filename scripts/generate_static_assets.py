#!/usr/bin/env python3
"""Generates original GitHub-native Linear/Raycast dark & light SVGs."""

from pathlib import Path
from theme import FONT_MONO, FONT_SANS, THEMES, esc

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
CARDS_DIR = ASSETS / "cards"

CARDS = [
    {
        "slug": "sentinel",
        "color": "#2dd4bf",
        "tag": "MACOS SECURITY",
        "title": "Sentinel (auto-lock)",
        "line1": "Native multi-display lock on seat departure,",
        "line2": "media auto-pause/resume & local vision alerts.",
        "stack": "Swift · Apple Vision · Python · Ollama",
        "glyph": "M20 8 L32 13 V21 C32 28 26.5 33 20 35 C13.5 33 8 28 8 21 V13 Z",
    },
    {
        "slug": "mailmind",
        "color": "#818cf8",
        "tag": "LOCAL NLP",
        "title": "MailMind",
        "line1": "Zero-storage email assistant for triaging,",
        "line2": "priority detection & smart reply drafts.",
        "stack": "Python · Local NLP · OAuth",
        "glyph": "M7 12 H33 V29 H7 Z M7 12 L20 22 L33 12",
    },
    {
        "slug": "gestureos",
        "color": "#38bdf8",
        "tag": "COMPUTER VISION",
        "title": "GestureOS & Hologram",
        "line1": "Real-time hand landmark tracking that turns",
        "line2": "webcam motion into an air cursor & hologram.",
        "stack": "Python · OpenCV · MediaPipe",
        "glyph": "M20 7 V33 M7 20 H33 M11 11 L29 29 M29 11 L11 29",
    },
    {
        "slug": "scholarconnect",
        "color": "#34d399",
        "tag": "OCR & SEARCH",
        "title": "ScholarConnect",
        "line1": "Parses academic marksheets via OCR to match",
        "line2": "scholarships and generate local study plans.",
        "stack": "Flask · Tesseract · OpenCV",
        "glyph": "M9 10 H31 V30 H9 Z M14 16 H26 M14 21 H22",
    },
    {
        "slug": "ragsystem",
        "color": "#a78bfa",
        "tag": "RETRIEVAL",
        "title": "RAG System",
        "line1": "Hybrid dense and sparse retrieval with",
        "line2": "re-ranking tuned for technical docs.",
        "stack": "TypeScript · Vector Search · BM25",
        "glyph": "M10 12 A6 6 0 1 0 22 12 A6 6 0 1 0 10 12 M21 21 L32 32",
    },
    {
        "slug": "dischargebuddy",
        "color": "#f472b6",
        "tag": "HEALTHCARE",
        "title": "Discharge Buddy",
        "line1": "Post-discharge patient companion combining",
        "line2": "prescription OCR & medication reminders.",
        "stack": "TypeScript · Voice · OCR",
        "glyph": "M20 9 V31 M9 20 H31",
    },
]


def render_banner(t: dict) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="330" viewBox="0 0 1200 330" role="img" aria-label="Raghaw Shukla — Software Engineer">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['stage_a']}"/>
      <stop offset="100%" stop-color="{t['stage_b']}"/>
    </linearGradient>
    <radialGradient id="aurora1" cx="82%" cy="22%" r="48%">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="{t['stage_a']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="aurora2" cx="62%" cy="88%" r="40%">
      <stop offset="0%" stop-color="{t['accent_alt']}" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="{t['stage_a']}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="accentLine" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['accent']}"/>
      <stop offset="100%" stop-color="{t['accent_alt']}"/>
    </linearGradient>
  </defs>

  <rect width="1200" height="330" rx="18" fill="url(#bg)"/>
  <rect width="1200" height="330" rx="18" fill="url(#aurora1)"/>
  <rect width="1200" height="330" rx="18" fill="url(#aurora2)"/>
  <rect x="0.75" y="0.75" width="1198.5" height="328.5" rx="17.25" fill="none" stroke="{t['border']}" stroke-width="1.2"/>

  <!-- Left intro -->
  <g transform="translate(56, 48)">
    <rect x="0" y="0" width="198" height="26" rx="13" fill="{t['pill_bg']}" stroke="{t['border']}"/>
    <circle cx="16" cy="13" r="4" fill="{t['pulse']}">
      <animate attributeName="opacity" values="1;0.4;1" dur="2s" repeatCount="indefinite"/>
    </circle>
    <text x="28" y="17" fill="{t['text_secondary']}" font-family="{FONT_MONO}" font-size="11">@PyRaghaw · Kolkata</text>
  </g>

  <text x="56" y="144" fill="{t['text_primary']}" font-family="{FONT_SANS}" font-size="60" font-weight="800" letter-spacing="-1.8">Raghaw Shukla</text>
  <text x="58" y="186" fill="{t['text_secondary']}" font-family="{FONT_SANS}" font-size="21" font-weight="400">Local-first AI tools, computer vision &amp; full-stack engineering.</text>

  <rect x="58" y="212" width="160" height="3" rx="1.5" fill="url(#accentLine)"/>

  <g transform="translate(56, 246)" font-family="{FONT_MONO}" font-size="11.5">
    <rect x="0" y="0" width="76" height="28" rx="8" fill="{t['pill_bg']}" stroke="{t['border']}"/>
    <text x="38" y="18" text-anchor="middle" fill="{t['text_primary']}">Python</text>
    <rect x="86" y="0" width="68" height="28" rx="8" fill="{t['pill_bg']}" stroke="{t['border']}"/>
    <text x="120" y="18" text-anchor="middle" fill="{t['text_primary']}">Swift</text>
    <rect x="164" y="0" width="98" height="28" rx="8" fill="{t['pill_bg']}" stroke="{t['border']}"/>
    <text x="213" y="18" text-anchor="middle" fill="{t['text_primary']}">TypeScript</text>
    <rect x="272" y="0" width="84" height="28" rx="8" fill="{t['pill_bg']}" stroke="{t['border']}"/>
    <text x="314" y="18" text-anchor="middle" fill="{t['text_primary']}">OpenCV</text>
    <rect x="366" y="0" width="98" height="28" rx="8" fill="{t['pill_bg']}" stroke="{t['border']}"/>
    <text x="415" y="18" text-anchor="middle" fill="{t['text_primary']}">RAG / LLMs</text>
  </g>

  <!-- Right visual: clean pipeline architecture diagram -->
  <g transform="translate(744, 52)">
    <rect width="400" height="226" rx="14" fill="{t['card_a']}" stroke="{t['border']}" stroke-width="1.2"/>
    <circle cx="22" cy="22" r="4" fill="#ef4444" opacity="0.8"/>
    <circle cx="36" cy="22" r="4" fill="#f59e0b" opacity="0.8"/>
    <circle cx="50" cy="22" r="4" fill="#10b981" opacity="0.8"/>
    <text x="378" y="26" text-anchor="end" fill="{t['text_muted']}" font-family="{FONT_MONO}" font-size="10.5">architecture.flow</text>
    <line x1="0" y1="42" x2="400" y2="42" stroke="{t['divider']}"/>

    <!-- Node flow -->
    <rect x="24" y="64" width="104" height="52" rx="9" fill="{t['pill_bg']}" stroke="{t['border']}"/>
    <text x="76" y="86" text-anchor="middle" fill="{t['accent_alt']}" font-family="{FONT_MONO}" font-size="10">INPUT</text>
    <text x="76" y="104" text-anchor="middle" fill="{t['text_primary']}" font-family="{FONT_SANS}" font-size="12" font-weight="600">Vision / Text</text>

    <path d="M128 90 H152" stroke="{t['accent']}" stroke-width="1.6" stroke-dasharray="4 3"/>

    <rect x="152" y="64" width="104" height="52" rx="9" fill="{t['pill_bg']}" stroke="{t['accent']}" stroke-opacity="0.7"/>
    <text x="204" y="86" text-anchor="middle" fill="{t['accent']}" font-family="{FONT_MONO}" font-size="10">ENGINE</text>
    <text x="204" y="104" text-anchor="middle" fill="{t['text_primary']}" font-family="{FONT_SANS}" font-size="12" font-weight="600">On-Device AI</text>

    <path d="M256 90 H280" stroke="{t['accent_alt']}" stroke-width="1.6" stroke-dasharray="4 3"/>

    <rect x="280" y="64" width="96" height="52" rx="9" fill="{t['pill_bg']}" stroke="{t['border']}"/>
    <text x="328" y="86" text-anchor="middle" fill="{t['pulse']}" font-family="{FONT_MONO}" font-size="10">OUTPUT</text>
    <text x="328" y="104" text-anchor="middle" fill="{t['text_primary']}" font-family="{FONT_SANS}" font-size="12" font-weight="600">Native App</text>

    <!-- Bottom bar -->
    <rect x="24" y="140" width="352" height="62" rx="10" fill="{t['card_b']}" stroke="{t['divider']}"/>
    <text x="40" y="164" fill="{t['text_secondary']}" font-family="{FONT_MONO}" font-size="11">focus  : macOS utilities · OCR · retrieval</text>
    <text x="40" y="185" fill="{t['text_muted']}" font-family="{FONT_MONO}" font-size="11">status : shipping daily on GitHub</text>
  </g>
</svg>
"""


def render_card(c: dict, t: dict) -> str:
    col = c["color"]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="560" height="202" viewBox="0 0 560 202" role="img" aria-label="{esc(c['title'])}">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['card_a']}"/>
      <stop offset="100%" stop-color="{t['card_b']}"/>
    </linearGradient>
    <radialGradient id="gl" cx="92%" cy="14%" r="48%">
      <stop offset="0%" stop-color="{col}" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="{t['card_a']}" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <rect width="560" height="202" rx="14" fill="url(#bg)"/>
  <rect width="560" height="202" rx="14" fill="url(#gl)"/>
  <rect x="0.75" y="0.75" width="558.5" height="200.5" rx="13.25" fill="none" stroke="{t['border']}" stroke-width="1.2"/>

  <g transform="translate(28, 24)">
    <rect width="40" height="40" rx="10" fill="{t['pill_bg']}" stroke="{t['border']}"/>
    <path d="{c['glyph']}" fill="none" stroke="{col}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  </g>

  <text x="82" y="40" fill="{col}" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" letter-spacing="1.2">{esc(c['tag'])}</text>
  <text x="82" y="64" fill="{t['text_primary']}" font-family="{FONT_SANS}" font-size="22" font-weight="700" letter-spacing="-0.4">{esc(c['title'])}</text>
  <text x="530" y="48" text-anchor="end" fill="{t['text_muted']}" font-family="{FONT_SANS}" font-size="16">↗</text>

  <text x="28" y="106" fill="{t['text_secondary']}" font-family="{FONT_SANS}" font-size="14.5">{esc(c['line1'])}</text>
  <text x="28" y="128" fill="{t['text_secondary']}" font-family="{FONT_SANS}" font-size="14.5">{esc(c['line2'])}</text>

  <line x1="28" y1="154" x2="532" y2="154" stroke="{t['divider']}"/>
  <text x="28" y="178" fill="{t['text_muted']}" font-family="{FONT_MONO}" font-size="11.5">{esc(c['stack'])}</text>
</svg>
"""


def render_system_profile(t: dict) -> str:
    cols = [
        ("AI & ML", "Applied Intelligence", "Python · PyTorch · Ollama", "RAG · Hugging Face · OCR", t["accent"], 40),
        ("VISION", "Computer Vision", "Apple Vision · OpenCV", "MediaPipe · YOLOv8", t["accent_alt"], 336),
        ("SYSTEMS", "Backend & Native", "FastAPI · Flask · Swift", "TypeScript · Node · SQL", "#38bdf8", 632),
        ("PRODUCT", "Web & Mobile", "React · Next.js · Tailwind", "Flutter · Docker · Git", "#a78bfa", 928),
    ]
    groups = []
    for k, title, l1, l2, col, x in cols:
        groups.append(
            f'<g transform="translate({x}, 36)">'
            f'<circle cx="5" cy="11" r="4" fill="{col}"/>'
            f'<text x="16" y="15" fill="{col}" font-family="{FONT_MONO}" font-size="11" font-weight="600" letter-spacing="1.2">{esc(k)}</text>'
            f'<text x="0" y="50" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="20" font-weight="700">{esc(title)}</text>'
            f'<text x="0" y="84" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="14">{esc(l1)}</text>'
            f'<text x="0" y="108" fill="{t["text_muted"]}" font-family="{FONT_SANS}" font-size="14">{esc(l2)}</text>'
            f"</g>"
        )
    divs = "".join(f'<line x1="{dx}" y1="36" x2="{dx}" y2="164" stroke="{t["divider"]}"/>' for dx in (308, 604, 900))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="200" viewBox="0 0 1200 200" role="img" aria-label="Technical Stack">
  <defs>
    <linearGradient id="specBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['card_a']}"/>
      <stop offset="100%" stop-color="{t['card_b']}"/>
    </linearGradient>
  </defs>
  <rect width="1200" height="200" rx="14" fill="url(#specBg)"/>
  <rect x="0.75" y="0.75" width="1198.5" height="198.5" rx="13.25" fill="none" stroke="{t['border']}" stroke-width="1.2"/>
  {''.join(groups)}
  {divs}
</svg>
"""


def main():
    ASSETS.mkdir(parents=True, exist_ok=True)
    CARDS_DIR.mkdir(parents=True, exist_ok=True)
    for mode, t in THEMES.items():
        (ASSETS / f"banner-{mode}.svg").write_text(render_banner(t))
        (ASSETS / f"system-profile-{mode}.svg").write_text(render_system_profile(t))
        for c in CARDS:
            (CARDS_DIR / f"{c['slug']}-{mode}.svg").write_text(render_card(c, t))
    print("Generated original Linear/Raycast static SVGs (dark + light).")


if __name__ == "__main__":
    main()
