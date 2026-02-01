"""
Modern help screen for convrt.
Sleek keyboard shortcuts and tips overlay.
"""

from textual.app import ComposeResult
from textual.screen import ModalScreen
from textual.widgets import Static, Label, Button
from textual.containers import Container, Vertical, Horizontal
from textual import on
from rich.text import Text


class ShortcutItem(Static):
    """
    A keyboard shortcut item.
    """
    
    DEFAULT_CSS = """
    ShortcutItem {
        width: 100%;
        height: 2;
        padding: 0 1;
    }
    
    ShortcutItem .shortcut-row {
        width: 100%;
        height: 100%;
    }
    
    ShortcutItem .key-box {
        width: 12;
        height: 1;
        background: #2a2a4a;
        border: round #3b3b6d;
        content-align: center middle;
        text-style: bold;
        color: #8b5cf6;
    }
    
    ShortcutItem .desc-text {
        width: 1fr;
        padding-left: 2;
        color: #f8fafc;
        content-align: left middle;
    }
    """
    
    def __init__(self, key: str, description: str, **kwargs):
        super().__init__(**kwargs)
        self.key = key
        self.description = description
    
    def compose(self):
        with Horizontal(classes="shortcut-row"):
            yield Static(self.key, classes="key-box")
            yield Static(self.description, classes="desc-text")


class ModernHelpScreen(ModalScreen):
    """
    Modern help modal with keyboard shortcuts.
    """
    
    BINDINGS = [
        ("escape", "close", "Close"),
        ("q", "close", "Close"),
        ("?", "close", "Close"),
    ]
    
    CSS = """
    ModernHelpScreen {
        align: center middle;
        background: rgba(15, 15, 35, 0.85);
    }
    
    ModernHelpScreen .help-modal {
        width: 60;
        height: auto;
        max-height: 80%;
        background: #16213e;
        border: round #6366f1;
        padding: 1 2;
    }
    
    ModernHelpScreen .help-header {
        width: 100%;
        height: 3;
        content-align: center middle;
        border-bottom: solid #3b3b6d;
    }
    
    ModernHelpScreen .help-title {
        text-style: bold;
        color: #8b5cf6;
    }
    
    ModernHelpScreen .help-content {
        width: 100%;
        height: auto;
        padding: 1 0;
    }
    
    ModernHelpScreen .section-title {
        width: 100%;
        height: 2;
        padding: 1 0 0 0;
        text-style: bold;
        color: #6366f1;
    }
    
    ModernHelpScreen .shortcuts-list {
        width: 100%;
        height: auto;
        padding: 0;
    }
    
    ModernHelpScreen .help-footer {
        width: 100%;
        height: 3;
        border-top: solid #3b3b6d;
        padding-top: 1;
        content-align: center middle;
    }
    
    ModernHelpScreen Button {
        min-width: 16;
        background: #6366f1;
        color: #f8fafc;
        border: none;
    }
    
    ModernHelpScreen Button:hover {
        background: #8b5cf6;
    }
    """
    
    SHORTCUTS = {
        "Navigation": [
            ("↑ / ↓", "Move up / down"),
            ("Enter", "Select / Confirm"),
            ("Esc", "Go back / Cancel"),
            ("Tab", "Next element"),
        ],
        "File Selection": [
            ("Space", "Toggle file selection"),
            ("A", "Select all files"),
            ("N", "Deselect all files"),
        ],
        "General": [
            ("1-5", "Quick format select"),
            ("Q", "Quit application"),
            ("?", "Toggle help"),
        ],
    }
    
    def compose(self) -> ComposeResult:
        """Compose the help modal."""
        with Container(classes="help-modal"):
            # Header
            with Container(classes="help-header"):
                yield Label("⌨️  Keyboard Shortcuts", classes="help-title")
            
            # Content
            with Vertical(classes="help-content"):
                for section, shortcuts in self.SHORTCUTS.items():
                    yield Label(section, classes="section-title")
                    with Vertical(classes="shortcuts-list"):
                        for key, desc in shortcuts:
                            yield ShortcutItem(key, desc)
            
            # Footer
            with Container(classes="help-footer"):
                yield Button("Got it!", id="btn-close")
    
    @on(Button.Pressed, "#btn-close")
    def close_help(self, event: Button.Pressed):
        self.app.pop_screen()
    
    def action_close(self):
        self.app.pop_screen()
