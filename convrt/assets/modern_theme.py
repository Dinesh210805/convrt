
"""
Modern theme and styling for convrt.
Sleek, glassmorphism-inspired design with smooth animations.
"""

# Modern color palette - Cyberpunk/Neon inspired
MODERN_COLORS = {
    # Primary accents
    "accent_primary": "#6366f1",      # Indigo/Purple
    "accent_secondary": "#8b5cf6",    # Violet
    "accent_tertiary": "#ec4899",     # Pink
    
    # Neon highlights
    "neon_cyan": "#22d3ee",
    "neon_green": "#4ade80",
    "neon_pink": "#f472b6",
    "neon_blue": "#60a5fa",
    "neon_purple": "#a78bfa",
    
    # Backgrounds - Deep dark with blue tint
    "bg_primary": "#0f0f23",          # Near black
    "bg_secondary": "#1a1a2e",        # Dark blue-gray
    "bg_tertiary": "#16213e",         # Slightly lighter
    "bg_card": "#1e1e3f",             # Card background
    "bg_hover": "#2a2a4a",            # Hover state
    
    # Glass effect colors
    "glass_bg": "rgba(30, 30, 63, 0.8)",
    "glass_border": "#3b3b6d",
    
    # Text colors
    "text_primary": "#f8fafc",        # Almost white
    "text_secondary": "#94a3b8",      # Muted gray-blue
    "text_muted": "#64748b",          # More muted
    
    # Status colors
    "success": "#4ade80",
    "warning": "#fbbf24",
    "error": "#f87171",
    "info": "#60a5fa",
    
    # Borders
    "border_subtle": "#2a2a4a",
    "border_accent": "#6366f1",
}

# Gradient definitions for rich visual effects
GRADIENTS = {
    "primary": ["#6366f1", "#8b5cf6", "#a855f7"],
    "sunset": ["#f472b6", "#ec4899", "#db2777"],
    "ocean": ["#22d3ee", "#06b6d4", "#0891b2"],
    "forest": ["#4ade80", "#22c55e", "#16a34a"],
    "fire": ["#fbbf24", "#f59e0b", "#d97706"],
}

# Unicode box drawing for modern card effects
BOX_CHARS = {
    "top_left": "╭",
    "top_right": "╮",
    "bottom_left": "╰",
    "bottom_right": "╯",
    "horizontal": "─",
    "vertical": "│",
    "horizontal_thick": "━",
    "vertical_thick": "┃",
}

# Modern icons - Using more stylish alternatives
MODERN_ICONS = {
    "pdf": "󰈙",           # Nerd font PDF
    "word": "󰈬",          # Nerd font Word
    "excel": "󰈛",         # Nerd font Excel
    "image": "󰋩",         # Nerd font Image
    "markdown": "󰍔",      # Nerd font Markdown
    "folder": "󰉋",        # Nerd font Folder
    "file": "󰈔",          # Nerd font File
    "check": "󰄬",         # Nerd font Check
    "error": "󰅚",         # Nerd font Error
    "warning": "󰀪",       # Nerd font Warning
    "info": "󰋽",          # Nerd font Info
    "arrow_right": "󰁔",   # Nerd font Arrow
    "sparkle": "󱐋",       # Nerd font Sparkle
    
    # Fallback emojis for compatibility
    "pdf_emoji": "📕",
    "word_emoji": "📘",
    "excel_emoji": "📊",
    "image_emoji": "🖼️",
    "markdown_emoji": "📝",
    "folder_emoji": "📁",
    "file_emoji": "📄",
    "check_emoji": "✓",
    "sparkle_emoji": "✨",
}

# Animation frames for loading spinner
SPINNER_FRAMES = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]

# Braille progress bar characters
PROGRESS_CHARS = ["⣀", "⣄", "⣤", "⣦", "⣶", "⣷", "⣿"]

# Block characters for visual effects
BLOCKS = {
    "full": "█",
    "seven_eighths": "▉",
    "three_quarters": "▊",
    "five_eighths": "▋",
    "half": "▌",
    "three_eighths": "▍",
    "quarter": "▎",
    "eighth": "▏",
    "shade_light": "░",
    "shade_medium": "▒",
    "shade_dark": "▓",
}
