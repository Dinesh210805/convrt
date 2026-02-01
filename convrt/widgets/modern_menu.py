"""
Modern menu widget with glassmorphism styling and smooth interactions.
"""

from typing import List, Optional
from dataclasses import dataclass

from textual.widgets import Static, ListView, ListItem, Label
from textual.containers import Vertical, Horizontal, Container
from textual.message import Message
from textual.reactive import reactive
from textual import on
from rich.text import Text
from rich.console import RenderableType


@dataclass
class MenuItem:
    """Represents a menu item."""
    id: str
    name: str
    description: str = ""
    icon: str = ""
    disabled: bool = False
    data: Optional[dict] = None
    shortcut: str = ""


class ModernCard(Static):
    """
    A modern card component with glassmorphism-style design.
    Features smooth hover effects and accent borders.
    """
    
    DEFAULT_CSS = """
    ModernCard {
        width: 100%;
        height: auto;
        padding: 1 2;
        margin: 0 0 1 0;
        background: #1e1e3f;
        border: tall #3b3b6d;
        border-title-color: #8b5cf6;
        transition: background 200ms;
    }
    
    ModernCard:hover {
        background: #2a2a5a;
        border: tall #6366f1;
    }
    
    ModernCard:focus {
        background: #2a2a5a;
        border: tall #8b5cf6;
    }
    
    ModernCard .card-icon {
        width: 4;
        height: 3;
        content-align: center middle;
        text-style: bold;
    }
    
    ModernCard .card-content {
        width: 1fr;
        height: auto;
        padding-left: 1;
    }
    
    ModernCard .card-title {
        text-style: bold;
        color: #f8fafc;
    }
    
    ModernCard .card-desc {
        color: #94a3b8;
        text-style: italic;
    }
    
    ModernCard .card-shortcut {
        width: auto;
        color: #64748b;
        text-style: dim;
    }
    """
    
    def __init__(
        self,
        title: str,
        description: str = "",
        icon: str = "",
        shortcut: str = "",
        **kwargs
    ):
        super().__init__(**kwargs)
        self.card_title = title
        self.card_description = description
        self.card_icon = icon
        self.card_shortcut = shortcut
    
    def compose(self):
        """Compose the card layout."""
        with Horizontal():
            if self.card_icon:
                yield Static(self.card_icon, classes="card-icon")
            with Vertical(classes="card-content"):
                yield Label(self.card_title, classes="card-title")
                if self.card_description:
                    yield Label(self.card_description, classes="card-desc")
            if self.card_shortcut:
                yield Static(self.card_shortcut, classes="card-shortcut")


class ModernMenuItem(ListItem):
    """
    A sleek, modern menu item with visual polish.
    """
    
    DEFAULT_CSS = """
    ModernMenuItem {
        width: 100%;
        height: auto;
        padding: 1 2;
        background: transparent;
        border-left: thick transparent;
        transition: background 150ms, border 150ms;
    }
    
    ModernMenuItem:hover {
        background: #1e1e4f 60%;
        border-left: thick #6366f1;
    }
    
    ModernMenuItem.-highlight {
        background: #2a2a5a;
        border-left: thick #8b5cf6;
    }
    
    ModernMenuItem.--disabled {
        opacity: 0.5;
    }
    
    ModernMenuItem .item-row {
        width: 100%;
        height: auto;
    }
    
    ModernMenuItem .item-icon {
        width: 5;
        text-style: bold;
        padding-right: 1;
    }
    
    ModernMenuItem .item-main {
        width: 1fr;
    }
    
    ModernMenuItem .item-name {
        text-style: bold;
        color: #f8fafc;
    }
    
    ModernMenuItem .item-desc {
        color: #64748b;
        padding-top: 0;
    }
    
    ModernMenuItem .item-arrow {
        width: 3;
        color: #6366f1;
        content-align: center middle;
    }
    """
    
    def __init__(self, menu_item: MenuItem):
        super().__init__()
        self.menu_item = menu_item
        if menu_item.disabled:
            self.add_class("--disabled")
    
    def compose(self):
        """Compose the menu item."""
        item = self.menu_item
        
        with Horizontal(classes="item-row"):
            # Icon with glow effect
            if item.icon:
                yield Static(f" {item.icon} ", classes="item-icon")
            
            # Main content
            with Vertical(classes="item-main"):
                yield Label(item.name, classes="item-name")
                if item.description:
                    yield Label(item.description, classes="item-desc")
            
            # Arrow indicator
            yield Static("→", classes="item-arrow")


class ModernMenuList(Container):
    """
    Modern menu list with smooth animations and glassmorphism design.
    """
    
    BINDINGS = [
        ("enter", "select", "Select"),
        ("escape", "back", "Back"),
    ]
    
    DEFAULT_CSS = """
    ModernMenuList {
        width: 100%;
        height: auto;
        max-height: 100%;
        padding: 0;
    }
    
    ModernMenuList .menu-header {
        width: 100%;
        height: auto;
        padding: 1 2;
        background: #16213e;
        border-bottom: solid #3b3b6d;
    }
    
    ModernMenuList .menu-title {
        text-style: bold;
        color: #8b5cf6;
    }
    
    ModernMenuList .menu-subtitle {
        color: #64748b;
    }
    
    ModernMenuList ListView {
        width: 100%;
        height: auto;
        max-height: 20;
        background: #0f0f23 50%;
        border: round #3b3b6d;
        padding: 1 0;
        scrollbar-background: #1a1a2e;
        scrollbar-color: #3b3b6d;
        scrollbar-color-hover: #6366f1;
        scrollbar-color-active: #8b5cf6;
    }
    
    ModernMenuList ListView:focus {
        border: round #6366f1;
    }
    
    ModernMenuList ListView > ListItem {
        background: transparent;
    }
    
    ModernMenuList ListView > ListItem:hover {
        background: #1e1e4f 40%;
    }
    
    ModernMenuList ListView > ListItem.-highlight {
        background: #2a2a5a 80%;
    }
    """
    
    class ItemSelected(Message):
        """Message sent when an item is selected."""
        def __init__(self, item: MenuItem):
            self.item = item
            super().__init__()
    
    class BackRequested(Message):
        """Message sent when back is requested."""
        pass
    
    def __init__(
        self,
        items: Optional[List[MenuItem]] = None,
        title: str = "",
        subtitle: str = "",
        **kwargs
    ):
        super().__init__(**kwargs)
        self.menu_items = items or []
        self.menu_title = title
        self.menu_subtitle = subtitle
        self._list_view: Optional[ListView] = None
    
    def compose(self):
        """Compose the modern menu."""
        # Header section
        if self.menu_title or self.menu_subtitle:
            with Vertical(classes="menu-header"):
                if self.menu_title:
                    yield Label(self.menu_title, classes="menu-title")
                if self.menu_subtitle:
                    yield Label(self.menu_subtitle, classes="menu-subtitle")
        
        # Menu items
        yield ListView(
            *[ModernMenuItem(item) for item in self.menu_items],
            id="menu-list-view"
        )
    
    def on_mount(self):
        """Initialize the menu."""
        self._list_view = self.query_one("#menu-list-view", ListView)
    
    def load_items(self, items: List[MenuItem]):
        """Load new menu items."""
        self.menu_items = items
        if self._list_view:
            self._list_view.clear()
            for item in items:
                self._list_view.append(ModernMenuItem(item))
    
    @on(ListView.Selected)
    def handle_selection(self, event: ListView.Selected):
        """Handle item selection."""
        if isinstance(event.item, ModernMenuItem):
            menu_item = event.item.menu_item
            if not menu_item.disabled:
                self.post_message(self.ItemSelected(menu_item))
    
    def action_select(self):
        """Select the highlighted item."""
        if self._list_view and self._list_view.highlighted_child:
            item = self._list_view.highlighted_child
            if isinstance(item, ModernMenuItem) and not item.menu_item.disabled:
                self.post_message(self.ItemSelected(item.menu_item))
    
    def action_back(self):
        """Request to go back."""
        self.post_message(self.BackRequested())


class GlowText(Static):
    """
    Text with a subtle glow effect using color gradients.
    """
    
    DEFAULT_CSS = """
    GlowText {
        text-style: bold;
    }
    """
    
    def __init__(self, text: str, color: str = "#8b5cf6", **kwargs):
        super().__init__(**kwargs)
        self._text = text
        self._color = color
    
    def on_mount(self):
        """Render the glow text."""
        styled_text = Text(self._text, style=f"bold {self._color}")
        self.update(styled_text)


class AnimatedLogo(Static):
    """
    Animated logo with gradient colors.
    """
    
    DEFAULT_CSS = """
    AnimatedLogo {
        width: 100%;
        height: auto;
        content-align: center middle;
        padding: 1 0;
    }
    """
    
    # Gradient colors for the logo
    GRADIENT = ["#6366f1", "#8b5cf6", "#a855f7", "#d946ef", "#ec4899"]
    
    def on_mount(self):
        """Render the animated logo."""
        self._render_logo()
    
    def _render_logo(self):
        """Create the gradient logo."""
        logo_lines = [
            "   ██████╗ ██████╗ ███╗   ██╗██╗   ██╗██████╗ ████████╗",
            "  ██╔════╝██╔═══██╗████╗  ██║██║   ██║██╔══██╗╚══██╔══╝",
            "  ██║     ██║   ██║██╔██╗ ██║██║   ██║██████╔╝   ██║   ",
            "  ██║     ██║   ██║██║╚██╗██║╚██╗ ██╔╝██╔══██╗   ██║   ",
            "  ╚██████╗╚██████╔╝██║ ╚████║ ╚████╔╝ ██║  ██║   ██║   ",
            "   ╚═════╝ ╚═════╝ ╚═╝  ╚═══╝  ╚═══╝  ╚═╝  ╚═╝   ╚═╝   ",
        ]
        
        text = Text()
        for i, line in enumerate(logo_lines):
            color = self.GRADIENT[i % len(self.GRADIENT)]
            text.append(line + "\n", style=f"bold {color}")
        
        self.update(text)


class ModernHeader(Static):
    """
    Modern header with subtle gradient effect.
    """
    
    DEFAULT_CSS = """
    ModernHeader {
        width: 100%;
        height: 3;
        background: #16213e;
        border-bottom: solid #3b3b6d;
        padding: 0 2;
        content-align: center middle;
    }
    
    ModernHeader .header-text {
        text-style: bold;
        color: #f8fafc;
    }
    """
    
    def __init__(self, title: str, **kwargs):
        super().__init__(**kwargs)
        self.header_title = title
    
    def compose(self):
        """Compose the header."""
        yield Label(self.header_title, classes="header-text")


class Breadcrumb(Static):
    """
    Breadcrumb navigation indicator.
    """
    
    DEFAULT_CSS = """
    Breadcrumb {
        width: 100%;
        height: 1;
        padding: 0 2;
        color: #64748b;
    }
    """
    
    def __init__(self, items: List[str], **kwargs):
        super().__init__(**kwargs)
        self.items = items
    
    def on_mount(self):
        """Render the breadcrumb."""
        text = Text()
        for i, item in enumerate(self.items):
            if i > 0:
                text.append(" › ", style="#3b3b6d")
            
            if i == len(self.items) - 1:
                # Current item
                text.append(item, style="bold #8b5cf6")
            else:
                text.append(item, style="#64748b")
        
        self.update(text)
