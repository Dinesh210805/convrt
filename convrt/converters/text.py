"""
Text and Markdown conversion operations.
"""

from pathlib import Path
from typing import List, Optional
import time

from convrt.converters.base import BaseConverter, ConversionResult, ConversionOptions


class TextConverter(BaseConverter):
    """Converter for text and markdown operations."""
    
    name = "Text/Markdown Converter"
    source_types = ["markdown", "text"]
    target_types = ["pdf", "html", "docx"]
    
    def __init__(self):
        super().__init__()
        self._markdown_available = False
        self._reportlab_available = False
        self._check_dependencies()
    
    def _check_dependencies(self):
        """Check for available text libraries."""
        self.missing_dependencies = []
        
        try:
            import markdown
            self._markdown_available = True
        except ImportError:
            self._markdown_available = False
            self.missing_dependencies.append("markdown")
        
        try:
            import reportlab
            self._reportlab_available = True
        except ImportError:
            self._reportlab_available = False
            self.missing_dependencies.append("reportlab")
        
        self.dependencies_available = self._markdown_available
    
    def _get_valid_extensions(self) -> List[str]:
        return [".md", ".markdown", ".txt"]
    
    def _get_output_extension(self) -> str:
        return ".html"
    
    def convert(
        self,
        input_file: Path,
        output_file: Path,
        options: Optional[ConversionOptions] = None,
    ) -> ConversionResult:
        """Convert Markdown to HTML."""
        return self.markdown_to_html(input_file, output_file, options)
    
    def markdown_to_html(
        self,
        input_file: Path,
        output_file: Path,
        options: Optional[ConversionOptions] = None,
        include_styling: bool = True,
    ) -> ConversionResult:
        """Convert Markdown file to HTML."""
        if not self._markdown_available:
            return ConversionResult(
                success=False,
                input_file=input_file,
                error="markdown library required for Markdown conversion",
            )
        
        start_time = time.time()
        
        try:
            import markdown
            
            # Read markdown content
            md_content = input_file.read_text(encoding="utf-8")
            
            # Convert to HTML
            html_body = markdown.markdown(
                md_content,
                extensions=['tables', 'fenced_code', 'codehilite', 'toc']
            )
            
            # Wrap in full HTML document
            if include_styling:
                html = self._wrap_html_with_style(html_body, input_file.stem)
            else:
                html = html_body
            
            output_file.parent.mkdir(parents=True, exist_ok=True)
            output_file.write_text(html, encoding="utf-8")
            
            return ConversionResult(
                success=True,
                input_file=input_file,
                output_file=output_file,
                duration=time.time() - start_time,
            )
        except Exception as e:
            return ConversionResult(
                success=False,
                input_file=input_file,
                error=str(e),
                duration=time.time() - start_time,
            )
    
    def _wrap_html_with_style(self, body: str, title: str) -> str:
        """Wrap HTML body with document structure and styling."""
        return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, sans-serif;
            line-height: 1.6;
            max-width: 800px;
            margin: 0 auto;
            padding: 20px;
            color: #333;
        }}
        h1, h2, h3, h4, h5, h6 {{
            margin-top: 1.5em;
            margin-bottom: 0.5em;
            color: #2c3e50;
        }}
        h1 {{ border-bottom: 2px solid #3498db; padding-bottom: 0.3em; }}
        h2 {{ border-bottom: 1px solid #bdc3c7; padding-bottom: 0.2em; }}
        code {{
            background: #f4f4f4;
            padding: 2px 6px;
            border-radius: 3px;
            font-family: 'Consolas', 'Monaco', monospace;
        }}
        pre {{
            background: #2c3e50;
            color: #ecf0f1;
            padding: 15px;
            border-radius: 5px;
            overflow-x: auto;
        }}
        pre code {{
            background: none;
            padding: 0;
            color: inherit;
        }}
        blockquote {{
            border-left: 4px solid #3498db;
            margin: 1em 0;
            padding: 0.5em 1em;
            background: #f9f9f9;
        }}
        table {{
            border-collapse: collapse;
            width: 100%;
            margin: 1em 0;
        }}
        th, td {{
            border: 1px solid #ddd;
            padding: 8px 12px;
            text-align: left;
        }}
        th {{
            background: #3498db;
            color: white;
        }}
        tr:nth-child(even) {{
            background: #f9f9f9;
        }}
        a {{
            color: #3498db;
            text-decoration: none;
        }}
        a:hover {{
            text-decoration: underline;
        }}
        img {{
            max-width: 100%;
            height: auto;
        }}
    </style>
</head>
<body>
{body}
</body>
</html>"""
    
    def markdown_to_pdf(
        self,
        input_file: Path,
        output_file: Path,
        options: Optional[ConversionOptions] = None,
    ) -> ConversionResult:
        """Convert Markdown file to PDF."""
        if not self._reportlab_available:
            return ConversionResult(
                success=False,
                input_file=input_file,
                error="reportlab library required for PDF generation",
            )
        
        start_time = time.time()
        
        try:
            from reportlab.lib.pagesizes import A4, letter
            from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
            from reportlab.lib.units import inch
            from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
            
            # Read markdown content
            md_content = input_file.read_text(encoding="utf-8")
            
            # Parse markdown to simple text (basic conversion)
            lines = md_content.split('\n')
            
            output_file.parent.mkdir(parents=True, exist_ok=True)
            
            # Create PDF
            page_size = A4 if options and options.page_size == "A4" else letter
            doc = SimpleDocTemplate(
                str(output_file),
                pagesize=page_size,
                rightMargin=inch,
                leftMargin=inch,
                topMargin=inch,
                bottomMargin=inch,
            )
            
            styles = getSampleStyleSheet()
            story = []
            
            for line in lines:
                if not line.strip():
                    story.append(Spacer(1, 12))
                    continue
                
                # Simple heading detection
                if line.startswith('# '):
                    story.append(Paragraph(line[2:], styles['Heading1']))
                elif line.startswith('## '):
                    story.append(Paragraph(line[3:], styles['Heading2']))
                elif line.startswith('### '):
                    story.append(Paragraph(line[4:], styles['Heading3']))
                else:
                    # Regular paragraph
                    story.append(Paragraph(line, styles['Normal']))
            
            doc.build(story)
            
            return ConversionResult(
                success=True,
                input_file=input_file,
                output_file=output_file,
                duration=time.time() - start_time,
            )
        except Exception as e:
            return ConversionResult(
                success=False,
                input_file=input_file,
                error=str(e),
                duration=time.time() - start_time,
            )
    
    def text_to_pdf(
        self,
        input_file: Path,
        output_file: Path,
        options: Optional[ConversionOptions] = None,
    ) -> ConversionResult:
        """Convert plain text file to PDF."""
        if not self._reportlab_available:
            return ConversionResult(
                success=False,
                input_file=input_file,
                error="reportlab library required for PDF generation",
            )
        
        start_time = time.time()
        
        try:
            from reportlab.lib.pagesizes import A4, letter
            from reportlab.lib.styles import getSampleStyleSheet
            from reportlab.lib.units import inch
            from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
            
            # Read text content
            text_content = input_file.read_text(encoding="utf-8")
            lines = text_content.split('\n')
            
            output_file.parent.mkdir(parents=True, exist_ok=True)
            
            # Create PDF
            page_size = A4 if options and options.page_size == "A4" else letter
            doc = SimpleDocTemplate(
                str(output_file),
                pagesize=page_size,
                rightMargin=inch,
                leftMargin=inch,
                topMargin=inch,
                bottomMargin=inch,
            )
            
            styles = getSampleStyleSheet()
            story = []
            
            for line in lines:
                if not line.strip():
                    story.append(Spacer(1, 12))
                else:
                    # Escape special characters
                    safe_line = line.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
                    story.append(Paragraph(safe_line, styles['Normal']))
            
            doc.build(story)
            
            return ConversionResult(
                success=True,
                input_file=input_file,
                output_file=output_file,
                duration=time.time() - start_time,
            )
        except Exception as e:
            return ConversionResult(
                success=False,
                input_file=input_file,
                error=str(e),
                duration=time.time() - start_time,
            )
