"""
Modern options screen for convrt.
Sleek configuration interface.
"""

from pathlib import Path
from typing import Dict, Any

from textual.app import ComposeResult
from textual.screen import Screen
from textual.widgets import Static, Label, Input, Button, Switch, Select
from textual.containers import Container, Vertical, Horizontal
from textual import on
from rich.text import Text

from convrt.config import CONVERSIONS


class OptionRow(Static):
    """
    A single option row with label and control.
    """
    
    DEFAULT_CSS = """
    OptionRow {
        width: 100%;
        height: 4;
        background: #1a1a2e;
        border: round #2a2a4a;
        padding: 1 2;
        margin: 0 0 1 0;
    }
    
    OptionRow:hover {
        background: #1e1e3f;
        border: round #3b3b6d;
    }
    
    OptionRow .option-content {
        width: 100%;
        height: 100%;
    }
    
    OptionRow .option-label {
        width: 1fr;
        height: auto;
    }
    
    OptionRow .option-name {
        text-style: bold;
        color: #f8fafc;
    }
    
    OptionRow .option-desc {
        color: #64748b;
    }
    
    OptionRow .option-control {
        width: auto;
        height: 100%;
        content-align: center middle;
    }
    
    OptionRow Switch {
        background: #3b3b6d;
    }
    
    OptionRow Switch.-on {
        background: #4ade80;
    }
    
    OptionRow Input {
        width: 20;
        background: #0f0f23;
        border: tall #3b3b6d;
        color: #f8fafc;
    }
    
    OptionRow Input:focus {
        border: tall #6366f1;
    }
    """
    
    def __init__(
        self,
        option_id: str,
        name: str,
        description: str = "",
        control_type: str = "switch",
        default_value: Any = None,
        **kwargs
    ):
        super().__init__(**kwargs)
        self.option_id = option_id
        self.option_name = name
        self.option_desc = description
        self.control_type = control_type
        self.default_value = default_value
    
    def compose(self):
        with Horizontal(classes="option-content"):
            with Vertical(classes="option-label"):
                yield Label(self.option_name, classes="option-name")
                if self.option_desc:
                    yield Label(self.option_desc, classes="option-desc")
            
            with Container(classes="option-control"):
                if self.control_type == "switch":
                    yield Switch(value=bool(self.default_value), id=f"ctrl-{self.option_id}")
                elif self.control_type == "input":
                    yield Input(value=str(self.default_value or ""), id=f"ctrl-{self.option_id}")


class FilesSummary(Static):
    """
    Summary of selected files.
    """
    
    DEFAULT_CSS = """
    FilesSummary {
        width: 100%;
        height: auto;
        background: #16213e;
        border: round #3b3b6d;
        padding: 1 2;
        margin-bottom: 1;
    }
    
    FilesSummary .summary-row {
        width: 100%;
        height: auto;
    }
    
    FilesSummary .summary-icon {
        width: 4;
        content-align: center middle;
        color: #4ade80;
    }
    
    FilesSummary .summary-text {
        width: 1fr;
        padding-left: 1;
    }
    
    FilesSummary .file-count {
        text-style: bold;
        color: #f8fafc;
    }
    
    FilesSummary .file-list {
        color: #64748b;
        padding-top: 0;
    }
    """
    
    def __init__(self, files: list, **kwargs):
        super().__init__(**kwargs)
        self.files = files
    
    def compose(self):
        count = len(self.files)
        file_names = ", ".join([f.name for f in self.files[:3]])
        if count > 3:
            file_names += f" +{count - 3} more"
        
        with Horizontal(classes="summary-row"):
            yield Static("📁", classes="summary-icon")
            with Vertical(classes="summary-text"):
                yield Label(f"{count} file{'s' if count > 1 else ''} selected", classes="file-count")
                yield Label(file_names, classes="file-list")


class OutputPathOption(Static):
    """
    Output path selection.
    """
    
    DEFAULT_CSS = """
    OutputPathOption {
        width: 100%;
        height: auto;
        background: #1a1a2e;
        border: round #2a2a4a;
        padding: 1 2;
        margin: 0 0 1 0;
    }
    
    OutputPathOption .output-content {
        width: 100%;
        height: auto;
    }
    
    OutputPathOption .output-label {
        text-style: bold;
        color: #f8fafc;
        padding-bottom: 1;
    }
    
    OutputPathOption Input {
        width: 100%;
        background: #0f0f23;
        border: tall #3b3b6d;
        color: #f8fafc;
    }
    
    OutputPathOption Input:focus {
        border: tall #6366f1;
    }
    """
    
    def __init__(self, default_path: str, **kwargs):
        super().__init__(**kwargs)
        self.default_path = default_path
    
    def compose(self):
        with Vertical(classes="output-content"):
            yield Label("📁 Output Directory", classes="output-label")
            yield Input(value=self.default_path, id="output-path")


class ModernOptionsScreen(Screen):
    """
    Modern options screen.
    """
    
    BINDINGS = [
        ("q", "quit", "Quit"),
        ("?", "help", "Help"),
        ("escape", "back", "Back"),
        ("enter", "start_conversion", "Start"),
    ]
    
    CSS = """
    ModernOptionsScreen {
        background: #0f0f23;
        layout: vertical;
    }
    
    ModernOptionsScreen .main-container {
        width: 100%;
        height: 1fr;
        align: center top;
        padding: 1 2;
    }
    
    ModernOptionsScreen .content-box {
        width: 70;
        height: auto;
    }
    
    ModernOptionsScreen .options-list {
        width: 100%;
        height: auto;
        padding: 1 0;
    }
    
    ModernOptionsScreen .section-title {
        width: 100%;
        height: 2;
        padding: 0;
        margin: 1 0;
    }
    
    ModernOptionsScreen .footer-bar {
        width: 100%;
        height: 3;
        dock: bottom;
        background: #16213e;
        border-top: solid #3b3b6d;
        padding: 0 2;
    }
    
    ModernOptionsScreen .footer-row {
        width: 100%;
        height: 100%;
        align: center middle;
    }
    
    ModernOptionsScreen Button {
        margin: 0 1;
        min-width: 20;
    }
    
    ModernOptionsScreen Button.btn-primary {
        background: #4ade80;
        color: #0f0f23;
        border: none;
        text-style: bold;
    }
    
    ModernOptionsScreen Button.btn-primary:hover {
        background: #22c55e;
    }
    
    ModernOptionsScreen Button.btn-secondary {
        background: #2a2a4a;
        color: #f8fafc;
        border: solid #3b3b6d;
    }
    """
    
    def compose(self) -> ComposeResult:
        """Compose the screen."""
        format_id = getattr(self.app, 'selected_format', 'pdf') if hasattr(self, 'app') and self.app else 'pdf'
        format_info = CONVERSIONS.get(format_id, CONVERSIONS['pdf'])
        files = getattr(self.app, 'selected_files', []) if hasattr(self, 'app') and self.app else []
        
        output_path = str(Path.cwd() / "converted")
        
        # Breadcrumb
        bc = Text()
        bc.append("◇ Home", style="bold #6366f1")
        bc.append("  ›  ", style="#3b3b6d")
        bc.append(f"{format_info['icon']} {format_info['name']}", style="bold #8b5cf6")
        bc.append("  ›  ", style="#3b3b6d")
        bc.append("Options", style="#64748b")
        yield Static(bc, classes="header-bar")
        
        with Container(classes="main-container"):
            with Vertical(classes="content-box"):
                # Files summary
                if files:
                    yield FilesSummary(files)
                
                # Section: Output
                yield self._section_title("Output Settings")
                yield OutputPathOption(output_path)
                
                # Section: Options
                yield self._section_title("Conversion Options")
                
                with Vertical(classes="options-list"):
                    yield OptionRow(
                        "overwrite",
                        "Overwrite existing files",
                        "Replace files if they already exist",
                        control_type="switch",
                        default_value=False
                    )
                    yield OptionRow(
                        "open_folder",
                        "Open folder when done",
                        "Open the output folder after conversion",
                        control_type="switch",
                        default_value=True
                    )
                    yield OptionRow(
                        "preserve_structure",
                        "Preserve folder structure",
                        "Keep the original folder hierarchy",
                        control_type="switch",
                        default_value=False
                    )
        
        # Footer with action buttons
        with Static(classes="footer-bar"):
            with Horizontal(classes="footer-row"):
                yield Button("← Back", id="btn-back", classes="btn-secondary")
                yield Button("🚀 Start Conversion", id="btn-start", classes="btn-primary")
    
    def _section_title(self, title: str) -> Static:
        """Create a section title."""
        text = Text()
        text.append(f"─── {title} ", style="bold #6366f1")
        text.append("─" * 30, style="#3b3b6d")
        return Static(text, classes="section-title")
    
    @on(Button.Pressed, "#btn-back")
    def go_back(self, event: Button.Pressed):
        self.app.pop_screen()
    
    @on(Button.Pressed, "#btn-start")
    def start_conversion(self, event: Button.Pressed):
        self._gather_options_and_start()
    
    def action_start_conversion(self):
        self._gather_options_and_start()
    
    def _gather_options_and_start(self):
        """Gather options and start conversion."""
        options = {}
        
        # Get output path
        try:
            output_input = self.query_one("#output-path", Input)
            options["output_path"] = output_input.value
        except:
            options["output_path"] = str(Path.cwd() / "converted")
        
        # Get switch values
        for opt_id in ["overwrite", "open_folder", "preserve_structure"]:
            try:
                switch = self.query_one(f"#ctrl-{opt_id}", Switch)
                options[opt_id] = switch.value
            except:
                pass
        
        self.app.conversion_options = options
        self.app.push_screen("progress")
    
    def action_quit(self):
        self.app.exit()
    
    def action_help(self):
        self.app.push_screen("help")
    
    def action_back(self):
        self.app.pop_screen()
