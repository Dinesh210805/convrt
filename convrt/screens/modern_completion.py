"""
Modern completion screen for convrt.
Beautiful success summary with confetti effect.
"""

from pathlib import Path
from typing import List
import subprocess
import os

from textual.app import ComposeResult
from textual.screen import Screen
from textual.widgets import Static, Label, Button
from textual.containers import Container, Vertical, Horizontal, ScrollableContainer
from textual import on
from rich.text import Text


class SuccessHeader(Static):
    """
    Big success header with celebratory styling.
    """
    
    DEFAULT_CSS = """
    SuccessHeader {
        width: 100%;
        height: 8;
        content-align: center middle;
    }
    """
    
    def on_mount(self):
        text = Text()
        text.append("\n")
        text.append("  ✨ ", style="bold")
        text.append("CONVERSION COMPLETE", style="bold #4ade80")
        text.append(" ✨  \n\n", style="bold")
        self.update(text)


class StatCard(Static):
    """
    Statistics card.
    """
    
    DEFAULT_CSS = """
    StatCard {
        width: 1fr;
        height: 5;
        background: #1a1a2e;
        border: round #3b3b6d;
        padding: 1;
        margin: 0 1;
        content-align: center middle;
    }
    
    StatCard .stat-value {
        text-style: bold;
        color: #f8fafc;
        text-align: center;
        width: 100%;
    }
    
    StatCard .stat-label {
        color: #64748b;
        text-align: center;
        width: 100%;
    }
    
    StatCard.-success .stat-value {
        color: #4ade80;
    }
    
    StatCard.-error .stat-value {
        color: #f87171;
    }
    """
    
    def __init__(self, value: str, label: str, style: str = "", **kwargs):
        super().__init__(**kwargs)
        self.stat_value = value
        self.stat_label = label
        if style:
            self.add_class(f"-{style}")
    
    def compose(self):
        with Vertical():
            yield Label(self.stat_value, classes="stat-value")
            yield Label(self.stat_label, classes="stat-label")


class ResultItem(Static):
    """
    Individual result item.
    """
    
    DEFAULT_CSS = """
    ResultItem {
        width: 100%;
        height: 3;
        background: #1a1a2e;
        border: round #2a2a4a;
        padding: 0 2;
        margin: 0 0 1 0;
    }
    
    ResultItem.-success {
        border: round #2a4a2e;
    }
    
    ResultItem.-error {
        border: round #4a2a2a;
    }
    
    ResultItem .result-row {
        width: 100%;
        height: 100%;
    }
    
    ResultItem .result-icon {
        width: 4;
        content-align: center middle;
    }
    
    ResultItem.-success .result-icon {
        color: #4ade80;
    }
    
    ResultItem.-error .result-icon {
        color: #f87171;
    }
    
    ResultItem .result-info {
        width: 1fr;
        padding-left: 1;
    }
    
    ResultItem .result-name {
        color: #f8fafc;
    }
    
    ResultItem .result-status {
        color: #64748b;
    }
    """
    
    def __init__(self, result: dict, **kwargs):
        super().__init__(**kwargs)
        self.result = result
        self.add_class("-success" if result.get("success") else "-error")
    
    def compose(self):
        success = self.result.get("success", False)
        file_path = self.result.get("file", Path())
        
        with Horizontal(classes="result-row"):
            yield Static("✓" if success else "✗", classes="result-icon")
            with Vertical(classes="result-info"):
                yield Label(file_path.name if isinstance(file_path, Path) else str(file_path), classes="result-name")
                status = "Converted successfully" if success else self.result.get("error", "Failed")
                yield Label(status, classes="result-status")


class ModernCompletionScreen(Screen):
    """
    Modern completion screen.
    """
    
    BINDINGS = [
        ("q", "quit", "Quit"),
        ("escape", "home", "Home"),
        ("o", "open_folder", "Open Folder"),
        ("n", "new_conversion", "New"),
    ]
    
    CSS = """
    ModernCompletionScreen {
        background: #0f0f23;
        layout: vertical;
    }
    
    ModernCompletionScreen .main-container {
        width: 100%;
        height: 1fr;
        align: center top;
        padding: 1 2;
    }
    
    ModernCompletionScreen .content-box {
        width: 70;
        height: 1fr;
    }
    
    ModernCompletionScreen .stats-row {
        width: 100%;
        height: auto;
        padding: 1 0;
    }
    
    ModernCompletionScreen .results-header {
        width: 100%;
        height: 2;
        padding: 1 0;
    }
    
    ModernCompletionScreen .results-container {
        width: 100%;
        height: 1fr;
        border: round #3b3b6d;
        background: #0f0f23;
    }
    
    ModernCompletionScreen .results-scroll {
        width: 100%;
        height: 1fr;
        padding: 1;
    }
    
    ModernCompletionScreen .footer-bar {
        width: 100%;
        height: 3;
        dock: bottom;
        background: #16213e;
        border-top: solid #3b3b6d;
        padding: 0 2;
    }
    
    ModernCompletionScreen .footer-row {
        width: 100%;
        height: 100%;
        align: center middle;
    }
    
    ModernCompletionScreen Button {
        margin: 0 1;
        min-width: 16;
    }
    
    ModernCompletionScreen Button.btn-primary {
        background: #6366f1;
        color: #f8fafc;
        border: none;
    }
    
    ModernCompletionScreen Button.btn-primary:hover {
        background: #8b5cf6;
    }
    
    ModernCompletionScreen Button.btn-secondary {
        background: #2a2a4a;
        color: #f8fafc;
        border: solid #3b3b6d;
    }
    
    ModernCompletionScreen Button.btn-success {
        background: #4ade80;
        color: #0f0f23;
        border: none;
    }
    """
    
    def compose(self) -> ComposeResult:
        """Compose the screen."""
        results = getattr(self.app, 'conversion_results', []) if hasattr(self, 'app') and self.app else []
        options = getattr(self.app, 'conversion_options', {}) if hasattr(self, 'app') and self.app else {}
        
        success_count = sum(1 for r in results if r.get("success"))
        error_count = len(results) - success_count
        
        with Container(classes="main-container"):
            with Vertical(classes="content-box"):
                yield SuccessHeader()
                
                # Stats row
                with Horizontal(classes="stats-row"):
                    yield StatCard(str(len(results)), "Total Files")
                    yield StatCard(str(success_count), "Successful", "success")
                    yield StatCard(str(error_count), "Failed", "error" if error_count > 0 else "")
                
                # Results header
                text = Text()
                text.append("─── Conversion Results ", style="bold #6366f1")
                text.append("─" * 30, style="#3b3b6d")
                yield Static(text, classes="results-header")
                
                # Results list
                with Container(classes="results-container"):
                    with ScrollableContainer(classes="results-scroll"):
                        for result in results:
                            yield ResultItem(result)
        
        # Footer
        with Static(classes="footer-bar"):
            with Horizontal(classes="footer-row"):
                yield Button("📁 Open Folder", id="btn-open", classes="btn-secondary")
                yield Button("🔄 New Conversion", id="btn-new", classes="btn-primary")
                yield Button("✓ Done", id="btn-done", classes="btn-success")
    
    @on(Button.Pressed, "#btn-open")
    def open_output_folder(self, event: Button.Pressed):
        """Open the output folder."""
        options = getattr(self.app, 'conversion_options', {})
        output_path = options.get("output_path", str(Path.cwd() / "converted"))
        
        try:
            if os.name == 'nt':  # Windows
                os.startfile(output_path)
            elif os.name == 'posix':  # macOS/Linux
                subprocess.run(['open' if os.uname().sysname == 'Darwin' else 'xdg-open', output_path])
        except:
            pass
    
    @on(Button.Pressed, "#btn-new")
    def new_conversion(self, event: Button.Pressed):
        """Start a new conversion."""
        # Reset state
        self.app.selected_format = None
        self.app.selected_operation = None
        self.app.selected_files = []
        self.app.conversion_options = {}
        self.app.conversion_results = []
        
        # Go back to welcome
        while len(self.app.screen_stack) > 1:
            self.app.pop_screen()
    
    @on(Button.Pressed, "#btn-done")
    def done(self, event: Button.Pressed):
        """Exit the application."""
        self.app.exit()
    
    def action_quit(self):
        self.app.exit()
    
    def action_home(self):
        self.new_conversion(None)
    
    def action_open_folder(self):
        self.open_output_folder(None)
    
    def action_new_conversion(self):
        self.new_conversion(None)
