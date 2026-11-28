#!/usr/bin/env python3
"""Generates dark & light static studio SVGs (banner, cards, capabilities, footer)."""

from pathlib import Path
from theme import FONT_DISPLAY, FONT_TEXT, THEMES, esc

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
CARDS_DIR = ASSETS / "cards"

CARDS = [
    {
        "slug": "sentinel",
        "dot_accent": True,
        "tag": "MACOS SECURITY",
        "title": "Sentinel",
        "line1": "Locks all displays when you leave your desk,",
        "line2": "pauses media, and resumes the moment you return.",
        "stack": "Swift · Apple Vision · Python · Ollama",
    },
    {
        "slug": "mailmind",
        "dot_accent": False,
        "tag": "LOCAL AI",
        "title": "MailMind",
        "line1": "Privacy-first email assistant for triaging,",
        "line2": "prioritizing, and drafting replies locally.",
        "stack": "Python · Local NLP · OAuth",
    },
    {
        "slug": "gestureos",
        "dot_accent": False,
        "tag": "COMPUTER VISION",
        "title": "GestureOS",
        "line1": "Real-time hand tracking that turns webcam",
        "line2": "gestures into an effortless air cursor.",
        "stack": "Python · OpenCV · MediaPipe",
    },
    {
        "slug": "scholarconnect",
        "dot_accent": False,
        "tag": "SEARCH & OCR",
        "title": "ScholarConnect",
        "line1": "Reads academic marksheets via OCR to match",
        "line2": "students with scholarships and study plans.",
        "stack": "Flask · Tesseract · OpenCV",
    },
    {
        "slug": "ragsystem",
        "dot_accent": False,
        "tag": "RETRIEVAL",
        "title": "RAG System",
        "line1": "Hybrid dense and sparse retrieval with",
        "line2": "re-ranking built for messy technical docs.",
        "stack": "TypeScript · Vector Search · BM25",
    },
    {
        "slug": "dischargebuddy",
        "dot_accent": True,
        "tag": "HEALTHCARE",
        "title": "Discharge Buddy",
        "line1": "Post-discharge companion for patients with",
        "line2": "prescription parsing and medication tracking.",
        "stack": "TypeScript · Voice · OCR",
    },
]


def render_banner(t: dict) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="360" viewBox="0 0 1200 360" role="img" aria-label="Raghaw Shukla — Software built with craft and clarity">
  <defs>
    <linearGradient id="stageBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['stage_a']}"/>
      <stop offset="55%" stop-color="{t['stage_b']}"/>
      <stop offset="100%" stop-color="{t['stage_a']}"/>
    </linearGradient>
    <radialGradient id="topStageLight" cx="50%" cy="0%" r="75%">
      <stop offset="0%" stop-color="{t['sheen']}" stop-opacity="{t['sheen_op']}"/>
      <stop offset="100%" stop-color="{t['stage_a']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="crimsonSubtle" cx="84%" cy="55%" r="36%">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="0.12"/>
      <stop offset="100%" stop-color="{t['stage_a']}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="headlineGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t['headline_a']}"/>
      <stop offset="100%" stop-color="{t['headline_b']}"/>
    </linearGradient>
    <linearGradient id="glassCard" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['glass_a']}"/>
      <stop offset="100%" stop-color="{t['glass_b']}"/>
    </linearGradient>
  </defs>

  <rect width="1200" height="360" rx="24" fill="url(#stageBg)"/>
  <rect width="1200" height="360" rx="24" fill="url(#topStageLight)"/>
  <rect width="1200" height="360" rx="24" fill="url(#crimsonSubtle)"/>
  <rect x="0.75" y="0.75" width="1198.5" height="358.5" rx="23.25" fill="none" stroke="{t['border']}" stroke-width="1.5"/>

  <circle cx="64" cy="54" r="4" fill="{t['accent']}"/>
  <text x="78" y="58" fill="{t['text_secondary']}" font-family="{FONT_TEXT}" font-size="13" font-weight="500" letter-spacing="0.4">Raghaw Shukla</text>
  <text x="1136" y="58" text-anchor="end" fill="{t['text_muted']}" font-family="{FONT_TEXT}" font-size="13">Kolkata, India</text>

  <text x="64" y="152" fill="url(#headlineGrad)" font-family="{FONT_DISPLAY}" font-size="64" font-weight="700" letter-spacing="-2.2">Software built with</text>
  <text x="64" y="218" fill="url(#headlineGrad)" font-family="{FONT_DISPLAY}" font-size="64" font-weight="700" letter-spacing="-2.2">craft &amp; clarity.</text>
  <text x="66" y="264" fill="{t['text_muted']}" font-family="{FONT_TEXT}" font-size="19">AI products, computer vision &amp; full-stack systems — from idea to production.</text>

  <g transform="translate(64, 296)" font-family="{FONT_TEXT}" font-size="12" font-weight="500">
    <rect x="0" y="0" width="76" height="28" rx="14" fill="{t['pill_bg']}" stroke="{t['border']}"/>
    <text x="38" y="18" text-anchor="middle" fill="{t['text_secondary']}">Python</text>
    <rect x="86" y="0" width="66" height="28" rx="14" fill="{t['pill_bg']}" stroke="{t['border']}"/>
    <text x="119" y="18" text-anchor="middle" fill="{t['text_secondary']}">Swift</text>
    <rect x="162" y="0" width="96" height="28" rx="14" fill="{t['pill_bg']}" stroke="{t['border']}"/>
    <text x="210" y="18" text-anchor="middle" fill="{t['text_secondary']}">TypeScript</text>
    <rect x="268" y="0" width="128" height="28" rx="14" fill="{t['pill_bg']}" stroke="{t['border']}"/>
    <text x="332" y="18" text-anchor="middle" fill="{t['text_secondary']}">Computer Vision</text>
    <rect x="406" y="0" width="106" height="28" rx="14" fill="{t['pill_bg']}" stroke="{t['border']}"/>
    <text x="459" y="18" text-anchor="middle" fill="{t['text_secondary']}">Applied AI</text>
  </g>

  <g transform="translate(835, 88)">
    <rect x="34" y="0" width="268" height="178" rx="18" fill="{t['glass_back']}" stroke="{t['border']}"/>
    <rect x="16" y="18" width="268" height="178" rx="18" fill="{t['glass_mid']}" stroke="{t['border']}"/>
    <rect x="0" y="36" width="268" height="178" rx="18" fill="url(#glassCard)" stroke="{t['glass_border']}" stroke-width="1.2"/>

    <circle cx="22" cy="58" r="4" fill="{t['text_muted']}"/>
    <circle cx="36" cy="58" r="4" fill="{t['text_muted']}"/>
    <circle cx="50" cy="58" r="4" fill="{t['text_muted']}"/>

    <rect x="22" y="84" width="44" height="3" rx="1.5" fill="{t['accent']}"/>
    <text x="22" y="114" fill="{t['text_primary']}" font-family="{FONT_DISPLAY}" font-size="22" font-weight="600">@PyRaghaw</text>
    <text x="22" y="138" fill="{t['text_muted']}" font-family="{FONT_TEXT}" font-size="13">20+ repositories shipped</text>

    <line x1="22" y1="162" x2="246" y2="162" stroke="{t['divider']}"/>
    <text x="22" y="186" fill="{t['text_secondary']}" font-family="{FONT_TEXT}" font-size="12">AI · Vision · macOS · Web</text>
  </g>
</svg>
"""


def render_card(c: dict, t: dict) -> str:
    dot = t["accent"] if c["dot_accent"] else t["text_primary"]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="560" height="204" viewBox="0 0 560 204" role="img" aria-label="{esc(c['title'])}">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['card_a']}"/>
      <stop offset="100%" stop-color="{t['card_b']}"/>
    </linearGradient>
    <radialGradient id="sheen" cx="15%" cy="0%" r="75%">
      <stop offset="0%" stop-color="{t['sheen']}" stop-opacity="{t['sheen_op']}"/>
      <stop offset="100%" stop-color="{t['card_a']}" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <rect width="560" height="204" rx="18" fill="url(#bg)"/>
  <rect width="560" height="204" rx="18" fill="url(#sheen)"/>
  <rect x="0.75" y="0.75" width="558.5" height="202.5" rx="17.25" fill="none" stroke="{t['border']}" stroke-width="1.2"/>

  <circle cx="34" cy="34" r="3.5" fill="{dot}"/>
  <text x="46" y="38" fill="{t['text_muted']}" font-family="{FONT_TEXT}" font-size="11.5" font-weight="600" letter-spacing="1.2">{esc(c['tag'])}</text>
  <text x="526" y="39" text-anchor="end" fill="{t['text_muted']}" font-family="{FONT_TEXT}" font-size="16">↗</text>

  <text x="32" y="78" fill="{t['text_primary']}" font-family="{FONT_DISPLAY}" font-size="26" font-weight="700" letter-spacing="-0.6">{esc(c['title'])}</text>
  <text x="32" y="110" fill="{t['text_secondary']}" font-family="{FONT_TEXT}" font-size="14.5">{esc(c['line1'])}</text>
  <text x="32" y="132" fill="{t['text_secondary']}" font-family="{FONT_TEXT}" font-size="14.5">{esc(c['line2'])}</text>

  <line x1="32" y1="158" x2="528" y2="158" stroke="{t['divider']}"/>
  <text x="32" y="180" fill="{t['text_muted']}" font-family="{FONT_TEXT}" font-size="12.5" font-weight="500">{esc(c['stack'])}</text>
</svg>
"""


def render_system_profile(t: dict) -> str:
    cols = [
        ("INTELLIGENCE", "Applied AI & LLMs", "Python · PyTorch · Ollama", "RAG · Hugging Face · OCR", "Local & Cloud Inference", 48),
        ("PERCEPTION", "Computer Vision", "Apple Vision · OpenCV", "MediaPipe · YOLOv8", "Real-Time Tracking", 346),
        ("SYSTEMS", "Backend & Native", "FastAPI · Flask · Swift", "Node · TypeScript · SQL", "macOS Daemons & APIs", 630),
        ("PRODUCT", "Web & Mobile", "React · Next.js · Tailwind", "Flutter · React Native", "Docker · CI/CD · Git", 926),
    ]
    groups = []
    for k, title, l1, l2, l3, x in cols:
        groups.append(
            f'<g transform="translate({x}, 44)">'
            f'<text x="0" y="16" fill="{t["text_muted"]}" font-family="{FONT_TEXT}" font-size="12" font-weight="600" letter-spacing="1.2">{esc(k)}</text>'
            f'<text x="0" y="54" fill="{t["text_primary"]}" font-family="{FONT_DISPLAY}" font-size="22" font-weight="600">{esc(title)}</text>'
            f'<text x="0" y="92" fill="{t["text_secondary"]}" font-family="{FONT_TEXT}" font-size="14">{esc(l1)}</text>'
            f'<text x="0" y="118" fill="{t["text_secondary"]}" font-family="{FONT_TEXT}" font-size="14">{esc(l2)}</text>'
            f'<text x="0" y="144" fill="{t["text_muted"]}" font-family="{FONT_TEXT}" font-size="14">{esc(l3)}</text>'
            f"</g>"
        )
    divs = "".join(f'<line x1="{dx}" y1="42" x2="{dx}" y2="228" stroke="{t["divider"]}"/>' for dx in (316, 600, 896))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="270" viewBox="0 0 1200 270" role="img" aria-label="Technical Capabilities">
  <defs>
    <linearGradient id="specBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['card_a']}"/>
      <stop offset="100%" stop-color="{t['card_b']}"/>
    </linearGradient>
  </defs>
  <rect width="1200" height="270" rx="20" fill="url(#specBg)"/>
  <rect x="0.75" y="0.75" width="1198.5" height="268.5" rx="19.25" fill="none" stroke="{t['border']}" stroke-width="1.2"/>
  {''.join(groups)}
  {divs}
</svg>
"""


def render_connect(t: dict) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="148" viewBox="0 0 1200 148" role="img" aria-label="Connect with Raghaw Shukla">
  <defs>
    <linearGradient id="cBg" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['card_b']}"/>
      <stop offset="50%" stop-color="{t['card_a']}"/>
      <stop offset="100%" stop-color="{t['card_b']}"/>
    </linearGradient>
  </defs>
  <rect width="1200" height="148" rx="20" fill="url(#cBg)"/>
  <rect x="0.75" y="0.75" width="1198.5" height="146.5" rx="19.25" fill="none" stroke="{t['border']}" stroke-width="1.2"/>
  <text x="600" y="64" text-anchor="middle" fill="{t['text_primary']}" font-family="{FONT_DISPLAY}" font-size="25" font-weight="600" letter-spacing="-0.4">Have something ambitious in mind?</text>
  <text x="600" y="96" text-anchor="middle" fill="{t['text_muted']}" font-family="{FONT_TEXT}" font-size="15">Always open to thoughtful engineering work and product collaborations.</text>
</svg>
"""


def main():
    ASSETS.mkdir(parents=True, exist_ok=True)
    CARDS_DIR.mkdir(parents=True, exist_ok=True)
    for mode, t in THEMES.items():
        (ASSETS / f"banner-{mode}.svg").write_text(render_banner(t))
        (ASSETS / f"system-profile-{mode}.svg").write_text(render_system_profile(t))
        (ASSETS / f"connect-{mode}.svg").write_text(render_connect(t))
        for c in CARDS:
            (CARDS_DIR / f"{c['slug']}-{mode}.svg").write_text(render_card(c, t))
    print("Generated dark + light static studio SVGs.")


if __name__ == "__main__":
    main()
