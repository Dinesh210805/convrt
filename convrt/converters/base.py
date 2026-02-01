"""
Base converter class for all conversion operations.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional
import time


@dataclass
class ConversionResult:
    """Result of a conversion operation."""
    success: bool
    input_file: Path
    output_file: Optional[Path] = None
    error: Optional[str] = None
    duration: float = 0.0
    details: Dict[str, Any] = field(default_factory=dict)


@dataclass
class ConversionOptions:
    """Options for conversion operations."""
    output_dir: Path = field(default_factory=lambda: Path.cwd() / "converted")
    overwrite: bool = False
    quality: int = 90  # For lossy formats
    dpi: int = 150  # For image conversions
    page_size: str = "A4"  # For PDF creation
    orientation: str = "auto"  # portrait, landscape, auto
    custom_options: Dict[str, Any] = field(default_factory=dict)


class BaseConverter(ABC):
    """
    Abstract base class for all converters.
    
    All converters must implement the convert() method and provide
    metadata about supported operations.
    """
    
    # Class attributes to be overridden
    name: str = "Base Converter"
    source_types: List[str] = []
    target_types: List[str] = []
    
    def __init__(self):
        self._check_dependencies()
    
    def _check_dependencies(self):
        """Check if required dependencies are available."""
        self.dependencies_available = True
        self.missing_dependencies = []
    
    @abstractmethod
    def convert(
        self,
        input_file: Path,
        output_file: Path,
        options: Optional[ConversionOptions] = None,
    ) -> ConversionResult:
        """
        Convert a single file.
        
        Args:
            input_file: Path to the input file
            output_file: Path to the output file
            options: Conversion options
            
        Returns:
            ConversionResult with success status and details
        """
        pass
    
    def convert_batch(
        self,
        input_files: List[Path],
        output_dir: Path,
        options: Optional[ConversionOptions] = None,
        progress_callback: Optional[callable] = None,
    ) -> List[ConversionResult]:
        """
        Convert multiple files.
        
        Args:
            input_files: List of input file paths
            output_dir: Directory for output files
            options: Conversion options
            progress_callback: Called with (current, total, result) after each file
            
        Returns:
            List of ConversionResult objects
        """
        if options is None:
            options = ConversionOptions(output_dir=output_dir)
        else:
            options.output_dir = output_dir
        
        results = []
        total = len(input_files)
        
        for i, input_file in enumerate(input_files):
            # Determine output filename
            output_file = self._get_output_path(input_file, options)
            
            # Convert
            result = self.convert(input_file, output_file, options)
            results.append(result)
            
            # Progress callback
            if progress_callback:
                progress_callback(i + 1, total, result)
        
        return results
    
    def _get_output_path(
        self,
        input_file: Path,
        options: ConversionOptions,
    ) -> Path:
        """
        Determine the output path for a converted file.
        
        Override in subclasses to customize output naming.
        """
        output_dir = options.output_dir
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # Default: same name with new extension
        output_name = input_file.stem + self._get_output_extension()
        output_path = output_dir / output_name
        
        # Handle existing files
        if not options.overwrite and output_path.exists():
            counter = 1
            while output_path.exists():
                output_name = f"{input_file.stem}({counter}){self._get_output_extension()}"
                output_path = output_dir / output_name
                counter += 1
        
        return output_path
    
    def _get_output_extension(self) -> str:
        """Get the default output file extension."""
        return ".out"
    
    def validate_input(self, file_path: Path) -> tuple[bool, str]:
        """
        Validate an input file.
        
        Args:
            file_path: Path to validate
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        if not file_path.exists():
            return False, f"File not found: {file_path}"
        
        if not file_path.is_file():
            return False, f"Not a file: {file_path}"
        
        # Check extension
        ext = file_path.suffix.lower()
        valid_extensions = self._get_valid_extensions()
        
        if valid_extensions and ext not in valid_extensions:
            return False, f"Invalid file type: {ext}"
        
        return True, ""
    
    def _get_valid_extensions(self) -> List[str]:
        """Get list of valid input extensions."""
        return []
    
    def get_options_schema(self) -> Dict[str, Any]:
        """
        Get the schema for conversion options.
        
        Override in subclasses to provide operation-specific options.
        
        Returns:
            Dict describing available options
        """
        return {
            "quality": {
                "type": "int",
                "min": 1,
                "max": 100,
                "default": 90,
                "description": "Output quality (for lossy formats)",
            },
            "overwrite": {
                "type": "bool",
                "default": False,
                "description": "Overwrite existing files",
            },
        }
    
    def estimate_time(self, file_size: int) -> float:
        """
        Estimate conversion time based on file size.
        
        Args:
            file_size: File size in bytes
            
        Returns:
            Estimated time in seconds
        """
        # Default: 1 second per MB
        return max(0.5, file_size / (1024 * 1024))
    
    def _timed_convert(
        self,
        convert_func: callable,
        input_file: Path,
        output_file: Path,
    ) -> ConversionResult:
        """
        Wrapper to time a conversion and handle errors.
        
        Args:
            convert_func: Function that performs the conversion
            input_file: Input file path
            output_file: Output file path
            
        Returns:
            ConversionResult
        """
        start_time = time.time()
        
        try:
            convert_func()
            duration = time.time() - start_time
            
            return ConversionResult(
                success=True,
                input_file=input_file,
                output_file=output_file,
                duration=duration,
            )
        except Exception as e:
            duration = time.time() - start_time
            
            return ConversionResult(
                success=False,
                input_file=input_file,
                output_file=output_file,
                error=str(e),
                duration=duration,
            )
