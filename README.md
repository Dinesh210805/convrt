# convrt 🔄

**Interactive TUI Document Converter**

A beautiful terminal-based document converter that eliminates the friction of converting files between formats. Navigate with arrow keys, select files visually, and complete conversions in seconds—all without leaving your terminal.

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## ✨ Features

- **Beautiful Terminal UI** - Intuitive navigation with arrow keys
- **Works Anywhere** - Convert files in any directory without uploads
- **Visual File Selection** - See files with icons, sizes, and batch select
- **All-in-One** - PDF, Word, Excel, Images, Markdown, and more
- **Zero Configuration** - Works immediately after installation

## 🚀 Quick Start

### Installation

```bash
pip install convrt
```

### Usage

Simply run in any directory:

```bash
convrt
```

Navigate with arrow keys, select files with Space, and press Enter to confirm!

## 📋 Supported Conversions

### PDF Operations
- PDF → Word (.docx)
- PDF → Images (PNG, JPG)
- PDF → Text
- Merge PDFs
- Split PDF
- Compress PDF
- Rotate Pages

### Word Operations
- Word → PDF
- Word → Text
- Merge Documents

### Image Operations
- Images → PDF
- Format Conversion (PNG ↔ JPG ↔ WebP ↔ GIF)
- Batch Resize
- Batch Compress

### Excel/CSV Operations
- Excel → CSV
- CSV → Excel
- Excel → PDF

### Markdown Operations
- Markdown → PDF
- Markdown → HTML
- Markdown → Word

## ⌨️ Keyboard Shortcuts

| Key | Action |
|-----|--------|
| ↑/↓ | Navigate menu |
| Enter | Select/Confirm |
| Esc | Back/Cancel |
| Space | Toggle file selection |
| A | Select all files |
| N | Deselect all |
| Q | Quit |
| ? | Show help |

## 🔧 System Requirements

- Python 3.10+
- **LibreOffice** (optional, for Word ↔ PDF conversions)

## 📁 Project Structure

```
convrt/
├── convrt/
│   ├── __init__.py
│   ├── __main__.py          # Entry point
│   ├── app.py               # Main Textual app
│   ├── config.py            # Configuration
│   ├── screens/             # TUI screens
│   ├── widgets/             # UI components
│   ├── converters/          # Conversion logic
│   └── utils/               # Utilities
├── tests/
├── pyproject.toml
└── README.md
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

Made with ❤️ for the terminal
