"""Original GitHub-native Linear/Raycast dark & light palettes."""

from html import escape

THEMES = {
    "dark": {
        "stage_a": "#0d1117",
        "stage_b": "#131924",
        "card_a": "#161b22",
        "card_b": "#11161d",
        "pill_bg": "#1f2630",
        "border": "#30363d",
        "divider": "#21262d",
        "sheen": "#ffffff",
        "sheen_op": "0.04",
        "text_primary": "#f0f6fc",
        "text_secondary": "#8b949e",
        "text_muted": "#6e7681",
        "accent": "#818cf8",
        "accent_alt": "#2dd4bf",
        "pulse": "#34d399",
        "bar_track": "#21262d",
        "levels": {
            0: "#161b22",
            1: "#1e293b",
            2: "#3730a3",
            3: "#6366f1",
            4: "#2dd4bf",
        },
        "lang_palette": ["#818cf8", "#2dd4bf", "#38bdf8", "#a78bfa", "#64748b"],
    },
    "light": {
        "stage_a": "#ffffff",
        "stage_b": "#f6f8fa",
        "card_a": "#ffffff",
        "card_b": "#f6f8fa",
        "pill_bg": "#eef2f6",
        "border": "#d0d7de",
        "divider": "#e5e9f0",
        "sheen": "#000000",
        "sheen_op": "0.02",
        "text_primary": "#1f2328",
        "text_secondary": "#59636e",
        "text_muted": "#6e7781",
        "accent": "#4f46e5",
        "accent_alt": "#0d9488",
        "pulse": "#10b981",
        "bar_track": "#eaeef2",
        "levels": {
            0: "#ebedf0",
            1: "#c7d2fe",
            2: "#818cf8",
            3: "#4f46e5",
            4: "#0d9488",
        },
        "lang_palette": ["#4f46e5", "#0d9488", "#0284c7", "#7c3aed", "#64748b"],
    },
}

FONT_SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_MONO = "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"


def esc(val: str) -> str:
    return escape(str(val), quote=True)
