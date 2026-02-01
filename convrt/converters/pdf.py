"""
PDF conversion operations.
"""

from pathlib import Path
from typing import List, Optional
import time

from convrt.converters.base import BaseConverter, ConversionResult, ConversionOptions


class PDFConverter(BaseConverter):
    """Converter for PDF operations."""
    
    name = "PDF Converter"
    source_types = ["pdf"]
    target_types = ["docx", "png", "jpg", "txt"]
    
    def __init__(self):
        super().__init__()
        self._pdf2docx_available = False
        self._pypdf_available = False
        self._fitz_available = False
        self._check_dependencies()
    
    def _check_dependencies(self):
        """Check for available PDF libraries."""
        self.missing_dependencies = []
        
        try:
            import pdf2docx
            self._pdf2docx_available = True
        except ImportError:
            self._pdf2docx_available = False
            self.missing_dependencies.append("pdf2docx")
        
        try:
            import pypdf
            self._pypdf_available = True
        except ImportError:
            self._pypdf_available = False
            self.missing_dependencies.append("pypdf")
        
        try:
            import fitz  # PyMuPDF
            self._fitz_available = True
        except ImportError:
            self._fitz_available = False
            # Not critical, we can use other methods
        
        self.dependencies_available = self._pdf2docx_available or self._pypdf_available
    
    def _get_valid_extensions(self) -> List[str]:
        return [".pdf"]
    
    def _get_output_extension(self) -> str:
        return ".docx"
    
    def convert(
        self,
        input_file: Path,
        output_file: Path,
        options: Optional[ConversionOptions] = None,
    ) -> ConversionResult:
        """Convert PDF to Word document."""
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
            lambda: self._pdf_to_word(input_file, output_file, options),
            input_file,
            output_file,
        )
    
    def _pdf_to_word(
        self,
        input_file: Path,
        output_file: Path,
        options: ConversionOptions,
    ):
        """Convert PDF to Word using pdf2docx."""
        if not self._pdf2docx_available:
            raise ImportError("pdf2docx library is required for PDF to Word conversion")
        
        from pdf2docx import Converter
        
        cv = Converter(str(input_file))
        cv.convert(str(output_file))
        cv.close()
    
    def pdf_to_images(
        self,
        input_file: Path,
        output_dir: Path,
        options: Optional[ConversionOptions] = None,
        image_format: str = "png",
    ) -> List[ConversionResult]:
        """Convert PDF pages to images."""
        if options is None:
            options = ConversionOptions()
        
        results = []
        start_time = time.time()
        
        try:
            if self._fitz_available:
                results = self._pdf_to_images_fitz(input_file, output_dir, options, image_format)
            else:
                # Fallback using pdf2image if available
                results = self._pdf_to_images_fallback(input_file, output_dir, options, image_format)
        except Exception as e:
            results.append(ConversionResult(
                success=False,
                input_file=input_file,
                error=str(e),
                duration=time.time() - start_time,
            ))
        
        return results
    
    def _pdf_to_images_fitz(
        self,
        input_file: Path,
        output_dir: Path,
        options: ConversionOptions,
        image_format: str,
    ) -> List[ConversionResult]:
        """Convert PDF to images using PyMuPDF."""
        import fitz
        
        results = []
        output_dir.mkdir(parents=True, exist_ok=True)
        
        doc = fitz.open(str(input_file))
        
        for page_num in range(len(doc)):
            start_time = time.time()
            
            page = doc[page_num]
            
            # Set resolution
            zoom = options.dpi / 72
            matrix = fitz.Matrix(zoom, zoom)
            
            pix = page.get_pixmap(matrix=matrix)
            
            output_file = output_dir / f"{input_file.stem}_page{page_num + 1}.{image_format}"
            pix.save(str(output_file))
            
            results.append(ConversionResult(
                success=True,
                input_file=input_file,
                output_file=output_file,
                duration=time.time() - start_time,
                details={"page": page_num + 1},
            ))
        
        doc.close()
        return results
    
    def _pdf_to_images_fallback(
        self,
        input_file: Path,
        output_dir: Path,
        options: ConversionOptions,
        image_format: str,
    ) -> List[ConversionResult]:
        """Fallback method for PDF to images."""
        raise NotImplementedError(
            "PDF to images requires PyMuPDF (fitz). "
            "Install with: pip install pymupdf"
        )
    
    def pdf_to_text(
        self,
        input_file: Path,
        output_file: Path,
        options: Optional[ConversionOptions] = None,
    ) -> ConversionResult:
        """Extract text from PDF."""
        if options is None:
            options = ConversionOptions()
        
        start_time = time.time()
        
        try:
            if self._pypdf_available:
                text = self._extract_text_pypdf(input_file)
            elif self._fitz_available:
                text = self._extract_text_fitz(input_file)
            else:
                raise ImportError("pypdf or PyMuPDF required for text extraction")
            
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
    
    def _extract_text_pypdf(self, input_file: Path) -> str:
        """Extract text using pypdf."""
        from pypdf import PdfReader
        
        reader = PdfReader(str(input_file))
        text_parts = []
        
        for page in reader.pages:
            text_parts.append(page.extract_text() or "")
        
        return "\n\n".join(text_parts)
    
    def _extract_text_fitz(self, input_file: Path) -> str:
        """Extract text using PyMuPDF."""
        import fitz
        
        doc = fitz.open(str(input_file))
        text_parts = []
        
        for page in doc:
            text_parts.append(page.get_text())
        
        doc.close()
        return "\n\n".join(text_parts)
    
    def merge_pdfs(
        self,
        input_files: List[Path],
        output_file: Path,
        options: Optional[ConversionOptions] = None,
    ) -> ConversionResult:
        """Merge multiple PDFs into one."""
        if not self._pypdf_available:
            return ConversionResult(
                success=False,
                input_file=input_files[0] if input_files else Path(),
                error="pypdf library required for merging PDFs",
            )
        
        start_time = time.time()
        
        try:
            from pypdf import PdfWriter
            
            writer = PdfWriter()
            
            for pdf_file in input_files:
                writer.append(str(pdf_file))
            
            output_file.parent.mkdir(parents=True, exist_ok=True)
            
            with open(output_file, "wb") as f:
                writer.write(f)
            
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
    
    def split_pdf(
        self,
        input_file: Path,
        output_dir: Path,
        options: Optional[ConversionOptions] = None,
    ) -> List[ConversionResult]:
        """Split PDF into individual pages."""
        if not self._pypdf_available:
            return [ConversionResult(
                success=False,
                input_file=input_file,
                error="pypdf library required for splitting PDFs",
            )]
        
        results = []
        
        try:
            from pypdf import PdfReader, PdfWriter
            
            reader = PdfReader(str(input_file))
            output_dir.mkdir(parents=True, exist_ok=True)
            
            for i, page in enumerate(reader.pages):
                start_time = time.time()
                
                writer = PdfWriter()
                writer.add_page(page)
                
                output_file = output_dir / f"{input_file.stem}_page{i + 1}.pdf"
                
                with open(output_file, "wb") as f:
                    writer.write(f)
                
                results.append(ConversionResult(
                    success=True,
                    input_file=input_file,
                    output_file=output_file,
                    duration=time.time() - start_time,
                    details={"page": i + 1},
                ))
        except Exception as e:
            results.append(ConversionResult(
                success=False,
                input_file=input_file,
                error=str(e),
            ))
        
        return results
    
    def compress_pdf(
        self,
        input_file: Path,
        output_file: Path,
        options: Optional[ConversionOptions] = None,
    ) -> ConversionResult:
        """Compress PDF to reduce file size."""
        if not self._pypdf_available:
            return ConversionResult(
                success=False,
                input_file=input_file,
                error="pypdf library required for compressing PDFs",
            )
        
        start_time = time.time()
        
        try:
            from pypdf import PdfReader, PdfWriter
            
            reader = PdfReader(str(input_file))
            writer = PdfWriter()
            
            for page in reader.pages:
                page.compress_content_streams()
                writer.add_page(page)
            
            output_file.parent.mkdir(parents=True, exist_ok=True)
            
            with open(output_file, "wb") as f:
                writer.write(f)
            
            # Calculate compression ratio
            original_size = input_file.stat().st_size
            compressed_size = output_file.stat().st_size
            ratio = (1 - compressed_size / original_size) * 100
            
            return ConversionResult(
                success=True,
                input_file=input_file,
                output_file=output_file,
                duration=time.time() - start_time,
                details={
                    "original_size": original_size,
                    "compressed_size": compressed_size,
                    "compression_ratio": f"{ratio:.1f}%",
                },
            )
        except Exception as e:
            return ConversionResult(
                success=False,
                input_file=input_file,
                error=str(e),
                duration=time.time() - start_time,
            )
    
    def rotate_pdf(
        self,
        input_file: Path,
        output_file: Path,
        rotation: int = 90,
        pages: Optional[List[int]] = None,
        options: Optional[ConversionOptions] = None,
    ) -> ConversionResult:
        """Rotate PDF pages."""
        if not self._pypdf_available:
            return ConversionResult(
                success=False,
                input_file=input_file,
                error="pypdf library required for rotating PDFs",
            )
        
        start_time = time.time()
        
        try:
            from pypdf import PdfReader, PdfWriter
            
            reader = PdfReader(str(input_file))
            writer = PdfWriter()
            
            for i, page in enumerate(reader.pages):
                if pages is None or (i + 1) in pages:
                    page.rotate(rotation)
                writer.add_page(page)
            
            output_file.parent.mkdir(parents=True, exist_ok=True)
            
            with open(output_file, "wb") as f:
                writer.write(f)
            
            return ConversionResult(
                success=True,
                input_file=input_file,
                output_file=output_file,
                duration=time.time() - start_time,
                details={"rotation": rotation, "pages": pages or "all"},
            )
        except Exception as e:
            return ConversionResult(
                success=False,
                input_file=input_file,
                error=str(e),
                duration=time.time() - start_time,
            )
