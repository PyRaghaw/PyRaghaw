#!/usr/bin/env python3
"""Generates dark & light editorial SVGs matching raghawshukla.xyz."""

from pathlib import Path
from theme import FONT_MONO, FONT_SANS, FONT_SERIF, THEMES, crosshairs, esc

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
CARDS_DIR = ASSETS / "cards"

CARDS = [
    {
        "slug": "sentinel",
        "idx": "01",
        "tag": "MACOS_SECURITY",
        "title": "Sentinel",
        "line1": "Native multi-display lock on seat departure,",
        "line2": "auto-media pause/resume & Apple Vision dossiers.",
        "stack": "Swift · Apple Vision · Python · Ollama",
        "glyph": "M20 8 L32 13 V21 C32 28 26.5 33 20 35 C13.5 33 8 28 8 21 V13 Z",
    },
    {
        "slug": "mailmind",
        "idx": "02",
        "tag": "LOCAL_NLP",
        "title": "MailMind",
        "line1": "Zero-storage email intelligence for priority",
        "line2": "scoring, triage & local quick-reply drafting.",
        "stack": "Python · Local NLP · OAuth",
        "glyph": "M7 12 H33 V29 H7 Z M7 12 L20 22 L33 12",
    },
    {
        "slug": "gestureos",
        "idx": "03",
        "tag": "SPATIAL_VISION",
        "title": "GestureOS",
        "line1": "Real-time hand landmark tracking turning",
        "line2": "webcam motion into an air-cursor & hologram.",
        "stack": "Python · OpenCV · MediaPipe",
        "glyph": "M20 7 V33 M7 20 H33 M11 11 L29 29 M29 11 L11 29",
    },
    {
        "slug": "scholarconnect",
        "idx": "04",
        "tag": "OCR_SEARCH",
        "title": "ScholarConnect",
        "line1": "Reads academic marksheets via OCR to map",
        "line2": "eligibility and build local study roadmaps.",
        "stack": "Flask · Tesseract · OpenCV",
        "glyph": "M9 10 H31 V30 H9 Z M14 16 H26 M14 21 H22",
    },
    {
        "slug": "ragsystem",
        "idx": "05",
        "tag": "HYBRID_RAG",
        "title": "RAG System",
        "line1": "Dense + sparse retrieval pipeline with",
        "line2": "re-ranking engineered for technical corpora.",
        "stack": "TypeScript · Vector Search · BM25",
        "glyph": "M10 12 A6 6 0 1 0 22 12 A6 6 0 1 0 10 12 M21 21 L32 32",
    },
    {
        "slug": "dischargebuddy",
        "idx": "06",
        "tag": "HEALTHCARE_AI",
        "title": "Discharge Buddy",
        "line1": "Post-hospital recovery companion with voice",
        "line2": "guidance, prescription OCR & med schedules.",
        "stack": "TypeScript · Voice · OCR",
        "glyph": "M20 9 V31 M9 20 H31",
    },
]


def render_banner(t: dict) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="390" viewBox="0 0 1200 390" role="img" aria-label="Raghaw Shukla — I craft what others only talk about">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['stage_a']}"/>
      <stop offset="100%" stop-color="{t['stage_b']}"/>
    </linearGradient>
    <radialGradient id="mist" cx="76%" cy="42%" r="48%">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="0.14"/>
      <stop offset="100%" stop-color="{t['stage_a']}" stop-opacity="0"/>
    </radialGradient>
    <filter id="grain">
      <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" stitchTiles="stitch"/>
      <feColorMatrix type="saturate" values="0"/>
      <feComponentTransfer><feFuncA type="table" tableValues="0 0.045"/></feComponentTransfer>
    </filter>
  </defs>

  <rect width="1200" height="390" rx="16" fill="url(#bg)"/>
  <rect width="1200" height="390" rx="16" fill="url(#mist)"/>
  <rect width="1200" height="390" rx="16" filter="url(#grain)"/>
  <rect x="0.75" y="0.75" width="1198.5" height="388.5" rx="15.25" fill="none" stroke="{t['border']}" stroke-width="1.2"/>
  {crosshairs(1200, 390, t['crosshair'], 18)}

  <!-- Top telemetry header -->
  <text x="56" y="54" fill="{t['text_muted']}" font-family="{FONT_MONO}" font-size="11.5" letter-spacing="2">[ RAGHAW_SHUKLA // PYRAGHAW ]</text>
  <circle cx="932" cy="50" r="4" fill="{t['pulse']}">
    <animate attributeName="opacity" values="1;0.3;1" dur="1.6s" repeatCount="indefinite"/>
  </circle>
  <text x="944" y="54" fill="{t['text_muted']}" font-family="{FONT_MONO}" font-size="11.5" letter-spacing="1.4">LOCAL_LOGIC: ENABLED · 12-18ms</text>
  <line x1="56" y1="74" x2="1144" y2="74" stroke="{t['divider']}"/>

  <!-- Editorial Serif Hero -->
  <text x="56" y="182" fill="{t['text_primary']}" font-family="{FONT_SERIF}" font-size="92" font-weight="400" letter-spacing="1">I CRAFT</text>
  <text x="60" y="222" fill="{t['accent']}" font-family="{FONT_MONO}" font-size="18" font-weight="500" letter-spacing="4.5">WHAT OTHERS ONLY TALK ABOUT.</text>

  <text x="60" y="272" fill="{t['text_secondary']}" font-family="{FONT_MONO}" font-size="13.5">I build what others 'Prompt'. No wrappers. No shortcuts. Pure owned logic.</text>
  <text x="60" y="296" fill="{t['text_muted']}" font-family="{FONT_MONO}" font-size="12.5">&gt; B.Tech CSE · Academy of Technology · Kolkata, WB</text>

  <!-- Bottom architectural rule -->
  <line x1="56" y1="330" x2="780" y2="330" stroke="{t['divider']}"/>
  <text x="56" y="356" fill="{t['text_muted']}" font-family="{FONT_MONO}" font-size="11" letter-spacing="1.8">PYTHON · ML · COMPUTER VISION · SWIFT · FULL-STACK SYSTEMS</text>

  <!-- Right Geometric Astrolabe / Viewfinder Emblem -->
  <g transform="translate(970, 212)" stroke="{t['crosshair']}" fill="none">
    <rect x="-112" y="-112" width="224" height="224" stroke="{t['divider']}" stroke-width="1"/>
    <circle r="88" stroke-width="1" stroke-dasharray="2 6" opacity="0.8">
      <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="36s" repeatCount="indefinite"/>
    </circle>
    <circle r="62" stroke="{t['accent']}" stroke-width="1.2" stroke-dasharray="90 30" opacity="0.85">
      <animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="20s" repeatCount="indefinite"/>
    </circle>
    <polygon points="0,-42 36,22 -36,22" stroke="{t['text_primary']}" stroke-width="1.2" opacity="0.85"/>
    <circle r="3.5" fill="{t['text_primary']}" stroke="none"/>
    <line x1="-112" y1="0" x2="-74" y2="0" stroke="{t['divider']}"/>
    <line x1="74" y1="0" x2="112" y2="0" stroke="{t['divider']}"/>
    <text y="132" text-anchor="middle" fill="{t['text_muted']}" stroke="none" font-family="{FONT_MONO}" font-size="10" letter-spacing="2">OWNED_LOGIC_ENGINE</text>
  </g>
</svg>
"""


def render_card(c: dict, t: dict) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="560" height="214" viewBox="0 0 560 214" role="img" aria-label="{esc(c['title'])}">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['card_a']}"/>
      <stop offset="100%" stop-color="{t['card_b']}"/>
    </linearGradient>
  </defs>

  <rect width="560" height="214" rx="12" fill="url(#bg)"/>
  <rect x="0.75" y="0.75" width="558.5" height="212.5" rx="11.25" fill="none" stroke="{t['border']}" stroke-width="1.2"/>
  {crosshairs(560, 214, t['crosshair'], 12)}

  <text x="32" y="38" fill="{t['accent']}" font-family="{FONT_MONO}" font-size="11" font-weight="500" letter-spacing="1.4">[ {c['idx']} // {esc(c['tag'])} ]</text>

  <!-- Minimal geometric glyph badge -->
  <g transform="translate(492, 22)">
    <rect width="40" height="40" rx="8" fill="{t['pill_bg']}" stroke="{t['border']}"/>
    <path d="{c['glyph']}" fill="none" stroke="{t['text_primary']}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>
  </g>

  <text x="32" y="84" fill="{t['text_primary']}" font-family="{FONT_SERIF}" font-size="31" font-weight="400" letter-spacing="0.4">{esc(c['title'])}</text>
  <text x="32" y="118" fill="{t['text_secondary']}" font-family="{FONT_MONO}" font-size="12.5">{esc(c['line1'])}</text>
  <text x="32" y="138" fill="{t['text_secondary']}" font-family="{FONT_MONO}" font-size="12.5">{esc(c['line2'])}</text>

  <line x1="32" y1="166" x2="528" y2="166" stroke="{t['divider']}"/>
  <text x="32" y="188" fill="{t['text_muted']}" font-family="{FONT_MONO}" font-size="11.5">{esc(c['stack'])}</text>
  <text x="528" y="188" text-anchor="end" fill="{t['accent']}" font-family="{FONT_MONO}" font-size="12">INSPECT ↗</text>
</svg>
"""


def render_system_profile(t: dict) -> str:
    cols = [
        ("01", "INTELLIGENCE", "Applied AI & LLMs", "Python · PyTorch · Ollama", "RAG · Hugging Face · OCR", 44),
        ("02", "PERCEPTION", "Computer Vision", "Apple Vision · OpenCV", "MediaPipe · YOLOv8", 336),
        ("03", "ARCHITECTURE", "Systems & Backend", "FastAPI · Flask · Swift", "TypeScript · SQL · Daemons", 628),
        ("04", "EXECUTION", "Product & Ops", "React · Next.js · Flutter", "Docker · CI/CD · Git", 920),
    ]
    groups = []
    for idx, k, title, l1, l2, x in cols:
        groups.append(
            f'<g transform="translate({x}, 40)">'
            f'<text x="0" y="16" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="11" letter-spacing="1.4">[ {idx} // {esc(k)} ]</text>'
            f'<text x="0" y="54" fill="{t["text_primary"]}" font-family="{FONT_SERIF}" font-size="25">{esc(title)}</text>'
            f'<text x="0" y="92" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="12.5">{esc(l1)}</text>'
            f'<text x="0" y="116" fill="{t["text_muted"]}" font-family="{FONT_MONO}" font-size="12.5">{esc(l2)}</text>'
            f"</g>"
        )
    divs = "".join(f'<line x1="{dx}" y1="38" x2="{dx}" y2="176" stroke="{t["divider"]}"/>' for dx in (308, 600, 892))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="214" viewBox="0 0 1200 214" role="img" aria-label="Technical Capabilities">
  <defs>
    <linearGradient id="specBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['card_a']}"/>
      <stop offset="100%" stop-color="{t['card_b']}"/>
    </linearGradient>
  </defs>
  <rect width="1200" height="214" rx="12" fill="url(#specBg)"/>
  <rect x="0.75" y="0.75" width="1198.5" height="212.5" rx="11.25" fill="none" stroke="{t['border']}" stroke-width="1.2"/>
  {crosshairs(1200, 214, t['crosshair'], 14)}
  {''.join(groups)}
  {divs}
</svg>
"""


def render_connect(t: dict) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="164" viewBox="0 0 1200 164" role="img" aria-label="Connect with Raghaw Shukla">
  <defs>
    <linearGradient id="cBg" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['card_b']}"/>
      <stop offset="50%" stop-color="{t['card_a']}"/>
      <stop offset="100%" stop-color="{t['card_b']}"/>
    </linearGradient>
  </defs>
  <rect width="1200" height="164" rx="12" fill="url(#cBg)"/>
  <rect x="0.75" y="0.75" width="1198.5" height="162.5" rx="11.25" fill="none" stroke="{t['border']}" stroke-width="1.2"/>
  {crosshairs(1200, 164, t['crosshair'], 14)}
  <text x="600" y="64" text-anchor="middle" fill="{t['text_primary']}" font-family="{FONT_SERIF}" font-size="32" letter-spacing="0.6">In a world of rented APIs, I build owned logic.</text>
  <text x="600" y="102" text-anchor="middle" fill="{t['text_muted']}" font-family="{FONT_MONO}" font-size="12" letter-spacing="2.2">OPEN FOR AMBITIOUS SYSTEMS &amp; RESEARCH COLLABORATIONS</text>
  <line x1="420" y1="126" x2="780" y2="126" stroke="{t['accent']}" stroke-opacity="0.5"/>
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
    print("Generated Obsidian-Bone-Moss static SVGs (dark + light).")


if __name__ == "__main__":
    main()
