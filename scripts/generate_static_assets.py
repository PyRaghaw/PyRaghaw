#!/usr/bin/env python3
"""Generates minimalist Apple x Netflix dark & light studio hero and product cards."""

from pathlib import Path
from theme import FONT_DISPLAY, FONT_TEXT, THEMES, esc

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
CARDS_DIR = ASSETS / "cards"


def render_banner(t: dict) -> str:
    is_dark = t["bg"] == "#08080a"
    bezel_hi = "#3a3a42" if is_dark else "#d1d1d6"
    bezel_lo = "#18181c" if is_dark else "#e5e5ea"
    glass_fill = "#121216" if is_dark else "#ffffff"
    lens_core = "#050507" if is_dark else "#1c1c1e"
    lens_ring = "#2c2c34" if is_dark else "#d1d1d6"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="420" viewBox="0 0 1200 420" role="img" aria-label="Raghaw Shukla — AI Systems, Computer Vision &amp; Native Software">
  <defs>
    <linearGradient id="stageBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['bg']}"/>
      <stop offset="60%" stop-color="{t['surface']}"/>
      <stop offset="100%" stop-color="{t['bg']}"/>
    </linearGradient>
    <radialGradient id="studioSpot" cx="76%" cy="48%" r="48%">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="0.22"/>
      <stop offset="48%" stop-color="{t['rim']}" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="{t['bg']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="topSheen" cx="28%" cy="0%" r="65%">
      <stop offset="0%" stop-color="{t['rim']}" stop-opacity="0.08"/>
      <stop offset="100%" stop-color="{t['bg']}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="metalName" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t['text_primary']}"/>
      <stop offset="100%" stop-color="{t['text_secondary']}"/>
    </linearGradient>
    <linearGradient id="titaniumBezel" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{bezel_hi}"/>
      <stop offset="50%" stop-color="{bezel_lo}"/>
      <stop offset="100%" stop-color="{bezel_hi}"/>
    </linearGradient>
    <radialGradient id="opticalCoat" cx="38%" cy="35%" r="60%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.28"/>
      <stop offset="40%" stop-color="{t['accent']}" stop-opacity="0.32"/>
      <stop offset="100%" stop-color="{lens_core}" stop-opacity="1"/>
    </radialGradient>
    <linearGradient id="sweep" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{t['accent']}" stop-opacity="0.85"/>
      <stop offset="100%" stop-color="{t['accent']}" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="stageClip">
      <rect width="1200" height="420" rx="24"/>
    </clipPath>
  </defs>

  <g clip-path="url(#stageClip)">
    <rect width="1200" height="420" fill="url(#stageBg)"/>
    <rect width="1200" height="420" fill="url(#studioSpot)"/>
    <rect width="1200" height="420" fill="url(#topSheen)"/>
    <rect x="0.75" y="0.75" width="1198.5" height="418.5" rx="23.25" fill="none" stroke="{t['border']}" stroke-width="1"/>

    <!-- Subtle editorial top bar -->
    <text x="64" y="56" fill="{t['text_muted']}" font-family="{FONT_TEXT}" font-size="12" font-weight="600" letter-spacing="2.4">PYRAGHAW · KOLKATA, INDIA</text>
    <line x1="64" y1="76" x2="640" y2="76" stroke="{t['divider']}"/>

    <!-- Left monumental editorial typography -->
    <text x="64" y="168" fill="url(#metalName)" font-family="{FONT_DISPLAY}" font-size="74" font-weight="700" letter-spacing="-2.8">Raghaw</text>
    <text x="64" y="238" fill="url(#metalName)" font-family="{FONT_DISPLAY}" font-size="74" font-weight="700" letter-spacing="-2.8">Shukla<tspan fill="{t['accent']}">.</tspan></text>

    <text x="66" y="286" fill="{t['text_secondary']}" font-family="{FONT_TEXT}" font-size="18.5" font-weight="400">Architecting on-device AI, computer vision,</text>
    <text x="66" y="312" fill="{t['text_secondary']}" font-family="{FONT_TEXT}" font-size="18.5" font-weight="400">and native software engineered for speed.</text>

    <!-- Bottom clean discipline strip -->
    <line x1="64" y1="348" x2="640" y2="348" stroke="url(#sweep)" stroke-opacity="0.5"/>
    <text x="64" y="378" fill="{t['text_muted']}" font-family="{FONT_TEXT}" font-size="12.5" font-weight="600" letter-spacing="1.4">PYTHON   ·   SWIFT   ·   TYPESCRIPT   ·   APPLE VISION   ·   LOCAL LLMS</text>

    <!-- Right Apple Pro Hardware & Optical Lens Studio Visual -->
    <g transform="translate(716, 48)">
      <!-- Brushed Titanium Outer Chassis -->
      <rect x="0" y="0" width="420" height="324" rx="28" fill="{glass_fill}" stroke="url(#titaniumBezel)" stroke-width="2"/>
      <rect x="12" y="12" width="396" height="300" rx="20" fill="{t['bg']}" stroke="{t['divider']}" stroke-width="1"/>

      <!-- Precision optical lens array -->
      <g transform="translate(210, 146)">
        <circle r="106" fill="{t['surface']}" stroke="url(#titaniumBezel)" stroke-width="2.5"/>
        <circle r="90" fill="{lens_core}" stroke="{lens_ring}" stroke-width="1.5"/>
        <circle r="72" fill="none" stroke="{t['text_muted']}" stroke-width="1" stroke-dasharray="2 6" opacity="0.55">
          <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="45s" repeatCount="indefinite"/>
        </circle>
        <circle r="54" fill="url(#opticalCoat)" stroke="{t['border']}" stroke-width="1.5"/>
        <!-- Precision aperture blades -->
        <g stroke="{t['text_secondary']}" stroke-width="1" opacity="0.35">
          <line x1="-38" y1="-18" x2="20" y2="-46"/>
          <line x1="18" y1="-46" x2="46" y2="10"/>
          <line x1="46" y1="10" x2="12" y2="46"/>
          <line x1="12" y1="46" x2="-42" y2="24"/>
          <line x1="-42" y1="24" x2="-38" y2="-18"/>
        </g>
        <circle r="18" fill="{lens_core}" stroke="{t['accent']}" stroke-width="1.5" stroke-opacity="0.8"/>
        <circle cx="-6" cy="-6" r="4" fill="#ffffff" opacity="0.65"/>
      </g>

      <!-- Subtle hardware engraved label -->
      <text x="210" y="284" text-anchor="middle" fill="{t['text_muted']}" font-family="{FONT_TEXT}" font-size="10.5" font-weight="600" letter-spacing="2.4">EDGE COMPUTE · LOCAL FIRST</text>
    </g>
  </g>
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
