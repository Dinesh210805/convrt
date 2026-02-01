"""
Modern progress screen for convrt.
Stunning animated progress with live updates.
"""

from pathlib import Path
from typing import List
import asyncio

from textual.app import ComposeResult
from textual.screen import Screen
from textual.widgets import Static, Label, ProgressBar, Button
from textual.containers import Container, Vertical, Horizontal, ScrollableContainer
from textual.reactive import reactive
from textual import on, work
from rich.text import Text
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TaskProgressColumn

from convrt.config import CONVERSIONS


class AnimatedSpinner(Static):
    """
    Animated spinner with pulsing effect.
    """
    
    DEFAULT_CSS = """
    AnimatedSpinner {
        width: 3;
        height: 1;
        content-align: center middle;
        color: #8b5cf6;
    }
    """
    
    FRAMES = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
    
    frame = reactive(0)
    running = reactive(True)
    
    def on_mount(self):
        self.set_interval(0.1, self._advance_frame)
    
    def _advance_frame(self):
        if self.running:
            self.frame = (self.frame + 1) % len(self.FRAMES)
    
    def watch_frame(self, frame: int):
        if self.running:
            self.update(self.FRAMES[frame])
    
    def stop(self):
        self.running = False
        self.update("✓")
        self.add_class("-complete")


class FileProgress(Static):
    """
    Individual file progress indicator.
    """
    
    DEFAULT_CSS = """
    FileProgress {
        width: 100%;
        height: 3;
        background: #1a1a2e;
        border: round #2a2a4a;
        padding: 0 2;
        margin: 0 0 1 0;
    }
    
    FileProgress.-processing {
        border: round #8b5cf6;
    }
    
    FileProgress.-complete {
        border: round #4ade80;
        background: #1a2e1f;
    }
    
    FileProgress.-error {
        border: round #f87171;
        background: #2e1a1a;
    }
    
    FileProgress .progress-row {
        width: 100%;
        height: 100%;
    }
    
    FileProgress .status-icon {
        width: 3;
        content-align: center middle;
    }
    
    FileProgress.-pending .status-icon {
        color: #64748b;
    }
    
    FileProgress.-processing .status-icon {
        color: #8b5cf6;
    }
    
    FileProgress.-complete .status-icon {
        color: #4ade80;
    }
    
    FileProgress.-error .status-icon {
        color: #f87171;
    }
    
    FileProgress .file-info {
        width: 1fr;
        padding-left: 1;
    }
    
    FileProgress .file-name {
        color: #f8fafc;
    }
    
    FileProgress .file-status {
        color: #64748b;
    }
    """
    
    status = reactive("pending")  # pending, processing, complete, error
    
    def __init__(self, file_path: Path, **kwargs):
        super().__init__(**kwargs)
        self.file_path = file_path
        self._spinner = None
    
    def compose(self):
        with Horizontal(classes="progress-row"):
            yield Static("○", classes="status-icon", id="icon")
            with Vertical(classes="file-info"):
                yield Label(self.file_path.name, classes="file-name")
                yield Label("Waiting...", classes="file-status", id="status-text")
    
    def set_processing(self):
        self.status = "processing"
        self.add_class("-processing")
        self.remove_class("-pending")
        self.query_one("#icon", Static).update("◉")
        self.query_one("#status-text", Label).update("Converting...")
    
    def set_complete(self):
        self.status = "complete"
        self.add_class("-complete")
        self.remove_class("-processing")
        self.query_one("#icon", Static).update("✓")
        self.query_one("#status-text", Label).update("Complete")
    
    def set_error(self, message: str = "Error"):
        self.status = "error"
        self.add_class("-error")
        self.remove_class("-processing")
        self.query_one("#icon", Static).update("✗")
        self.query_one("#status-text", Label).update(f"Error: {message}")


class OverallProgress(Static):
    """
    Overall progress display with percentage.
    """
    
    DEFAULT_CSS = """
    OverallProgress {
        width: 100%;
        height: 6;
        background: #16213e;
        border: round #3b3b6d;
        padding: 1 2;
        margin-bottom: 1;
    }
    
    OverallProgress .progress-content {
        width: 100%;
        height: auto;
    }
    
    OverallProgress .progress-header {
        width: 100%;
        height: 1;
    }
    
    OverallProgress .progress-title {
        width: 1fr;
        text-style: bold;
        color: #f8fafc;
    }
    
    OverallProgress .progress-percent {
        width: auto;
        text-style: bold;
        color: #8b5cf6;
    }
    
    OverallProgress ProgressBar {
        width: 100%;
        height: 1;
        margin-top: 1;
    }
    
    OverallProgress ProgressBar > .bar--bar {
        color: #8b5cf6;
    }
    
    OverallProgress ProgressBar > .bar--complete {
        color: #4ade80;
    }
    """
    
    progress = reactive(0.0)
    
    def __init__(self, total: int, **kwargs):
        super().__init__(**kwargs)
        self.total = total
        self.completed = 0
    
    def compose(self):
        with Vertical(classes="progress-content"):
            with Horizontal(classes="progress-header"):
                yield Label("Converting files...", classes="progress-title", id="title")
                yield Label("0%", classes="progress-percent", id="percent")
            yield ProgressBar(total=100, id="progress-bar")
    
    def update_progress(self, completed: int):
        self.completed = completed
        percent = int((completed / self.total) * 100) if self.total > 0 else 0
        self.query_one("#percent", Label).update(f"{percent}%")
        self.query_one("#progress-bar", ProgressBar).update(progress=percent)
        
        if completed >= self.total:
            self.query_one("#title", Label).update("✨ Conversion complete!")
            self.query_one("#progress-bar", ProgressBar).add_class("-complete")


class ModernProgressScreen(Screen):
    """
    Modern progress screen with live updates.
    """
    
    BINDINGS = [
        ("q", "quit", "Quit"),
        ("escape", "cancel", "Cancel"),
    ]
    
    CSS = """
    ModernProgressScreen {
        background: #0f0f23;
        layout: vertical;
    }
    
    ModernProgressScreen .main-container {
        width: 100%;
        height: 1fr;
        align: center top;
        padding: 1 2;
    }
    
    ModernProgressScreen .content-box {
        width: 70;
        height: 1fr;
    }
    
    ModernProgressScreen .header-text {
        width: 100%;
        height: 3;
        content-align: center middle;
        text-style: bold;
        color: #8b5cf6;
    }
    
    ModernProgressScreen .files-container {
        width: 100%;
        height: 1fr;
        border: round #3b3b6d;
        background: #0f0f23;
    }
    
    ModernProgressScreen .files-scroll {
        width: 100%;
        height: 1fr;
        padding: 1;
    }
    
    ModernProgressScreen .footer-bar {
        width: 100%;
        height: 3;
        dock: bottom;
        background: #16213e;
        border-top: solid #3b3b6d;
        padding: 0 2;
    }
    
    ModernProgressScreen .footer-row {
        width: 100%;
        height: 100%;
        align: center middle;
    }
    
    ModernProgressScreen Button {
        min-width: 16;
    }
    
    ModernProgressScreen Button.btn-cancel {
        background: #f87171;
        color: #0f0f23;
        border: none;
    }
    
    ModernProgressScreen Button.btn-cancel:hover {
        background: #ef4444;
    }
    
    ModernProgressScreen Button.btn-complete {
        background: #4ade80;
        color: #0f0f23;
        border: none;
        display: none;
    }
    
    ModernProgressScreen Button.btn-complete.-visible {
        display: block;
    }
    """
    
    is_converting = reactive(False)
    is_complete = reactive(False)
    
    def __init__(self):
        super().__init__()
        self.file_progress_widgets = {}
        self.cancelled = False
    
    def compose(self) -> ComposeResult:
        """Compose the screen."""
        files = getattr(self.app, 'selected_files', []) if hasattr(self, 'app') and self.app else []
        
        with Container(classes="main-container"):
            with Vertical(classes="content-box"):
                yield Static("🚀 Converting Files", classes="header-text")
                
                # Overall progress
                yield OverallProgress(len(files), id="overall-progress")
                
                # File progress list
                with Container(classes="files-container"):
                    with ScrollableContainer(classes="files-scroll"):
                        for f in files:
                            widget = FileProgress(f, id=f"file-{hash(f)}")
                            self.file_progress_widgets[f] = widget
                            yield widget
        
        # Footer
        with Static(classes="footer-bar"):
            with Horizontal(classes="footer-row"):
                yield Button("Cancel", id="btn-cancel", classes="btn-cancel")
                yield Button("✓ Done", id="btn-complete", classes="btn-complete")
    
    def on_mount(self):
        """Start conversion on mount."""
        self.run_conversion()
    
    @work(exclusive=True)
    async def run_conversion(self):
        """Run the conversion process."""
        self.is_converting = True
        files = getattr(self.app, 'selected_files', [])
        operation = getattr(self.app, 'selected_operation', 'pdf_to_word')
        options = getattr(self.app, 'conversion_options', {})
        
        overall = self.query_one("#overall-progress", OverallProgress)
        completed = 0
        results = []
        
        for file_path in files:
            if self.cancelled:
                break
            
            # Get progress widget
            widget = self.file_progress_widgets.get(file_path)
            if widget:
                widget.set_processing()
            
            # Simulate conversion (replace with actual converter call)
            try:
                await asyncio.sleep(0.5)  # Simulated delay
                
                # Actual conversion would happen here
                # result = await self._convert_file(file_path, operation, options)
                
                if widget:
                    widget.set_complete()
                
                results.append({
                    "file": file_path,
                    "success": True,
                    "output": options.get("output_path", "converted")
                })
            except Exception as e:
                if widget:
                    widget.set_error(str(e))
                results.append({
                    "file": file_path,
                    "success": False,
                    "error": str(e)
                })
            
            completed += 1
            overall.update_progress(completed)
        
        self.is_converting = False
        self.is_complete = True
        self.app.conversion_results = results
        
        # Show done button
        try:
            btn_cancel = self.query_one("#btn-cancel", Button)
            btn_complete = self.query_one("#btn-complete", Button)
            btn_cancel.display = False
            btn_complete.add_class("-visible")
            btn_complete.display = True
        except:
            pass
    
    @on(Button.Pressed, "#btn-cancel")
    def cancel_conversion(self, event: Button.Pressed):
        self.cancelled = True
        self.app.pop_screen()
    
    @on(Button.Pressed, "#btn-complete")
    def finish_conversion(self, event: Button.Pressed):
        self.app.push_screen("completion")
    
    def action_quit(self):
        self.cancelled = True
        self.app.exit()
    
    def action_cancel(self):
        if not self.is_complete:
            self.cancelled = True
            self.app.pop_screen()
        else:
            self.app.push_screen("completion")
