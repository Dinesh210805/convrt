"""
Modern operation selection screen for convrt.
"""

from textual.app import ComposeResult
from textual.screen import Screen
from textual.widgets import Static, Label, OptionList
from textual.widgets.option_list import Option
from textual.containers import Container, Vertical, Horizontal, Center
from textual.message import Message
from textual import on
from rich.text import Text

from convrt.config import CONVERSIONS


class ModernOperationSelectScreen(Screen):
    """
    Modern operation selection screen.
    """
    
    BINDINGS = [
        ("q", "quit", "Quit"),
        ("?", "help", "Help"),
        ("escape", "back", "Back"),
    ]
    
    CSS = """
    ModernOperationSelectScreen {
        background: #0f0f23;
        layout: vertical;
    }
    
    ModernOperationSelectScreen .breadcrumb {
        width: 100%;
        height: 2;
        content-align: center middle;
        padding: 1 0;
    }
    
    ModernOperationSelectScreen .format-header {
        width: 100%;
        height: 3;
        content-align: center middle;
        background: #16213e;
        border-bottom: solid #3b3b6d;
        padding: 1 0;
    }
    
    ModernOperationSelectScreen .menu-box {
        width: 100%;
        height: 1fr;
        align: center top;
        padding-top: 1;
    }
    
    ModernOperationSelectScreen OptionList {
        width: 70;
        height: auto;
        max-height: 20;
        background: #0f0f23;
        border: round #3b3b6d;
        padding: 1 2;
        scrollbar-background: #1a1a2e;
        scrollbar-color: #3b3b6d;
    }
    
    ModernOperationSelectScreen OptionList:focus {
        border: round #6366f1;
    }
    
    ModernOperationSelectScreen OptionList > .option-list--option-highlighted {
        background: #2a2a5a;
    }
    
    ModernOperationSelectScreen .footer-bar {
        width: 100%;
        height: 1;
        dock: bottom;
        background: #16213e;
        border-top: solid #3b3b6d;
        padding: 0 2;
    }
    """
    
    def __init__(self):
        super().__init__()
        self.format_id = None
        self.format_info = None
    
    def _make_option_text(self, index: int, op: dict) -> Text:
        """Create styled text for an operation option."""
        text = Text()
        text.append(f" ◆ ", style="bold #4ade80")
        text.append(op['name'], style="bold #f8fafc")
        text.append(f"  [{index}]\n", style="bold #8b5cf6")
        text.append(f"     {op['desc']}", style="#64748b")
        return text
    
    def on_screen_resume(self):
        """Called when screen is shown."""
        self.format_id = getattr(self.app, 'selected_format', 'pdf')
        self.format_info = CONVERSIONS.get(self.format_id, CONVERSIONS['pdf'])
        self._rebuild()
    
    def _rebuild(self):
        """Rebuild the option list with current format's operations."""
        try:
            option_list = self.query_one("#operation-menu", OptionList)
            option_list.clear_options()
            for i, op in enumerate(self.format_info['operations'], 1):
                text = self._make_option_text(i, op)
                option_list.add_option(Option(text, id=op['id']))
        except Exception:
            pass
    
    def compose(self) -> ComposeResult:
        """Compose the screen."""
        # Get format info
        format_id = getattr(self.app, 'selected_format', 'pdf') if hasattr(self, 'app') and self.app else 'pdf'
        format_info = CONVERSIONS.get(format_id, CONVERSIONS['pdf'])
        
        # Breadcrumb
        bc = Text()
        bc.append("◇ Home", style="bold #6366f1")
        bc.append("  ›  ", style="#3b3b6d")
        bc.append(f"{format_info['icon']} {format_info['name']}", style="bold #8b5cf6")
        bc.append("  ›  ", style="#3b3b6d")
        bc.append("Operations", style="#64748b")
        yield Static(bc, classes="breadcrumb")
        
        # Format header
        header = Text()
        header.append(f"{format_info['icon']} ", style="bold")
        header.append(format_info['name'], style="bold #f8fafc")
        header.append(" Operations", style="#94a3b8")
        yield Static(header, classes="format-header")
        
        # Operations menu
        options = []
        for i, op in enumerate(format_info['operations'], 1):
            text = self._make_option_text(i, op)
            options.append(Option(text, id=op['id']))
        
        with Center(classes="menu-box"):
            yield OptionList(*options, id="operation-menu")
        
        # Footer
        footer_text = Text()
        footer_text.append(" ↑↓ ", style="bold #8b5cf6")
        footer_text.append("Navigate", style="#94a3b8")
        footer_text.append("  │  ", style="#3b3b6d")
        footer_text.append(" Enter ", style="bold #8b5cf6")
        footer_text.append("Select", style="#94a3b8")
        footer_text.append("  │  ", style="#3b3b6d")
        footer_text.append(" Esc ", style="bold #8b5cf6")
        footer_text.append("Back", style="#94a3b8")
        footer_text.append("  │  ", style="#3b3b6d")
        footer_text.append(" q ", style="bold #8b5cf6")
        footer_text.append("Quit", style="#94a3b8")
        
        yield Static(footer_text, classes="footer-bar")
    
    def on_mount(self):
        """Focus operation list."""
        try:
            self.query_one("#operation-menu", OptionList).focus()
        except Exception:
            pass
    
    @on(OptionList.OptionSelected)
    def handle_operation_selected(self, event: OptionList.OptionSelected):
        """Handle operation selection."""
        if event.option_id:
            self.app.selected_operation = str(event.option_id)
            self.app.push_screen("file_select")
    
    def action_quit(self):
        self.app.exit()
    
    def action_help(self):
        self.app.push_screen("help")
    
    def action_back(self):
        self.app.pop_screen()
