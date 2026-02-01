"""
Modern Textual application for convrt.
Sleek, animated, and visually stunning TUI.
"""

from pathlib import Path
from typing import List, Optional, Dict, Any

from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.theme import Theme

from convrt.config import APP_TITLE
from convrt.screens.modern_welcome import ModernWelcomeScreen
from convrt.screens.modern_operation_select import ModernOperationSelectScreen
from convrt.screens.modern_file_select import ModernFileSelectScreen
from convrt.screens.modern_options import ModernOptionsScreen
from convrt.screens.modern_progress import ModernProgressScreen
from convrt.screens.modern_completion import ModernCompletionScreen
from convrt.screens.modern_help import ModernHelpScreen


# Custom dark theme
CONVRT_THEME = Theme(
    name="convrt",
    primary="#8b5cf6",
    secondary="#6366f1",
    accent="#a855f7",
    foreground="#f8fafc",
    background="#0f0f23",
    surface="#1a1a2e",
    panel="#16213e",
    warning="#fbbf24",
    error="#f87171",
    success="#4ade80",
    dark=True,
)


class ConvrtApp(App):
    """
    convrt - Modern Document Converter
    
    A stunning terminal-based document converter with smooth
    animations and a sleek, modern interface.
    """
    
    TITLE = "convrt"
    
    CSS = """
    /* Global styles for the modern theme */
    
    Screen {
        background: #0f0f23;
    }
    
    /* Smooth scrollbars */
    * {
        scrollbar-background: #1a1a2e;
        scrollbar-color: #3b3b6d;
        scrollbar-color-hover: #6366f1;
        scrollbar-color-active: #8b5cf6;
        scrollbar-size-vertical: 1;
    }
    
    /* Focus styles */
    *:focus {
        border: round #8b5cf6;
    }
    
    /* Button base styles */
    Button {
        min-width: 12;
        height: 3;
        background: #2a2a4a;
        color: #f8fafc;
        border: solid #3b3b6d;
        text-style: bold;
        transition: background 200ms;
    }
    
    Button:hover {
        background: #3b3b6d;
        border: solid #6366f1;
    }
    
    Button:focus {
        border: solid #8b5cf6;
    }
    
    Button.-primary {
        background: #6366f1;
        border: none;
    }
    
    Button.-primary:hover {
        background: #8b5cf6;
    }
    
    /* Input styles */
    Input {
        background: #1a1a2e;
        border: tall #3b3b6d;
        color: #f8fafc;
        padding: 0 1;
    }
    
    Input:focus {
        border: tall #8b5cf6;
    }
    
    Input > .input--placeholder {
        color: #64748b;
    }
    
    /* Switch styles */
    Switch {
        background: #3b3b6d;
    }
    
    Switch.-on {
        background: #4ade80;
    }
    
    Switch > .switch--slider {
        background: #f8fafc;
    }
    
    /* ListView styles */
    ListView {
        background: transparent;
        border: round #3b3b6d;
    }
    
    ListView:focus {
        border: round #6366f1;
    }
    
    ListView > ListItem {
        background: transparent;
        padding: 0;
    }
    
    ListView > ListItem:hover {
        background: #1e1e4f 40%;
    }
    
    ListView > ListItem.-highlight {
        background: #2a2a5a 80%;
    }
    
    /* ProgressBar styles */
    ProgressBar {
        padding: 0;
    }
    
    ProgressBar > .bar--bar {
        color: #8b5cf6;
        background: #2a2a4a;
    }
    
    ProgressBar > .bar--complete {
        color: #4ade80;
    }
    
    /* Label styles */
    Label {
        padding: 0;
    }
    
    /* Footer styles */
    Footer {
        background: #16213e;
        color: #94a3b8;
    }
    
    Footer > .footer--key {
        background: #2a2a4a;
        color: #8b5cf6;
    }
    
    Footer > .footer--description {
        color: #94a3b8;
    }
    
    /* Modal background */
    ModalScreen {
        background: rgba(15, 15, 35, 0.9);
    }
    """
    
    BINDINGS = [
        Binding("q", "quit", "Quit", show=True),
        Binding("?", "help", "Help", show=True),
        Binding("escape", "back", "Back", show=False),
    ]
    
    SCREENS = {
        "welcome": ModernWelcomeScreen,
        "operation_select": ModernOperationSelectScreen,
        "file_select": ModernFileSelectScreen,
        "options": ModernOptionsScreen,
        "progress": ModernProgressScreen,
        "completion": ModernCompletionScreen,
    }
    
    def __init__(self):
        super().__init__()
        
        # Register custom theme
        self.register_theme(CONVRT_THEME)
        
        # Application state
        self.selected_format: Optional[str] = None
        self.selected_operation: Optional[str] = None
        self.selected_files: List[Path] = []
        self.conversion_options: Dict[str, Any] = {}
        self.conversion_results: List = []
        self.current_directory: Path = Path.cwd()
    
    def on_mount(self):
        """Called when the app is mounted."""
        # Apply custom theme
        self.theme = "convrt"
        
        # Push the welcome screen
        self.push_screen("welcome")
    
    def action_quit(self):
        """Quit the application."""
        self.exit()
    
    def action_back(self):
        """Go back to the previous screen."""
        if len(self.screen_stack) > 1:
            self.pop_screen()
    
    def action_help(self):
        """Show help screen."""
        self.push_screen(ModernHelpScreen())


def main():
    """Main entry point."""
    app = ConvrtApp()
    app.run()


if __name__ == "__main__":
    main()
