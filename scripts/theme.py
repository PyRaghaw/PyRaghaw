"""Editorial Obsidian x Bone x Moss palettes matching raghawshukla.xyz."""

from html import escape

THEMES = {
    "dark": {
        "stage_a": "#0a0a0a",
        "stage_b": "#111210",
        "card_a": "#0f100e",
        "card_b": "#0a0a0a",
        "pill_bg": "#141613",
        "border": "#262924",
        "divider": "#1d201c",
        "crosshair": "#5e665a",
        "sheen": "#e3e3dc",
        "sheen_op": "0.04",
        "text_primary": "#e3e3dc",
        "text_secondary": "#a6aba2",
        "text_muted": "#6c7567",
        "accent": "#8fa882",
        "pulse": "#00ff41",
        "alert": "#ff3333",
        "bar_track": "#1a1c18",
        "levels": {
            0: "#141613",
            1: "#2b3328",
            2: "#455240",
            3: "#6c8264",
            4: "#a8c49c",
        },
        "lang_palette": ["#e3e3dc", "#8fa882", "#5e665a", "#455240", "#2f362d"],
    },
    "light": {
        "stage_a": "#f5f4ef",
        "stage_b": "#ecebe4",
        "card_a": "#faf9f5",
        "card_b": "#f1f0ea",
        "pill_bg": "#e8e7df",
        "border": "#d4d3ca",
        "divider": "#e0dfd6",
        "crosshair": "#7a8275",
        "sheen": "#0a0a0a",
        "sheen_op": "0.02",
        "text_primary": "#141412",
        "text_secondary": "#4a4f46",
        "text_muted": "#6e756a",
        "accent": "#4d5e46",
        "pulse": "#16a34a",
        "alert": "#dc2626",
        "bar_track": "#dfded5",
        "levels": {
            0: "#e8e7df",
            1: "#cfd8cb",
            2: "#9fb098",
            3: "#6c8264",
            4: "#3e4e38",
        },
        "lang_palette": ["#141412", "#4d5e46", "#6c8264", "#9fb098", "#cfd8cb"],
    },
}

FONT_SERIF = "Didot, 'Bodoni MT', 'Times New Roman', Georgia, serif"
FONT_MONO = "'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"
FONT_SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"


def esc(val: str) -> str:
    return escape(str(val), quote=True)


def crosshairs(w: int, h: int, color: str, pad: int = 16) -> str:
    pts = [(pad, pad), (w - pad, pad), (pad, h - pad), (w - pad, h - pad)]
    lines = []
    for x, y in pts:
        lines.append(
            f'<path d="M{x-5} {y}H{x+5} M{x} {y-5}V{y+5}" stroke="{color}" stroke-width="1" opacity="0.7"/>'
        )
    return "".join(lines)
