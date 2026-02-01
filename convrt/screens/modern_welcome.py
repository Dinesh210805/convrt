"""
Modern welcome screen for convrt.
Sleek, animated, and visually stunning.
"""

from pathlib import Path

from textual.app import ComposeResult
from textual.screen import Screen
from textual.widgets import Static, Label, OptionList
from textual.widgets.option_list import Option
from textual.containers import Container, Vertical, Horizontal, Center
from textual.reactive import reactive
from textual.message import Message
from textual import on
from rich.text import Text

from convrt.config import CONVERSIONS, APP_VERSION


class ModernWelcomeScreen(Screen):
    """Stunning modern welcome screen."""
    
    BINDINGS = [
        ("q", "quit", "Quit"),
        ("?", "help", "Help"),
        ("escape", "back", "Back"),
        ("1", "select_pdf", "PDF"),
        ("2", "select_word", "Word"),
        ("3", "select_image", "Images"),
        ("4", "select_excel", "Excel"),
        ("5", "select_markdown", "Markdown"),
    ]
    
    CSS = """
    ModernWelcomeScreen {
        background: #0f0f23;
    }
    
    ModernWelcomeScreen .logo {
        width: 100%;
        height: auto;
        content-align: center middle;
        padding: 1 0;
    }
    
    ModernWelcomeScreen .version {
        width: 100%;
        height: 1;
        content-align: center middle;
    }
    
    ModernWelcomeScreen .tagline {
        width: 100%;
        height: 2;
        content-align: center middle;
        color: #94a3b8;
        text-style: italic;
    }
    
    ModernWelcomeScreen .directory {
        width: 100%;
        height: 2;
        content-align: center middle;
    }
    
    ModernWelcomeScreen .section-header {
        width: 100%;
        height: 2;
        content-align: center middle;
    }
    
    ModernWelcomeScreen .menu-box {
        width: 100%;
        height: 1fr;
        align: center top;
    }
    
    ModernWelcomeScreen OptionList {
        width: 70;
        height: auto;
        max-height: 24;
        background: #0f0f23;
        border: round #3b3b6d;
        padding: 1 2;
        scrollbar-background: #1a1a2e;
        scrollbar-color: #3b3b6d;
    }
    
    ModernWelcomeScreen OptionList:focus {
        border: round #6366f1;
    }
    
    ModernWelcomeScreen OptionList > .option-list--option-highlighted {
        background: #2a2a5a;
    }
    
    ModernWelcomeScreen .hint {
        width: 100%;
        height: 1;
        content-align: center middle;
        color: #475569;
    }
    
    ModernWelcomeScreen .footer {
        width: 100%;
        height: 1;
        dock: bottom;
        background: #16213e;
        border-top: solid #3b3b6d;
        padding: 0 2;
    }
    """
    
    LOGO = [
        ("   ██████╗ ██████╗ ███╗   ██╗██╗   ██╗██████╗ ████████╗", "#818cf8"),
        ("  ██╔════╝██╔═══██╗████╗  ██║██║   ██║██╔══██╗╚══██╔══╝", "#a78bfa"),
        ("  ██║     ██║   ██║██╔██╗ ██║██║   ██║██████╔╝   ██║   ", "#c084fc"),
        ("  ██║     ██║   ██║██║╚██╗██║╚██╗ ██╔╝██╔══██╗   ██║   ", "#e879f9"),
        ("  ╚██████╗╚██████╔╝██║ ╚████║ ╚████╔╝ ██║  ██║   ██║   ", "#f472b6"),
        ("   ╚═════╝ ╚═════╝ ╚═╝  ╚═══╝  ╚═══╝  ╚═╝  ╚═╝   ╚═╝   ", "#fb7185"),
    ]
    
    FORMAT_ORDER = ["pdf", "word", "image", "excel", "markdown"]
    
    def __init__(self):
        super().__init__()
        self.current_dir = Path.cwd()
    
    def _make_option_text(self, index: int, format_id: str, info: dict) -> Text:
        """Create styled text for a format option."""
        text = Text()
        text.append(f" {info['icon']}  ", style="bold")
        text.append(info["name"], style="bold #f8fafc")
        text.append(f"  [{index}]\n", style="bold #8b5cf6")
        text.append(f"     Convert and transform {info['name']} files", style="#64748b")
        return text
    
    def compose(self) -> ComposeResult:
        # Logo
        logo = Text()
        for line, color in self.LOGO:
            logo.append(line + "\n", style=f"bold {color}")
        yield Static(logo, classes="logo")
        
        # Version
        ver = Text()
        ver.append("━━━━━ ", style="#3b3b6d")
        ver.append(f"v{APP_VERSION}", style="bold #8b5cf6")
        ver.append(" ━━━━━", style="#3b3b6d")
        yield Static(ver, classes="version")
        
        # Tagline
        yield Static("✨ Transform your documents with style", classes="tagline")
        
        # Directory
        dir_text = Text()
        dir_text.append("📁 ", style="bold")
        dir_text.append(str(self.current_dir), style="#60a5fa")
        yield Static(dir_text, classes="directory")
        
        # Section header
        header = Text()
        header.append("─── Select Format ", style="bold #6366f1")
        header.append("─" * 40, style="#3b3b6d")
        yield Static(header, classes="section-header")
        
        # Format menu using OptionList
        options = []
        for i, fid in enumerate(self.FORMAT_ORDER, 1):
            if fid in CONVERSIONS:
                info = CONVERSIONS[fid]
                text = self._make_option_text(i, fid, info)
                options.append(Option(text, id=fid))
        
        with Center(classes="menu-box"):
            yield OptionList(*options, id="format-menu")
        
        yield Static("↑↓ Navigate  •  Enter Select  •  1-5 Quick Select", classes="hint")
        
        # Footer
        foot = Text()
        for i, (k, d) in enumerate([("↑↓", "Navigate"), ("Enter", "Select"), ("Esc", "Back"), ("q", "Quit"), ("?", "Help")]):
            if i > 0:
                foot.append("  │  ", style="#3b3b6d")
            foot.append(f" {k} ", style="bold #8b5cf6")
            foot.append(d, style="#94a3b8")
        yield Static(foot, classes="footer")
    
    def on_mount(self):
        try:
            self.query_one("#format-menu", OptionList).focus()
        except:
            pass
    
    @on(OptionList.OptionSelected)
    def on_format_selected(self, event: OptionList.OptionSelected):
        if event.option_id:
            self._navigate_to_operations(str(event.option_id))
    
    def _navigate_to_operations(self, format_id: str):
        self.app.selected_format = format_id
        self.app.push_screen("operation_select")
    
    def action_select_pdf(self):
        self._navigate_to_operations("pdf")
    
    def action_select_word(self):
        self._navigate_to_operations("word")
    
    def action_select_image(self):
        self._navigate_to_operations("image")
    
    def action_select_excel(self):
        self._navigate_to_operations("excel")
    
    def action_select_markdown(self):
        self._navigate_to_operations("markdown")
    
    def action_quit(self):
        self.app.exit()
    
    def action_help(self):
        self.app.push_screen("help")
    
    def action_back(self):
        pass
