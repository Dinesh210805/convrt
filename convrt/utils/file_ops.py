"""
File operation utilities for convrt.
"""

import os
from pathlib import Path
from typing import List, Optional, Tuple
from datetime import datetime

from convrt.config import FILE_EXTENSIONS, get_file_type, get_file_icon


def get_files_in_directory(
    directory: Path,
    file_types: Optional[List[str]] = None,
    include_dirs: bool = True,
    show_hidden: bool = False,
) -> List[Tuple[Path, dict]]:
    """
    Get all files in a directory with metadata.
    
    Args:
        directory: Directory to scan
        file_types: Filter by file types (e.g., ["pdf", "word"])
        include_dirs: Include subdirectories in results
        show_hidden: Include hidden files/folders
        
    Returns:
        List of tuples (Path, metadata_dict)
    """
    files = []
    
    try:
        entries = sorted(directory.iterdir(), key=lambda x: (not x.is_dir(), x.name.lower()))
    except PermissionError:
        return files
    
    for entry in entries:
        # Skip hidden files unless requested
        if not show_hidden and entry.name.startswith("."):
            continue
            
        # Handle directories
        if entry.is_dir():
            if include_dirs:
                files.append((entry, {
                    "type": "folder",
                    "icon": "📁",
                    "size": None,
                    "modified": get_modified_time(entry),
                }))
            continue
            
        # Get file type
        file_type = get_file_type(entry)
        
        # Filter by type if specified
        if file_types and file_type not in file_types:
            continue
            
        files.append((entry, {
            "type": file_type,
            "icon": get_file_icon(entry),
            "size": entry.stat().st_size,
            "modified": get_modified_time(entry),
        }))
    
    return files


def get_modified_time(path: Path) -> str:
    """Get formatted modification time of a file."""
    try:
        mtime = path.stat().st_mtime
        return datetime.fromtimestamp(mtime).strftime("%Y-%m-%d %H:%M")
    except (OSError, ValueError):
        return ""


def format_file_size(size_bytes: Optional[int]) -> str:
    """Format file size in human-readable format."""
    if size_bytes is None:
        return ""
    
    for unit in ["B", "KB", "MB", "GB"]:
        if size_bytes < 1024:
            if unit == "B":
                return f"{size_bytes} {unit}"
            return f"{size_bytes:.1f} {unit}"
        size_bytes /= 1024
    
    return f"{size_bytes:.1f} TB"


def ensure_output_dir(base_dir: Path, output_name: str = "converted") -> Path:
    """
    Ensure output directory exists and return its path.
    
    Args:
        base_dir: Base directory (usually current working directory)
        output_name: Name of the output folder
        
    Returns:
        Path to the output directory
    """
    output_dir = base_dir / output_name
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir


def get_unique_filename(output_dir: Path, filename: str) -> Path:
    """
    Get a unique filename in the output directory.
    
    If file already exists, adds a number suffix: file(1).ext, file(2).ext, etc.
    
    Args:
        output_dir: Directory where file will be saved
        filename: Desired filename
        
    Returns:
        Unique path for the file
    """
    output_path = output_dir / filename
    
    if not output_path.exists():
        return output_path
    
    # Split name and extension
    stem = output_path.stem
    suffix = output_path.suffix
    
    counter = 1
    while True:
        new_name = f"{stem}({counter}){suffix}"
        new_path = output_dir / new_name
        if not new_path.exists():
            return new_path
        counter += 1


def get_compatible_files(directory: Path, source_type: str) -> List[Path]:
    """
    Get all files compatible with a specific conversion type.
    
    Args:
        directory: Directory to scan
        source_type: Type of files to find (e.g., "pdf", "word", "image")
        
    Returns:
        List of compatible file paths
    """
    extensions = FILE_EXTENSIONS.get(source_type, [])
    files = []
    
    try:
        for entry in directory.iterdir():
            if entry.is_file() and entry.suffix.lower() in extensions:
                files.append(entry)
    except PermissionError:
        pass
    
    return sorted(files, key=lambda x: x.name.lower())


def calculate_total_size(files: List[Path]) -> int:
    """Calculate total size of a list of files."""
    total = 0
    for f in files:
        try:
            total += f.stat().st_size
        except OSError:
            pass
    return total
