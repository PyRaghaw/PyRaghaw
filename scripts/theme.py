"""Shared Apple x Netflix dark & light palettes for all profile SVGs."""

from html import escape

THEMES = {
    "dark": {
        "stage_a": "#09090b",
        "stage_b": "#111114",
        "card_a": "#141417",
        "card_b": "#0c0c0f",
        "subcard": "#18181b",
        "pill_bg": "#18181b",
        "border": "#27272a",
        "divider": "#222226",
        "sheen": "#ffffff",
        "sheen_op": "0.06",
        "headline_a": "#ffffff",
        "headline_b": "#b4b4bc",
        "text_primary": "#f5f5f7",
        "text_secondary": "#a1a1aa",
        "text_muted": "#71717a",
        "glass_a": "#222228",
        "glass_b": "#131317",
        "glass_back": "#111115",
        "glass_mid": "#16161b",
        "glass_border": "#3f3f46",
        "accent": "#e50914",
        "bar_track": "#1f1f24",
        "levels": {
            0: "#18181b",
            1: "#450a0a",
            2: "#991b1b",
            3: "#dc2626",
            4: "#e50914",
        },
        "lang_palette": ["#e50914", "#f5f5f7", "#a1a1aa", "#71717a", "#52525b"],
    },
    "light": {
        "stage_a": "#ffffff",
        "stage_b": "#f5f5f7",
        "card_a": "#ffffff",
        "card_b": "#f8f8fa",
        "subcard": "#f4f4f5",
        "pill_bg": "#f4f4f5",
        "border": "#e4e4e7",
        "divider": "#e4e4e7",
        "sheen": "#000000",
        "sheen_op": "0.02",
        "headline_a": "#1d1d1f",
        "headline_b": "#424245",
        "text_primary": "#1d1d1f",
        "text_secondary": "#52525b",
        "text_muted": "#71717a",
        "glass_a": "#ffffff",
        "glass_b": "#f4f4f6",
        "glass_back": "#e4e4e7",
        "glass_mid": "#f4f4f5",
        "glass_border": "#d4d4d8",
        "accent": "#e50914",
        "bar_track": "#e4e4e7",
        "levels": {
            0: "#f4f4f5",
            1: "#fecaca",
            2: "#f87171",
            3: "#ef4444",
            4: "#e50914",
        },
        "lang_palette": ["#e50914", "#1d1d1f", "#52525b", "#71717a", "#a1a1aa"],
    },
}

FONT_DISPLAY = "-apple-system, BlinkMacSystemFont, SF Pro Display, Segoe UI, Helvetica, Arial, sans-serif"
FONT_TEXT = "-apple-system, BlinkMacSystemFont, SF Pro Text, Segoe UI, Helvetica, Arial, sans-serif"


def esc(val: str) -> str:
    return escape(str(val), quote=True)
