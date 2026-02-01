"""
Excel and CSV conversion operations.
"""

from pathlib import Path
from typing import List, Optional
import time

from convrt.converters.base import BaseConverter, ConversionResult, ConversionOptions


class ExcelConverter(BaseConverter):
    """Converter for Excel and CSV operations."""
    
    name = "Excel/CSV Converter"
    source_types = ["excel"]
    target_types = ["csv", "xlsx", "json"]
    
    def __init__(self):
        super().__init__()
        self._pandas_available = False
        self._openpyxl_available = False
        self._check_dependencies()
    
    def _check_dependencies(self):
        """Check for available Excel libraries."""
        self.missing_dependencies = []
        
        try:
            import pandas
            self._pandas_available = True
        except ImportError:
            self._pandas_available = False
            self.missing_dependencies.append("pandas")
        
        try:
            import openpyxl
            self._openpyxl_available = True
        except ImportError:
            self._openpyxl_available = False
            self.missing_dependencies.append("openpyxl")
        
        self.dependencies_available = self._pandas_available and self._openpyxl_available
    
    def _get_valid_extensions(self) -> List[str]:
        return [".xlsx", ".xls", ".csv"]
    
    def _get_output_extension(self) -> str:
        return ".csv"
    
    def convert(
        self,
        input_file: Path,
        output_file: Path,
        options: Optional[ConversionOptions] = None,
    ) -> ConversionResult:
        """Convert Excel to CSV."""
        return self.excel_to_csv(input_file, output_file, options)
    
    def excel_to_csv(
        self,
        input_file: Path,
        output_file: Path,
        options: Optional[ConversionOptions] = None,
        sheet_name: Optional[str] = None,
    ) -> ConversionResult:
        """Convert Excel file to CSV."""
        if not self._pandas_available:
            return ConversionResult(
                success=False,
                input_file=input_file,
                error="pandas library required for Excel conversion",
            )
        
        start_time = time.time()
        
        try:
            import pandas as pd
            
            # Read Excel file
            if sheet_name:
                df = pd.read_excel(input_file, sheet_name=sheet_name)
            else:
                df = pd.read_excel(input_file)
            
            output_file.parent.mkdir(parents=True, exist_ok=True)
            df.to_csv(output_file, index=False)
            
            return ConversionResult(
                success=True,
                input_file=input_file,
                output_file=output_file,
                duration=time.time() - start_time,
                details={
                    "rows": len(df),
                    "columns": len(df.columns),
                },
            )
        except Exception as e:
            return ConversionResult(
                success=False,
                input_file=input_file,
                error=str(e),
                duration=time.time() - start_time,
            )
    
    def csv_to_excel(
        self,
        input_file: Path,
        output_file: Path,
        options: Optional[ConversionOptions] = None,
    ) -> ConversionResult:
        """Convert CSV file to Excel."""
        if not self._pandas_available or not self._openpyxl_available:
            return ConversionResult(
                success=False,
                input_file=input_file,
                error="pandas and openpyxl libraries required for Excel conversion",
            )
        
        start_time = time.time()
        
        try:
            import pandas as pd
            
            df = pd.read_csv(input_file)
            
            output_file.parent.mkdir(parents=True, exist_ok=True)
            df.to_excel(output_file, index=False, engine='openpyxl')
            
            return ConversionResult(
                success=True,
                input_file=input_file,
                output_file=output_file,
                duration=time.time() - start_time,
                details={
                    "rows": len(df),
                    "columns": len(df.columns),
                },
            )
        except Exception as e:
            return ConversionResult(
                success=False,
                input_file=input_file,
                error=str(e),
                duration=time.time() - start_time,
            )
    
    def excel_to_json(
        self,
        input_file: Path,
        output_file: Path,
        options: Optional[ConversionOptions] = None,
        sheet_name: Optional[str] = None,
    ) -> ConversionResult:
        """Convert Excel file to JSON."""
        if not self._pandas_available:
            return ConversionResult(
                success=False,
                input_file=input_file,
                error="pandas library required for JSON conversion",
            )
        
        start_time = time.time()
        
        try:
            import pandas as pd
            
            if sheet_name:
                df = pd.read_excel(input_file, sheet_name=sheet_name)
            else:
                df = pd.read_excel(input_file)
            
            output_file.parent.mkdir(parents=True, exist_ok=True)
            df.to_json(output_file, orient='records', indent=2)
            
            return ConversionResult(
                success=True,
                input_file=input_file,
                output_file=output_file,
                duration=time.time() - start_time,
                details={
                    "rows": len(df),
                    "columns": len(df.columns),
                },
            )
        except Exception as e:
            return ConversionResult(
                success=False,
                input_file=input_file,
                error=str(e),
                duration=time.time() - start_time,
            )
    
    def get_sheet_names(self, input_file: Path) -> List[str]:
        """Get list of sheet names in an Excel file."""
        if not self._pandas_available:
            return []
        
        try:
            import pandas as pd
            xl = pd.ExcelFile(input_file)
            return xl.sheet_names
        except Exception:
            return []
    
    def extract_sheets(
        self,
        input_file: Path,
        output_dir: Path,
        options: Optional[ConversionOptions] = None,
    ) -> List[ConversionResult]:
        """Extract each sheet to a separate CSV file."""
        if not self._pandas_available:
            return [ConversionResult(
                success=False,
                input_file=input_file,
                error="pandas library required for sheet extraction",
            )]
        
        results = []
        
        try:
            import pandas as pd
            
            output_dir.mkdir(parents=True, exist_ok=True)
            xl = pd.ExcelFile(input_file)
            
            for sheet_name in xl.sheet_names:
                start_time = time.time()
                
                df = pd.read_excel(xl, sheet_name=sheet_name)
                output_file = output_dir / f"{input_file.stem}_{sheet_name}.csv"
                df.to_csv(output_file, index=False)
                
                results.append(ConversionResult(
                    success=True,
                    input_file=input_file,
                    output_file=output_file,
                    duration=time.time() - start_time,
                    details={
                        "sheet": sheet_name,
                        "rows": len(df),
                    },
                ))
        except Exception as e:
            results.append(ConversionResult(
                success=False,
                input_file=input_file,
                error=str(e),
            ))
        
        return results
