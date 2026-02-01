"""
Modern file selection screen for convrt.
Beautiful file browser with smooth interactions.
"""

from pathlib import Path
from typing import List, Set

from textual.app import ComposeResult
from textual.screen import Screen
from textual.widgets import Static, Label, Input, Button, ListView, ListItem
from textual.containers import Container, Vertical, Horizontal, ScrollableContainer
from textual.reactive import reactive
from textual.message import Message
from textual import on
from rich.text import Text

from convrt.config import FILE_EXTENSIONS, CONVERSIONS


class FileItem(ListItem):
    """
    Modern file item in the file list.
    """
    
    DEFAULT_CSS = """
    FileItem {
        width: 100%;
        height: 2;
        padding: 0 2;
        background: transparent;
        border-left: wide transparent;
    }
    
    FileItem:hover {
        background: #1e1e4f 60%;
        border-left: wide #6366f1;
    }
    
    FileItem.-highlight {
        background: #2a2a5a;
        border-left: wide #8b5cf6;
    }
    
    FileItem.-selected {
        background: #1e3a2f;
        border-left: wide #4ade80;
    }
    
    FileItem Label {
        width: 100%;
    }
    """
    
    selected = reactive(False)
    
    def __init__(self, file_path: Path, **kwargs):
        super().__init__(**kwargs)
        self.file_path = file_path
        self._is_dir = file_path.is_dir()
    
    def compose(self):
        check = "◉" if self.selected else "○"
        icon = "📁" if self._is_dir else self._get_file_icon()
        name = self.file_path.name
        
        # Get file size
        try:
            if not self._is_dir:
                size = self.file_path.stat().st_size
                size_str = f"  ({self._format_size(size)})"
            else:
                size_str = ""
        except:
            size_str = ""
        
        # Use simple label with formatted text
        if self._is_dir:
            label_text = f"{check}  {icon}  [bold #60a5fa]{name}[/]"
        elif self.selected:
            label_text = f"[#4ade80]{check}[/]  {icon}  [bold #f8fafc]{name}[/][#64748b]{size_str}[/]"
        else:
            label_text = f"[#64748b]{check}[/]  {icon}  [#f8fafc]{name}[/][#64748b]{size_str}[/]"
        
        yield Label(label_text, markup=True, id="file-label")
    
    def _get_file_icon(self) -> str:
        ext = self.file_path.suffix.lower()
        icons = {
            '.pdf': '📕',
            '.docx': '📘',
            '.doc': '📘',
            '.xlsx': '📊',
            '.xls': '📊',
            '.csv': '📊',
            '.png': '🖼️',
            '.jpg': '🖼️',
            '.jpeg': '🖼️',
            '.gif': '🖼️',
            '.md': '📝',
            '.txt': '📄',
        }
        return icons.get(ext, '📄')
    
    def _format_size(self, size: int) -> str:
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size < 1024:
                return f"{size:.1f} {unit}"
            size /= 1024
        return f"{size:.1f} TB"
    
    def toggle_selected(self):
        self.selected = not self.selected
        if self.selected:
            self.add_class("-selected")
        else:
            self.remove_class("-selected")
        # Update the label
        self._update_label()
    
    def _update_label(self):
        """Update the file label text."""
        check = "◉" if self.selected else "○"
        icon = "📁" if self._is_dir else self._get_file_icon()
        name = self.file_path.name
        
        try:
            if not self._is_dir:
                size = self.file_path.stat().st_size
                size_str = f"  ({self._format_size(size)})"
            else:
                size_str = ""
        except:
            size_str = ""
        
        if self._is_dir:
            label_text = f"{check}  {icon}  [bold #60a5fa]{name}[/]"
        elif self.selected:
            label_text = f"[#4ade80]{check}[/]  {icon}  [bold #f8fafc]{name}[/][#64748b]{size_str}[/]"
        else:
            label_text = f"[#64748b]{check}[/]  {icon}  [#f8fafc]{name}[/][#64748b]{size_str}[/]"
        
        try:
            label = self.query_one("#file-label", Label)
            label.update(label_text)
        except:
            pass


class PathBar(Static):
    """
    Current path bar with navigation.
    """
    
    DEFAULT_CSS = """
    PathBar {
        width: 100%;
        height: 3;
        background: #16213e;
        border: round #3b3b6d;
        padding: 0 2;
        margin-bottom: 1;
    }
    
    PathBar .path-row {
        width: 100%;
        height: 100%;
    }
    
    PathBar .path-icon {
        width: 4;
        content-align: center middle;
        color: #60a5fa;
    }
    
    PathBar .path-text {
        width: 1fr;
        content-align: left middle;
        color: #f8fafc;
    }
    
    PathBar .path-up {
        width: 8;
        content-align: center middle;
        color: #8b5cf6;
    }
    """
    
    class GoUp(Message):
        """Event to go up a directory."""
        pass
    
    def __init__(self, path: Path, **kwargs):
        super().__init__(**kwargs)
        self.current_path = path
    
    def compose(self):
        with Horizontal(classes="path-row"):
            yield Static("📁", classes="path-icon")
            yield Static(str(self.current_path), classes="path-text", id="path-display")
            yield Button("⬆ Up", classes="path-up", id="btn-up")
    
    def update_path(self, path: Path):
        self.current_path = path
        self.query_one("#path-display", Static).update(str(path))
    
    @on(Button.Pressed, "#btn-up")
    def go_up(self, event: Button.Pressed):
        self.post_message(self.GoUp())


class SelectionInfo(Static):
    """
    Shows current selection info.
    """
    
    DEFAULT_CSS = """
    SelectionInfo {
        width: 100%;
        height: 2;
        background: #1a1a2e;
        border: round #3b3b6d;
        padding: 0 2;
        margin: 1 0;
        content-align: left middle;
    }
    """
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.count = 0
    
    def on_mount(self):
        self._update_display()
    
    def update_count(self, count: int):
        self.count = count
        self._update_display()
    
    def _update_display(self):
        text = Text()
        if self.count == 0:
            text.append("○ ", style="#64748b")
            text.append("No files selected", style="#64748b")
        else:
            text.append("◉ ", style="#4ade80")
            text.append(f"{self.count} file{'s' if self.count > 1 else ''} selected", style="#4ade80")
        self.update(text)


class ActionBar(Static):
    """
    Action buttons at the bottom.
    """
    
    DEFAULT_CSS = """
    ActionBar {
        width: 100%;
        height: 3;
        dock: bottom;
        background: #16213e;
        border-top: solid #3b3b6d;
        padding: 0 2;
    }
    
    ActionBar .action-row {
        width: 100%;
        height: 100%;
        align: center middle;
    }
    
    ActionBar Button {
        margin: 0 1;
        min-width: 16;
    }
    
    ActionBar Button.btn-primary {
        background: #6366f1;
        color: #f8fafc;
        border: none;
    }
    
    ActionBar Button.btn-primary:hover {
        background: #8b5cf6;
    }
    
    ActionBar Button.btn-secondary {
        background: #2a2a4a;
        color: #f8fafc;
        border: solid #3b3b6d;
    }
    
    ActionBar Button.btn-secondary:hover {
        background: #3b3b6d;
    }
    """
    
    def compose(self):
        with Horizontal(classes="action-row"):
            yield Button("Select All", id="btn-all", classes="btn-secondary")
            yield Button("Clear", id="btn-clear", classes="btn-secondary")
            yield Button("Continue →", id="btn-continue", classes="btn-primary")


class ModernFileSelectScreen(Screen):
    """
    Modern file selection screen.
    """
    
    BINDINGS = [
        ("q", "quit", "Quit"),
        ("?", "help", "Help"),
        ("escape", "back", "Back"),
        ("a", "select_all", "Select All"),
        ("n", "clear_all", "Clear All"),
        ("space", "toggle_selection", "Toggle"),
        ("enter", "continue_or_open", "Continue"),
    ]
    
    CSS = """
    ModernFileSelectScreen {
        background: #0f0f23;
    }
    
    ModernFileSelectScreen .header-bar {
        width: 100%;
        height: 2;
        content-align: center middle;
        padding: 1 0;
    }
    
    ModernFileSelectScreen .content-wrapper {
        width: 100%;
        height: 1fr;
        align: center top;
    }
    
    ModernFileSelectScreen .content-box {
        width: 80;
        height: 100%;
        max-height: 100%;
    }
    
    ModernFileSelectScreen .file-list-container {
        width: 100%;
        height: 1fr;
        background: #0f0f23;
        border: round #3b3b6d;
        margin: 1 0;
    }
    
    ModernFileSelectScreen .file-list-container:focus-within {
        border: round #6366f1;
    }
    
    ModernFileSelectScreen ListView {
        width: 100%;
        height: 100%;
        background: transparent;
        scrollbar-background: #1a1a2e;
        scrollbar-color: #3b3b6d;
        scrollbar-color-hover: #6366f1;
    }
    """
    
    def __init__(self):
        super().__init__()
        self.current_path = Path.cwd()
        self.selected_files: Set[Path] = set()
        self.valid_extensions: List[str] = []
    
    def compose(self) -> ComposeResult:
        """Compose the screen."""
        # Get valid extensions based on format
        format_id = getattr(self.app, 'selected_format', 'pdf') if hasattr(self, 'app') and self.app else 'pdf'
        self.valid_extensions = FILE_EXTENSIONS.get(format_id, ['.pdf'])
        format_info = CONVERSIONS.get(format_id, CONVERSIONS['pdf'])
        
        # Breadcrumb
        bc = Text()
        bc.append("◇ Home", style="bold #6366f1")
        bc.append("  ›  ", style="#3b3b6d")
        bc.append(f"{format_info['icon']} {format_info['name']}", style="bold #8b5cf6")
        bc.append("  ›  ", style="#3b3b6d")
        bc.append("Select Files", style="#64748b")
        yield Static(bc, classes="header-bar")
        
        with Container(classes="content-wrapper"):
            with Vertical(classes="content-box"):
                # Path bar
                yield PathBar(self.current_path, id="path-bar")
                
                # File list
                with Container(classes="file-list-container"):
                    yield ListView(id="file-list")
                
                # Selection info
                yield SelectionInfo(id="selection-info")
        
        yield ActionBar()
    
    def on_mount(self):
        """Load files on mount."""
        self._refresh_file_list()
    
    def on_screen_resume(self):
        """Refresh when screen is shown."""
        format_id = getattr(self.app, 'selected_format', 'pdf')
        self.valid_extensions = FILE_EXTENSIONS.get(format_id, ['.pdf'])
        self._refresh_file_list()
    
    def _refresh_file_list(self):
        """Refresh the file list."""
        file_list = self.query_one("#file-list", ListView)
        file_list.clear()
        
        try:
            # Get directories and files
            items = list(self.current_path.iterdir())
            
            # Separate directories and files
            dirs = sorted([p for p in items if p.is_dir() and not p.name.startswith('.')], key=lambda x: x.name.lower())
            files = sorted([p for p in items if p.is_file() and p.suffix.lower() in self.valid_extensions], key=lambda x: x.name.lower())
            
            # Add directories first
            for d in dirs:
                item = FileItem(d)
                file_list.append(item)
            
            # Then files
            for f in files:
                item = FileItem(f)
                # Check if already selected
                if f in self.selected_files:
                    item.selected = True
                    item.add_class("-selected")
                file_list.append(item)
        except PermissionError:
            pass
    
    @on(PathBar.GoUp)
    def go_up_directory(self, event: PathBar.GoUp):
        """Go up a directory."""
        parent = self.current_path.parent
        if parent != self.current_path:
            self.current_path = parent
            self.query_one("#path-bar", PathBar).update_path(parent)
            self._refresh_file_list()
    
    @on(ListView.Selected)
    def handle_file_selection(self, event: ListView.Selected):
        """Handle file/directory selection."""
        if isinstance(event.item, FileItem):
            file_item = event.item
            if file_item._is_dir:
                # Navigate into directory
                self.current_path = file_item.file_path
                self.query_one("#path-bar", PathBar).update_path(self.current_path)
                self._refresh_file_list()
            else:
                # Toggle file selection
                file_item.toggle_selected()
                if file_item.selected:
                    self.selected_files.add(file_item.file_path)
                else:
                    self.selected_files.discard(file_item.file_path)
                self._update_selection_info()
    
    @on(Button.Pressed, "#btn-all")
    def select_all_files(self, event: Button.Pressed):
        self.action_select_all()
    
    @on(Button.Pressed, "#btn-clear")
    def clear_files_selection(self, event: Button.Pressed):
        self.action_clear_all()
    
    @on(Button.Pressed, "#btn-continue")
    def continue_pressed(self, event: Button.Pressed):
        self._continue_to_options()
    
    def _update_selection_info(self):
        """Update the selection info display."""
        info = self.query_one("#selection-info", SelectionInfo)
        info.update_count(len(self.selected_files))
    
    def action_select_all(self):
        """Select all files."""
        file_list = self.query_one("#file-list", ListView)
        for item in file_list.children:
            if isinstance(item, FileItem) and not item._is_dir:
                if not item.selected:
                    item.toggle_selected()
                    self.selected_files.add(item.file_path)
        self._update_selection_info()
    
    def action_clear_all(self):
        """Clear all selections."""
        file_list = self.query_one("#file-list", ListView)
        for item in file_list.children:
            if isinstance(item, FileItem) and item.selected:
                item.toggle_selected()
        self.selected_files.clear()
        self._update_selection_info()
    
    def action_toggle_selection(self):
        """Toggle current selection."""
        file_list = self.query_one("#file-list", ListView)
        if file_list.highlighted_child and isinstance(file_list.highlighted_child, FileItem):
            item = file_list.highlighted_child
            if not item._is_dir:
                item.toggle_selected()
                if item.selected:
                    self.selected_files.add(item.file_path)
                else:
                    self.selected_files.discard(item.file_path)
                self._update_selection_info()
    
    def action_continue_or_open(self):
        """Continue to options or open directory."""
        file_list = self.query_one("#file-list", ListView)
        if file_list.highlighted_child and isinstance(file_list.highlighted_child, FileItem):
            item = file_list.highlighted_child
            if item._is_dir:
                self.current_path = item.file_path
                self.query_one("#path-bar", PathBar).update_path(self.current_path)
                self._refresh_file_list()
            else:
                self._continue_to_options()
        elif self.selected_files:
            self._continue_to_options()
    
    def _continue_to_options(self):
        """Continue to options screen."""
        if self.selected_files:
            self.app.selected_files = list(self.selected_files)
            self.app.push_screen("options")
    
    def action_quit(self):
        self.app.exit()
    
    def action_help(self):
        self.app.push_screen("help")
    
    def action_back(self):
        self.app.pop_screen()
