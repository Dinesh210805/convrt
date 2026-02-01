"""
Word document conversion operations.
"""

from pathlib import Path
from typing import List, Optional
import time

from convrt.converters.base import BaseConverter, ConversionResult, ConversionOptions


class WordConverter(BaseConverter):
    """Converter for Word document operations."""
    
    name = "Word Converter"
    source_types = ["word"]
    target_types = ["pdf", "txt", "html"]
    
    def __init__(self):
        super().__init__()
        self._docx_available = False
        self._docx2pdf_available = False
        self._check_dependencies()
    
    def _check_dependencies(self):
        """Check for available Word libraries."""
        self.missing_dependencies = []
        
        try:
            import docx
            self._docx_available = True
        except ImportError:
            self._docx_available = False
            self.missing_dependencies.append("python-docx")
        
        try:
            import docx2pdf
            self._docx2pdf_available = True
        except ImportError:
            self._docx2pdf_available = False
            self.missing_dependencies.append("docx2pdf")
        
        self.dependencies_available = self._docx_available
    
    def _get_valid_extensions(self) -> List[str]:
        return [".docx", ".doc"]
    
    def _get_output_extension(self) -> str:
        return ".pdf"
    
    def convert(
        self,
        input_file: Path,
        output_file: Path,
        options: Optional[ConversionOptions] = None,
    ) -> ConversionResult:
        """Convert Word document to PDF."""
        if options is None:
            options = ConversionOptions()
        
        # Validate input
        valid, error = self.validate_input(input_file)
        if not valid:
            return ConversionResult(
                success=False,
                input_file=input_file,
                error=error,
            )
        
        # Ensure output directory exists
        output_file.parent.mkdir(parents=True, exist_ok=True)
        
        return self._timed_convert(
            lambda: self._word_to_pdf(input_file, output_file, options),
            input_file,
            output_file,
        )
    
    def _word_to_pdf(
        self,
        input_file: Path,
        output_file: Path,
        options: ConversionOptions,
    ):
        """Convert Word to PDF using docx2pdf."""
        if not self._docx2pdf_available:
            raise ImportError(
                "docx2pdf library is required for Word to PDF conversion. "
                "Note: This also requires LibreOffice or Microsoft Word."
            )
        
        from docx2pdf import convert
        
        convert(str(input_file), str(output_file))
    
    def word_to_text(
        self,
        input_file: Path,
        output_file: Path,
        options: Optional[ConversionOptions] = None,
    ) -> ConversionResult:
        """Extract text from Word document."""
        if not self._docx_available:
            return ConversionResult(
                success=False,
                input_file=input_file,
                error="python-docx library required for text extraction",
            )
        
        start_time = time.time()
        
        try:
            from docx import Document
            
            doc = Document(str(input_file))
            text_parts = []
            
            for para in doc.paragraphs:
                text_parts.append(para.text)
            
            # Also extract text from tables
            for table in doc.tables:
                for row in table.rows:
                    row_text = []
                    for cell in row.cells:
                        row_text.append(cell.text)
                    text_parts.append("\t".join(row_text))
            
            text = "\n".join(text_parts)
            
            output_file.parent.mkdir(parents=True, exist_ok=True)
            output_file.write_text(text, encoding="utf-8")
            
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
    
    def word_to_html(
        self,
        input_file: Path,
        output_file: Path,
        options: Optional[ConversionOptions] = None,
    ) -> ConversionResult:
        """Convert Word document to HTML."""
        if not self._docx_available:
            return ConversionResult(
                success=False,
                input_file=input_file,
                error="python-docx library required for HTML conversion",
            )
        
        start_time = time.time()
        
        try:
            from docx import Document
            
            doc = Document(str(input_file))
            
            html_parts = [
                "<!DOCTYPE html>",
                "<html>",
                "<head>",
                f"<title>{input_file.stem}</title>",
                "<meta charset='utf-8'>",
                "<style>",
                "body { font-family: Arial, sans-serif; max-width: 800px; margin: 0 auto; padding: 20px; }",
                "table { border-collapse: collapse; width: 100%; margin: 10px 0; }",
                "td, th { border: 1px solid #ddd; padding: 8px; }",
                "h1, h2, h3 { color: #333; }",
                "</style>",
                "</head>",
                "<body>",
            ]
            
            for para in doc.paragraphs:
                if para.style.name.startswith("Heading"):
                    level = para.style.name[-1] if para.style.name[-1].isdigit() else "1"
                    html_parts.append(f"<h{level}>{para.text}</h{level}>")
                else:
                    if para.text.strip():
                        html_parts.append(f"<p>{para.text}</p>")
            
            # Convert tables
            for table in doc.tables:
                html_parts.append("<table>")
                for row in table.rows:
                    html_parts.append("<tr>")
                    for cell in row.cells:
                        html_parts.append(f"<td>{cell.text}</td>")
                    html_parts.append("</tr>")
                html_parts.append("</table>")
            
            html_parts.extend(["</body>", "</html>"])
            html = "\n".join(html_parts)
            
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
    
    def merge_documents(
        self,
        input_files: List[Path],
        output_file: Path,
        options: Optional[ConversionOptions] = None,
    ) -> ConversionResult:
        """Merge multiple Word documents into one."""
        if not self._docx_available:
            return ConversionResult(
                success=False,
                input_file=input_files[0] if input_files else Path(),
                error="python-docx library required for merging documents",
            )
        
        start_time = time.time()
        
        try:
            from docx import Document
            from docx.oxml.ns import qn
            from docx.oxml import OxmlElement
            
            # Create new document from first file
            merged = Document(str(input_files[0]))
            
            # Append remaining documents
            for doc_file in input_files[1:]:
                # Add page break before each new document
                merged.add_page_break()
                
                doc = Document(str(doc_file))
                
                for element in doc.element.body:
                    merged.element.body.append(element)
            
            output_file.parent.mkdir(parents=True, exist_ok=True)
            merged.save(str(output_file))
            
            return ConversionResult(
                success=True,
                input_file=input_files[0],
                output_file=output_file,
                duration=time.time() - start_time,
                details={"merged_count": len(input_files)},
            )
        except Exception as e:
            return ConversionResult(
                success=False,
                input_file=input_files[0] if input_files else Path(),
                error=str(e),
                duration=time.time() - start_time,
            )
    
    def extract_images(
        self,
        input_file: Path,
        output_dir: Path,
        options: Optional[ConversionOptions] = None,
    ) -> List[ConversionResult]:
        """Extract images from Word document."""
        if not self._docx_available:
            return [ConversionResult(
                success=False,
                input_file=input_file,
                error="python-docx library required for image extraction",
            )]
        
        results = []
        
        try:
            from docx import Document
            import zipfile
            
            output_dir.mkdir(parents=True, exist_ok=True)
            
            # Word files are zip archives
            with zipfile.ZipFile(input_file, 'r') as zip_ref:
                for file_info in zip_ref.filelist:
                    if file_info.filename.startswith('word/media/'):
                        start_time = time.time()
                        
                        # Extract image
                        image_name = Path(file_info.filename).name
                        output_path = output_dir / image_name
                        
                        with zip_ref.open(file_info) as source:
                            output_path.write_bytes(source.read())
                        
                        results.append(ConversionResult(
                            success=True,
                            input_file=input_file,
                            output_file=output_path,
                            duration=time.time() - start_time,
                        ))
            
            if not results:
                results.append(ConversionResult(
                    success=True,
                    input_file=input_file,
                    details={"message": "No images found in document"},
                ))
        except Exception as e:
            results.append(ConversionResult(
                success=False,
                input_file=input_file,
                error=str(e),
            ))
        
        return results
