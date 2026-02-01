# Product Requirements Document
# DocForge - Interactive TUI Document Converter

**Version:** 1.0  
**Date:** January 31, 2026  
**Status:** Implementation Ready

---

## 1. Executive Summary

DocForge is a terminal-based interactive document converter that eliminates the friction of converting files between formats. Unlike existing CLI tools that require memorizing complex commands, DocForge provides an intuitive, visual interface directly in the terminal. Users navigate with arrow keys, select files visually, and complete conversions in seconds—all without leaving their current working directory.

**Key Differentiators:**
- Beautiful terminal UI with intuitive navigation
- Works in any directory—no file uploads to websites
- Visual file selection with batch operations
- All-in-one tool covering PDF, Word, Excel, images, and more
- Zero configuration—works immediately after installation

---

## 2. Product Overview

### 2.1 Problem Statement

Current document conversion workflows are inefficient. Users must either:
- Navigate to websites like ilovepdf.com, upload files (privacy/security concerns), wait for conversion, and download
- Use complex CLI commands with unintuitive syntax (e.g., `soffice --headless --convert-to pdf file.docx`)
- Install and learn multiple separate tools for different conversion types

### 2.2 Solution

DocForge provides a single, unified TUI (Text User Interface) that:
- Opens directly in your current working directory
- Displays available files visually with format icons and file sizes
- Guides users through intuitive menus with arrow key navigation
- Handles all conversions offline with smart defaults
- Shows real-time progress with beautiful visualizations

### 2.3 Target Users

- Developers who work primarily in the terminal
- Power users who value efficiency and keyboard navigation
- Privacy-conscious users avoiding online conversion services
- Anyone who frequently converts documents and wants a faster workflow

---

## 3. Goals & Success Metrics

### 3.1 Primary Goals

1. Reduce conversion time from minutes to seconds
2. Enable batch conversions of 10+ files with 3 clicks
3. Support 90% of common document conversion use cases
4. Achieve zero-configuration installation and usage

### 3.2 Success Metrics

- Time to first conversion: < 10 seconds from launch
- User satisfaction: 0 need to consult documentation for basic conversions
- Conversion success rate: > 95% for supported formats
- Performance: Handle 100+ file batch within reasonable time

---

## 4. Technical Stack

### 4.1 Core Technologies

| Component | Technology | Justification |
|-----------|-----------|---------------|
| Language | Python 3.10+ | Rich library ecosystem, cross-platform, rapid development |
| TUI Framework | Textual | Modern, reactive TUI framework with excellent documentation and widgets |
| CLI Framework | Click/Typer | For argument parsing if CLI mode is needed |
| Output Formatting | Rich | Beautiful terminal output (used by Textual) |
| Package Manager | Poetry/pip | Dependency management |

### 4.2 Conversion Libraries

| Operation | Library | Notes |
|-----------|---------|-------|
| PDF → Word | pdf2docx | Good quality, pure Python |
| Word → PDF | docx2pdf | Requires LibreOffice installed |
| PDF Manipulation | pypdf | Merge, split, rotate, compress |
| Word Manipulation | python-docx | Read/write .docx files |
| Images → PDF | img2pdf | Lossless conversion, batch support |
| Image Processing | Pillow | Format conversion, resizing, compression |
| Excel Operations | openpyxl | Read/write Excel files |
| CSV Operations | pandas | Data manipulation, Excel/CSV conversion |
| Markdown → HTML/PDF | markdown + pdfkit | Markdown processing |
| PDF Generation | reportlab | Create PDFs from scratch |

### 4.3 System Dependencies

- **LibreOffice** (for Word ↔ PDF conversions) - Runs in headless mode
- **wkhtmltopdf** (optional, for advanced HTML → PDF)

**Note:** The tool should gracefully handle missing dependencies and inform users which features require them.

---

## 5. Core Features & Specifications

### 5.1 PDF Operations

#### PDF Conversions
- PDF → Word (.docx) - Preserve formatting, images, tables
- PDF → Images (PNG, JPG, WebP) - Individual pages or all pages
- PDF → Text (.txt) - Plain text extraction
- PDF → Markdown (experimental) - Structured text with headers

#### PDF Manipulation
- Merge multiple PDFs - Combine in selected order
- Split PDF - By page numbers, ranges, or every N pages
- Rotate pages - 90°, 180°, 270°, all or specific pages
- Compress PDF - Reduce file size with quality options
- Extract images - Save all images from PDF
- Add watermark - Text or image watermark
- Encrypt/Decrypt - Password protection
- Edit metadata - Title, author, subject, keywords

### 5.2 Word Operations

- Word → PDF - High-quality conversion
- Word → Text - Plain text extraction
- Word → Markdown - Structured conversion
- Merge Word documents - Combine multiple .docx files
- Extract images - Save embedded images
- Word → HTML - Web-ready HTML output

### 5.3 Image Operations

- Images → PDF - Single image or batch with options:
  - Page size (A4, Letter, Auto)
  - Fit mode (contain, cover, stretch)
  - Orientation (portrait, landscape, auto)
- Format conversion - PNG ↔ JPG ↔ WebP ↔ GIF ↔ BMP
- Batch resize - Specify dimensions or percentage
- Batch compress - Quality slider for lossy formats
- Convert to grayscale

### 5.4 Spreadsheet Operations

- Excel → CSV - Convert all sheets or specific sheets
- CSV → Excel - Single sheet or merge multiple CSVs
- Excel → PDF - Convert spreadsheet to PDF
- Sheet extraction - Extract specific sheets to separate files
- Excel → JSON - Convert data to JSON format

### 5.5 Text & Markup Operations

- Markdown → PDF - With styling options
- Markdown → HTML - Static HTML output
- Markdown → Word - Formatted document
- HTML → PDF - Webpage to PDF
- Text → PDF - Simple text to PDF conversion

### 5.6 Batch Operations

- Multi-select files - Space bar to toggle, 'A' for all, 'N' for none
- Folder processing - Process all compatible files in a folder
- Pattern matching - Filter files by glob patterns (*.pdf, report*.docx)
- Parallel processing - Convert multiple files simultaneously
- Progress tracking - Individual file progress + overall batch progress

---

## 6. User Interface Specifications

### 6.1 Design Principles

- **Stunning visuals:** Use rich colors, borders, icons, and animations
- **Intuitive navigation:** Arrow keys for movement, Enter to confirm, Esc to go back
- **Clear feedback:** Always show what will happen before it happens
- **Efficient workflow:** Minimize clicks, maximize speed
- **Responsive:** Never freeze UI, show progress for long operations

### 6.2 Color Scheme

| Element | Color | Purpose |
|---------|-------|---------|
| Primary | #3498db (Blue) | Selections, primary buttons |
| Success | #2ecc71 (Green) | Completed operations, success messages |
| Warning | #f39c12 (Orange) | Warnings, important notices |
| Error | #e74c3c (Red) | Errors, failures |
| Info | #9b59b6 (Purple) | Information, tips |
| Background | Dark theme default | Better for terminal use |
| Text | White/Light gray | High contrast readability |
| Border | #7f8c8d (Gray) | Separators, frames |

### 6.3 Icons & Symbols

| File Type | Icon | Format Types |
|-----------|------|--------------|
| PDF | 📕 | .pdf |
| Word | 📘 | .docx, .doc |
| Excel | 📊 | .xlsx, .xls, .csv |
| Image | 🖼️ | .png, .jpg, .jpeg, .gif, .webp |
| Text | 📝 | .txt |
| Markdown | 📋 | .md |
| Folder | 📁 | Directories |
| Success | ✓ | Completed operations |
| In Progress | ⏳ | Current operation |
| Error | ✗ | Failed operations |

### 6.4 Screen Layouts

#### Layout Components
- **Header:** App name, current screen title
- **Main Content:** Menu options, file list, or conversion progress
- **Context Info:** Current directory, selected files count, file sizes
- **Footer:** Keyboard shortcuts, navigation hints
- **Status Bar:** System info, errors, notifications

### 6.5 Keyboard Shortcuts

| Key | Action | Context |
|-----|--------|---------|
| ↑/↓ | Navigate menu items | All screens |
| ←/→ | Navigate tabs/pages | File selection |
| Enter | Select/Confirm | All screens |
| Esc | Back/Cancel | All screens |
| Space | Toggle selection | File selection |
| A | Select all | File selection |
| N | Deselect all | File selection |
| D | Use default output | Options screen |
| C | Choose custom output | Options screen |
| Q | Quit application | All screens |
| F | Open output folder | Completion screen |
| R | Retry failed conversions | Completion screen |
| / | Search/Filter files | File selection |
| ? | Show help | All screens |

### 6.6 Progress Indicators

- **Individual file progress:** Animated progress bar with percentage
- **Overall batch progress:** X of Y completed, overall percentage
- **Time estimates:** Elapsed time and estimated remaining time
- **Spinners:** For indeterminate operations
- **Status indicators:** Queue, processing, completed, error states

---

## 7. Detailed User Flows

### 7.1 Main Conversion Flow

1. **Launch:** User runs `docforge` in terminal
2. **Welcome Screen:** Display app logo, current directory, menu of source formats
3. **Format Selection:** User selects source format (PDF, Word, Images, etc.)
4. **Operation Selection:** Show available operations for selected format
5. **File Selection:** Display compatible files with:
   - File name, size, modified date
   - Checkbox for selection
   - Directory navigation (../ to go up)
   - Selection counter at bottom
6. **Options Screen:** Configure conversion options:
   - Output directory (default: ./converted/)
   - Operation-specific settings
   - Preview of what will happen
7. **Confirmation:** Show summary and 'Start Conversion' button
8. **Processing:** Real-time progress with file-by-file status
9. **Completion:** Success summary with options to:
   - Open output folder
   - Start new conversion
   - View detailed log
   - Exit

### 7.2 Error Handling Flow

If conversion fails for a file:
- Mark file as failed with error icon
- Continue processing remaining files
- Display error details in summary
- Offer to retry failed files
- Log detailed error for debugging

### 7.3 Quick Mode (Future Enhancement)

Allow CLI arguments to skip menus for power users:
```bash
docforge pdf-to-word *.pdf
docforge img-to-pdf images/ --output docs/report.pdf
```

---

## 8. Technical Architecture

### 8.1 Project Structure

```
docforge/
├── docforge/
│   ├── __init__.py
│   ├── __main__.py              # Entry point
│   ├── app.py                   # Main Textual app class
│   ├── config.py                # Configuration & defaults
│   ├── screens/                 # TUI screens
│   │   ├── __init__.py
│   │   ├── welcome.py
│   │   ├── format_select.py
│   │   ├── operation_select.py
│   │   ├── file_select.py
│   │   ├── options.py
│   │   ├── progress.py
│   │   └── completion.py
│   ├── widgets/                 # Reusable UI components
│   │   ├── __init__.py
│   │   ├── file_list.py
│   │   ├── progress_bar.py
│   │   ├── menu.py
│   │   └── status_bar.py
│   ├── converters/             # Conversion logic
│   │   ├── __init__.py
│   │   ├── base.py             # Base converter class
│   │   ├── pdf.py
│   │   ├── word.py
│   │   ├── image.py
│   │   ├── excel.py
│   │   └── text.py
│   ├── utils/                  # Utilities
│   │   ├── __init__.py
│   │   ├── file_ops.py         # File operations
│   │   ├── validation.py       # Input validation
│   │   └── logger.py           # Logging
│   └── assets/                 # Static assets
│       └── themes.py           # Color themes
├── tests/
│   ├── test_converters.py
│   ├── test_screens.py
│   └── test_utils.py
├── docs/
│   ├── README.md
│   ├── INSTALL.md
│   └── CONTRIBUTING.md
├── pyproject.toml              # Poetry config
├── requirements.txt            # pip requirements
├── setup.py
└── README.md
```

### 8.2 Core Components

#### 8.2.1 Main Application (app.py)

**Responsibilities:**
- Initialize Textual app
- Manage screen navigation
- Handle global state (selected files, options, etc.)
- Coordinate between screens

#### 8.2.2 Converter Classes (converters/)

Each converter inherits from `base.Converter` and implements:
- `convert(input_file, output_file, options) → bool`
- `validate_input(file_path) → bool`
- `get_options_schema() → dict`
- `estimate_time(file_size) → float`

#### 8.2.3 Screen Classes (screens/)

Each screen is a Textual Screen subclass with:
- `compose() → Widget layout`
- `on_mount() → Initialization`
- Event handlers for user input

### 8.3 Data Flow

1. User selects format → App stores in state
2. User selects operation → App determines converter class
3. User selects files → App creates file list
4. User configures options → App validates and stores
5. Conversion starts → App creates worker threads
6. Workers call converters → Progress updates sent to UI
7. Completion → Results logged and displayed

### 8.4 Configuration Management

Store user preferences in `~/.docforge/config.json`:
- Default output directory
- Color theme preference
- Last used conversion settings
- Keyboard shortcut customizations
- Performance settings (thread count, etc.)

### 8.5 Error Handling Strategy

- **Graceful degradation:** If optional dependencies missing, disable those features
- **Detailed logging:** Log all errors to `~/.docforge/logs/`
- **User-friendly messages:** Don't show stack traces in UI
- **Recovery options:** Offer retry, skip, or cancel
- **Validation early:** Check file types and permissions before conversion

---

## 9. Implementation Phases

### 9.1 Phase 1: MVP (Minimum Viable Product)

**Goal:** Working TUI with core PDF and image conversions

**Features:**
- Basic TUI with Textual framework
- Welcome, format selection, file selection screens
- PDF → Word conversion
- Images → PDF conversion
- Basic progress bar
- Simple file selection (no batch yet)

**Deliverable:** Functional prototype demonstrating core concept  
**Timeline:** 1-2 weeks

### 9.2 Phase 2: Enhanced Features

**Goal:** Add more conversion types and batch processing

**Features:**
- All Word operations (Word ↔ PDF, Word → Text/Markdown)
- All image operations (format conversion, resize, compress)
- PDF manipulation (merge, split, rotate)
- Batch file selection and processing
- Advanced progress tracking
- Options screen for conversion settings

**Deliverable:** Feature-complete version for most common use cases  
**Timeline:** 2-3 weeks

### 9.3 Phase 3: Advanced Features

**Goal:** Add remaining formats and power user features

**Features:**
- Excel/CSV operations
- Markdown/HTML conversions
- PDF encryption/compression
- Search/filter in file selection
- Conversion history
- Saved presets
- Configuration file support

**Deliverable:** Complete, production-ready tool  
**Timeline:** 2-3 weeks

### 9.4 Phase 4: Polish & Distribution

**Goal:** Make it distribution-ready

**Tasks:**
- Comprehensive testing
- Documentation (README, user guide, API docs)
- Performance optimization
- Cross-platform testing (Windows, Mac, Linux)
- Package for pip (PyPI)
- Create demo video/GIFs
- Set up GitHub repository

**Deliverable:** Public release on PyPI and GitHub  
**Timeline:** 1-2 weeks

---

## 10. Non-Functional Requirements

### 10.1 Performance

- UI must remain responsive during conversions (no freezing)
- File selection screen loads within 1 second for directories with <1000 files
- Progress updates at least every 500ms
- Support parallel conversion of up to CPU core count files

### 10.2 Usability

- Zero learning curve - intuitive for first-time users
- All critical actions accessible within 3 clicks
- Keyboard shortcuts for all actions
- Clear error messages with suggested fixes

### 10.3 Reliability

- Handle corrupted files gracefully without crashing
- Validate inputs before processing
- Atomic operations - no partial conversions
- Auto-save conversion logs

### 10.4 Portability

- Work on Windows, macOS, Linux
- Python 3.10+ compatibility
- Single command installation via pip
- Minimal system dependencies

### 10.5 Maintainability

- Modular architecture - easy to add new converters
- Comprehensive inline documentation
- Type hints throughout codebase
- Unit tests for all converters
- Integration tests for user flows

---

## 11. AI Features (Phase 5 - Future Enhancement)

### 11.1 Smart OCR (Optical Character Recognition)

**What:** Extract text from scanned PDFs and images  
**Libraries:**
- `pytesseract` + Tesseract OCR (offline, free)
- `easyocr` (deep learning, better accuracy)
- `paddleocr` (fast, accurate)

**Use case:** Convert scanned receipts/documents to editable text

### 11.2 AI-Powered File Naming

**What:** Auto-generate descriptive filenames from content  
**Examples:**
- `scan001.pdf` → `Amazon_Invoice_Dec2024_$156.pdf`
- `meeting_notes.docx` → `Q4_Strategy_Meeting_Jan31_2026.docx`

**Tech:** 
- Claude API for cloud-based
- Ollama with Llama 3.2 for offline

### 11.3 Document Summarization

**What:** Add AI-generated summary to converted documents  
**Options:**
- **Online:** Claude API, OpenAI API
- **Offline:** Ollama with local LLMs

**Use case:** PDF → Word with auto-summary at the top

### 11.4 Smart Image Enhancement

**What:** Auto-enhance images before converting to PDF  
**Libraries:**
- `opencv-python` - Denoise, sharpen, contrast
- `pillow-simd` - Fast processing
- AI models for upscaling

**Features:**
- Auto-rotate based on text detection
- Remove background noise
- Enhance readability
- Smart cropping

### 11.5 Content-Based Organization

**What:** Auto-sort/organize converted files  
**Example:**
```
converted/
├── invoices/
├── contracts/
├── presentations/
└── personal/
```

**Tech:** Classify documents using keywords or mini-LLM

### 11.6 Language Translation

**What:** Translate documents during conversion  
**Libraries:**
- `deep-translator` (Google Translate API)
- `argos-translate` (offline neural translation)

**Use case:** Spanish PDF → English Word doc

### 11.7 Quality Analysis

**What:** Warn about quality issues before conversion  
**Examples:**
- "Low resolution images detected (< 150 DPI)"
- "Scanned document - OCR recommended"
- "Large file size - compression suggested"

### 11.8 AI Auto-Pilot Mode

**Coolest Feature:** Intelligent batch processing  
**Example workflow:**
```
User drops 50 scanned receipts → DocForge:
1. OCRs all of them
2. Extracts dates, amounts, vendors
3. Renames: "Amazon_2024-12-15_$156.00.pdf"
4. Organizes by month/vendor
5. Creates summary spreadsheet
```

### 11.9 AI Features Architecture

```
docforge/
├── ai/
│   ├── __init__.py
│   ├── ocr.py           # Tesseract/EasyOCR/PaddleOCR
│   ├── naming.py        # Smart file naming
│   ├── summarizer.py    # Document summarization
│   ├── classifier.py    # Content classification
│   ├── enhancer.py      # Image AI enhancement
│   ├── translator.py    # Language translation
│   └── analyzer.py      # Quality analysis
```

### 11.10 AI Configuration

```json
{
  "ai_features": {
    "ocr_enabled": true,
    "ocr_engine": "easyocr",  // tesseract, easyocr, paddleocr
    "smart_naming": true,
    "summarization": false,
    "translation": false,
    "image_enhancement": true,
    "auto_organization": false,
    
    "api_settings": {
      "provider": "anthropic",  // anthropic, openai, ollama
      "api_key": "your-key-here",
      "model": "claude-sonnet-4"
    },
    
    "offline_settings": {
      "use_offline_llm": true,
      "ollama_model": "llama3.2",
      "ollama_url": "http://localhost:11434"
    }
  }
}
```

### 11.11 Implementation Tiers

#### Tier 1 (Easy, No External API)
- Smart image enhancement (OpenCV)
- Basic OCR with Tesseract
- Simple content classification (keyword-based)
- File size optimization suggestions

#### Tier 2 (API-Based)
- AI file naming (Claude/GPT API)
- Document summarization
- Advanced translation
- Quality analysis with AI feedback

#### Tier 3 (Local LLM with Ollama)
- Offline AI with Llama/Mistral
- Privacy-focused features
- No internet required
- Slower but free

### 11.12 UI Integration

Add new menu option: **"⚡ AI Features"**

**File Selection Screen:**
```
┌─────────────────────────────────────────────────┐
│  Select Files                                   │
├─────────────────────────────────────────────────┤
│  [✓] scanned_receipt_001.jpg                   │
│  [✓] scanned_receipt_002.jpg                   │
│  [ ] document.pdf                               │
│                                                 │
│  ⚡ AI Options:                                 │
│  [✓] Auto-OCR scanned images                   │
│  [✓] Smart file naming                         │
│  [ ] Auto-summarize documents                  │
│  [ ] Enhance image quality                     │
└─────────────────────────────────────────────────┘
```

**Conversion Screen with AI:**
```
┌─────────────────────────────────────────────────┐
│  Converting with AI... 1/2                      │
├─────────────────────────────────────────────────┤
│  ✓ receipt_001.jpg                              │
│    → OCR: Extracted text (95% confidence)      │
│    → AI Name: "Walmart_2024-01-15_$45.67.pdf"  │
│  ⏳ receipt_002.jpg [████████░░] 80%            │
│    → Enhancing image quality...                │
└─────────────────────────────────────────────────┘
```

---

## 12. Out of Scope (v1.0)

The following features are explicitly excluded from version 1.0:
- Cloud storage integration (Google Drive, Dropbox, etc.)
- Advanced OCR capabilities (basic Tesseract only)
- Document editing capabilities
- GUI version (desktop app)
- Web service/API
- Video/audio format support
- Advanced PDF features (forms, signatures, annotations)
- Email integration
- Scheduled/automated conversions

---

## 13. Future Enhancements (v2.0+)

Post-launch considerations for future versions:
- **Watch mode:** Automatically convert files when they appear in a folder
- **Plugins system:** Allow third-party converters
- **Templates:** Save and reuse conversion workflows
- **Cloud sync:** Sync settings across devices
- **Advanced AI features:** Full suite from section 11
- **Web dashboard:** Monitor conversion history, statistics
- **Mobile companion app:** Trigger conversions from phone
- **Collaboration features:** Share conversion presets with teams

---

## 14. Installation & Deployment

### 14.1 Installation Methods

#### Via pip (Recommended)
```bash
pip install docforge
```

#### From source
```bash
git clone https://github.com/yourusername/docforge.git
cd docforge
pip install -e .
```

#### System Dependencies

For full functionality, users need:
- **LibreOffice** (for Word ↔ PDF conversions)

Installation should detect missing dependencies and:
- Show which features are unavailable
- Provide installation instructions
- Allow tool to run with reduced functionality

### 14.2 Running the Tool

Simple command to launch:
```bash
docforge
```

With options (future):
```bash
docforge --help                    # Show help
docforge --version                 # Show version
docforge --config                  # Open config file
docforge pdf-to-word *.pdf        # Quick mode
```

---

## 15. Testing Strategy

### 15.1 Unit Tests

- Test each converter independently
- Mock file I/O to avoid dependency on real files
- Test validation logic
- Test utility functions

### 15.2 Integration Tests

- Test complete conversion workflows with real files
- Test batch operations
- Test error handling scenarios
- Test on sample files of various sizes and complexities

### 15.3 UI Tests

- Test screen navigation
- Test keyboard shortcuts
- Test file selection logic
- Verify UI renders correctly on different terminal sizes

### 15.4 Manual Testing Checklist

- Test on Windows, macOS, Linux
- Test in different terminal emulators
- Test with various terminal sizes
- Test all conversion types end-to-end
- Test error scenarios (corrupted files, permissions, disk space)

---

## 16. Documentation Requirements

### 16.1 README.md

Must include:
- Project description and features
- Installation instructions
- Quick start guide
- Screenshots/GIFs of the TUI
- Supported formats table
- License information

### 16.2 User Guide

- Detailed walkthrough of each screen
- All conversion types explained
- Keyboard shortcuts reference
- Troubleshooting common issues
- Configuration options

### 16.3 Developer Documentation

- Architecture overview
- How to add new converters
- API documentation (generated from docstrings)
- Contributing guidelines
- Code style guide

---

## 17. Definition of Done

The project is considered complete when:
- All Phase 1-3 features are implemented and tested
- Unit test coverage > 80%
- All common conversion types work reliably
- TUI is visually polished and intuitive
- Documentation is complete and accurate
- Successfully tested on Windows, macOS, and Linux
- Package published to PyPI
- GitHub repository is public with clear README
- No critical bugs or performance issues
- User can perform a complete conversion workflow in < 30 seconds

---

**— End of Document —**
