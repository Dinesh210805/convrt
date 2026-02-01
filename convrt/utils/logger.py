"""
Logging utilities for convrt.
"""

import logging
import sys
from datetime import datetime
from pathlib import Path
from typing import Optional

from convrt.config import LOG_DIR, ensure_config_dirs


def setup_logger(
    name: str = "convrt",
    level: int = logging.INFO,
    log_to_file: bool = True,
) -> logging.Logger:
    """
    Set up and configure the application logger.
    
    Args:
        name: Logger name
        level: Logging level
        log_to_file: Whether to also log to a file
        
    Returns:
        Configured logger instance
    """
    logger = logging.getLogger(name)
    logger.setLevel(level)
    
    # Clear existing handlers
    logger.handlers.clear()
    
    # Console handler (only for errors in TUI mode)
    console_handler = logging.StreamHandler(sys.stderr)
    console_handler.setLevel(logging.ERROR)
    console_format = logging.Formatter("%(levelname)s: %(message)s")
    console_handler.setFormatter(console_format)
    logger.addHandler(console_handler)
    
    # File handler
    if log_to_file:
        ensure_config_dirs()
        log_file = LOG_DIR / f"convrt_{datetime.now().strftime('%Y%m%d')}.log"
        
        file_handler = logging.FileHandler(log_file, encoding="utf-8")
        file_handler.setLevel(level)
        file_format = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )
        file_handler.setFormatter(file_format)
        logger.addHandler(file_handler)
    
    return logger


def get_logger(name: str = "convrt") -> logging.Logger:
    """
    Get an existing logger or create a new one.
    
    Args:
        name: Logger name
        
    Returns:
        Logger instance
    """
    logger = logging.getLogger(name)
    
    # If logger has no handlers, set it up
    if not logger.handlers:
        return setup_logger(name)
    
    return logger


class ConversionLogger:
    """
    Logger for tracking conversion operations.
    
    Logs conversion details and provides summary statistics.
    """
    
    def __init__(self):
        self.logger = get_logger("convrt.conversion")
        self.operations = []
    
    def log_start(self, operation: str, files: list):
        """Log the start of a conversion operation."""
        self.logger.info(f"Starting {operation} with {len(files)} file(s)")
        self.operations.append({
            "operation": operation,
            "files": len(files),
            "start_time": datetime.now(),
            "results": [],
        })
    
    def log_file_success(self, input_file: Path, output_file: Path, duration: float):
        """Log a successful file conversion."""
        self.logger.info(f"Converted: {input_file.name} -> {output_file.name} ({duration:.2f}s)")
        if self.operations:
            self.operations[-1]["results"].append({
                "input": str(input_file),
                "output": str(output_file),
                "success": True,
                "duration": duration,
            })
    
    def log_file_error(self, input_file: Path, error: str):
        """Log a failed file conversion."""
        self.logger.error(f"Failed: {input_file.name} - {error}")
        if self.operations:
            self.operations[-1]["results"].append({
                "input": str(input_file),
                "success": False,
                "error": error,
            })
    
    def log_complete(self):
        """Log completion of a conversion operation."""
        if not self.operations:
            return
        
        op = self.operations[-1]
        op["end_time"] = datetime.now()
        
        results = op["results"]
        success = sum(1 for r in results if r.get("success"))
        failed = len(results) - success
        
        duration = (op["end_time"] - op["start_time"]).total_seconds()
        
        self.logger.info(
            f"Completed {op['operation']}: {success} succeeded, {failed} failed "
            f"in {duration:.2f}s"
        )
    
    def get_summary(self) -> dict:
        """Get summary of the last operation."""
        if not self.operations:
            return {}
        
        op = self.operations[-1]
        results = op.get("results", [])
        
        return {
            "operation": op["operation"],
            "total": len(results),
            "success": sum(1 for r in results if r.get("success")),
            "failed": sum(1 for r in results if not r.get("success")),
            "duration": (op.get("end_time", datetime.now()) - op["start_time"]).total_seconds(),
            "results": results,
        }
