"""
Image conversion operations.
"""

from pathlib import Path
from typing import List, Optional, Tuple
import time

from convrt.converters.base import BaseConverter, ConversionResult, ConversionOptions


class ImageConverter(BaseConverter):
    """Converter for image operations."""
    
    name = "Image Converter"
    source_types = ["image"]
    target_types = ["pdf", "png", "jpg", "webp", "gif", "bmp"]
    
    def __init__(self):
        super().__init__()
        self._pillow_available = False
        self._img2pdf_available = False
        self._check_dependencies()
    
    def _check_dependencies(self):
        """Check for available image libraries."""
        self.missing_dependencies = []
        
        try:
            from PIL import Image
            self._pillow_available = True
        except ImportError:
            self._pillow_available = False
            self.missing_dependencies.append("Pillow")
        
        try:
            import img2pdf
            self._img2pdf_available = True
        except ImportError:
            self._img2pdf_available = False
            self.missing_dependencies.append("img2pdf")
        
        self.dependencies_available = self._pillow_available
    
    def _get_valid_extensions(self) -> List[str]:
        return [".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp", ".tiff"]
    
    def _get_output_extension(self) -> str:
        return ".png"
    
    def convert(
        self,
        input_file: Path,
        output_file: Path,
        options: Optional[ConversionOptions] = None,
    ) -> ConversionResult:
        """Convert image to another format."""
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
            lambda: self._convert_image(input_file, output_file, options),
            input_file,
            output_file,
        )
    
    def _convert_image(
        self,
        input_file: Path,
        output_file: Path,
        options: ConversionOptions,
    ):
        """Convert image using Pillow."""
        if not self._pillow_available:
            raise ImportError("Pillow library is required for image conversion")
        
        from PIL import Image
        
        with Image.open(input_file) as img:
            # Convert to RGB if saving as JPEG
            if output_file.suffix.lower() in [".jpg", ".jpeg"]:
                if img.mode in ("RGBA", "P"):
                    img = img.convert("RGB")
            
            # Save with quality setting
            save_kwargs = {}
            if output_file.suffix.lower() in [".jpg", ".jpeg", ".webp"]:
                save_kwargs["quality"] = options.quality
            
            img.save(output_file, **save_kwargs)
    
    def images_to_pdf(
        self,
        input_files: List[Path],
        output_file: Path,
        options: Optional[ConversionOptions] = None,
    ) -> ConversionResult:
        """Convert multiple images to a single PDF."""
        if options is None:
            options = ConversionOptions()
        
        start_time = time.time()
        
        try:
            if self._img2pdf_available:
                self._images_to_pdf_img2pdf(input_files, output_file, options)
            elif self._pillow_available:
                self._images_to_pdf_pillow(input_files, output_file, options)
            else:
                raise ImportError("img2pdf or Pillow required for image to PDF conversion")
            
            return ConversionResult(
                success=True,
                input_file=input_files[0],
                output_file=output_file,
                duration=time.time() - start_time,
                details={"image_count": len(input_files)},
            )
        except Exception as e:
            return ConversionResult(
                success=False,
                input_file=input_files[0] if input_files else Path(),
                error=str(e),
                duration=time.time() - start_time,
            )
    
    def _images_to_pdf_img2pdf(
        self,
        input_files: List[Path],
        output_file: Path,
        options: ConversionOptions,
    ):
        """Convert images to PDF using img2pdf (lossless)."""
        import img2pdf
        
        output_file.parent.mkdir(parents=True, exist_ok=True)
        
        # Filter to supported formats
        supported_files = []
        for f in input_files:
            if f.suffix.lower() in [".jpg", ".jpeg", ".png"]:
                supported_files.append(str(f))
            else:
                # Convert unsupported formats first
                if self._pillow_available:
                    from PIL import Image
                    with Image.open(f) as img:
                        temp_path = f.parent / f"{f.stem}_temp.jpg"
                        if img.mode in ("RGBA", "P"):
                            img = img.convert("RGB")
                        img.save(temp_path, "JPEG", quality=95)
                        supported_files.append(str(temp_path))
        
        # Determine page size
        layout_fun = None
        if options.page_size == "A4":
            layout_fun = img2pdf.get_layout_fun((img2pdf.mm_to_pt(210), img2pdf.mm_to_pt(297)))
        elif options.page_size == "Letter":
            layout_fun = img2pdf.get_layout_fun((img2pdf.in_to_pt(8.5), img2pdf.in_to_pt(11)))
        
        with open(output_file, "wb") as f:
            if layout_fun:
                f.write(img2pdf.convert(supported_files, layout_fun=layout_fun))
            else:
                f.write(img2pdf.convert(supported_files))
    
    def _images_to_pdf_pillow(
        self,
        input_files: List[Path],
        output_file: Path,
        options: ConversionOptions,
    ):
        """Convert images to PDF using Pillow."""
        from PIL import Image
        
        output_file.parent.mkdir(parents=True, exist_ok=True)
        
        images = []
        first_image = None
        
        for i, file_path in enumerate(input_files):
            img = Image.open(file_path)
            
            # Convert to RGB if necessary
            if img.mode in ("RGBA", "P"):
                img = img.convert("RGB")
            
            if i == 0:
                first_image = img
            else:
                images.append(img)
        
        if first_image:
            first_image.save(
                output_file,
                "PDF",
                save_all=True,
                append_images=images,
                resolution=options.dpi,
            )
    
    def resize_image(
        self,
        input_file: Path,
        output_file: Path,
        size: Optional[Tuple[int, int]] = None,
        scale: Optional[float] = None,
        options: Optional[ConversionOptions] = None,
    ) -> ConversionResult:
        """Resize an image."""
        if not self._pillow_available:
            return ConversionResult(
                success=False,
                input_file=input_file,
                error="Pillow library required for image resizing",
            )
        
        start_time = time.time()
        
        try:
            from PIL import Image
            
            with Image.open(input_file) as img:
                original_size = img.size
                
                if size:
                    new_size = size
                elif scale:
                    new_size = (int(img.width * scale), int(img.height * scale))
                else:
                    # Default: 50% scale
                    new_size = (img.width // 2, img.height // 2)
                
                resized = img.resize(new_size, Image.Resampling.LANCZOS)
                
                output_file.parent.mkdir(parents=True, exist_ok=True)
                
                save_kwargs = {}
                if output_file.suffix.lower() in [".jpg", ".jpeg", ".webp"]:
                    if options:
                        save_kwargs["quality"] = options.quality
                    else:
                        save_kwargs["quality"] = 90
                
                resized.save(output_file, **save_kwargs)
            
            return ConversionResult(
                success=True,
                input_file=input_file,
                output_file=output_file,
                duration=time.time() - start_time,
                details={
                    "original_size": f"{original_size[0]}x{original_size[1]}",
                    "new_size": f"{new_size[0]}x{new_size[1]}",
                },
            )
        except Exception as e:
            return ConversionResult(
                success=False,
                input_file=input_file,
                error=str(e),
                duration=time.time() - start_time,
            )
    
    def compress_image(
        self,
        input_file: Path,
        output_file: Path,
        quality: int = 80,
        options: Optional[ConversionOptions] = None,
    ) -> ConversionResult:
        """Compress an image to reduce file size."""
        if not self._pillow_available:
            return ConversionResult(
                success=False,
                input_file=input_file,
                error="Pillow library required for image compression",
            )
        
        start_time = time.time()
        
        try:
            from PIL import Image
            
            original_size = input_file.stat().st_size
            
            with Image.open(input_file) as img:
                # Convert to RGB if saving as JPEG
                if output_file.suffix.lower() in [".jpg", ".jpeg"]:
                    if img.mode in ("RGBA", "P"):
                        img = img.convert("RGB")
                
                output_file.parent.mkdir(parents=True, exist_ok=True)
                
                # Optimize and compress
                img.save(
                    output_file,
                    optimize=True,
                    quality=quality,
                )
            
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
    
    def to_grayscale(
        self,
        input_file: Path,
        output_file: Path,
        options: Optional[ConversionOptions] = None,
    ) -> ConversionResult:
        """Convert image to grayscale."""
        if not self._pillow_available:
            return ConversionResult(
                success=False,
                input_file=input_file,
                error="Pillow library required for grayscale conversion",
            )
        
        start_time = time.time()
        
        try:
            from PIL import Image
            
            with Image.open(input_file) as img:
                grayscale = img.convert("L")
                
                output_file.parent.mkdir(parents=True, exist_ok=True)
                
                save_kwargs = {}
                if output_file.suffix.lower() in [".jpg", ".jpeg", ".webp"]:
                    if options:
                        save_kwargs["quality"] = options.quality
                    else:
                        save_kwargs["quality"] = 90
                
                grayscale.save(output_file, **save_kwargs)
            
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
    
    def get_image_info(self, file_path: Path) -> dict:
        """Get information about an image."""
        if not self._pillow_available:
            return {"error": "Pillow required"}
        
        try:
            from PIL import Image
            
            with Image.open(file_path) as img:
                return {
                    "format": img.format,
                    "mode": img.mode,
                    "width": img.width,
                    "height": img.height,
                    "size": file_path.stat().st_size,
                }
        except Exception as e:
            return {"error": str(e)}
