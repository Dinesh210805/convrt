"""
Configuration and defaults for convrt.
"""

import json
import os
from pathlib import Path
from typing import Any, Dict

# Application info
APP_NAME = "convrt"
APP_VERSION = "1.0.0"
APP_TITLE = "convrt - Document Converter"

# Default directories
CONFIG_DIR = Path.home() / ".convrt"
LOG_DIR = CONFIG_DIR / "logs"
CONFIG_FILE = CONFIG_DIR / "config.json"

# Default output directory name
DEFAULT_OUTPUT_DIR = "converted"

# Color scheme
COLORS = {
    "primary": "#3498db",      # Blue - selections, primary buttons
    "success": "#2ecc71",      # Green - completed operations
    "warning": "#f39c12",      # Orange - warnings
    "error": "#e74c3c",        # Red - errors
    "info": "#9b59b6",         # Purple - information
    "border": "#7f8c8d",       # Gray - separators
    "text": "#ecf0f1",         # Light gray - text
    "background": "#2c3e50",   # Dark - background
}

# File type icons
FILE_ICONS = {
    "pdf": "📕",
    "word": "📘",
    "excel": "📊",
    "image": "🖼️",
    "text": "📝",
    "markdown": "📋",
    "folder": "📁",
    "unknown": "📄",
}

# Status icons
STATUS_ICONS = {
    "success": "✓",
    "progress": "⏳",
    "error": "✗",
    "pending": "○",
}

# File extensions by type
FILE_EXTENSIONS = {
    "pdf": [".pdf"],
    "word": [".docx", ".doc"],
    "excel": [".xlsx", ".xls", ".csv"],
    "image": [".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp"],
    "text": [".txt"],
    "markdown": [".md", ".markdown"],
}

# Supported conversions
CONVERSIONS = {
    "pdf": {
        "name": "PDF",
        "icon": "📕",
        "operations": [
            {"id": "pdf_to_word", "name": "PDF → Word", "desc": "Convert PDF to editable Word document"},
            {"id": "pdf_to_images", "name": "PDF → Images", "desc": "Extract pages as PNG/JPG images"},
            {"id": "pdf_to_text", "name": "PDF → Text", "desc": "Extract plain text from PDF"},
            {"id": "merge_pdf", "name": "Merge PDFs", "desc": "Combine multiple PDFs into one"},
            {"id": "split_pdf", "name": "Split PDF", "desc": "Split PDF into separate files"},
            {"id": "compress_pdf", "name": "Compress PDF", "desc": "Reduce PDF file size"},
            {"id": "rotate_pdf", "name": "Rotate Pages", "desc": "Rotate PDF pages"},
        ],
    },
    "word": {
        "name": "Word",
        "icon": "📘",
        "operations": [
            {"id": "word_to_pdf", "name": "Word → PDF", "desc": "Convert Word to PDF"},
            {"id": "word_to_text", "name": "Word → Text", "desc": "Extract plain text"},
            {"id": "merge_word", "name": "Merge Documents", "desc": "Combine multiple Word files"},
        ],
    },
    "image": {
        "name": "Images",
        "icon": "🖼️",
        "operations": [
            {"id": "images_to_pdf", "name": "Images → PDF", "desc": "Combine images into PDF"},
            {"id": "convert_image", "name": "Convert Format", "desc": "PNG ↔ JPG ↔ WebP ↔ GIF"},
            {"id": "resize_images", "name": "Resize Images", "desc": "Batch resize images"},
            {"id": "compress_images", "name": "Compress Images", "desc": "Reduce image file size"},
        ],
    },
    "excel": {
        "name": "Excel/CSV",
        "icon": "📊",
        "operations": [
            {"id": "excel_to_csv", "name": "Excel → CSV", "desc": "Convert Excel to CSV"},
            {"id": "csv_to_excel", "name": "CSV → Excel", "desc": "Convert CSV to Excel"},
            {"id": "excel_to_pdf", "name": "Excel → PDF", "desc": "Convert spreadsheet to PDF"},
        ],
    },
    "markdown": {
        "name": "Markdown",
        "icon": "📋",
        "operations": [
            {"id": "md_to_pdf", "name": "Markdown → PDF", "desc": "Convert Markdown to PDF"},
            {"id": "md_to_html", "name": "Markdown → HTML", "desc": "Convert Markdown to HTML"},
            {"id": "md_to_word", "name": "Markdown → Word", "desc": "Convert Markdown to Word"},
        ],
    },
}


def get_file_type(file_path: Path) -> str:
    """Get the type of a file based on its extension."""
    ext = file_path.suffix.lower()
    for file_type, extensions in FILE_EXTENSIONS.items():
        if ext in extensions:
            return file_type
    return "unknown"


def get_file_icon(file_path: Path) -> str:
    """Get the icon for a file based on its type."""
    if file_path.is_dir():
        return FILE_ICONS["folder"]
    file_type = get_file_type(file_path)
    return FILE_ICONS.get(file_type, FILE_ICONS["unknown"])


def ensure_config_dirs():
    """Ensure configuration directories exist."""
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    LOG_DIR.mkdir(parents=True, exist_ok=True)


def load_config() -> Dict[str, Any]:
    """Load configuration from file."""
    ensure_config_dirs()
    if CONFIG_FILE.exists():
        try:
            with open(CONFIG_FILE, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return {}
    return {}


def save_config(config: Dict[str, Any]):
    """Save configuration to file."""
    ensure_config_dirs()
    with open(CONFIG_FILE, "w") as f:
        json.dump(config, f, indent=2)


# Default configuration
DEFAULT_CONFIG = {
    "output_directory": DEFAULT_OUTPUT_DIR,
    "theme": "dark",
    "show_hidden_files": False,
    "confirm_before_convert": True,
    "open_folder_after_convert": False,
    "max_parallel_conversions": 4,
}
