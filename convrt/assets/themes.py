"""
Color themes for convrt.
"""

# Dark theme (default)
DARK_THEME = {
    "primary": "#3498db",
    "secondary": "#9b59b6",
    "success": "#2ecc71",
    "warning": "#f39c12",
    "error": "#e74c3c",
    "info": "#3498db",
    "background": "#1a1a2e",
    "surface": "#16213e",
    "surface-darken-1": "#0f1626",
    "border": "#7f8c8d",
    "text": "#ecf0f1",
    "text-muted": "#95a5a6",
}

# Light theme
LIGHT_THEME = {
    "primary": "#2980b9",
    "secondary": "#8e44ad",
    "success": "#27ae60",
    "warning": "#e67e22",
    "error": "#c0392b",
    "info": "#2980b9",
    "background": "#ecf0f1",
    "surface": "#ffffff",
    "surface-darken-1": "#bdc3c7",
    "border": "#95a5a6",
    "text": "#2c3e50",
    "text-muted": "#7f8c8d",
}

# Ocean theme
OCEAN_THEME = {
    "primary": "#00b4d8",
    "secondary": "#0077b6",
    "success": "#06d6a0",
    "warning": "#ffd166",
    "error": "#ef476f",
    "info": "#118ab2",
    "background": "#03045e",
    "surface": "#023e8a",
    "surface-darken-1": "#0c0f3d",
    "border": "#48cae4",
    "text": "#caf0f8",
    "text-muted": "#90e0ef",
}

# Forest theme
FOREST_THEME = {
    "primary": "#2d6a4f",
    "secondary": "#40916c",
    "success": "#52b788",
    "warning": "#d4a373",
    "error": "#bc4749",
    "info": "#74c69d",
    "background": "#1b4332",
    "surface": "#2d6a4f",
    "surface-darken-1": "#081c15",
    "border": "#74c69d",
    "text": "#d8f3dc",
    "text-muted": "#95d5b2",
}

THEMES = {
    "dark": DARK_THEME,
    "light": LIGHT_THEME,
    "ocean": OCEAN_THEME,
    "forest": FOREST_THEME,
}


def get_theme(name: str = "dark") -> dict:
    """Get a theme by name."""
    return THEMES.get(name, DARK_THEME)
