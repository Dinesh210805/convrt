"""
Input validation utilities for convrt.
"""

import os
from pathlib import Path
from typing import List, Optional, Tuple

from convrt.config import FILE_EXTENSIONS


def validate_file_exists(file_path: Path) -> Tuple[bool, str]:
    """
    Validate that a file exists and is readable.
    
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not file_path.exists():
        return False, f"File not found: {file_path}"
    
    if not file_path.is_file():
        return False, f"Not a file: {file_path}"
    
    if not os.access(file_path, os.R_OK):
        return False, f"Cannot read file: {file_path}"
    
    return True, ""


def validate_file_type(file_path: Path, expected_type: str) -> Tuple[bool, str]:
    """
    Validate that a file is of the expected type.
    
    Args:
        file_path: Path to the file
        expected_type: Expected file type (e.g., "pdf", "word")
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    extensions = FILE_EXTENSIONS.get(expected_type, [])
    
    if not extensions:
        return False, f"Unknown file type: {expected_type}"
    
    if file_path.suffix.lower() not in extensions:
        expected = ", ".join(extensions)
        return False, f"Expected {expected_type} file ({expected}), got {file_path.suffix}"
    
    return True, ""


def validate_output_path(output_path: Path) -> Tuple[bool, str]:
    """
    Validate that an output path is writable.
    
    Returns:
        Tuple of (is_valid, error_message)
    """
    # Check if parent directory exists
    parent = output_path.parent
    
    if not parent.exists():
        try:
            parent.mkdir(parents=True, exist_ok=True)
        except PermissionError:
            return False, f"Cannot create directory: {parent}"
        except OSError as e:
            return False, f"Error creating directory: {e}"
    
    # Check if we can write to the directory
    if not os.access(parent, os.W_OK):
        return False, f"Cannot write to directory: {parent}"
    
    # Check if file already exists
    if output_path.exists():
        if not os.access(output_path, os.W_OK):
            return False, f"Cannot overwrite file: {output_path}"
    
    return True, ""


def validate_files_for_conversion(
    files: List[Path],
    source_type: str
) -> Tuple[List[Path], List[Tuple[Path, str]]]:
    """
    Validate a list of files for conversion.
    
    Args:
        files: List of file paths to validate
        source_type: Expected source file type
        
    Returns:
        Tuple of (valid_files, invalid_files_with_errors)
    """
    valid = []
    invalid = []
    
    for file_path in files:
        # Check file exists
        exists_ok, exists_msg = validate_file_exists(file_path)
        if not exists_ok:
            invalid.append((file_path, exists_msg))
            continue
        
        # Check file type
        type_ok, type_msg = validate_file_type(file_path, source_type)
        if not type_ok:
            invalid.append((file_path, type_msg))
            continue
        
        valid.append(file_path)
    
    return valid, invalid


def validate_batch_size(files: List[Path], max_size_mb: int = 500) -> Tuple[bool, str]:
    """
    Validate that total batch size is within limits.
    
    Args:
        files: List of files to check
        max_size_mb: Maximum allowed total size in MB
        
    Returns:
        Tuple of (is_valid, warning_message)
    """
    total_size = sum(f.stat().st_size for f in files if f.exists())
    max_size_bytes = max_size_mb * 1024 * 1024
    
    if total_size > max_size_bytes:
        size_mb = total_size / (1024 * 1024)
        return False, f"Total size ({size_mb:.1f} MB) exceeds limit ({max_size_mb} MB)"
    
    return True, ""
