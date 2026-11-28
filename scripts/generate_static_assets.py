#!/usr/bin/env python3
"""Generates minimalist Apple x Netflix dark & light studio hero and product cards."""

from pathlib import Path
from theme import FONT_DISPLAY, FONT_TEXT, THEMES, esc

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
CARDS_DIR = ASSETS / "cards"


def render_banner(t: dict) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="380" viewBox="0 0 1200 380" role="img" aria-label="Raghaw Shukla — Software Engineer">
  <defs>
    <linearGradient id="stage" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t['bg']}"/>
      <stop offset="100%" stop-color="{t['surface']}"/>
    </linearGradient>
    <radialGradient id="topKey" cx="50%" cy="-10%" r="85%">
      <stop offset="0%" stop-color="{t['rim']}" stop-opacity="0.11"/>
      <stop offset="55%" stop-color="{t['rim']}" stop-opacity="0.02"/>
      <stop offset="100%" stop-color="{t['bg']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="cinemaRed" cx="50%" cy="115%" r="55%">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="0.14"/>
      <stop offset="100%" stop-color="{t['bg']}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="titleMetal" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t['text_primary']}"/>
      <stop offset="100%" stop-color="{t['text_secondary']}"/>
    </linearGradient>
    <linearGradient id="rimArc" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['rim']}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{t['rim']}" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="{t['rim']}" stop-opacity="0"/>
    </linearGradient>
  </defs>

  <rect width="1200" height="380" rx="24" fill="url(#stage)"/>
  <rect width="1200" height="380" rx="24" fill="url(#topKey)"/>
  <rect width="1200" height="380" rx="24" fill="url(#cinemaRed)"/>
  <rect x="0.75" y="0.75" width="1198.5" height="378.5" rx="23.25" fill="none" stroke="{t['border']}" stroke-width="1"/>

  <!-- Subtle titanium horizon arc -->
  <path d="M120 330 Q600 248 1080 330" fill="none" stroke="url(#rimArc)" stroke-width="1.2"/>

  <!-- Pure centered Apple Keynote typography -->
  <text x="600" y="96" text-anchor="middle" fill="{t['accent']}" font-family="{FONT_TEXT}" font-size="12" font-weight="600" letter-spacing="3">PYRAGHAW · KOLKATA</text>
  <text x="600" y="182" text-anchor="middle" fill="url(#titleMetal)" font-family="{FONT_DISPLAY}" font-size="78" font-weight="700" letter-spacing="-2.6">Raghaw Shukla</text>
  <text x="600" y="232" text-anchor="middle" fill="{t['text_secondary']}" font-family="{FONT_TEXT}" font-size="22" font-weight="400" letter-spacing="-0.2">AI Systems, Computer Vision &amp; Native Software.</text>
  <text x="600" y="274" text-anchor="middle" fill="{t['text_muted']}" font-family="{FONT_TEXT}" font-size="15">Python  ·  Swift  ·  TypeScript</text>
</svg>
"""


def render_sentinel_card(t: dict) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="560" height="280" viewBox="0 0 560 280" role="img" aria-label="Sentinel">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['surface']}"/>
      <stop offset="100%" stop-color="{t['bg']}"/>
    </linearGradient>
    <radialGradient id="lensGlow" cx="78%" cy="68%" r="45%">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="{t['bg']}" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect width="560" height="280" rx="22" fill="url(#bg)"/>
  <rect width="560" height="280" rx="22" fill="url(#lensGlow)"/>
  <rect x="0.75" y="0.75" width="558.5" height="278.5" rx="21.25" fill="none" stroke="{t['border']}" stroke-width="1"/>

  <text x="36" y="46" fill="{t['accent']}" font-family="{FONT_TEXT}" font-size="11.5" font-weight="600" letter-spacing="1.6">MACOS SECURITY</text>
  <text x="36" y="90" fill="{t['text_primary']}" font-family="{FONT_DISPLAY}" font-size="36" font-weight="700" letter-spacing="-1">Sentinel</text>
  <text x="36" y="124" fill="{t['text_secondary']}" font-family="{FONT_TEXT}" font-size="15">Auto-locks all displays when you step away,</text>
  <text x="36" y="146" fill="{t['text_secondary']}" font-family="{FONT_TEXT}" font-size="15">pauses media, and resumes on return.</text>

  <!-- Minimalist MacBook + Iris silhouette -->
  <g transform="translate(338, 138)" fill="none" stroke="{t['text_muted']}" stroke-width="1.3">
    <rect x="0" y="0" width="182" height="114" rx="10" fill="{t['surface_elevated']}" stroke="{t['border']}"/>
    <circle cx="91" cy="57" r="28" stroke="{t['text_secondary']}" stroke-opacity="0.5"/>
    <circle cx="91" cy="57" r="16" stroke="{t['accent']}" stroke-opacity="0.85"/>
    <circle cx="91" cy="57" r="5" fill="{t['accent']}" stroke="none"/>
    <line x1="-18" y1="118" x2="200" y2="118" stroke="{t['text_muted']}" stroke-width="2" stroke-linecap="round"/>
  </g>

  <text x="36" y="246" fill="{t['text_muted']}" font-family="{FONT_TEXT}" font-size="13">Swift · Apple Vision · Ollama</text>
</svg>
"""


def render_gesture_card(t: dict) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="560" height="280" viewBox="0 0 560 280" role="img" aria-label="GestureOS">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['surface']}"/>
      <stop offset="100%" stop-color="{t['bg']}"/>
    </linearGradient>
    <radialGradient id="gGlow" cx="76%" cy="68%" r="44%">
      <stop offset="0%" stop-color="{t['rim']}" stop-opacity="0.09"/>
      <stop offset="100%" stop-color="{t['bg']}" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect width="560" height="280" rx="22" fill="url(#bg)"/>
  <rect width="560" height="280" rx="22" fill="url(#gGlow)"/>
  <rect x="0.75" y="0.75" width="558.5" height="278.5" rx="21.25" fill="none" stroke="{t['border']}" stroke-width="1"/>

  <text x="36" y="46" fill="{t['text_muted']}" font-family="{FONT_TEXT}" font-size="11.5" font-weight="600" letter-spacing="1.6">SPATIAL COMPUTING</text>
  <text x="36" y="90" fill="{t['text_primary']}" font-family="{FONT_DISPLAY}" font-size="36" font-weight="700" letter-spacing="-1">GestureOS</text>
  <text x="36" y="124" fill="{t['text_secondary']}" font-family="{FONT_TEXT}" font-size="15">Turns hand landmarks into a low-latency</text>
  <text x="36" y="146" fill="{t['text_secondary']}" font-family="{FONT_TEXT}" font-size="15">air cursor and 3D hologram controller.</text>

  <!-- Minimal spatial constellation -->
  <g transform="translate(362, 134)" stroke="{t['text_secondary']}" stroke-width="1.2" fill="none">
    <circle cx="76" cy="56" r="50" stroke="{t['border']}"/>
    <circle cx="76" cy="56" r="30" stroke="{t['text_muted']}" stroke-dasharray="3 5"/>
    <path d="M40 82 L68 48 L96 62 L114 26" stroke="{t['text_primary']}" stroke-width="1.5"/>
    <circle cx="40" cy="82" r="3.5" fill="{t['text_primary']}" stroke="none"/>
    <circle cx="68" cy="48" r="3.5" fill="{t['text_primary']}" stroke="none"/>
    <circle cx="96" cy="62" r="3.5" fill="{t['text_primary']}" stroke="none"/>
    <circle cx="114" cy="26" r="4.5" fill="{t['accent']}" stroke="none"/>
  </g>

  <text x="36" y="246" fill="{t['text_muted']}" font-family="{FONT_TEXT}" font-size="13">Python · OpenCV · MediaPipe</text>
</svg>
"""


def render_mailmind_card(t: dict) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="560" height="280" viewBox="0 0 560 280" role="img" aria-label="MailMind">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['surface']}"/>
      <stop offset="100%" stop-color="{t['bg']}"/>
    </linearGradient>
  </defs>
  <rect width="560" height="280" rx="22" fill="url(#bg)"/>
  <rect x="0.75" y="0.75" width="558.5" height="278.5" rx="21.25" fill="none" stroke="{t['border']}" stroke-width="1"/>

  <text x="36" y="46" fill="{t['text_muted']}" font-family="{FONT_TEXT}" font-size="11.5" font-weight="600" letter-spacing="1.6">LOCAL INTELLIGENCE</text>
  <text x="36" y="90" fill="{t['text_primary']}" font-family="{FONT_DISPLAY}" font-size="36" font-weight="700" letter-spacing="-1">MailMind</text>
  <text x="36" y="124" fill="{t['text_secondary']}" font-family="{FONT_TEXT}" font-size="15">Zero-storage email assistant for instant</text>
  <text x="36" y="146" fill="{t['text_secondary']}" font-family="{FONT_TEXT}" font-size="15">triage, priority scoring, and smart replies.</text>

  <!-- Layered minimal cards motif -->
  <g transform="translate(346, 146)">
    <rect x="20" y="0" width="156" height="92" rx="10" fill="{t['bg']}" stroke="{t['border']}"/>
    <rect x="0" y="16" width="156" height="92" rx="10" fill="{t['surface_elevated']}" stroke="{t['border']}"/>
    <path d="M16 36 L78 72 L140 36" fill="none" stroke="{t['text_secondary']}" stroke-width="1.5"/>
    <circle cx="136" cy="30" r="4" fill="{t['accent']}"/>
  </g>

  <text x="36" y="246" fill="{t['text_muted']}" font-family="{FONT_TEXT}" font-size="13">Python · Local NLP · OAuth</text>
</svg>
"""


def render_rag_card(t: dict) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="560" height="280" viewBox="0 0 560 280" role="img" aria-label="RAG System">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['surface']}"/>
      <stop offset="100%" stop-color="{t['bg']}"/>
    </linearGradient>
  </defs>
  <rect width="560" height="280" rx="22" fill="url(#bg)"/>
  <rect x="0.75" y="0.75" width="558.5" height="278.5" rx="21.25" fill="none" stroke="{t['border']}" stroke-width="1"/>

  <text x="36" y="46" fill="{t['text_muted']}" font-family="{FONT_TEXT}" font-size="11.5" font-weight="600" letter-spacing="1.6">HYBRID RETRIEVAL</text>
  <text x="36" y="90" fill="{t['text_primary']}" font-family="{FONT_DISPLAY}" font-size="36" font-weight="700" letter-spacing="-1">RAG System</text>
  <text x="36" y="124" fill="{t['text_secondary']}" font-family="{FONT_TEXT}" font-size="15">Dense and sparse search with re-ranking</text>
  <text x="36" y="146" fill="{t['text_secondary']}" font-family="{FONT_TEXT}" font-size="15">engineered for large technical corpora.</text>

  <!-- Clean geometric vector bars -->
  <g transform="translate(362, 152)">
    <rect x="0" y="64" width="22" height="32" rx="4" fill="{t['border']}"/>
    <rect x="34" y="42" width="22" height="54" rx="4" fill="{t['text_muted']}"/>
    <rect x="68" y="16" width="22" height="80" rx="4" fill="{t['text_secondary']}"/>
    <rect x="102" y="0" width="22" height="96" rx="4" fill="{t['accent']}"/>
    <rect x="136" y="30" width="22" height="66" rx="4" fill="{t['text_muted']}"/>
  </g>

  <text x="36" y="246" fill="{t['text_muted']}" font-family="{FONT_TEXT}" font-size="13">TypeScript · Vector Search · BM25</text>
</svg>
"""


def main():
    ASSETS.mkdir(parents=True, exist_ok=True)
    CARDS_DIR.mkdir(parents=True, exist_ok=True)
    for mode, t in THEMES.items():
        (ASSETS / f"banner-{mode}.svg").write_text(render_banner(t))
        (CARDS_DIR / f"sentinel-{mode}.svg").write_text(render_sentinel_card(t))
        (CARDS_DIR / f"gestureos-{mode}.svg").write_text(render_gesture_card(t))
        (CARDS_DIR / f"mailmind-{mode}.svg").write_text(render_mailmind_card(t))
        (CARDS_DIR / f"ragsystem-{mode}.svg").write_text(render_rag_card(t))
    print("Generated Apple x Netflix studio hero & product cards (dark + light).")


if __name__ == "__main__":
    main()
