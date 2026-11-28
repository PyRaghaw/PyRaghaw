"""Apple Studio Titanium x Netflix Cinema dark & light palettes."""

from html import escape

THEMES = {
    "dark": {
        "bg": "#08080a",
        "surface": "#111114",
        "surface_elevated": "#17171b",
        "border": "#242429",
        "divider": "#1c1c21",
        "text_primary": "#f5f5f7",
        "text_secondary": "#a1a1a6",
        "text_muted": "#6e6e73",
        "accent": "#e50914",
        "rim": "#ffffff",
        "bar_track": "#1d1d22",
        "levels": {
            0: "#17171b",
            1: "#4a1216",
            2: "#8a161d",
            3: "#c4121d",
            4: "#e50914",
        },
        "lang_palette": ["#f5f5f7", "#e50914", "#8e8e93", "#636366", "#3a3a3c"],
    },
    "light": {
        "bg": "#ffffff",
        "surface": "#f5f5f7",
        "surface_elevated": "#ffffff",
        "border": "#e5e5ea",
        "divider": "#e5e5ea",
        "text_primary": "#1d1d1f",
        "text_secondary": "#424245",
        "text_muted": "#86868b",
        "accent": "#e50914",
        "rim": "#1d1d1f",
        "bar_track": "#e5e5ea",
        "levels": {
            0: "#ebebf0",
            1: "#fecaca",
            2: "#f87171",
            3: "#ef4444",
            4: "#e50914",
        },
        "lang_palette": ["#1d1d1f", "#e50914", "#6e6e73", "#aeaeb2", "#d1d1d6"],
    },
}

FONT_DISPLAY = "-apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Helvetica Neue', Arial, sans-serif"
FONT_TEXT = "-apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Helvetica Neue', Arial, sans-serif"


def esc(val: str) -> str:
    return escape(str(val), quote=True)
